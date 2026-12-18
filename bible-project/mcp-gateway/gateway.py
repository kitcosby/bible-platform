#!/usr/bin/env python3
"""Lampy MCP gateway - Phases 2-5.

Serves a Streamable HTTP MCP endpoint on 127.0.0.1 only, authenticated by
opaque bearer tokens from a local token store (hashed, scoped, revocable).
The Phase 2 read tools are open to any read-scope token. Phase 5 adds
fs_write / fs_edit / exec_run for tokens carrying the "write" scope: file
writes are confined to the write roots under the same denylist as reads,
and execution runs as root via a single setuid-launched helper - the
general-access path the owner granted so the connected agent can work in
the Lampy environment and run the project's test suites through this
gateway. All calls are audit-logged without secrets.

Design notes (requirements doc 2026-11-12):
- SEC-1: binds localhost; exposure is a separate phase.
- SEC-2: dedicated credentials, stored hashed, rotation/revocation via
  gw_admin.py. The OAuth authorization server for ChatGPT (Phase 4) will
  issue tokens into this same store; the verifier does not change.
- SEC-4: runs as the unprivileged mcpgw user; filesystem tools are
  confined to allowlisted roots with a secret-file denylist; PostgreSQL
  access goes through the mcp_ro role (read-only transactions enforced
  server-side) plus a statement filter here as defense in depth.
- SEC-5: audit JSONL at /home/mcpgw/logs/audit.jsonl.
"""
import asyncio
import base64
import errno
import fcntl
import hashlib
import hmac
import json
import os
import re
import secrets
import socket
import sqlite3
import stat
import subprocess
import tempfile
import threading
import time
import urllib.request
import urllib.error
from datetime import datetime, timedelta, timezone
from pathlib import Path

import psycopg2
from oauth_as import PUBLIC_PREFIXES, mount_oauth
from mcp.server.fastmcp import FastMCP
from gateway_lifecycle import AccessLifecycleMiddleware, GatewayLifecycle, make_uvicorn_server
from mcp.server.transport_security import TransportSecuritySettings
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

BASE = Path("/home/mcpgw")
SECRETS = BASE / "secrets"
TOKEN_STORE = SECRETS / "tokens.json"
PG_CRED_FILE = SECRETS / "pg_mcp_ro.password"
PG_RW_CRED_FILE = SECRETS / "pg_mcp_rw.password"
PG_WRITE_STATE_FILE = SECRETS / "pg_write_state.json"
PG_DUMP_BIN = "/usr/local/pgsql/bin/pg_dump"
PG_RESTORE_BIN = "/usr/local/pgsql/bin/pg_restore"
SUPERVISOR_CONF = "/etc/supervisor/conf.d/lampy.conf"
DUMP_DIR = BASE / "dumps"
AUDIT_LOG = BASE / "logs" / "audit.jsonl"
WATCHDOG_STATUS_PATH = Path("/run/lampy/watchdog/status.json")
HOST = os.environ.get("MCPGW_HOST", "127.0.0.1")
PORT = int(os.environ.get("MCPGW_PORT", "8765"))
REQUEST_TIMEOUT_SECONDS = float(os.environ.get("MCPGW_REQUEST_TIMEOUT_SECONDS", "120"))
ACCESS_LIFECYCLE = GatewayLifecycle()
ALLOWED_HOSTS = os.environ.get(
    "MCPGW_ALLOWED_HOSTS", "127.0.0.1:*,localhost:*"
).split(",")

ROOTS = {
    "projects": BASE / "projects",
    "bible-website": Path("/opt/bible/website"),
    "bible-data": Path("/opt/bible"),
}
REPOS = {
    "bible-project": BASE / "projects" / "bible-project",
    "BibleApp": BASE / "projects" / "BibleApp",
}
# Kit, 2026-12-08: the Lampy tool may read every database on this
# PostgreSQL instance. mcp_ro holds CONNECT + SELECT on all tables in all
# schemas of each database below (templates excluded - not connectable
# targets). New databases must be added here AND granted to mcp_ro.
PG_DATABASES = [
    "artifact_catalog",
    "bible",
    "bible_app",
    "bible_app_debug",
    "bible_app_pwa_stage_20261109",
    "bible_dump_audit_20261112",
    "bible_greek_bridge_test_20261106",
    "bible_hebrew_variant_shadow_20261107",
    "bible_reconcile_20261111",
    "bible_restore_verify_20261106",
    "bible_search_prod_20261111",
    "bible_search_stage_20261109",
    "ceg_app_fixture_20261201",
    "ceg_ddl_fixture_20261202",
    "ceg_ddl_fixture_inc48_20261202",
    "ceg_ddl_fixture_inc48b_20261202",
    "ceg_ddl_fixture_inc49_20261202",
    "ceg_ddl_fixture_inc49_export_20261202",
    "ceg_fixture_20261201",
    "ceg_inc50_20261202",
    "ceg_inc50_replay_20261202",
    "ceg_inc51_20261202",
    "ceg_inc53_20261203",
    "ceg_inc54_concurrency_20261203",
    "ceg_inc55_real_source_20261203",
    "ceg_inc56_annotation_boundary_20261203",
    "forum",
    "gwen_lab_bible",
    "gwen_lab_rtheory",
    "gwen_training",
    "postgres",
    "rtheory",
]
DENY_COMPONENT = re.compile(
    r"((^|\.)env($|\.)|\.envrc$|secret|credential|\.key$|\.pem$"
    r"|^id_(rsa|ed25519|toe)|\.password$|\.cred$|tokens\.json$)",
    re.IGNORECASE,
)
MAX_READ_BYTES = 256 * 1024
WRITE_ROOTS = {
    **ROOTS,
    "stage": Path("/opt/stage"),
    "bible-app-api": Path("/opt/bible-app-api"),
}
MAX_WRITE_BYTES = 1024 * 1024
# The distro ships no sudo: the privileged path is a setuid launcher
# (root:root 4755) that refuses every caller except mcpgw and execs the
# root-owned helper. See root_helper_launcher.c / root_helper.py.
ROOT_HELPER = "/usr/local/bin/mcpgw-root-helper"

# ---------------------------------------------------------------- LAMPY-CR-001
# Dedicated inbox tools for the Muse->GPT channel in the gpt-queue
# (Phase 6). The queue lives inside the existing "projects" root, so
# no new filesystem roots are needed. MCPGW_QUEUE_DIR exists as a
# testability hook only: it lets a development instance run against a
# scratch queue with zero production contact. The default is exactly
# the production layout.
QUEUE_DIR = Path(os.environ.get(
    "MCPGW_QUEUE_DIR", str(BASE / "projects" / "gpt-queue")))
INBOX_DIR = QUEUE_DIR / "inbox"
ACKS_DIR = INBOX_DIR / "acks"
OUTBOX_DIR = QUEUE_DIR / "outbox"
MESSAGE_TYPES = ("note", "question", "decision", "handoff", "blocker",
                 "urgent")
MESSAGE_ID_RE = re.compile(
    r"^\d{8}T\d{6}(?:\d{6})?Z-(note|question|decision|handoff|blocker|urgent)"
    r"-[a-z0-9][a-z0-9-]{0,63}$")
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
TASK_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$")
ACK_STATES = ("read", "acted")  # forward-only: rank increases only
ACK_RANK = {state: rank for rank, state in enumerate(ACK_STATES, start=1)}

# ---------------------------------------------------------------- CR-005
# inbox_send idempotency. A caller may pass a `key`; the first call with
# a key atomically reserves it in a SQLite marker store inside the queue
# dir (the reservation, carrying the exact message id and content to be
# published, is committed BEFORE anything is published), then publishes,
# then finalizes the marker to state "sent" with the stored result.
# A later call with the same key and the same payload replays the stored
# result without re-sending; the same key with a different payload is a
# deterministic conflict. A marker left in "reserved" state by a crash
# between reservation and finalization is reconciled by the next call
# with that key (and by inbox_send_status): if the message file exists
# with the reserved content, the send is finalized; if it does not, the
# reserved content is published exactly once. The store path derives
# from QUEUE_DIR at call time so the MCPGW_QUEUE_DIR test hook and the
# test suites' rebinding keep working. Fails closed: when a key is
# supplied and the store cannot be opened, nothing is sent.
IDEMPOTENCY_KEY_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{7,127}$")
IDEMPOTENCY_STORE_NAME = "inbox-send-idempotency.db"


# ---------------------------------------------------------------- audit
def audit(event):
    event = {"ts": datetime.now(timezone.utc).isoformat(), **event}
    try:
        AUDIT_LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(AUDIT_LOG, "a") as f:
            f.write(json.dumps(event) + "\n")
    except OSError:
        pass


# ---------------------------------------------------------------- auth
def load_tokens():
    try:
        return json.loads(TOKEN_STORE.read_text()).get("tokens", [])
    except (OSError, json.JSONDecodeError):
        return []


def verify_token(presented):
    """Return the token record for a valid bearer token, else None."""
    if not presented or not presented.startswith("mcpgw1."):
        return None
    parts = presented.split(".")
    if len(parts) != 3:
        return None
    token_id, secret = parts[1], parts[2]
    digest = hashlib.sha256(secret.encode()).hexdigest()
    for rec in load_tokens():
        if rec.get("id") != token_id or rec.get("revoked"):
            continue
        if rec.get("expires") and rec["expires"] < time.time():
            continue
        if hmac.compare_digest(rec.get("sha256", ""), digest):
            return rec
    return None


PUBLIC_ORIGIN = os.environ.get(
    "MCPGW_PUBLIC_ORIGIN", "https://lampy.taila7a335.ts.net"
).rstrip("/")


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        if request.url.path.startswith(PUBLIC_PREFIXES):
            return await call_next(request)  # OAuth/well-known self-authenticate
        auth = request.headers.get("authorization", "")
        token = auth[7:] if auth.lower().startswith("bearer ") else ""
        rec = verify_token(token)
        if rec is None:
            audit({"kind": "auth_reject", "path": request.url.path})
            return JSONResponse(
                {"error": "unauthorized"}, status_code=401,
                headers={
                    "WWW-Authenticate": (
                        'Bearer resource_metadata="'
                        + PUBLIC_ORIGIN
                        + '/.well-known/oauth-protected-resource"'
                    )
                },
            )
        request.state.token_id = rec["id"]
        request.state.scopes = rec.get("scopes", [])
        if "read" not in request.state.scopes:
            return JSONResponse({"error": "insufficient scope"}, status_code=403)
        return await call_next(request)


# ---------------------------------------------------------------- helpers
def safe_path(root_name, subpath, roots=None):
    roots = ROOTS if roots is None else roots
    if root_name not in roots:
        raise ValueError(
            f"unknown root {root_name!r}; choose from {sorted(roots)}")
    root = roots[root_name].resolve()
    target = (root / subpath).resolve() if subpath else root
    if not target.is_relative_to(root):
        raise ValueError("path escapes the allowlisted root")
    rel_parts = target.relative_to(root).parts
    for part in rel_parts:
        if part == ".git" or DENY_COMPONENT.search(part):
            raise ValueError(f"path component denied: {part}")
    return target


def run_fixed(argv, cwd=None, timeout=25, max_lines=400):
    proc = subprocess.run(
        argv, cwd=cwd, capture_output=True, text=True, timeout=timeout
    )
    out = (proc.stdout or "").splitlines()
    err = (proc.stderr or "").strip()
    return {
        "exit_code": proc.returncode,
        "stdout": "\n".join(out[:max_lines]),
        "truncated": len(out) > max_lines,
        **({"stderr": err[:500]} if err else {}),
    }


def pg_connect(database):
    if database not in PG_DATABASES:
        raise ValueError(
            f"database {database!r} not allowlisted; choose from {PG_DATABASES}"
        )
    cred = PG_CRED_FILE.read_text().strip()
    return psycopg2.connect(
        host="127.0.0.1", dbname=database, user="mcp_ro", password=cred,
        connect_timeout=10,
    )


# ---------------------------------------------------------------- server
mcp = FastMCP(
    "lampy-bible-gateway",
    host=HOST,
    port=PORT,
    stateless_http=True,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=ALLOWED_HOSTS,
        allowed_origins=[f"http://{h}" for h in ALLOWED_HOSTS]
        + [f"https://{h}" for h in ALLOWED_HOSTS],
    ),
)
# The gateway's own release version, reported as serverInfo.version
# in the MCP initialize handshake (the SDK otherwise reports its own
# package version there). v2.0.0 (2026-12-08): the full admin tool
# set (31 tools) plus approval-time privilege tiers (full / data /
# read) and the configurable public origin. v2.1.0 (2026-12-09):
# James mail tools (34 tools) - mail_list / mail_get / mail_send,
# each caller fenced to its own mailbox by server-side identity.
GATEWAY_VERSION = "2.1.0"
mcp._mcp_server.version = GATEWAY_VERSION

RO = {"readOnlyHint": True, "destructiveHint": False, "openWorldHint": False}


@mcp.tool(annotations=RO)
def fs_list(root: str, subpath: str = "") -> dict:
    """List a directory inside an allowlisted root.
    Roots: projects (gateway clones), bible-website, bible-data."""
    target = safe_path(root, subpath)
    if not target.is_dir():
        raise ValueError(f"not a directory: {subpath or '.'}")
    entries = []
    for p in sorted(target.iterdir())[:500]:
        entries.append(
            {
                "name": p.name,
                "type": "dir" if p.is_dir() else "file",
                **({"size": p.stat().st_size} if p.is_file() else {}),
            }
        )
    audit({"kind": "tool", "tool": "fs_list", "root": root, "subpath": subpath})
    return {"root": root, "subpath": subpath, "entries": entries}


@mcp.tool(annotations=RO)
def fs_read(root: str, subpath: str) -> str:
    """Read a UTF-8 text file (max 256 KB) inside an allowlisted root.
    Secret-shaped files (.env, keys, credential stores) are denied.

    Returns the file content as a plain string. (Changed 2026-11-12 from
    a {root, subpath, content} dict: ChatGPT's connector surfaced the
    structured result to the agent as an empty object {}, which blocked
    read-dependent workflows; plain text content is surfaced correctly.)"""
    target = safe_path(root, subpath)
    if not target.is_file():
        raise ValueError(f"not a file: {subpath}")
    if target.stat().st_size > MAX_READ_BYTES:
        raise ValueError("file larger than 256 KB read cap")
    try:
        text = target.read_bytes().decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError("not a UTF-8 text file")
    audit({"kind": "tool", "tool": "fs_read", "root": root, "subpath": subpath})
    return text


def _denied_name(name):
    return name == ".git" or bool(DENY_COMPONENT.search(name))


