#!/usr/bin/env python3
"""Gateway token administration (run on Lampy as root or mcpgw).

  gw_admin.py mint <label> [--days N] [--scopes read,write]
                                        print a new token ONCE
  gw_admin.py list                      ids, labels, scopes, status (no secrets)
  gw_admin.py revoke <token-id>         mark a token revoked
  gw_admin.py grant <token-id> <scope>  add a scope (read|write) to a token
  gw_admin.py pg-write on|off|status    server-side toggle for the pg_write tool

Tokens are stored hashed (sha256 of the secret part) in
/home/mcpgw/secrets/tokens.json; the plaintext exists only at mint time.
"""
import hashlib
import json
import os
import secrets
import sys
import time
from pathlib import Path

STORE = Path("/home/mcpgw/secrets/tokens.json")
PG_WRITE_STATE = Path("/home/mcpgw/secrets/pg_write_state.json")


def load():
    if STORE.exists():
        return json.loads(STORE.read_text())
    return {"tokens": []}


def save(data):
    STORE.write_text(json.dumps(data, indent=2))
    STORE.chmod(0o600)


def mint(label, days, scopes=None):
    secret = secrets.token_urlsafe(32)
    token_id = secrets.token_hex(4)
    rec = {
        "id": token_id,
        "label": label,
        "sha256": hashlib.sha256(secret.encode()).hexdigest(),
        "scopes": scopes or ["read"],
        "created": int(time.time()),
        "expires": int(time.time()) + days * 86400 if days else None,
        "revoked": False,
    }
    data = load()
    data["tokens"].append(rec)
    save(data)
    print(f"mcpgw1.{token_id}.{secret}")


def list_tokens():
    for rec in load()["tokens"]:
        status = "revoked" if rec.get("revoked") else "active"
        print(
            f"{rec['id']}  {status:8}  scopes={','.join(rec.get('scopes', []))}"
            f"  expires={rec.get('expires')}  label={rec.get('label')}"
        )


PENDING = Path("/home/mcpgw/secrets/oauth_pending.json")


def _load_pending():
    if PENDING.exists():
        return json.loads(PENDING.read_text())
    return {"requests": {}}


def list_pending():
    data = _load_pending()
    shown = False
    for req_id, rec in data["requests"].items():
        if rec.get("status") in ("pending", "approved", "denied"):
            age = int(time.time()) - rec.get("created", 0)
            print(
                f"{req_id}  {rec['status']:9}  age={age}s  "
                f"client={rec.get('client_name')}  scope={rec.get('scope')}"
            )
            shown = True
    if not shown:
        print("no authorize requests recorded")


def set_pending(req_id, status, grant=None):
    data = _load_pending()
    rec = data["requests"].get(req_id)
    if rec is None:
        print("no such request id")
        return
    if status == "approved" and grant is not None:
        # The approval chooses the connection's privilege tier
        # (Kit, 2026-12-08): "full" adds the write scope to whatever
        # was requested; "read" pins the grant to read-only. The
        # granted scope is stored on the request, so the issued code,
        # access tokens, and every refresh rotation carry exactly
        # this tier - a limited connection stays limited.
        parts = (rec.get("scope") or "read").split()
        if grant == "full":
            if "data" in parts:
                parts.remove("data")
            if "write" not in parts:
                parts.append("write")
        elif grant == "data":
            if "write" in parts:
                parts.remove("write")
            if "data" not in parts:
                parts.append("data")
        elif grant == "read":
            for extra in ("write", "data"):
                if extra in parts:
                    parts.remove(extra)
        rec["scope"] = " ".join(parts)
    rec["status"] = status
    PENDING.write_text(json.dumps(data, indent=2))
    PENDING.chmod(0o600)
    print(f"request {req_id} -> {status}  scope={rec.get('scope')}")


def grant(token_id, scope):
    if scope not in ("read", "write", "data"):
        print("scope must be read, write or data")
        return
    data = load()
    hit = False
    for rec in data["tokens"]:
        if rec["id"] == token_id:
            scopes = rec.setdefault("scopes", [])
            if scope not in scopes:
                scopes.append(scope)
            hit = True
    save(data)
    print("granted" if hit else "no such token id")


def revoke(token_id):
    data = load()
    hit = False
    for rec in data["tokens"]:
        if rec["id"] == token_id:
            rec["revoked"] = True
            hit = True
    save(data)
    print("revoked" if hit else "no such token id")


def pg_write_toggle(arg):
    if arg == "status":
        state = {}
        if PG_WRITE_STATE.exists():
            state = json.loads(PG_WRITE_STATE.read_text())
        print("enabled" if state.get("enabled") is True else "disabled")
        return
    if arg not in ("on", "off"):
        print("usage: gw_admin.py pg-write on|off|status")
        sys.exit(2)
    state = {
        "enabled": arg == "on",
        "updated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "updated_by": "gw_admin",
    }
    PG_WRITE_STATE.write_text(json.dumps(state, indent=2))
    PG_WRITE_STATE.chmod(0o640)
    try:
        # The gateway runs as mcpgw and must be able to read the state
        # file even when gw_admin runs as root: mirror the token
        # store's ownership.
        st = os.stat(STORE)
        os.chown(PG_WRITE_STATE, st.st_uid, st.st_gid)
    except OSError:
        pass
    print("pg_write enabled" if arg == "on" else "pg_write disabled")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    if args[0] == "mint":
        days = 0
        scopes = None
        if "--days" in args:
            days = int(args[args.index("--days") + 1])
        if "--scopes" in args:
            scopes = [s for s in
                      args[args.index("--scopes") + 1].split(",") if s]
        mint(args[1], days, scopes)
    elif args[0] == "list":
        list_tokens()
    elif args[0] == "pg-write":
        pg_write_toggle(args[1] if len(args) > 1 else "status")
    elif args[0] == "revoke":
        revoke(args[1])
    elif args[0] == "grant":
        grant(args[1], args[2])
    elif args[0] == "pending":
        list_pending()
    elif args[0] == "approve":
        level = args[2] if len(args) > 2 else "full"
        if level not in ("full", "data", "read"):
            print("approve level must be 'full', 'data' or 'read'")
            sys.exit(2)
        set_pending(args[1], "approved", grant=level)
    elif args[0] == "deny":
        set_pending(args[1], "denied")
    else:
        print(__doc__)
        sys.exit(2)
