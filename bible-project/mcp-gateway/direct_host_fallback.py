"""Fail-closed direct-host fallback for reviewed read-only artifact catalog calls.

Live handlers are loaded only from the exact inspected deployment source hash.
The fallback cannot run arbitrary commands or import arbitrary functions.
"""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Mapping

REVIEWED_SOURCE = Path("/home/mcpgw/gateway/gateway.py")
REVIEWED_SOURCE_SHA256 = "0f637290bbdf06b17f2a1ee0b2e2cb7c7e3567ab64b6a928a4129c1501412c1d"
EVIDENCE_ROOT = Path("/tmp/lampy-watchdog-disposable").resolve()
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$")
QUERY_RE = re.compile(r"^[A-Za-z0-9 ._:#/\-]{0,128}$")

ALLOWED = {
    "catalog_find": frozenset({"query", "source_system", "kind", "limit"}),
    "catalog_show": frozenset({"artifact_id"}),
    # Text-based semantic search is excluded because it invokes Ollama embedding.
    "catalog_neighbors": frozenset({"artifact_id", "limit"}),
}


def _validate_args(operation: str, arguments: Mapping) -> dict:
    if operation not in ALLOWED:
        raise ValueError("operation is not on the reviewed read-only allowlist")
    if not isinstance(arguments, Mapping) or set(arguments) - ALLOWED[operation]:
        raise ValueError("arguments include an unreviewed field")
    args = dict(arguments)
    if operation == "catalog_find":
        query = args.get("query", "")
        source_system = args.get("source_system", "")
        kind = args.get("kind", "")
        limit = args.get("limit", 25)
        if not isinstance(query, str) or not QUERY_RE.fullmatch(query):
            raise ValueError("query contains unsupported characters or exceeds 128 characters")
        for name, value in (("source_system", source_system), ("kind", kind)):
            if not isinstance(value, str) or (value and not ID_RE.fullmatch(value)):
                raise ValueError(f"{name} is malformed")
        if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 100:
            raise ValueError("limit must be an integer from 1 through 100")
        return {"query": query, "source_system": source_system, "kind": kind, "limit": limit}
    if operation == "catalog_show":
        artifact_id = args.get("artifact_id")
        if not isinstance(artifact_id, str) or not ID_RE.fullmatch(artifact_id):
            raise ValueError("artifact_id is malformed")
        return {"artifact_id": artifact_id}
    artifact_id = args.get("artifact_id")
    limit = args.get("limit", 8)
    if not isinstance(artifact_id, str) or not ID_RE.fullmatch(artifact_id):
        raise ValueError("catalog_neighbors requires one valid artifact_id")
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 25:
        raise ValueError("limit must be an integer from 1 through 25")
    return {"artifact_id": artifact_id, "limit": limit}


def _source_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load_reviewed_handlers() -> tuple[dict[str, Callable], str]:
    resolved = REVIEWED_SOURCE.resolve(strict=True)
    if resolved != REVIEWED_SOURCE:
        raise RuntimeError("reviewed handler source resolved to an unexpected path")
    digest = _source_sha256(resolved)
    if digest != REVIEWED_SOURCE_SHA256:
        raise RuntimeError("catalog handler source hash differs from reviewed deployment source")
    tree = ast.parse(resolved.read_text(encoding="utf-8"), filename=str(resolved))
    names = {"_catalog", "_catalog_pg", *ALLOWED.keys()}
    nodes = [node for node in tree.body
             if isinstance(node, ast.FunctionDef) and node.name in names]
    found = {node.name for node in nodes}
    if not {"_catalog", "_catalog_pg", *ALLOWED.keys()} <= found:
        raise RuntimeError("reviewed catalog function set is incomplete")
    for node in nodes:
        node.decorator_list = []
    module = ast.fix_missing_locations(ast.Module(body=nodes, type_ignores=[]))
    namespace = {
        "Path": Path, "sqlite3": __import__("sqlite3"),
        "psycopg2": __import__("psycopg2"),
        "json": json, "urllib": __import__("urllib.request", fromlist=["request"]),
        "CATALOG_DB": Path("/home/mcpgw/projects/artifact-catalog/catalog.db"),
        "PG_CRED_FILE": Path("/home/mcpgw/secrets/pg_mcp_ro.password"),
        # The fallback records its own evidence; it does not append a second,
        # potentially sensitive audit row through the gateway's legacy helper.
        "audit": lambda _event: None,
    }
    exec(compile(module, str(resolved), "exec"), namespace)
    handlers = {name: namespace[name] for name in ALLOWED}
    return handlers, digest


def _redacted_arguments(operation: str, arguments: dict) -> dict:
    safe = dict(arguments)
    if operation == "catalog_find" and safe.get("query"):
        raw = safe["query"]
        safe["query"] = {
            "redacted": True,
            "length": len(raw),
            "sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
        }
    return safe


def _append_evidence(path: Path, record: dict) -> None:
    resolved = path.resolve()
    try:
        resolved.relative_to(EVIDENCE_ROOT)
    except ValueError as e:
        raise ValueError("direct-host evidence log must stay under disposable evidence root") from e
    resolved.parent.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n").encode()
    fd = os.open(resolved, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        with os.fdopen(fd, "ab") as f:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
    except Exception:
        raise


def run_catalog_fallback(operation: str, arguments: Mapping, *,
                          evidence_log: Path) -> dict:
    """Run only one approved catalog function; never shell out or replay."""
    if os.geteuid() == 0:
        raise PermissionError("direct-host fallback refuses root execution")
    args = _validate_args(operation, arguments)
    handlers, source_hash = _load_reviewed_handlers()
    handler = handlers[operation]
    try:
        if operation == "catalog_find":
            result = handler(**args)
        elif operation == "catalog_show":
            result = handler(artifact_id=args["artifact_id"])
        else:
            # Omitting text prevents the embedding service branch from being reached.
            result = handler(artifact_id=args["artifact_id"], limit=args["limit"])
        result_status = "ok"
        output = json.dumps(result, sort_keys=True, separators=(",", ":"), default=str)
        safe_result = result
    except Exception as error:
        result_status = "error"
        output = json.dumps({"error_type": type(error).__name__}, sort_keys=True)
        safe_result = {"error_type": type(error).__name__}
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "evidence_classification": "DIRECT-HOST / IMPLEMENTATION-LEVEL",
        "operation": operation,
        "working_directory": str(Path.cwd()),
        "source_path": str(REVIEWED_SOURCE),
        "source_sha256": source_hash,
        "source_release_identity": "deployment-source-sha256:" + source_hash,
        "arguments": _redacted_arguments(operation, args),
        "result_status": result_status,
        "output_sha256": hashlib.sha256(output.encode("utf-8")).hexdigest(),
        "connector_transport_tested": False,
        "oauth_tested": False,
        "tool_discovery_tested": False,
        "connector_session_tested": False,
    }
    _append_evidence(evidence_log, record)
    return {
        "evidence_classification": "DIRECT-HOST / IMPLEMENTATION-LEVEL",
        "operation": operation,
        "result": safe_result,
        "evidence": record,
    }