def _searchable_files(base):
    """Yield the files under base that fs_read would be allowed to open:
    no denied path component (the same DENY_COMPONENT rule fs_read
    enforces), no .git, and no symlinks. This keeps the fs_search
    boundary identical to the fs_read boundary (finding F6)."""
    if os.path.isfile(base):
        yield str(base)
        return
    for dirpath, dirnames, filenames in os.walk(str(base)):
        dirnames[:] = sorted(
            d for d in dirnames
            if not _denied_name(d)
            and not os.path.islink(os.path.join(dirpath, d))
        )
        for name in sorted(filenames):
            if _denied_name(name):
                continue
            fpath = os.path.join(dirpath, name)
            if not os.path.islink(fpath):
                yield fpath


@mcp.tool(annotations=RO)
def fs_search(root: str, pattern: str, subpath: str = "") -> dict:
    """Search file contents (regex) under an allowlisted root.
    Returns at most 200 matching lines in grep -n format. Traversal
    applies exactly the fs_read denylist, so files fs_read would refuse
    (secret/credential/env/key material) are never searched."""
    target = safe_path(root, subpath)
    try:
        rx = re.compile(pattern)
    except re.error as e:
        raise ValueError(f"invalid regex: {e}")
    matches = []
    truncated = False
    for fpath in _searchable_files(target):
        try:
            if os.path.getsize(fpath) > 1024 * 1024:
                continue
            with open(fpath, "rb") as f:
                raw = f.read()
        except OSError:
            continue
        if b"\x00" in raw[:8192]:
            continue  # binary file, like grep -I
        text = raw.decode("utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            if rx.search(line):
                matches.append(f"{fpath}:{lineno}:{line[:1000]}")
                if len(matches) >= 200:
                    truncated = True
                    break
        if truncated:
            break
    audit({"kind": "tool", "tool": "fs_search", "root": root})
    return {"root": root, "subpath": subpath,
            "matches": "\n".join(matches), "truncated": truncated}


def _repo_path(repo):
    if repo not in REPOS:
        raise ValueError(f"unknown repo {repo!r}; choose from {sorted(REPOS)}")
    return REPOS[repo]


@mcp.tool(annotations=RO)
def git_status(repo: str) -> dict:
    """Working-tree status and HEAD of a gateway repo clone
    (bible-project or BibleApp)."""
    path = _repo_path(repo)
    res = run_fixed(["git", "status", "--porcelain=v1", "--branch"], cwd=path)
    audit({"kind": "tool", "tool": "git_status", "repo": repo})
    return {"repo": repo, **res}


@mcp.tool(annotations=RO)
def git_log(repo: str, count: int = 20) -> dict:
    """Recent commit log of a gateway repo clone."""
    path = _repo_path(repo)
    count = max(1, min(int(count), 100))
    res = run_fixed(
        ["git", "log", f"-{count}", "--oneline", "--decorate"], cwd=path
    )
    audit({"kind": "tool", "tool": "git_log", "repo": repo})
    return {"repo": repo, **res}


@mcp.tool(annotations=RO)
def git_branches(repo: str) -> dict:
    """Local and remote branches of a gateway repo clone."""
    path = _repo_path(repo)
    res = run_fixed(["git", "branch", "-a"], cwd=path)
    audit({"kind": "tool", "tool": "git_branches", "repo": repo})
    return {"repo": repo, **res}


def _resolve_ref(path, ref):
    """Resolve a user-supplied ref to a verified commit SHA, or raise.
    Refs are never passed to git unresolved: a leading-dash ref would be
    parsed by git as an option (e.g. --output writes a file), so the
    only values that ever reach a git command line are hex SHAs
    (finding F7)."""
    if not ref or ref.startswith("-") or \
            not re.fullmatch(r"[A-Za-z0-9._/\-^~]+", ref):
        raise ValueError(f"suspicious ref: {ref!r}")
    res = run_fixed(
        ["git", "rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"],
        cwd=path,
    )
    sha = (res["stdout"] or "").strip()
    if res["exit_code"] != 0 or not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError(f"unresolvable ref: {ref!r}")
    return sha


def _resolve_diff_spec(path, ref_a, ref_b):
    if ref_b:
        return [_resolve_ref(path, ref_a), _resolve_ref(path, ref_b)]
    if "..." in ref_a:
        a, _, b = ref_a.partition("...")
        return [f"{_resolve_ref(path, a)}...{_resolve_ref(path, b)}"]
    if ".." in ref_a:
        a, _, b = ref_a.partition("..")
        return [f"{_resolve_ref(path, a)}..{_resolve_ref(path, b)}"]
    return [_resolve_ref(path, ref_a)]


@mcp.tool(annotations=RO)
def git_diff(repo: str, ref_a: str = "HEAD", ref_b: str = "") -> dict:
    """Diff of a gateway repo clone: ref_a..ref_b, or working tree vs ref_a
    when ref_b is empty. Output capped at 400 lines. Refs are resolved to
    commit SHAs before use (see _resolve_ref)."""
    path = _repo_path(repo)
    argv = ["git", "diff", "--stat"] + _resolve_diff_spec(path, ref_a, ref_b)
    res = run_fixed(argv, cwd=path)
    audit({"kind": "tool", "tool": "git_diff", "repo": repo})
    return {"repo": repo, **res}


@mcp.tool(annotations=RO)
def pg_databases() -> dict:
    """The allowlisted PostgreSQL databases, each with a live connection
    check and public-schema table count. The database is always chosen
    explicitly by name - never substituted."""
    out = []
    for db in PG_DATABASES:
        try:
            conn = pg_connect(db)
            cur = conn.cursor()
            cur.execute(
                "SELECT count(*) FROM information_schema.tables "
                "WHERE table_schema = 'public'"
            )
            out.append({"database": db, "reachable": True,
                        "public_tables": cur.fetchone()[0]})
            conn.close()
        except Exception as e:  # noqa: BLE001 - report, never hide
            out.append({"database": db, "reachable": False,
                        "error": str(e)[:200]})
    audit({"kind": "tool", "tool": "pg_databases"})
    return {"databases": out}


@mcp.tool(annotations=RO)
def pg_schema(database: str, table: str = "") -> dict:
    """Column listing for the public schema of an allowlisted database
    (one table when `table` is given)."""
    conn = pg_connect(database)
    cur = conn.cursor()
    if table:
        cur.execute(
            "SELECT column_name, data_type, is_nullable FROM "
            "information_schema.columns WHERE table_schema='public' AND "
            "table_name=%s ORDER BY ordinal_position", (table,),
        )
    else:
        cur.execute(
            "SELECT table_name, column_name, data_type, is_nullable FROM "
            "information_schema.columns WHERE table_schema='public' "
            "ORDER BY table_name, ordinal_position LIMIT 1000"
        )
    rows = [list(map(str, r)) for r in cur.fetchall()]
    conn.close()
    audit({"kind": "tool", "tool": "pg_schema", "database": database})
    return {"database": database, "table": table or None, "columns": rows}


def _sql_code_skeleton(stmt):
    """The statement with string-literal, quoted-identifier, and
    comment contents blanked to spaces. The keyword and semicolon
    checks run against this skeleton, so prose stored as DATA (a
    training lesson whose text mentions 'create', 'copy', or ';')
    is not mistaken for SQL code, while every keyword in a code
    position is still seen. PostgreSQL parses literals as data, so
    a keyword inside one can never act as a statement keyword; the
    scan keeps its full force exactly where execution could."""
    out = []
    i, n = 0, len(stmt)
    while i < n:
        c = stmt[i]
        if c == "'" or c == '"':
            quote = c
            j = i + 1
            while j < n:
                if stmt[j] == quote:
                    if j + 1 < n and stmt[j + 1] == quote:
                        j += 2
                        continue
                    j += 1
                    break
                j += 1
            out.append(quote + " " * max(0, j - i - 2) + quote)
            i = j
        elif c == "$":
            m = re.match(r"\$[A-Za-z_][A-Za-z_0-9]*\$|\$\$", stmt[i:])
            if m:
                tag = m.group(0)
                end = stmt.find(tag, i + len(tag))
                j = n if end == -1 else end + len(tag)
                out.append(" " * (j - i))
                i = j
            else:
                out.append(c)
                i += 1
        elif stmt.startswith("--", i):
            j = stmt.find("\n", i)
            j = n if j == -1 else j
            out.append(" " * (j - i))
            i = j
        elif stmt.startswith("/*", i):
            j = stmt.find("*/", i + 2)
            j = n if j == -1 else j + 2
            out.append(" " * (j - i))
            i = j
        else:
            out.append(c)
            i += 1
    return "".join(out)


SQL_FORBIDDEN = re.compile(
    r"\b(insert|update|delete|drop|alter|create|grant|revoke|truncate|copy|"
    r"vacuum|analyze|call|do|merge|replace|lock|comment|reindex|cluster|"
    r"refresh|security|definer)\b",
    re.IGNORECASE,
)


@mcp.tool(annotations=RO)
def pg_query(database: str, sql: str) -> dict:
    """Run ONE read-only SELECT/WITH query against an explicitly named
    allowlisted database. Writes are refused three ways: this filter,
    the read-only transaction default, and the mcp_ro role's grants.
    Rows capped at 200."""
    stmt = sql.strip().rstrip(";").strip()
    code = _sql_code_skeleton(stmt)
    if ";" in code:
        raise ValueError("a single statement only (no semicolons)")
    if not re.match(r"(?is)^(select|with)\b", code):
        raise ValueError("only SELECT / WITH queries are permitted")
    if SQL_FORBIDDEN.search(code):
        raise ValueError("statement contains a forbidden keyword")
    conn = pg_connect(database)
    try:
        cur = conn.cursor()
        cur.execute(stmt)
        cols = [d[0] for d in cur.description] if cur.description else []
        rows = [
            [None if v is None else str(v) for v in row]
            for row in cur.fetchmany(200)
        ]
        return {"database": database, "columns": cols, "rows": rows,
                "row_count": len(rows), "capped": len(rows) == 200}
    finally:
        conn.rollback()
        conn.close()
        audit({"kind": "tool", "tool": "pg_query", "database": database})


SQL_WRITE_FORBIDDEN = re.compile(
    r"\b(create|drop|alter|grant|revoke|truncate|copy|vacuum|analyze|call|do|"
    r"merge|replace|lock|comment|reindex|cluster|refresh|security|definer)\b",
    re.IGNORECASE,
)


def _pg_write_enabled() -> bool:
    """Server-side pg_write toggle (Kit, 2026-12-08). Flipped only on
    the host via gw_admin.py pg-write on|off; an absent or unreadable
    state file means OFF."""
    try:
        return json.loads(PG_WRITE_STATE_FILE.read_text()).get("enabled") is True
    except Exception:  # noqa: BLE001 - fail closed
        return False


def pg_write_connect(database):
    if database not in PG_DATABASES:
        raise ValueError(
            f"database {database!r} not allowlisted; choose from {PG_DATABASES}"
        )
    cred = PG_RW_CRED_FILE.read_text().strip()
    return psycopg2.connect(
        host="127.0.0.1", dbname=database, user="mcp_rw", password=cred,
        connect_timeout=10,
    )


def _watchdog_status_fields(path=WATCHDOG_STATUS_PATH) -> dict:
    """Read independent status; missing and stale data never imply health."""
    unavailable = {
        "gateway_process_state": "UNKNOWN", "local_mcp_state": "UNKNOWN",
        "public_mcp_state": "UNAVAILABLE", "gateway_release_id": None,
        "git_sha": None, "gateway_process_start_time": None,
        "mcp_protocol_version": None, "mcp_server_version": None,
        "registered_tool_count": None,
        "canonical_tool_manifest_sha256": None, "expected_manifest_count": None,
        "expected_manifest_sha256": None, "manifest_status": "UNAVAILABLE",
        "watchdog_state": "UNAVAILABLE", "last_successful_full_probe": None,
        "consecutive_failures": None, "watchdog_restart_count": None,
        "circuit_breaker": None, "observation_timestamp": None,
        "snapshot_age_seconds": None, "status_source": "independent_watchdog",
    }
    try:
        if not Path(path).is_file() or Path(path).stat().st_size > 65536:
            return unavailable
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        observed = datetime.fromisoformat(data["observed_at"]).timestamp()
        age = max(0, int(time.time() - observed))
        fields = {
            "gateway_process_state": data.get("gateway_process_state", "UNKNOWN"),
            "local_mcp_state": data.get("local_mcp_state", "UNKNOWN"),
            "public_mcp_state": data.get("public_mcp_state", "UNAVAILABLE"),
            "gateway_release_id": data.get("gateway_release_id"),
            "git_sha": data.get("git_sha"),
            "gateway_process_start_time": data.get("gateway_process_start_time"),
            "mcp_protocol_version": data.get("mcp_protocol_version"),
            "mcp_server_version": data.get("mcp_server_version"),
            "registered_tool_count": data.get("registered_tool_count"),
            "canonical_tool_manifest_sha256": data.get("manifest_sha256"),
            "expected_manifest_count": data.get("expected_manifest_count"),
            "expected_manifest_sha256": data.get("expected_manifest_sha256"),
            "manifest_status": data.get("manifest_status", "UNAVAILABLE"),
            "watchdog_state": data.get("watchdog_state", "UNKNOWN"),
            "last_successful_full_probe": data.get("last_successful_full_probe"),
            "consecutive_failures": data.get("consecutive_failures"),
            "watchdog_restart_count": data.get("watchdog_restart_count"),
            "circuit_breaker": data.get("circuit_breaker"),
            "observation_timestamp": data.get("observed_at"),
            "snapshot_age_seconds": age,
            "status_source": "independent_watchdog",
        }
        if age > 60:
            fields["local_mcp_state"] = "STALE"
            fields["watchdog_state"] = "STALE"
            if fields["manifest_status"] == "MATCH":
                fields["manifest_status"] = "UNAVAILABLE"
        return fields
    except Exception:
        return unavailable


@mcp.tool(annotations=RO)
def svc_probe() -> dict:
    """Availability probes for the Lampy service estate: TCP reachability
    of the fixed service ports plus three HTTP checks. (Supervisor's own
    socket is root-only by design, so this tool probes, it does not ask
    supervisor.)"""
    ports = {
        "flask_prod": 5057, "flask_staging": 5058, "express_prod": 8799,
        "express_staging": 8798, "postgres": 5432, "ollama": 11434,
        "apache": 80,
    }
    tcp = {}
    for name, port in ports.items():
        s = socket.socket()
        s.settimeout(2)
        try:
            s.connect(("127.0.0.1", port))
            tcp[name] = "open"
        except OSError:
            tcp[name] = "closed"
        finally:
            s.close()

    def http(url):
        try:
            with urllib.request.urlopen(url, timeout=5) as r:
                return r.status
        except urllib.error.HTTPError as e:
            return e.code
        except Exception:  # noqa: BLE001
            return None

    audit({"kind": "tool", "tool": "svc_probe"})
    return {
        "tcp": tcp,
        "http": {
            "flask_prod_books": http("http://127.0.0.1:5057/api/books"),
            "flask_staging_books": http("http://127.0.0.1:5058/api/books"),
            "express_prod_variant_noauth": http(
                "http://127.0.0.1:8799/api/lexicon/hebrew-vowel-variants/"
                "by-word/238432"
            ),
        },
        "qa0006_audit_tail": _audit_log_check(),
        "watchdog": _watchdog_status_fields(),
    }


# ---------------------------------------------------------------- Phase 5
# Write + execution tools. These exist so the connected agent can do real
# work in the Lampy environment through this gateway - edit code, run the
# project's test suites, administer services - instead of through a
# separate remote-desktop tunnel. They require the "write" scope on the
# caller's token; the read tools above never do. File operations stay
# inside WRITE_ROOTS under the same denylist as reads; execution is
# delegated to a root helper reachable from this process only through a
# setuid launcher that accepts no caller but mcpgw.
WR = {"readOnlyHint": False, "destructiveHint": True, "openWorldHint": False}


def _current_scopes():
    """Scopes of the token on the in-flight request, as the
    AuthMiddleware recorded them. Fail closed: no context, no scopes."""
    try:
        request = mcp.get_context().request_context.request
        return list(getattr(request.state, "scopes", []) or [])
    except Exception:  # noqa: BLE001 - fail closed on any doubt
        return []


def _require_write():
    scopes = _current_scopes()
    if "write" not in scopes:
        raise ValueError(
            "this tool requires the 'write' scope "
            f"(token scopes: {scopes or 'none'})"
        )


def _require_data_write():
    """Data-tier write gate (Kit, 2026-12-08): connections approved
    at the 'data' tier (scope 'data') may use the data-write tools -
    pg_write, pg_dump, fs_write, fs_edit, inbox_send, inbox_ack -
    but not the host-administration tools, which keep requiring the
    full 'write' scope via _require_write()."""
    scopes = _current_scopes()
    if "write" not in scopes and "data" not in scopes:
        raise ValueError(
            "this tool requires the 'write' or 'data' scope "
            f"(token scopes: {scopes or 'none'})"
        )


def _current_token_id():
    """Id of the token on the in-flight request, as the AuthMiddleware
    recorded it. This is the strongest caller identity the gateway has:
    token-grade, not a cryptographic agent identity. None when there is
    no request context."""
    try:
        request = mcp.get_context().request_context.request
        return getattr(request.state, "token_id", None)
    except Exception:  # noqa: BLE001 - no context, no identity
        return None


def _root_helper(req, timeout=40):
    proc = subprocess.run(
        [ROOT_HELPER],
        input=json.dumps(req), capture_output=True, text=True,
        timeout=timeout,
    )
    if proc.returncode != 0:
        raise ValueError(
            f"root helper failed (exit {proc.returncode}): "
            f"{(proc.stderr or '').strip()[:300]}"
        )
    try:
        res = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise ValueError("root helper returned unparseable output")
    if not res.get("ok"):
        raise ValueError(res.get("error", "root helper error"))
    return res


@mcp.tool(annotations=WR)
def pg_write(database: str, sql: str) -> dict:
    """Run ONE INSERT / UPDATE / DELETE against an explicitly named
    allowlisted database, as the mcp_rw role. Triple-gated: the
    caller's token must carry the 'write' or 'data' scope, the server-side
    pg-write toggle must be ON (gw_admin.py pg-write on, on the host;
    default OFF), and the statement must be DML only - DDL and
    administrative statements are refused. Commits on success and
    returns the affected row count; the statement is audit-logged."""
    _require_data_write()
    if not _pg_write_enabled():
        raise ValueError(
            "pg_write is toggled OFF on the server "
            "(gw_admin.py pg-write on enables it)"
        )
    stmt = sql.strip().rstrip(";").strip()
    code = _sql_code_skeleton(stmt)
    if ";" in code:
        raise ValueError("a single statement only (no semicolons)")
    if SQL_WRITE_FORBIDDEN.search(code):
        raise ValueError("statement contains a forbidden keyword (DML only)")
    if re.match(r"(?is)^(insert|update|delete)\b", code):
        pass
    elif re.match(r"(?is)^with\b", code) and re.search(
        r"\)\s*(insert|update|delete)\b", code, re.IGNORECASE
    ):
        pass
    else:
        raise ValueError(
            "only INSERT / UPDATE / DELETE statements are permitted"
        )
    conn = pg_write_connect(database)
    try:
        cur = conn.cursor()
        cur.execute(stmt)
        n = cur.rowcount
        conn.commit()
        return {"database": database, "rowcount": n, "committed": True}
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
        audit({"kind": "tool", "tool": "pg_write", "database": database,
               "statement": stmt[:500]})


@mcp.tool(annotations=WR)
def pg_dump(database: str, format: str = "custom",
            schema_only: bool = False) -> dict:
    """Start a pg_dump of an allowlisted database into the gateway's
    dumps directory, running as the read-only mcp_ro role in a
    background thread - poll pg_dump_status for completion. Requires
    the 'write' or 'data' scope: a dump is a full copy of the data. Formats:
    custom (compressed, pg_restore-ready) or plain (SQL text)."""
    _require_data_write()
    if database not in PG_DATABASES:
        raise ValueError(
            f"database {database!r} not allowlisted; choose from {PG_DATABASES}"
        )
    if format not in ("custom", "plain"):
        raise ValueError("format must be 'custom' or 'plain'")
    DUMP_DIR.mkdir(parents=True, exist_ok=True)
    try:
        DUMP_DIR.chmod(0o700)
    except OSError:
        pass
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dump_id = f"{database}-{stamp}-{secrets.token_hex(2)}"
    path = DUMP_DIR / (dump_id + (".dump" if format == "custom" else ".sql"))
    sidecar = DUMP_DIR / (dump_id + ".json")
    argv = [PG_DUMP_BIN, "-h", "127.0.0.1", "-U", "mcp_ro",
            "-d", database, "-F", "c" if format == "custom" else "p",
            "-f", str(path)]
    if schema_only:
        argv.append("--schema-only")
    env = {**os.environ,
           "PGPASSWORD": PG_CRED_FILE.read_text().strip()}
    state = {
        "dump_id": dump_id, "database": database, "format": format,
        "schema_only": bool(schema_only), "path": str(path),
        "status": "running",
        "started_at": datetime.now(timezone.utc).isoformat(),
        "finished_at": None, "size": None, "sha256": None,
        "error": None, "gateway_pid": os.getpid(),
    }
    sidecar.write_text(json.dumps(state, indent=2))

    def _run():
        try:
            proc = subprocess.run(argv, env=env, capture_output=True,
                                  text=True, timeout=3600)
            if proc.returncode == 0:
                h = hashlib.sha256()
                with open(path, "rb") as f:
                    for chunk in iter(lambda: f.read(1 << 20), b""):
                        h.update(chunk)
                state.update(status="done", size=path.stat().st_size,
                             sha256=h.hexdigest())
            else:
                state.update(status="failed",
                             error=(proc.stderr or "")[:500])
        except Exception as e:  # noqa: BLE001 - recorded, never hidden
            state.update(status="failed", error=str(e)[:500])
        state["finished_at"] = datetime.now(timezone.utc).isoformat()
        try:
            sidecar.write_text(json.dumps(state, indent=2))
        except OSError:
            pass

    threading.Thread(target=_run, daemon=True).start()
    audit({"kind": "tool", "tool": "pg_dump", "database": database,
           "dump_id": dump_id, "format": format,
           "schema_only": bool(schema_only)})
    return {"dump_id": dump_id, "database": database, "path": str(path),
            "status": "running"}


@mcp.tool(annotations=RO)
def pg_dump_status(dump_id: str = "") -> dict:
    """Status of pg_dump jobs: one dump when dump_id is given, else the
    20 most recent. A dump left 'running' by a gateway restart is
    reported as interrupted - its partial file is not a backup."""
    if not DUMP_DIR.is_dir():
        return {"dumps": []}
    if dump_id:
        if not re.fullmatch(r"[A-Za-z0-9._-]+", dump_id):
            raise ValueError("invalid dump_id")
        files = [DUMP_DIR / (dump_id + ".json")]
    else:
        files = sorted(DUMP_DIR.glob("*.json"),
                       key=lambda f: f.stat().st_mtime, reverse=True)[:20]
    out = []
    for f in files:
        try:
            st = json.loads(f.read_text())
        except Exception:  # noqa: BLE001 - skip unreadable sidecars
            continue
        if st.get("status") == "running" and \
                st.get("gateway_pid") != os.getpid():
            st = {**st, "status": "interrupted",
                  "error": "gateway restarted while the dump was running"}
        out.append(st)
    audit({"kind": "tool", "tool": "pg_dump_status",
           "dump_id": dump_id or None})
    return {"dumps": out}


def _dump_record(dump_id):
    if not re.fullmatch(r"[A-Za-z0-9._-]+", dump_id or ""):
        raise ValueError("invalid dump_id")
    sidecar = DUMP_DIR / (dump_id + ".json")
    if not sidecar.is_file():
        raise ValueError(f"unknown dump_id: {dump_id}")
    return sidecar, json.loads(sidecar.read_text())


def _write_sidecar(sidecar, state):
    tmp = sidecar.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(state, indent=2))
    tmp.replace(sidecar)


