"""AST-isolated svc_probe compatibility tests with fully stubbed estate probes."""
import ast
import json
import socket
import tempfile
import time
import types
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

source = Path(__file__).with_name("gateway.py").read_text(encoding="utf-8")
tree = ast.parse(source)
wanted = {"_watchdog_status_fields", "svc_probe"}
nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in wanted]
assert {n.name for n in nodes} == wanted
svc_node = next(n for n in nodes if n.name == "svc_probe")
svc_node.decorator_list = []
assert len(svc_node.args.args) == 0, "svc_probe input schema must remain unchanged"

class FakeSocket:
    def __init__(self): self.closed = False
    def settimeout(self, _): pass
    def connect(self, _): pass
    def close(self): self.closed = True

class FakeResponse:
    status = 200
    def __enter__(self): return self
    def __exit__(self, *_): pass

with tempfile.TemporaryDirectory(dir="/tmp") as tmp:
    snapshot = Path(tmp) / "status.json"
    now = datetime.now().astimezone().isoformat()
    snapshot.write_text(json.dumps({
        "observed_at": now,
        "gateway_process_state": "RUNNING",
        "local_mcp_state": "HEALTHY",
        "watchdog_state": "HEALTHY",
        "manifest_status": "MATCH",
        "manifest_sha256": "abc123",
        "expected_manifest_sha256": "abc123",
        "registered_tool_count": 24,
        "expected_manifest_count": 24,
        "last_successful_full_probe": now,
        "consecutive_failures": 0,
        "watchdog_restart_count": 0,
        "circuit_breaker": False,
    }))
    ns = {
        "Path": Path, "WATCHDOG_STATUS_PATH": snapshot,
        "datetime": datetime, "time": time, "json": json,
        "socket": types.SimpleNamespace(socket=FakeSocket),
        "urllib": types.SimpleNamespace(
            request=types.SimpleNamespace(urlopen=lambda *a, **k: FakeResponse()),
            error=urllib.error),
        "audit": lambda _event: None,
        "_audit_log_check": lambda: {"status": "ok", "present": True, "last_gateway_start": "test"},
    }
    exec(compile(ast.Module(body=nodes, type_ignores=[]), "gateway_status_helpers", "exec"), ns)
    status = ns["_watchdog_status_fields"]()
    assert status["watchdog_state"] == "HEALTHY"
    assert status["manifest_status"] == "MATCH"
    assert status["registered_tool_count"] == 24

    result = ns["svc_probe"]()
    assert set(result) == {"tcp", "http", "qa0006_audit_tail", "watchdog"}
    assert result["qa0006_audit_tail"] == {
        "status": "ok", "present": True, "last_gateway_start": "test"
    }
    assert len(result["tcp"]) == 7
    assert set(result["http"]) == {
        "flask_prod_books", "flask_staging_books", "express_prod_variant_noauth"
    }
    assert result["watchdog"]["gateway_process_state"] == "RUNNING"
    assert result["watchdog"]["canonical_tool_manifest_sha256"] == "abc123"

    stale = json.loads(snapshot.read_text())
    stale["observed_at"] = datetime.fromtimestamp(time.time() - 61).astimezone().isoformat()
    snapshot.write_text(json.dumps(stale))
    status = ns["_watchdog_status_fields"]()
    assert status["snapshot_age_seconds"] > 60
    assert status["local_mcp_state"] == "STALE"
    assert status["watchdog_state"] == "STALE"
    assert status["manifest_status"] == "UNAVAILABLE"

    snapshot.unlink()
    status = ns["_watchdog_status_fields"]()
    assert status["watchdog_state"] == "UNAVAILABLE"
    assert status["local_mcp_state"] == "UNKNOWN"

print("svc_probe_status_test: PASS")