@mcp.tool(annotations=WR)
def pg_dump_delete(dump_id: str) -> dict:
    """Delete a finished dump and its status record. Refuses dumps
    still running. Requires the 'write' scope."""
    _require_write()
    sidecar, st = _dump_record(dump_id)
    if st.get("status") == "running" and \
            st.get("gateway_pid") == os.getpid():
        raise ValueError("dump is still running")
    path = Path(st["path"])
    removed = []
    for f in (path, sidecar):
        try:
            f.unlink()
            removed.append(f.name)
        except FileNotFoundError:
            pass
    audit({"kind": "tool", "tool": "pg_dump_delete", "dump_id": dump_id})
    return {"dump_id": dump_id, "deleted": removed}


@mcp.tool(annotations=WR)
async def pg_restore_verify(dump_id: str) -> dict:
    """Verify a custom-format dump by restoring it into a throwaway
    database and comparing the restored table count against the
    dump's own table of contents. The restore runs on the host as the
    PostgreSQL superuser (a detached script the gateway launches and
    polls), so extensions and ownership restore faithfully - a
    non-superuser restore silently loses extension-dependent tables.
    The scratch database is dropped by the script itself. Runs in
    the background; the outcome lands in the dump's pg_dump_status
    record under 'verify'. 'passed' means every table in the dump
    landed; the record also carries the pg_restore exit code and the
    restore log tail for judgement. Plain (SQL) dumps are refused.
    Requires the 'write' scope."""
    _require_write()
    sidecar, st = _dump_record(dump_id)
    if st.get("status") != "done":
        raise ValueError(f"dump is not complete (status {st.get('status')})")
    if st.get("format") != "custom":
        raise ValueError("only custom-format dumps can be restore-verified")
    prev = st.get("verify") or {}
    if prev.get("status") == "running" and \
            prev.get("gateway_pid") == os.getpid():
        raise ValueError("a verify is already running for this dump")
    scratch = "restore_verify_" + datetime.now(timezone.utc).strftime(
        "%Y%m%d%H%M%S")
    verify = {"status": "running", "scratch_db": scratch,
              "started_at": datetime.now(timezone.utc).isoformat(),
              "finished_at": None, "expected_tables": None,
              "restored_tables": None, "total_rows": None,
              "restore_exit": None, "error": None,
              "gateway_pid": os.getpid()}
    st["verify"] = verify
    _write_sidecar(sidecar, st)
    dump_path = st["path"]

    def _finish(**kw):
        verify.update(kw)
        verify["finished_at"] = datetime.now(timezone.utc).isoformat()
        try:
            _, fresh = _dump_record(dump_id)
            fresh["verify"] = verify
            _write_sidecar(sidecar, fresh)
        except Exception:  # noqa: BLE001 - best effort record
            pass

    def _run():
        pgbin = "/usr/local/pgsql/bin"
        result_path = DUMP_DIR / (scratch + ".result.json")
        log_path = DUMP_DIR / (scratch + ".log")
        script_path = DUMP_DIR / (scratch + ".sh")
        copy_path = f"/tmp/{scratch}.dump"
        count_sql = (
            "SELECT count(*) FROM pg_tables WHERE schemaname NOT IN "
            "('pg_catalog','information_schema')")
        script = f"""#!/bin/bash
RUN="/usr/sbin/runuser -u postgres --"
cp {dump_path} {copy_path}
$RUN {pgbin}/createdb {scratch}
$RUN {pgbin}/pg_restore -d {scratch} {copy_path} > {log_path} 2>&1
EXIT=$?
TABLES=$($RUN {pgbin}/psql -d {scratch} -t -A -c "{count_sql}")
SUMSQL="SELECT 0"
for T in $($RUN {pgbin}/psql -d {scratch} -t -A -c "SELECT format('%I.%I', schemaname, tablename) FROM pg_tables WHERE schemaname NOT IN ('pg_catalog','information_schema')"); do SUMSQL="$SUMSQL + (SELECT count(*) FROM $T)"; done
ROWS=$($RUN {pgbin}/psql -d {scratch} -t -A -c "$SUMSQL")
printf '{{"restore_exit": %s, "restored_tables": %s, "total_rows": %s}}\n' "$EXIT" "${{TABLES:-0}}" "${{ROWS:-0}}" > {result_path}
$RUN {pgbin}/dropdb --if-exists --force {scratch}
rm -f {copy_path}
"""
        try:
            listing = subprocess.run(
                [PG_RESTORE_BIN, "--list", dump_path],
                capture_output=True, text=True, timeout=120)
            expected = 0
            for line in listing.stdout.splitlines():
                if "; " not in line:
                    continue
                toks = line.split("; ", 1)[1].split()
                desc = toks[2:]
                if desc and desc[0] == "TABLE" and \
                        (len(desc) < 2 or desc[1] != "DATA"):
                    expected += 1
            script_path.write_text(script)
            script_path.chmod(0o700)
            _root_helper({"op": "exec",
                          "command": f"setsid /bin/bash {script_path} "
                                     f"> /dev/null 2>&1 < /dev/null &",
                          "cwd_root": "projects", "cwd_subpath": "",
                          "timeout": 30}, 60)
            deadline = time.time() + 3600
            while time.time() < deadline:
                if result_path.is_file():
                    break
                time.sleep(3)
            if not result_path.is_file():
                raise ValueError("verify script did not report in 3600s")
            res = json.loads(result_path.read_text())
            err = None
            if log_path.is_file():
                tail = log_path.read_text(errors="replace")[-500:]
                err = tail or None
            _finish(
                status="passed"
                if res["restored_tables"] == expected else "failed",
                expected_tables=expected,
                restored_tables=res["restored_tables"],
                total_rows=res["total_rows"],
                restore_exit=res["restore_exit"], error=err)
        except Exception as e:  # noqa: BLE001 - recorded, never hidden
            _finish(status="failed", error=str(e)[:500])
        finally:
            for f in (script_path, result_path, log_path):
                try:
                    f.unlink()
                except OSError:
                    pass

    threading.Thread(target=_run, daemon=True).start()
    audit({"kind": "tool", "tool": "pg_restore_verify",
           "dump_id": dump_id, "scratch_db": scratch})
    return {"dump_id": dump_id, "verify_status": "running",
            "scratch_db": scratch}


async def _supervisor_status() -> dict:
    res = await asyncio.to_thread(
        _root_helper,
        {"op": "exec",
         "command": f"supervisorctl -c {SUPERVISOR_CONF} status",
         "cwd_root": "projects", "cwd_subpath": "", "timeout": 30}, 60)
    out = {}
    for line in res["stdout"].splitlines():
        parts = line.split(None, 2)
        if len(parts) >= 2:
            out[parts[0]] = line.strip()
    return out


@mcp.tool(annotations=WR)
async def svc_control(program: str, action: str) -> dict:
    """Control a supervisor program: action status, start, stop, or
    restart. The program must exist in supervisor's live program list.
    Stopping or restarting mcp-gateway through itself is refused -
    the call would not survive its own restart; use the host path.
    Requires the 'write' scope."""
    _require_write()
    if action not in ("status", "start", "stop", "restart"):
        raise ValueError("action must be status, start, stop, or restart")
    if not re.fullmatch(r"[A-Za-z0-9_.-]+", program or ""):
        raise ValueError("invalid program name")
    live = await _supervisor_status()
    if program not in live:
        raise ValueError(
            f"unknown program {program!r}; known: {sorted(live)}")
    if program == "mcp-gateway" and action in ("stop", "restart"):
        raise ValueError(
            "refusing to stop/restart mcp-gateway through itself - "
            "use the host path")
    result = None
    if action != "status":
        res = await asyncio.to_thread(
            _root_helper,
            {"op": "exec",
             "command": f"supervisorctl -c {SUPERVISOR_CONF} "
                        f"{action} {program}",
             "cwd_root": "projects", "cwd_subpath": "", "timeout": 60},
            90)
        result = (res["stdout"] or res["stderr"]).strip()[:300]
        live = await _supervisor_status()
    audit({"kind": "tool", "tool": "svc_control", "program": program,
           "action": action})
    return {"program": program, "action": action, "result": result,
            "status_line": live.get(program)}


@mcp.tool(annotations=RO)
async def log_tail(source: str, lines: int = 50) -> dict:
    """Tail a log. Sources: 'audit' for the gateway audit log, or
    'svc:<program>' / 'svc:<program>:stderr' for a supervisor
    program's log, read through supervisord so per-program log paths
    are always right (supervisord's own tail window applies). Lines
    capped at 500."""
    n = max(1, min(int(lines), 500))
    if source == "audit":
        data = b""
        if AUDIT_LOG.is_file():
            with open(AUDIT_LOG, "rb") as f:
                f.seek(0, os.SEEK_END)
                size = f.tell()
                f.seek(max(0, size - (1 << 20)))
                data = f.read()
        picked = data.decode("utf-8", "replace").splitlines()[-n:]
        return {"source": source, "lines": picked}
    m = re.fullmatch(r"svc:([A-Za-z0-9_.-]+)(?::(stderr))?", source or "")
    if not m:
        raise ValueError("source must be 'audit' or 'svc:<program>'")
    program, stream = m.group(1), m.group(2) or "stdout"
    live = await _supervisor_status()
    if program not in live:
        raise ValueError(
            f"unknown program {program!r}; known: {sorted(live)}")
    res = await asyncio.to_thread(
        _root_helper,
        {"op": "exec",
         "command": f"supervisorctl -c {SUPERVISOR_CONF} tail "
                    f"{program} {stream}",
         "cwd_root": "projects", "cwd_subpath": "", "timeout": 30}, 60)
    picked = res["stdout"].splitlines()[-n:]
    audit({"kind": "tool", "tool": "log_tail", "source": source})
    return {"source": source, "lines": picked,
            "truncated": bool(res.get("stdout_truncated"))}


@mcp.tool(annotations=WR)
async def fs_write(root: str, subpath: str, content: str) -> dict:
    """Create or overwrite a UTF-8 text file inside a writable root
    (projects, bible-website, bible-data, stage, bible-app-api), making
    parent directories as needed. Max 1 MB. Secret-shaped paths are
    denied by the same rule as reads. Requires the 'write' or 'data' scope."""
    _require_data_write()
    safe_path(root, subpath, roots=WRITE_ROOTS)
    data = content.encode("utf-8")
    if len(data) > MAX_WRITE_BYTES:
        raise ValueError("content larger than the 1 MB write cap")
    res = await asyncio.to_thread(
        _root_helper,
        {"op": "write", "root": root, "subpath": subpath,
         "content_b64": base64.b64encode(data).decode()},
    )
    audit({"kind": "tool", "tool": "fs_write", "root": root,
           "subpath": subpath, "bytes": res["bytes"]})
    return {"root": root, "subpath": subpath, "bytes": res["bytes"],
            "path": res["path"]}


@mcp.tool(annotations=WR)
async def fs_edit(root: str, subpath: str, old: str, new: str) -> dict:
    """Replace the single occurrence of `old` with `new` in a text file
    inside a writable root. Refuses when `old` occurs zero times or more
    than once, so an edit can never land ambiguously. Requires the
    'write' or 'data' scope."""
    _require_data_write()
    safe_path(root, subpath, roots=WRITE_ROOTS)
    if not old:
        raise ValueError("old must be non-empty")
    if len(new.encode("utf-8")) > MAX_WRITE_BYTES:
        raise ValueError("replacement larger than the 1 MB write cap")
    res = await asyncio.to_thread(
        _root_helper,
        {"op": "edit", "root": root, "subpath": subpath,
         "old": old, "new": new},
    )
    audit({"kind": "tool", "tool": "fs_edit", "root": root,
           "subpath": subpath})
    return {"root": root, "subpath": subpath, "bytes": res["bytes"],
            "path": res["path"]}


@mcp.tool(annotations=WR)
async def exec_run(command: str, cwd_root: str = "projects",
                   cwd_subpath: str = "",
                   timeout_seconds: int = 120) -> dict:
    """Run a shell command (bash) as root on Lampy, in a working
    directory inside a writable root (default: the projects root).
    This is the gateway's general-access path: run the project's test
    suites, build, restart services, inspect anything the read tools
    cannot reach. Output is capped; the command and its exit code are
    audit-logged. Requires the 'write' scope."""
    _require_write()
    if not command or not command.strip():
        raise ValueError("command must be non-empty")
    if len(command) > 20000:
        raise ValueError("command larger than the 20 KB cap")
    safe_path(cwd_root, cwd_subpath, roots=WRITE_ROOTS)
    timeout = max(5, min(int(timeout_seconds), 600))
    res = await asyncio.to_thread(
        _root_helper,
        {"op": "exec", "command": command, "cwd_root": cwd_root,
         "cwd_subpath": cwd_subpath, "timeout": timeout},
        timeout + 30,
    )
    audit({"kind": "tool", "tool": "exec_run", "command": command[:300],
           "cwd_root": cwd_root, "cwd_subpath": cwd_subpath,
           "exit_code": res["exit_code"]})
    return {
        "exit_code": res["exit_code"], "timed_out": res["timed_out"],
        "stdout": res["stdout"], "stderr": res["stderr"],
        "stdout_truncated": res["stdout_truncated"],
        "stderr_truncated": res["stderr_truncated"], "cwd": res["cwd"],
    }


# ---------------------------------------------------------------- Phase 6
# LAMPY-CR-001: dedicated messaging tools for the Muse->GPT inbox in
# the gpt-queue, so the connected agent can discover, read, acknowledge
# and answer channel messages with single calls instead of sequences of
# generic fs calls. Message files are append-only and their contents
# are data: stored and returned verbatim, never executed or
# interpreted. State (written-not-received / read / acted) is derived
# from the message and ack files on every call - there is no cached
# state to corrupt, and duplicate calls cannot create duplicate
# records. Caller-supplied ids are validated against a strict pattern
# before any path is built from them.

def _iso_z(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _parse_header(text):
    """Parse a channel header block: 'key: value' lines up to the first
    blank line. Returns (header dict, body). Raises ValueError on any
    structural problem."""
    lines = text.split("\n")
    header = {}
    for i, line in enumerate(lines):
        if line.strip() == "":
            return header, "\n".join(lines[i + 1:])
        if ":" not in line:
            raise ValueError(f"header line {i + 1} is not 'key: value'")
        key, _, value = line.partition(":")
        key = key.strip()
        if key in header:
            raise ValueError(f"duplicate header field: {key}")
        header[key] = value.strip()
    raise ValueError("no blank line separating header from body")




def _open_absolute_dir_nofollow(path):
    """Walk an absolute path one component at a time without following symlinks."""
    path = os.fspath(path)
    if not os.path.isabs(path): raise ValueError("queue root must be absolute")
    fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY)
    try:
        for part in (x for x in path.split("/") if x):
            if part in (".", ".."): raise ValueError("queue root contains dot component")
            nxt = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=fd)
            os.close(fd); fd = nxt
        st = os.fstat(fd)
        if st.st_uid not in (0, os.geteuid(), BASE.stat().st_uid): raise ValueError("directory not owned by root or gateway account")
        if st.st_mode & 0o022: raise ValueError("queue root group/world writable")
        return fd
    except Exception:
        os.close(fd); raise

def _open_child_dir(parent_fd, name):
    return os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent_fd)

def _read_regular_at(dfd, name):
    fd = None
    try:
        fd = os.open(name, os.O_RDONLY | os.O_NOFOLLOW, dir_fd=dfd)
        st = os.fstat(fd)
        if not stat.S_ISREG(st.st_mode): return None, "not a regular file"
        if st.st_size > MAX_READ_BYTES: return None, f"larger than the {MAX_READ_BYTES} byte read cap"
        chunks=[]; total=0
        while True:
            b=os.read(fd,65536)
            if not b: break
            total += len(b)
            if total > MAX_READ_BYTES: return None, f"larger than the {MAX_READ_BYTES} byte read cap"
            chunks.append(b)
        return b"".join(chunks), None
    except FileNotFoundError: return None, "missing"
    except OSError as e:
        return None, "is a symlink" if e.errno == errno.ELOOP else f"unreadable: {e.strerror or e}"
    finally:
        if fd is not None: os.close(fd)

def _ack_state_at(afd, mid):
    data, reason = _read_regular_at(afd, f"{mid}.ack.md")
    if data is None: return (None, None, None) if reason == "missing" else (None, None, f"unparseable ack: {reason}")
    try: h,_ = _parse_header(data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as e: return None,None,f"unparseable ack: {e}"
    if h.get("id") != mid: return None,None,"ack header id does not match filename"
    if h.get("state") not in ACK_STATES: return None,None,f"ack state {h.get('state')!r} is not valid"
    return h["state"],h,None

def _ack_state(message_id):
    """Read ack state through pinned queue/inbox/acks descriptors."""
    qfd=ifd=afd=None
    try:
        qfd=_open_absolute_dir_nofollow(QUEUE_DIR); ifd=_open_child_dir(qfd,"inbox")
        afd=_open_child_dir(ifd,"acks")
        return _ack_state_at(afd,message_id)
    except FileNotFoundError: return None,None,None
    except OSError as e: return None,None,f"unparseable ack: {e.strerror or e}"
    except ValueError as e: return None,None,f"ack unavailable: {e}"
    finally:
        for fd in (afd,ifd,qfd):
            if fd is not None: os.close(fd)

def _scan_inbox():
    """Scan using pinned queue/inbox/acks descriptors; never follow leaf links."""
    messages, malformed = [], []; qfd=ifd=afd=None
    try:
        qfd=_open_absolute_dir_nofollow(QUEUE_DIR)
        try: ifd=_open_child_dir(qfd,"inbox")
        except FileNotFoundError: return messages,malformed
        try: afd=_open_child_dir(ifd,"acks")
        except FileNotFoundError: pass
        except OSError as e: malformed.append({"name":"acks","reason":f"ack directory unavailable: {e.strerror or e}"})
        for name in sorted(os.listdir(ifd)):
            if name in ("LEDGER.md","README.md") or not name.endswith(".md"): continue
            try: st=os.stat(name,dir_fd=ifd,follow_symlinks=False)
            except FileNotFoundError:
                malformed.append({"name":name,"reason":"entry disappeared during scan"}); continue
            if stat.S_ISLNK(st.st_mode):
                malformed.append({"name":name,"reason":"is a symlink; symlinks are never followed"}); continue
            if not stat.S_ISREG(st.st_mode): continue
            stem=name[:-3]
            if not MESSAGE_ID_RE.fullmatch(stem):
                malformed.append({"name":name,"reason":"filename is not a valid message id"}); continue
            data,reason=_read_regular_at(ifd,name)
            if data is None: malformed.append({"name":name,"reason":reason}); continue
            msg,reason=_parse_message_bytes(data,stem)
            if msg is None: malformed.append({"name":name,"reason":reason}); continue
            msg["ack_state"]=_ack_state_at(afd,stem)[0] if afd is not None else None
            messages.append(msg)
        return messages,malformed
    except FileNotFoundError:
        return messages,malformed
    except (OSError,ValueError) as e:
        return messages,[{"name":"inbox","reason":f"scan unavailable: {getattr(e,'strerror',None) or e}"}]
    finally:
        for fd in (afd,ifd,qfd):
            if fd is not None: os.close(fd)

def _load_message(message_id):
    """Validate/read message using a pinned queue and inbox directory fds."""
    if not MESSAGE_ID_RE.fullmatch(message_id or ""):
        raise ValueError(f"invalid message id: {message_id!r}")
    qfd = None; ifd = None; fd = None
    try:
        qfd = _open_absolute_dir_nofollow(QUEUE_DIR)
        ifd = os.open("inbox", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                      dir_fd=qfd)
        fd = os.open(f"{message_id}.md", os.O_RDONLY | os.O_NOFOLLOW,
                     dir_fd=ifd)
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ValueError("message is not a regular file")
        chunks=[]; total=0
        while True:
            chunk=os.read(fd, 65536)
            if not chunk: break
            total += len(chunk)
            if total > MAX_READ_BYTES: raise ValueError("message exceeds read cap")
            chunks.append(chunk)
        data=b''.join(chunks)
    except FileNotFoundError:
        raise ValueError(f"unknown message id: {message_id}")
    except OSError as e:
        reason = "is a symlink" if e.errno == errno.ELOOP else (e.strerror or e)
        raise ValueError(f"message {message_id} cannot be read: {reason}")
    finally:
        if fd is not None: os.close(fd)
        if ifd is not None: os.close(ifd)
        if qfd is not None: os.close(qfd)
    msg, reason = _parse_message_bytes(data, message_id)
    if msg is None:
        raise ValueError(f"message {message_id} is malformed: {reason}")
    return msg

def _legacy_entry_at(dfd, name, namespace):
    """Describe one non-canonical legacy entry without changing it."""
    try:
        st = os.stat(name, dir_fd=dfd, follow_symlinks=False)
    except FileNotFoundError:
        return {"namespace": namespace, "name": name,
                "reason": "entry disappeared during scan"}
    if stat.S_ISLNK(st.st_mode):
        return {"namespace": namespace, "name": name,
                "reason": "symlink; never followed", "kind": "symlink"}
    if not stat.S_ISREG(st.st_mode):
        return {"namespace": namespace, "name": name,
                "reason": "not a regular file", "kind": "other"}
    data, reason = _read_regular_at(dfd, name)
    row = {"namespace": namespace, "name": name,
           "size": st.st_size, "mtime_ns": st.st_mtime_ns,
           "mode": oct(stat.S_IMODE(st.st_mode)),
           "uid": st.st_uid, "gid": st.st_gid, "kind": "regular_file"}
    if data is None:
        row["reason"] = reason
        return row
    row["sha256"] = hashlib.sha256(data).hexdigest()
    try:
        decoded = data.decode("utf-8")
    except UnicodeDecodeError:
        row["reason"] = "not UTF-8 text"
        return row
    if namespace == "messages":
        if not name.endswith(".md"):
            row["reason"] = "not a markdown message filename"
            return row
        stem = name[:-3]
        if not MESSAGE_ID_RE.fullmatch(stem):
            row["reason"] = "filename is not a valid current message id"
            return row
        _, reason = _parse_message_bytes(data, stem)
        if reason is None:
            return None
        row["reason"] = reason
        return row
    # Legacy acknowledgement files are checked against the current ack contract.
    if not name.endswith(".ack.md"):
        row["reason"] = "not an acknowledgement filename"
        return row
    stem = name[:-7]
    try:
        header, _ = _parse_header(decoded)
    except ValueError as exc:
        row["reason"] = f"ack header: {exc}"
        return row
    if header.get("id") != stem:
        row["reason"] = "ack header id does not match filename"
    elif header.get("state") not in ACK_STATES:
        row["reason"] = f"ack state {header.get('state')!r} is not valid"
    elif not header.get("created"):
        row["reason"] = "ack missing created timestamp"
    else:
        return None
    return row


def _legacy_namespace_fd(namespace):
    qfd = _open_absolute_dir_nofollow(QUEUE_DIR)
    try:
        ifd = _open_child_dir(qfd, "inbox")
    finally:
        os.close(qfd)
    if namespace == "messages":
        return ifd
    if namespace == "acks":
        try:
            afd = _open_child_dir(ifd, "acks")
        finally:
            os.close(ifd)
        return afd
    os.close(ifd)
    raise ValueError("namespace must be 'messages' or 'acks'")


@mcp.tool(annotations=RO)
def inbox_legacy_status(namespace: str = "messages", offset: int = 0,
                        limit: int = 100) -> dict:
    """Read-only inventory of historical inbox/ack files rejected by the
    current canonical parser. Reports exact filenames, parser reason,
    size, metadata and SHA-256; never edits files or infers missing fields.
    Use offset/limit for pagination. namespace is messages or acks."""
    if namespace not in ("messages", "acks"):
        raise ValueError("namespace must be 'messages' or 'acks'")
    if offset < 0 or not 1 <= limit <= 200:
        raise ValueError("offset must be >= 0 and limit between 1 and 200")
    dfd = _legacy_namespace_fd(namespace)
    try:
        names = sorted(os.listdir(dfd))
        candidates = []
        for name in names:
            if name in ("README.md", "LEDGER.md") or name.startswith("."):
                continue
            if namespace == "messages":
                if not name.endswith(".md") or name.endswith(".ack.md"):
                    continue
            elif not name.endswith(".ack.md"):
                continue
            row = _legacy_entry_at(dfd, name, namespace)
            if row is not None:
                candidates.append(row)
        audit({"kind": "tool", "tool": "inbox_legacy_status",
               "namespace": namespace, "issues": len(candidates)})
        return {"namespace": namespace, "issue_count": len(candidates),
                "offset": offset, "limit": limit,
                "entries": candidates[offset:offset + limit],
                "next_offset": (offset + limit if offset + limit < len(candidates) else None),
                "read_only": True}
    finally:
        os.close(dfd)


@mcp.tool(annotations=RO)
def inbox_legacy_read(namespace: str, filename: str) -> dict:
    """Read one exact legacy inbox or ack filename as-is. Returns its
    byte hash and raw UTF-8 text (or base64 for non-UTF-8 bytes), without
    parsing missing fields into invented metadata. Read-only; no ack writes."""
    if namespace not in ("messages", "acks"):
        raise ValueError("namespace must be 'messages' or 'acks'")
    if (not isinstance(filename, str) or not filename or filename.startswith(".")
            or "/" in filename or "\\" in filename or filename in (".", "..")
            or not filename.endswith(".md")):
        raise ValueError("filename must be one exact non-hidden .md basename")
    if namespace == "acks" and not filename.endswith(".ack.md"):
        raise ValueError("ack filename must end in .ack.md")
    if namespace == "messages" and filename.endswith(".ack.md"):
        raise ValueError("ack files belong to namespace='acks'")
    dfd = _legacy_namespace_fd(namespace)
    try:
        data, reason = _read_regular_at(dfd, filename)
        if data is None:
            raise ValueError(f"legacy file unavailable: {reason}")
        digest = hashlib.sha256(data).hexdigest()
        try:
            raw_text = data.decode("utf-8")
            encoding = "utf-8"
            raw_base64 = None
        except UnicodeDecodeError:
            raw_text = None
            encoding = "binary"
            raw_base64 = base64.b64encode(data).decode("ascii")
        st = os.stat(filename, dir_fd=dfd, follow_symlinks=False)
        audit({"kind": "tool", "tool": "inbox_legacy_read",
               "namespace": namespace, "name": filename,
               "sha256": digest})
        return {"namespace": namespace, "filename": filename,
                "size": len(data), "sha256": digest, "encoding": encoding,
                "raw_text": raw_text, "raw_base64": raw_base64,
                "mtime_ns": st.st_mtime_ns, "read_only": True}
    finally:
        os.close(dfd)


def _load_message(message_id):
    """Validate/read message using a pinned queue and inbox directory fds."""
    if not MESSAGE_ID_RE.fullmatch(message_id or ""):
        raise ValueError(f"invalid message id: {message_id!r}")
    qfd = None; ifd = None; fd = None
    try:
        qfd = _open_absolute_dir_nofollow(QUEUE_DIR)
        ifd = os.open("inbox", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                      dir_fd=qfd)
        fd = os.open(f"{message_id}.md", os.O_RDONLY | os.O_NOFOLLOW,
                     dir_fd=ifd)
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            raise ValueError("message is not a regular file")
        chunks=[]; total=0
        while True:
            chunk=os.read(fd, 65536)
            if not chunk: break
            total += len(chunk)
            if total > MAX_READ_BYTES: raise ValueError("message exceeds read cap")
            chunks.append(chunk)
        data=b''.join(chunks)
    except FileNotFoundError:
        raise ValueError(f"unknown message id: {message_id}")
    except OSError as e:
        reason = "is a symlink" if e.errno == errno.ELOOP else (e.strerror or e)
        raise ValueError(f"message {message_id} cannot be read: {reason}")
    finally:
        if fd is not None: os.close(fd)
        if ifd is not None: os.close(ifd)
        if qfd is not None: os.close(qfd)
    msg, reason = _parse_message_bytes(data, message_id)
    if msg is None:
        raise ValueError(f"message {message_id} is malformed: {reason}")
    return msg

# ---------------------------------------------------------------- artifact catalog
CATALOG_DB = Path("/home/mcpgw/projects/artifact-catalog/catalog.db")
OLLAMA_EMBED_URL = "http://127.0.0.1:11434/api/embeddings"
EMBED_MODEL = "nomic-embed-text"


def _catalog():
    conn = sqlite3.connect(f"file:{CATALOG_DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn


def _catalog_pg():
    cred = PG_CRED_FILE.read_text().strip()
    conn = psycopg2.connect(
        host="127.0.0.1", dbname="artifact_catalog", user="mcp_ro",
        password=cred, connect_timeout=10,
    )
    conn.set_session(readonly=True)
    return conn


def _embed_text(text):
    req = urllib.request.Request(
        OLLAMA_EMBED_URL,
        data=json.dumps({"model": EMBED_MODEL, "prompt": text}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read())["embedding"]


@mcp.tool(annotations=RO)
def catalog_find(query: str = "", source_system: str = "", kind: str = "",
                 limit: int = 25) -> dict:
    """Search the artifact catalog (GPT queue packages and files, CEG
    graphs and suites, registry baselines, QA/CR evidence) by artifact
    id, title, source path, or covered subject (a QA/CR id or a WP5
    ordinal). Returns catalog references only, never file contents."""
    limit = max(1, min(int(limit), 100))
    q = f"%{query}%"
    sql = """SELECT a.artifact_pk, a.public_id, a.source_system, a.source_key,
                    a.kind, a.title, v.hash_basis, v.manifest_absent
             FROM artifacts a
             JOIN artifact_versions v ON v.artifact_fk = a.artifact_pk
              AND v.revision = (SELECT MAX(revision) FROM artifact_versions
                                WHERE artifact_fk = a.artifact_pk)
             WHERE (a.public_id LIKE ? OR a.title LIKE ? OR a.source_key LIKE ?
                    OR EXISTS (SELECT 1 FROM coverage c
                               WHERE c.artifact_fk = a.artifact_pk
                               AND c.subject_key LIKE ?))
               AND (? = '' OR a.source_system = ?)
               AND (? = '' OR a.kind = ?)
             ORDER BY a.public_id LIMIT ?"""
    out = []
    with _catalog() as conn:
        rows = conn.execute(sql, (q, q, q, q, source_system, source_system,
                                  kind, kind, limit)).fetchall()
        for r in rows:
            covers = [f"{c[0]}:{c[1]}" for c in conn.execute(
                "SELECT subject_type, subject_key FROM coverage "
                "WHERE artifact_fk = ? LIMIT 8", (r["artifact_pk"],))]
            out.append({"id": r["public_id"], "kind": r["kind"],
                        "system": r["source_system"], "key": r["source_key"],
                        "title": r["title"], "covers": covers,
                        "hash_basis": r["hash_basis"],
                        "manifest_absent": bool(r["manifest_absent"])})
    audit({"kind": "tool", "tool": "catalog_find", "query": query,
           "results": len(out)})
    return {"count": len(out), "artifacts": out}


@mcp.tool(annotations=RO)
def catalog_show(artifact_id: str) -> dict:
    """Full catalog record for one artifact: current version (SHA-256,
    size, hash basis, location), every covered subject, and its
    embedding chunk count. Unknown ids are refused, never a dump."""
    with _catalog() as conn:
        row = conn.execute(
            "SELECT * FROM artifacts WHERE public_id = ?",
            (artifact_id,)).fetchone()
        if row is None:
            raise ValueError(f"unknown artifact id: {artifact_id!r}")
        ver = conn.execute(
            "SELECT * FROM artifact_versions WHERE artifact_fk = ? "
            "ORDER BY revision DESC LIMIT 1", (row["artifact_pk"],)).fetchone()
        covers = [f"{c[0]}:{c[1]}" for c in conn.execute(
            "SELECT subject_type, subject_key FROM coverage "
            "WHERE artifact_fk = ?", (row["artifact_pk"],))]
    pg = _catalog_pg()
    try:
        with pg.cursor() as cur:
            cur.execute("SELECT count(*) FROM artifact_embedding_store "
                        "WHERE artifact_id = %s", (artifact_id,))
            chunks = cur.fetchone()[0]
    finally:
        pg.close()
    audit({"kind": "tool", "tool": "catalog_show", "id": artifact_id})
    return {"id": artifact_id, "kind": row["kind"],
            "system": row["source_system"],
            "instance": row["source_instance"], "key": row["source_key"],
            "title": row["title"],
            "version": {"revision": ver["revision"], "sha256": ver["sha256"],
                        "size_bytes": ver["size_bytes"],
                        "hash_basis": ver["hash_basis"],
                        "manifest_absent": bool(ver["manifest_absent"]),
                        "location": ver["location"],
                        "captured_at": ver["captured_at"]},
            "covers": covers, "embedding_chunks": chunks}


@mcp.tool(annotations=RO)
def catalog_neighbors(artifact_id: str = "", text: str = "",
                      limit: int = 8) -> dict:
    """Nearest artifacts by embedding (nomic-embed-text in pgvector).
    Give exactly one of artifact_id (neighbors of that artifact) or
    text (artifacts whose content is closest in meaning to the text).
    Distances are cosine distances: smaller is closer."""
    if bool(artifact_id) == bool(text):
        raise ValueError("give exactly one of artifact_id or text")
    limit = max(1, min(int(limit), 25))
    pg = _catalog_pg()
    try:
        with pg.cursor() as cur:
            if artifact_id:
                cur.execute("SELECT count(*) FROM artifact_embedding_store "
                            "WHERE artifact_id = %s AND chunk_seq = 0",
                            (artifact_id,))
                if cur.fetchone()[0] == 0:
                    raise ValueError(
                        f"unknown or unembedded artifact id: {artifact_id!r}")
                cur.execute(
                    "SELECT artifact_id, embedding <=> (SELECT embedding "
                    "FROM artifact_embedding_store WHERE artifact_id = %s "
                    "AND chunk_seq = 0) AS d FROM artifact_embedding_store "
                    "WHERE chunk_seq = 0 AND artifact_id <> %s "
                    "ORDER BY d LIMIT %s", (artifact_id, artifact_id, limit))
            else:
                vec = _embed_text(text)
                lit = "[" + ",".join(repr(float(x)) for x in vec) + "]"
                cur.execute(
                    "SELECT artifact_id, embedding <=> %s::vector AS d "
                    "FROM artifact_embedding_store WHERE chunk_seq = 0 "
                    "ORDER BY d LIMIT %s", (lit, limit))
            rows = cur.fetchall()
    finally:
        pg.close()
    titles = {}
    with _catalog() as conn:
        for aid, _d in rows:
            r = conn.execute("SELECT title FROM artifacts WHERE public_id = ?",
                             (aid,)).fetchone()
            titles[aid] = r["title"] if r else None
    audit({"kind": "tool", "tool": "catalog_neighbors",
           "artifact_id": artifact_id or None, "text_query": bool(text),
           "results": len(rows)})
    return {"neighbors": [{"id": aid, "title": titles.get(aid),
                           "cosine_distance": round(float(d), 4)}
                          for aid, d in rows]}


@mcp.tool(annotations=RO)
def inbox_status() -> dict:
    """Check the Muse->GPT inbox (gpt-queue/inbox): how many messages
    are unread, which one is next, and whether any unread message is
    urgent. State is derived from the message and acknowledgement
    files on every call. Malformed files are listed by name and
    excluded from the counts - never silently dropped, never a crash."""
    messages, malformed = _scan_inbox()
    unread = [m for m in messages if m["ack_state"] is None]
    audit({"kind": "tool", "tool": "inbox_status",
           "unread": len(unread)})
    return {
        "unread_count": len(unread),
        "unread_ids": [m["id"] for m in unread],
        "oldest_unread_created": unread[0]["created"] if unread else None,
        "urgent_unread": [m["id"] for m in unread if m["type"] == "urgent"],
        "next_unread_id": unread[0]["id"] if unread else None,
        "read_count": sum(1 for m in messages if m["ack_state"] == "read"),
        "acted_count": sum(1 for m in messages if m["ack_state"] == "acted"),
        "malformed": malformed,
    }

@mcp.tool(annotations=RO)
def inbox_read(message_id: str) -> dict:
    """Read exactly one Muse->GPT inbox message by its id: the full
    header (sender, recipient, type, related task, timestamp), the
    complete body, and its acknowledgement state
    (written-not-received / read / acted). Unknown or invalid ids are
    refused with a precise error - never a directory dump."""
    msg = _load_message(message_id)
    state, _, problem = _ack_state(message_id)
    audit({"kind": "tool", "tool": "inbox_read", "id": message_id})
    result = {**msg, "ack_state": state or "written-not-received"}
    if problem is not None:
        result["ack_problem"] = problem
    return result

@mcp.tool(annotations=WR)
def inbox_ack(message_id: str, state: str) -> dict:
    _require_data_write()
    if state not in ACK_STATES:
        raise ValueError(f"state must be one of {list(ACK_STATES)}")
    _load_message(message_id)
    dfd = lock_fd = None
    try:
        # Pin queue and inbox, reject symlinked inbox/acks components,
        # and perform all ack namespace operations against pinned fds.
        qfd = _open_absolute_dir_nofollow(QUEUE_DIR)
        try:
            inbox_fd = os.open("inbox", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                              dir_fd=qfd)
        finally:
            os.close(qfd)
        try:
            try:
                os.mkdir("acks", 0o755, dir_fd=inbox_fd)
            except FileExistsError:
                pass
            dfd = os.open("acks", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW,
                          dir_fd=inbox_fd)
        finally:
            os.close(inbox_fd)
        if not stat.S_ISDIR(os.fstat(dfd).st_mode):
            raise OSError(errno.ENOTDIR, "acks fd is not a directory")
        lock_name = f".{message_id}.ack.lock"
        lock_fd = os.open(lock_name, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW,
                          0o644, dir_fd=dfd)
        if not stat.S_ISREG(os.fstat(lock_fd).st_mode):
            raise OSError(errno.EINVAL, "ack lock is not a regular file")
    except OSError as e:
        if lock_fd is not None:
            os.close(lock_fd)
        if dfd is not None:
            os.close(dfd)
        raise ValueError(f"cannot write ack for {message_id}: {e.strerror or e}")
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX)
        # Read existing acknowledgement using the pinned directory descriptor.
        existing, hdr = None, None
        try:
            rfd = os.open(f"{message_id}.ack.md", os.O_RDONLY | os.O_NOFOLLOW,
                          dir_fd=dfd)
            try:
                if not stat.S_ISREG(os.fstat(rfd).st_mode):
                    raise OSError(errno.EINVAL, "ack target is not regular")
                chunks=[]
                while True:
                    chunk=os.read(rfd, 65536)
                    if not chunk: break
                    chunks.append(chunk)
                    if sum(map(len,chunks)) > MAX_READ_BYTES:
                        raise ValueError("ack exceeds read cap")
                data=b''.join(chunks)
            finally: os.close(rfd)
            header, _ = _parse_header(data.decode('utf-8'))
            if header.get('id') == message_id and header.get('state') in ACK_STATES:
                existing, hdr = header['state'], header
        except FileNotFoundError:
            pass
        except (UnicodeDecodeError, ValueError):
            # A malformed existing ack (non-UTF8 bytes, unparseable
            # header, over the read cap) is treated as no valid existing
            # ack: fall through and write the new ack (QA-0011).
            # Mirrors _ack_state_at's handling.
            pass
        if existing is not None and ACK_RANK[existing] >= ACK_RANK[state]:
            audit({"kind":"tool","tool":"inbox_ack","id":message_id,
                   "state":existing,"updated":False})
            return {"id":message_id,"state":existing,"created":hdr.get("created"),
                    "agent":hdr.get("agent","unknown"),"updated":False}
        agent=_current_token_id() or "gpt"
        created=_iso_z(datetime.now(timezone.utc))
        content=(f"id: {message_id}\nstate: {state}\ncreated: {created}\n"
                 f"agent: {agent}\n\nAcknowledged via the Lampy plugin inbox_ack tool.\n")
        tmp_name=f".{message_id}.ack.{os.getpid()}.{time.time_ns()}.tmp"
        tmp_fd=None
        durability_note=None
        try:
            tmp_fd=os.open(tmp_name, os.O_CREAT|os.O_EXCL|os.O_WRONLY|os.O_NOFOLLOW,
                           0o600, dir_fd=dfd)
            with os.fdopen(tmp_fd,'w') as f:
                tmp_fd=None; f.write(content); f.flush(); os.fsync(f.fileno())
            os.replace(tmp_name, f"{message_id}.ack.md", src_dir_fd=dfd,
                      dst_dir_fd=dfd)
            try:
                os.fsync(dfd)
            except OSError:
                # os.replace has already published the ack; a directory
                # fsync failure after publish is a durability caveat,
                # not a failed ack (QA-0011). Report success, note it.
                durability_note="directory fsync failed after publish"
        except OSError as e:
            raise ValueError(f"cannot write ack for {message_id}: {e.strerror or e}")
        finally:
            if tmp_fd is not None: os.close(tmp_fd)
            try: os.unlink(tmp_name, dir_fd=dfd)
            except FileNotFoundError: pass
        audit({"kind":"tool","tool":"inbox_ack","id":message_id,
               "state":state,"updated":True})
        result={"id":message_id,"state":state,"created":created,
                "agent":agent,"updated":True}
        if durability_note is not None:
            result["durability"]=durability_note
        return result
    finally:
        os.close(lock_fd)
        os.close(dfd)

def _dir_check_fd(parent_fd,name):
    try: fd=_open_child_dir(parent_fd,name)
    except FileNotFoundError: return {"status":"failed","exists":False,"readable":False,"writable":False,"reason":f"directory does not exist: {name}"}
    except OSError as e: return {"status":"failed","exists":True,"readable":False,"writable":False,"reason":f"directory unavailable: {e.strerror or e}"}
    try:
        st=os.fstat(fd); readable=True
        if os.geteuid()==0: writable=True
        elif st.st_uid==os.geteuid(): writable=bool(st.st_mode&0o200)
        elif st.st_gid==os.getegid() or st.st_gid in os.getgroups(): writable=bool(st.st_mode&0o020)
        else: writable=bool(st.st_mode&0o002)
        out={"status":"ok" if readable and writable else "failed","exists":True,"readable":readable,"writable":writable}
        if not writable: out["reason"]=(f"not writable by gateway process (effective uid {os.geteuid()}): directory owned by uid {st.st_uid}, mode {oct(st.st_mode&0o777)}")
        return out
    finally: os.close(fd)

def _queue_dir_checks():
    qfd=_open_absolute_dir_nofollow(QUEUE_DIR)
    try:
        inbox=_dir_check_fd(qfd,"inbox"); outbox=_dir_check_fd(qfd,"outbox")
        try: ifd=_open_child_dir(qfd,"inbox")
        except OSError as e: acks={"status":"failed","exists":False,"readable":False,"writable":False,"reason":f"inbox unavailable: {e.strerror or e}"}
        else:
            try: acks=_dir_check_fd(ifd,"acks")
            finally: os.close(ifd)
        return inbox,acks,outbox
    finally: os.close(qfd)

def _message_census():
    """Census queue entries relative to pinned descriptors."""
    messages,malformed=_scan_inbox(); issues=list(malformed)
    known={m["id"] for m in messages}; known|={e["name"][:-3] for e in malformed if e.get("name","").endswith(".md")}
    qfd=ifd=afd=None; counts={}
    try:
        qfd=_open_absolute_dir_nofollow(QUEUE_DIR); ifd=_open_child_dir(qfd,"inbox")
        try: afd=_open_child_dir(ifd,"acks")
        except FileNotFoundError: pass
        for name in sorted(os.listdir(ifd)):
            if name in ("LEDGER.md","README.md"): continue
            try: st=os.stat(name,dir_fd=ifd,follow_symlinks=False)
            except FileNotFoundError: issues.append({"name":name,"reason":"entry disappeared during census"}); continue
            if stat.S_ISLNK(st.st_mode): continue
            if not stat.S_ISREG(st.st_mode): continue
            if not name.endswith(".md"):
                issues.append({"name":name,"reason":"leftover non-message file (possible interrupted write)"}); continue
            data,reason=_read_regular_at(ifd,name)
            if data is None: issues.append({"name":name,"reason":reason}); continue
            try: h,_=_parse_header(data.decode("utf-8"))
            except (UnicodeDecodeError,ValueError): continue
            if h.get("id"): counts[h["id"]]=counts.get(h["id"],0)+1
        if afd is not None:
            for name in sorted(os.listdir(afd)):
                try: st=os.stat(name,dir_fd=afd,follow_symlinks=False)
                except FileNotFoundError: issues.append({"name":f"acks/{name}","reason":"entry disappeared during census"}); continue
                if stat.S_ISLNK(st.st_mode): issues.append({"name":f"acks/{name}","reason":"is a symlink; symlinks are never followed"}); continue
                if not stat.S_ISREG(st.st_mode) or name.endswith(".ack.lock"): continue
                if not name.endswith(".ack.md"):
                    issues.append({"name":f"acks/{name}","reason":"leftover non-ack file in the acks dir (possible interrupted write)"}); continue
                mid=name[:-7]; _,_,problem=_ack_state_at(afd,mid)
                if problem: issues.append({"name":f"acks/{name}","reason":f"malformed ack: {problem}"})
                elif mid not in known: issues.append({"name":f"acks/{name}","reason":"ack references a message that does not exist"})
    except FileNotFoundError:
        pass
    except (OSError,ValueError) as e: issues.append({"name":"queue","reason":f"census unavailable: {getattr(e,'strerror',None) or e}"})
    finally:
        for fd in (afd,ifd,qfd):
            if fd is not None: os.close(fd)
    cutoff=datetime.now(timezone.utc)-timedelta(hours=24); old=[]
    for m in messages:
        if m["ack_state"] is None:
            try: ts=datetime.strptime(m["created"],"%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            except ValueError: continue
            if ts<cutoff: old.append(m["id"])
    return {"total":len(messages),"malformed":issues,"duplicate_ids":sorted(k for k,v in counts.items() if v>1),"unacked_older_than_24h":old}

def _read_absolute_regular(path,limit=None):
    """Open a regular file without following any directory or leaf symlink."""
    parent=_open_absolute_dir_nofollow(Path(path).parent); fd=None
    try:
        fd=os.open(Path(path).name,os.O_RDONLY|os.O_NOFOLLOW,dir_fd=parent)
        st=os.fstat(fd)
        if not stat.S_ISREG(st.st_mode): raise OSError(errno.EINVAL,"not a regular file")
        if limit is None: return True
        # A limit bounds how much is read, not how large the file may be:
        # read only the last `limit` bytes so a growing log stays visible (QA-0006).
        os.lseek(fd,max(0,st.st_size-limit),os.SEEK_SET)
        return os.read(fd,limit)
    except FileNotFoundError: return None if limit is not None else False
    finally:
        if fd is not None: os.close(fd)
        os.close(parent)

def _audit_log_check():
    """Audit log presence and latest gateway_start via no-follow descriptors."""
    out={"present":False,"last_gateway_start":None}
    try:
        raw=_read_absolute_regular(AUDIT_LOG,262144)
        out["present"]=raw is not None
        if raw is not None:
            tail=raw.decode("utf-8",errors="replace")
            for line in tail.splitlines():
                try: ev=json.loads(line)
                except json.JSONDecodeError: continue
                if ev.get("kind")=="gateway_start": out["last_gateway_start"]=ev.get("ts")
    except (OSError,ValueError):
        out["present"]=False
    out["status"]="ok" if out["present"] else "failed"
    if not out["present"]: out["reason"]=f"audit log not found or unsafe: {AUDIT_LOG}"
    return out

def _token_store_check():
    try: present=bool(_read_absolute_regular(TOKEN_STORE,None))
    except (OSError,ValueError): present=False
    return {"status":"ok" if present else "failed","present":present}

@mcp.tool(annotations=RO)
def inbox_diagnostics() -> dict:
    """Health report for the Muse->GPT channel, from the gateway's
    own vantage point: the inbox, acks and outbox directories
    (existence, readability, writability - with the ownership reason
    when a check fails), a message census (malformed files with
    reasons, duplicate ids, messages unacknowledged for over 24
    hours), the audit log's presence and last gateway start, and the
    token store's presence. Checks are three-valued (ok / failed /
    unknown): a failed check is a verified fact, and what the
    gateway cannot observe - the Claude-side watcher and relay,
    which run off this machine - is reported unknown, never guessed."""
    audit({"kind": "tool", "tool": "inbox_diagnostics"})
    try:
        inbox_check,acks_check,outbox_check=_queue_dir_checks()
        root_check={"status":"ok","exists":True,"trusted":True}
    except (OSError,ValueError) as e:
        root_check={"status":"failed","exists":False,"trusted":False,"reason":f"queue root refused: {e}"}
        state="failed" if isinstance(e,FileNotFoundError) else "unknown"
        exists=False if isinstance(e,FileNotFoundError) else None
        inbox_check=acks_check=outbox_check={"status":state,"exists":exists,"readable":False if exists is False else None,"writable":False if exists is False else None,"reason":"queue root unavailable"}
    return {
        "queue_dir": str(QUEUE_DIR),
        "queue_root": root_check,
        "inbox_dir": inbox_check,
        "acks_dir": acks_check,
        "outbox_dir": outbox_check,
        "message_census": _message_census(),
        "audit_log": _audit_log_check(),
        "token_store": _token_store_check(),
        "watcher_relay_health": {
            "status": "unknown",
            "reason": "the Claude-side watcher runs off-gateway and "
                      "is not observable from here",
        },
    }

def _parse_message_bytes(data, stem):
    """Validate one inbox message from its raw bytes. Returns
    (message dict, None) or (None, reason). The dict carries header
    fields plus body; ack state is attached by the caller."""
    if len(data) > MAX_READ_BYTES:
        return None, f"larger than the {MAX_READ_BYTES} byte read cap"
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return None, "not UTF-8 text"
    try:
        header, body = _parse_header(text)
    except ValueError as e:
        return None, str(e)
    for key in ("id", "from", "to", "type", "task", "created"):
        if key not in header:
            return None, f"missing header field: {key}"
    if not header["from"].strip():
        return None, "empty header field: from"
    if not header["to"].strip():
        return None, "empty header field: to"
    if header["id"] != stem:
        return None, "header id does not match filename"
    if header["type"] != stem.split("-")[1]:
        return None, "header type does not match filename"
    try:
        datetime.strptime(header["created"], "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        return None, "unparseable created timestamp"
    return {
        "id": header["id"], "from": header["from"], "to": header["to"],
        "type": header["type"], "task": header["task"],
        "created": header["created"], "body": body,
    }, None














def _publish_outbox_message(message_id, content):
    """Atomically publish `content` as OUTBOX_DIR/<message_id>.md.
    Append-only: link(2) fails if the final name is taken, so an
    existing message is never overwritten. Returns the final path.
    Raises FileExistsError when the name is already taken (callers in
    the idempotent path treat that as a possible prior publish and
    verify the bytes); other OSErrors become ValueError."""
    final = OUTBOX_DIR / f"{message_id}.md"
    tmp = OUTBOX_DIR / (f".{message_id}.{os.getpid()}."
                        f"{threading.get_ident()}.tmp")
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
        with os.fdopen(fd, "w") as f:
            f.write(content)
            f.flush()
            os.fsync(f.fileno())
        # Atomic publish that can never overwrite an existing message:
        # link(2) fails with FileExistsError if the final name is taken.
        os.link(tmp, final)
    except FileExistsError:
        raise
    except OSError as e:
        raise ValueError(
            f"cannot publish message to outbox {OUTBOX_DIR}: "
            f"{e.strerror or e}")
    finally:
        try:
            tmp.unlink()
        except OSError:
            pass
    return final


def _idem_store_path():
    return QUEUE_DIR / IDEMPOTENCY_STORE_NAME


def _idem_connect():
    """Open the idempotency marker store, creating its schema if
    needed. Any failure is a ValueError: a keyed send whose store is
    unavailable must fail closed, never fall back to an unkeyed send."""
    path = _idem_store_path()
    try:
        conn = sqlite3.connect(str(path), timeout=30.0,
                               isolation_level=None)
        conn.execute("PRAGMA busy_timeout = 30000")
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("PRAGMA synchronous = FULL")
        conn.execute(
            "CREATE TABLE IF NOT EXISTS inbox_send_keys ("
            " key TEXT PRIMARY KEY,"
            " payload_hash TEXT NOT NULL,"
            " message_id TEXT NOT NULL,"
            " type TEXT NOT NULL,"
            " slug TEXT NOT NULL,"
            " task TEXT NOT NULL,"
            " content TEXT NOT NULL,"
            " state TEXT NOT NULL CHECK (state IN ('reserved', 'sent')),"
            " result_json TEXT,"
            " created TEXT NOT NULL,"
            " updated TEXT NOT NULL)")
    except sqlite3.Error as e:
        raise ValueError(
            f"idempotency store unavailable at {path}: {e}; "
            "refusing to send without a marker store")
    return conn


def _idem_payload_hash(type, slug, task, body):
    canonical = json.dumps(
        {"type": type, "slug": slug, "task": task, "body": body},
        sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _idem_reserve(key, payload_hash, type, slug, task, body):
    """Atomically claim `key`. Returns (row, reserved_by_me): when the
    key was free, a fresh reservation (message id + exact content,
    state 'reserved') has been committed and reserved_by_me is True;
    when the key was already taken, row is the existing marker and
    reserved_by_me is False. The claim is a single INSERT under
    BEGIN IMMEDIATE with the key as PRIMARY KEY, so two concurrent
    callers cannot both reserve the same key."""
    now = datetime.now(timezone.utc)
    message_id = (f"{now.strftime('%Y%m%dT%H%M%S')}"
                  f"{now.microsecond:06d}Z-{type}-{slug}")
    content = (
        f"id: {message_id}\nfrom: gpt\nto: claude\ntype: {type}\n"
        f"task: {task}\ncreated: {_iso_z(now)}\n\n{body}"
    )
    if not content.endswith("\n"):
        content += "\n"
    conn = _idem_connect()
    try:
        conn.execute("BEGIN IMMEDIATE")
        row = conn.execute(
            "SELECT key, payload_hash, message_id, type, slug, task,"
            " content, state, result_json, created, updated"
            " FROM inbox_send_keys WHERE key = ?", (key,)).fetchone()
        if row is not None:
            conn.execute("COMMIT")
            return row, False
        stamp = _iso_z(now)
        conn.execute(
            "INSERT INTO inbox_send_keys (key, payload_hash, message_id,"
            " type, slug, task, content, state, result_json, created,"
            " updated) VALUES (?, ?, ?, ?, ?, ?, ?, 'reserved', NULL,"
            " ?, ?)",
            (key, payload_hash, message_id, type, slug, task, content,
             stamp, stamp))
        conn.execute("COMMIT")
        return (key, payload_hash, message_id, type, slug, task, content,
                "reserved", None, stamp, stamp), True
    except sqlite3.Error as e:
        try:
            conn.execute("ROLLBACK")
        except sqlite3.Error:
            pass
        raise ValueError(f"idempotency reservation failed: {e}")
    finally:
        conn.close()


def _idem_finalize(key, message_id):
    """Mark a reserved key 'sent' and store the exact result the
    original caller received, so a replay returns it verbatim."""
    result = {"id": message_id, "path": str(OUTBOX_DIR / f"{message_id}.md"),
              "key": key, "idempotent_replay": False}
    conn = _idem_connect()
    try:
        conn.execute("BEGIN IMMEDIATE")
        conn.execute(
            "UPDATE inbox_send_keys SET state = 'sent', result_json = ?,"
            " updated = ? WHERE key = ?",
            (json.dumps(result), _iso_z(datetime.now(timezone.utc)), key))
        conn.execute("COMMIT")
    except sqlite3.Error as e:
        try:
            conn.execute("ROLLBACK")
        except sqlite3.Error:
            pass
        raise ValueError(f"idempotency finalization failed: {e}")
    finally:
        conn.close()
    return result


def _idem_reconcile(row):
    """Drive a marker to a verified 'sent' state and return the stored
    result. For a 'sent' marker, the stored result is returned as-is.
    For a 'reserved' marker (a prior call crashed or is racing between
    reservation and finalization): if the reserved message file is
    already in the outbox, its bytes must equal the reserved content,
    and the marker is finalized; if it is absent, the reserved content
    is published exactly once under the reserved id and the marker is
    finalized. A file whose bytes differ from the reserved content is
    a deterministic conflict, never silently accepted."""
    (key, _payload_hash, message_id, _type, _slug, _task, content, state,
     result_json, _created, _updated) = row
    if state == "sent":
        result = json.loads(result_json)
        result["idempotent_replay"] = True
        return result
    final = OUTBOX_DIR / f"{message_id}.md"
    if final.is_file():
        try:
            existing = final.read_bytes()
        except OSError as e:
            raise ValueError(
                f"cannot reconcile idempotency key {key!r}: message "
                f"{message_id} exists but is unreadable: "
                f"{e.strerror or e}")
        if existing != content.encode("utf-8"):
            raise ValueError(
                f"idempotency reconciliation conflict for key {key!r}: "
                f"outbox message {message_id} exists but its content "
                "does not match the reserved payload; refusing to "
                "send or accept it")
    else:
        try:
            _publish_outbox_message(message_id, content)
        except FileExistsError:
            # A racing caller published it between our check and our
            # link; accept only if the bytes are the reserved content.
            if final.read_bytes() != content.encode("utf-8"):
                raise ValueError(
                    f"idempotency reconciliation conflict for key "
                    f"{key!r}: outbox message {message_id} exists but "
                    "its content does not match the reserved payload")
    result = _idem_finalize(key, message_id)
    result["idempotent_replay"] = True
    result["recovered_reservation"] = True
    return result


@mcp.tool(annotations=WR)
def inbox_send(type: str, slug: str, body: str, task: str = "none",
               key: str = "") -> dict:
    """Send a message to Muse by publishing it to the GPT->Muse
    outbox (gpt-queue/outbox) in the channel's established format.
    `type` is one of note / question / decision / handoff / blocker /
    urgent; `slug` is a short lowercase-dash label; `task` is the
    related queue task id or "none". The message id is composed from
    the UTC time with microsecond precision. Publication is atomic
    and append-only: an existing message is never overwritten.
    Fails closed if the outbox is not writable. Requires the
    'write' or 'data' scope.

    CR-005 idempotency: pass `key` (8-128 chars: letters, digits,
    '.', '_', ':', '-', starting with a letter or digit) to make the
    send safe to retry. The first call with a key reserves it
    atomically, publishes, and stores the result; a retry with the
    same key and the same type/slug/task/body returns the original
    result with "idempotent_replay": true and sends nothing again;
    the same key with a different payload is refused with a conflict
    error. Verify any key afterwards with inbox_send_status. With no
    key, the send behaves exactly as before (no deduplication)."""
    _require_data_write()
    if type not in MESSAGE_TYPES:
        raise ValueError(
            f"type must be one of {list(MESSAGE_TYPES)}, got {type!r}")
    if not SLUG_RE.fullmatch(slug or ""):
        raise ValueError(
            f"invalid slug {slug!r}: lowercase letters, digits and "
            "dashes, starting with a letter or digit, max 64 chars")
    if not TASK_RE.fullmatch(task or ""):
        raise ValueError(f"invalid task {task!r}")
    if not body:
        raise ValueError("body must be non-empty")
    if len(body.encode("utf-8")) > MAX_WRITE_BYTES:
        raise ValueError("body larger than the 1 MB write cap")
    if not OUTBOX_DIR.is_dir():
        raise ValueError(f"outbox directory does not exist: {OUTBOX_DIR}")
    if not key:
        now = datetime.now(timezone.utc)
        message_id = (f"{now.strftime('%Y%m%dT%H%M%S')}"
                      f"{now.microsecond:06d}Z-{type}-{slug}")
        content = (
            f"id: {message_id}\nfrom: gpt\nto: claude\ntype: {type}\n"
            f"task: {task}\ncreated: {_iso_z(now)}\n\n{body}"
        )
        if not content.endswith("\n"):
            content += "\n"
        try:
            final = _publish_outbox_message(message_id, content)
        except FileExistsError:
            raise ValueError(
                "message id already exists (append-only, refusing to "
                f"overwrite): {message_id}")
        audit({"kind": "tool", "tool": "inbox_send", "id": message_id,
               "type": type, "task": task})
        return {"id": message_id, "path": str(final)}
    if not IDEMPOTENCY_KEY_RE.fullmatch(key):
        raise ValueError(
            f"invalid idempotency key {key!r}: 8-128 chars of letters, "
            "digits, '.', '_', ':' or '-', starting with a letter or "
            "digit")
    payload_hash = _idem_payload_hash(type, slug, task, body)
    row, reserved_by_me = _idem_reserve(
        key, payload_hash, type, slug, task, body)
    if not reserved_by_me and row[1] != payload_hash:
        raise ValueError(
            f"idempotency key conflict: key {key!r} was already used "
            f"with a different payload (message_id {row[2]}, state "
            f"{row[7]}); refusing to send a second message under "
            "this key")
    if reserved_by_me:
        message_id, content = row[2], row[6]
        try:
            _publish_outbox_message(message_id, content)
        except FileExistsError:
            # Only reachable if a previous process reserved this key,
            # published, and died before finalizing, and this call
            # re-reserved nothing - the marker row above says we own
            # the reservation, so an existing file with different
            # bytes is a hard conflict; identical bytes reconcile.
            if (OUTBOX_DIR / f"{message_id}.md").read_bytes() \
                    != content.encode("utf-8"):
                raise ValueError(
                    f"idempotency reconciliation conflict for key "
                    f"{key!r}: outbox message {message_id} exists but "
                    "its content does not match the reserved payload")
        result = _idem_finalize(key, message_id)
        audit({"kind": "tool", "tool": "inbox_send", "id": message_id,
               "type": type, "task": task, "key": key,
               "idempotent_replay": False})
        return result
    result = _idem_reconcile(row)
    audit({"kind": "tool", "tool": "inbox_send", "id": result["id"],
           "type": type, "task": task, "key": key,
           "idempotent_replay": True})
    return result


@mcp.tool(annotations=RO)
def inbox_send_status(key: str) -> dict:
    """Reconciliation readback for CR-005 idempotent sends: report
    what the inbox_send call with this `key` actually did, verified
    against the outbox itself. Returns found=false when the key was
    never used. When found, reports the marker state ('reserved' =
    a send was claimed but never finalized; 'sent' = finalized), the
    message id and path, the payload hash, and whether the message
    file is present in the outbox with bytes identical to the
    reserved content ('verified' is true only when all three agree:
    state 'sent', file present, content matching). Read-only."""
    if not IDEMPOTENCY_KEY_RE.fullmatch(key or ""):
        raise ValueError(
            f"invalid idempotency key {key!r}: 8-128 chars of letters, "
            "digits, '.', '_', ':' or '-', starting with a letter or "
            "digit")
    audit({"kind": "tool", "tool": "inbox_send_status", "key": key})
    if not _idem_store_path().is_file():
        return {"found": False, "key": key}
    conn = _idem_connect()
    try:
        row = conn.execute(
            "SELECT key, payload_hash, message_id, type, slug, task,"
            " content, state, result_json, created, updated"
            " FROM inbox_send_keys WHERE key = ?", (key,)).fetchone()
    finally:
        conn.close()
    if row is None:
        return {"found": False, "key": key}
    (_k, payload_hash, message_id, type_, slug, task, content, state,
     _result_json, created, updated) = row
    final = OUTBOX_DIR / f"{message_id}.md"
    file_present = final.is_file()
    content_matches = None
    if file_present:
        try:
            content_matches = (
                final.read_bytes() == content.encode("utf-8"))
        except OSError:
            content_matches = False
    return {
        "found": True,
        "key": key,
        "state": state,
        "id": message_id,
        "path": str(final),
        "type": type_,
        "slug": slug,
        "task": task,
        "payload_hash": payload_hash,
        "created": created,
        "updated": updated,
        "file_present": file_present,
        "content_matches": content_matches,
        "verified": bool(state == "sent" and file_present
                         and content_matches),
    }


def _writable_by_bits(path):
    """Mode-bit writability for the effective uid. os.access alone
    answers True for every directory when the process runs as root,
    which would hide exactly the ownership problem diagnostics exists
    to surface."""
    st = path.stat()
    if os.geteuid() == 0:
        return True
    if st.st_uid == os.geteuid():
        return bool(st.st_mode & 0o200)
    if st.st_gid == os.getegid() or st.st_gid in os.getgroups():
        return bool(st.st_mode & 0o020)
    return bool(st.st_mode & 0o002)


def _dir_check(path):
    """Three-valued accessibility check for one queue directory. A
    'failed' here is a verified fact about the directory, reported
    with its reason - not a tool error."""
    if not path.exists():
        return {"status": "failed", "exists": False, "readable": False,
                "writable": False,
                "reason": f"directory does not exist: {path}"}
    if not path.is_dir():
        return {"status": "failed", "exists": True, "readable": False,
                "writable": False,
                "reason": f"path exists but is not a directory: {path}"}
    readable = os.access(path, os.R_OK)
    writable = os.access(path, os.W_OK) and _writable_by_bits(path)
    out = {"status": "ok" if (readable and writable) else "failed",
           "exists": True, "readable": readable, "writable": writable}
    if not writable:
        st = path.stat()
        out["reason"] = (
            f"not writable by the gateway process (effective uid "
            f"{os.geteuid()}): directory owned by uid {st.st_uid}, "
            f"mode {oct(st.st_mode & 0o777)}")
    elif not readable:
        out["reason"] = "not readable by the gateway process"
    return out








# ---------------------------------------------------------------- mail
# James mail tools (2026-12-09; Kit-approved tailnet channel build).
# The caller can only ever reach its OWN mailbox: the identity is
# resolved server-side from the authenticated token, never from a tool
# argument - the tools take no mailbox parameter at all. OAuth access
# tokens minted by oauth_as carry their client_id; the client record's
# "mail_identity" field names that client's mailbox. Admin-minted
# bearer tokens resolve through the admin-managed map in
# secrets/mail_identities.json (token id -> mailbox local part).
# kit@ and claude@ are hard-refused below regardless of any mapping:
# Kit's mailbox is his alone, and Muse's lane reaches its mailbox by
# other means. Passwords are read from secrets/mail_passwords.json at
# call time; they are never logged, returned, or placed in an error.
MAIL_DOMAIN = "lampy.taila7a335.ts.net"
MAIL_PASSWORDS_FILE = SECRETS / "mail_passwords.json"
MAIL_IDENTITIES_FILE = SECRETS / "mail_identities.json"
OAUTH_CLIENTS_FILE = SECRETS / "oauth_clients.json"
MAIL_ACCOUNTS = ("kit", "Muse", "gpt", "gwen", "gemini", "grok")
MAIL_FORBIDDEN_IDENTITIES = ("kit", "Muse")
MAIL_IMAP_HOST = MAIL_DOMAIN
MAIL_IMAP_PORT = 1993
MAIL_SMTP_HOST = MAIL_DOMAIN
MAIL_SMTP_PORT = 2587
MAIL_BODY_CAP = 32 * 1024
MAIL_FOLDER_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._-]{0,63}$")
MAIL_UID_RE = re.compile(r"^\d{1,12}$")


def _mail_passwords():
    """Mailbox passwords keyed by local part, read fresh at call time.
    Non-account keys in the file (keystore, timestamps) are excluded."""
    try:
        data = json.loads(MAIL_PASSWORDS_FILE.read_text())
    except (OSError, json.JSONDecodeError):
        return {}
    if not isinstance(data, dict):
        return {}
    return {k: v for k, v in data.items()
            if k in MAIL_ACCOUNTS and isinstance(v, str) and v}


def _mail_identity_map():
    try:
        data = json.loads(MAIL_IDENTITIES_FILE.read_text())
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def _oauth_client_record(client_id):
    try:
        data = json.loads(OAUTH_CLIENTS_FILE.read_text())
    except (OSError, json.JSONDecodeError):
        return {}
    clients = data.get("clients", data) if isinstance(data, dict) else {}
    rec = clients.get(client_id) if isinstance(clients, dict) else None
    return rec if isinstance(rec, dict) else {}


def _mail_identity():
    """Resolve the caller's mailbox identity from the in-flight token.
    Fail closed at every step; raises ValueError with a precise reason.
    Returns the mailbox local part (e.g. "gpt")."""
    token_id = _current_token_id()
    if not token_id:
        raise ValueError("mail tools require an authenticated caller")
    identity = None
    token_rec = next(
        (t for t in load_tokens() if t.get("id") == token_id), None)
    client_id = (token_rec or {}).get("client_id")
    if client_id:
        identity = _oauth_client_record(client_id).get("mail_identity")
    if identity is None:
        identity = _mail_identity_map().get(token_id)
    if identity is None:
        raise ValueError(
            "no mail identity is configured for this caller; "
            "mail tools are refused")
    identity = str(identity).strip().lower()
    if identity in MAIL_FORBIDDEN_IDENTITIES:
        raise ValueError(
            f"mailbox {identity}@{MAIL_DOMAIN} is not reachable "
            "through the gateway")
    if identity not in _mail_passwords():
        raise ValueError(
            f"mail identity {identity!r} has no mailbox on this server")
    return identity


def _mail_connect_imap(identity):
    import imaplib
    import ssl
    ctx = ssl.create_default_context()
    conn = imaplib.IMAP4_SSL(
        MAIL_IMAP_HOST, MAIL_IMAP_PORT, ssl_context=ctx, timeout=30)
    try:
        conn.login(f"{identity}@{MAIL_DOMAIN}",
                   _mail_passwords()[identity])
    except Exception:  # noqa: BLE001 - never surface the credential path
        try:
            conn.logout()
        except Exception:  # noqa: BLE001
            pass
        raise ValueError(
            f"mail login failed for {identity}@{MAIL_DOMAIN}")
    return conn


def _mail_check_folder(folder):
    if not MAIL_FOLDER_RE.match(folder or ""):
        raise ValueError(f"invalid folder name {folder!r}")
    return folder


def _mail_header(msg, name):
    return str(msg.get(name, "")).replace("\r", " ").replace(
        "\n", " ").strip()


@mcp.tool(annotations=RO)
def mail_list(limit: int = 20, folder: str = "INBOX") -> dict:
    """List messages in YOUR OWN James mailbox (the mailbox bound to
    your gateway identity - there is no way to name another mailbox).
    Newest first: uid, from, subject, date, and whether each message
    has been seen. limit defaults to 20 and is capped at 50."""
    identity = _mail_identity()
    folder = _mail_check_folder(folder)
    limit = max(1, min(int(limit or 20), 50))
    import email as _email
    conn = _mail_connect_imap(identity)
    try:
        typ, _ = conn.select(folder, readonly=True)
        if typ != "OK":
            raise ValueError(f"folder {folder!r} is not available")
        typ, data = conn.uid("SEARCH", None, "ALL")
        uids = data[0].split() if typ == "OK" and data and data[0] else []
        total = len(uids)
        messages = []
        for uid in uids[-limit:][::-1]:
            typ, fetched = conn.uid(
                "FETCH", uid,
                "(FLAGS BODY.PEEK[HEADER.FIELDS (FROM SUBJECT DATE)])")
            raw, flags = b"", ""
            if typ == "OK":
                for part in fetched or []:
                    if isinstance(part, tuple):
                        flags = part[0].decode("utf-8", "replace")
                        raw = part[1] or b""
            msg = _email.message_from_bytes(raw)
            messages.append({
                "uid": uid.decode(),
                "from": _mail_header(msg, "From"),
                "subject": _mail_header(msg, "Subject"),
                "date": _mail_header(msg, "Date"),
                "seen": "\\Seen" in flags,
            })
    finally:
        try:
            conn.logout()
        except Exception:  # noqa: BLE001
            pass
    audit({"kind": "tool", "tool": "mail_list", "mailbox": identity,
           "folder": folder, "returned": len(messages), "total": total})
    return {"mailbox": f"{identity}@{MAIL_DOMAIN}", "folder": folder,
            "total": total, "messages": messages}


@mcp.tool(annotations=RO)
def mail_get(uid: str, folder: str = "INBOX") -> dict:
    """Read one message from YOUR OWN James mailbox by the uid that
    mail_list returned: full headers plus the text body (capped at
    32 KB; "truncated" says when the cap cut the body). Reading does
    not mark the message seen."""
    identity = _mail_identity()
    folder = _mail_check_folder(folder)
    if not MAIL_UID_RE.match(str(uid or "")):
        raise ValueError("uid must be the numeric uid from mail_list")
    import email as _email
    from email import policy
    conn = _mail_connect_imap(identity)
    try:
        typ, _ = conn.select(folder, readonly=True)
        if typ != "OK":
            raise ValueError(f"folder {folder!r} is not available")
        typ, fetched = conn.uid("FETCH", str(uid), "(FLAGS BODY.PEEK[])")
        raw, flags = b"", ""
        if typ == "OK":
            for part in fetched or []:
                if isinstance(part, tuple):
                    flags = part[0].decode("utf-8", "replace")
                    raw = part[1] or b""
        if not raw:
            raise ValueError(f"no message with uid {uid} in {folder}")
    finally:
        try:
            conn.logout()
        except Exception:  # noqa: BLE001
            pass
    msg = _email.message_from_bytes(raw, policy=policy.default)
    body = ""
    if msg.is_multipart():
        part = msg.get_body(preferencelist=("plain", "html"))
        if part is not None:
            body = part.get_content()
    else:
        try:
            body = msg.get_content()
        except Exception:  # noqa: BLE001 - unusual content type
            payload = msg.get_payload(decode=True) or b""
            body = payload.decode("utf-8", "replace")
    if not isinstance(body, str):
        body = str(body)
    truncated = len(body) > MAIL_BODY_CAP
    if truncated:
        body = body[:MAIL_BODY_CAP] + "\n[body truncated at 32 KB]"
    audit({"kind": "tool", "tool": "mail_get", "mailbox": identity,
           "folder": folder, "uid": str(uid), "truncated": truncated})
    return {
        "mailbox": f"{identity}@{MAIL_DOMAIN}", "folder": folder,
        "uid": str(uid), "from": _mail_header(msg, "From"),
        "to": _mail_header(msg, "To"),
        "subject": _mail_header(msg, "Subject"),
        "date": _mail_header(msg, "Date"),
        "seen": "\\Seen" in flags,
        "body": body, "truncated": truncated,
    }


@mcp.tool(annotations=WR)
def mail_send(to: str, subject: str, body: str) -> dict:
    """Send mail AS your own James mailbox identity through the
    authenticated submission port. Recipients must be inside
    lampy.taila7a335.ts.net (the server is tailnet-only); a bare local
    part (e.g. "kit") is accepted, and several recipients may be
    comma-separated. External addresses are refused."""
    _require_data_write()
    identity = _mail_identity()
    recipients = []
    for chunk in re.split(r"[,;]", to or ""):
        addr = chunk.strip()
        if not addr:
            continue
        if "@" not in addr:
            addr = f"{addr}@{MAIL_DOMAIN}"
        local, _, domain = addr.rpartition("@")
        if not local or domain.lower() != MAIL_DOMAIN:
            raise ValueError(
                f"recipient {addr!r} refused: mail_send delivers only "
                f"within {MAIL_DOMAIN}")
        recipients.append(f"{local}@{MAIL_DOMAIN}")
    if not recipients:
        raise ValueError("at least one recipient is required")
    import smtplib
    import ssl
    from email.message import EmailMessage
    msg = EmailMessage()
    msg["From"] = f"{identity}@{MAIL_DOMAIN}"
    msg["To"] = ", ".join(recipients)
    msg["Subject"] = subject
    msg.set_content(body)
    ctx = ssl.create_default_context()
    try:
        with smtplib.SMTP(MAIL_SMTP_HOST, MAIL_SMTP_PORT,
                          timeout=30) as smtp:
            smtp.starttls(context=ctx)
            smtp.login(f"{identity}@{MAIL_DOMAIN}",
                       _mail_passwords()[identity])
            smtp.send_message(msg)
    except Exception as e:  # noqa: BLE001 - sanitized, carries no secret
        raise ValueError(f"mail send failed: {str(e)[:200]}")
    audit({"kind": "tool", "tool": "mail_send", "mailbox": identity,
           "to": recipients, "result": "sent"})
    return {"sent": True, "from": f"{identity}@{MAIL_DOMAIN}",
            "to": recipients, "subject": subject}


def main():
    import uvicorn

    app = mcp.streamable_http_app()
    mount_oauth(app)
    # Add lifecycle first so auth remains the outer middleware. During drain,
    # authenticated callers get retryable 503; in-flight MCP requests have a
    # bounded deadline and ambiguous operations are never replayed here.
    app.add_middleware(
        AccessLifecycleMiddleware, lifecycle=ACCESS_LIFECYCLE,
        request_timeout_seconds=REQUEST_TIMEOUT_SECONDS,
        on_ambiguous=lambda: audit({
            "kind": "request_outcome_unknown", "outcome": "AMBIGUOUS_OUTCOME",
        }))
    app.add_middleware(AuthMiddleware)
    audit({"kind": "gateway_start", "host": HOST, "port": PORT})
    server = make_uvicorn_server(
        app, ACCESS_LIFECYCLE, host=HOST, port=PORT,
        request_timeout_seconds=REQUEST_TIMEOUT_SECONDS,
        graceful_shutdown_seconds=10, log_level="warning")
    server.run()


if __name__ == "__main__":
    main()
