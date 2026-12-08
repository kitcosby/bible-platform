"""Real-SDK MCP wedge and recovery drill using disposable loopback only."""
import json
import asyncio
import signal
import urllib.request
import os
import socket
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from lampy_watchdog import Policy, Watchdog, ProbeError
from mcp_session_recovery import reinitialize_and_verify

PORT = 18765
VENV_PYTHON = "/home/mcpgw/gateway/.venv/bin/python"


class BlackholeHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", "0")))
        # Keep the TCP listener responsive but do not complete MCP initialize.
        time.sleep(7)

    def log_message(self, *_args):
        pass


class FakeSupervisor:
    def __init__(self):
        self.restarts = []
    def state(self):
        return "RUNNING"
    def restart(self, program):
        self.restarts.append(program)


def wait_tcp(timeout=8):
    end = time.monotonic() + timeout
    while time.monotonic() < end:
        try:
            with socket.create_connection(("127.0.0.1", PORT), timeout=.2):
                return
        except OSError:
            time.sleep(.05)
    raise RuntimeError("disposable test server did not bind")


def main():
    results = []
    sandbox = Path("/tmp/lampy-watchdog-disposable")
    sandbox.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="drill-", dir=str(sandbox)) as tmp:
        root = Path(tmp)
        policy = Policy(
            environment="disposable", url=f"http://127.0.0.1:{PORT}/mcp",
            snapshot_path=root / "state.json", lock_path=root / "lock",
            log_path=root / "events.jsonl", supervisor_program="mcp-gateway-test",
            expected_tool_count=1, enable_restart=True,
            request_timeout_seconds=2, full_probe_timeout_seconds=8,
            startup_timeout_seconds=0, maintenance_path=root / "maintenance.json")
        supervisor = FakeSupervisor()
        wd = Watchdog(policy, supervisor, sleep=lambda _: None, random_fn=lambda: .5)

        blackhole = ThreadingHTTPServer(("127.0.0.1", PORT), BlackholeHandler)
        blackhole.daemon_threads = True
        thread = threading.Thread(target=blackhole.serve_forever, daemon=True)
        thread.start()
        wait_tcp()
        # The process and TCP listener are present, but MCP initialize is wedged.
        for _ in range(3):
            wd.run_once()
        results.append(("TCP stayed open while MCP initialize failed",
                        wd.state.last_failure_category == "MCP_INITIALIZE_FAILED"))
        results.append(("exactly one restart eligible for incident",
                        supervisor.restarts == ["mcp-gateway-test"]))
        events = [json.loads(x)["event"] for x in policy.log_path.read_text().splitlines()]
        results.append(("diagnostics precede restart",
                        "restart_diagnostics" in events and "restart_initiated" in events and
                        events.index("restart_diagnostics") < events.index("restart_initiated")))
        blackhole.shutdown()
        blackhole.server_close()
        thread.join(timeout=2)

        server = subprocess.Popen(
            [VENV_PYTHON, str(Path(__file__).with_name("lampy_watchdog_disposable_server.py"))],
            cwd=str(Path(__file__).parent), stdout=subprocess.DEVNULL,
            stderr=(root / "server.stderr").open("w"), env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        try:
            wait_tcp()
            if server.poll() is not None:
                raise RuntimeError("disposable MCP server exited: " + (root / "server.stderr").read_text()[-1000:])
            initialize = json.dumps({
                "jsonrpc": "2.0", "id": 1, "method": "initialize",
                "params": {"protocolVersion": "2025-03-26", "capabilities": {},
                            "clientInfo": {"name": "stateless-test", "version": "1"}},
            }).encode()
            request = urllib.request.Request(
                policy.url, data=initialize, method="POST",
                headers={"Content-Type": "application/json",
                         "Accept": "application/json, text/event-stream"})
            with urllib.request.urlopen(request, timeout=5) as response:
                results.append(("stateless initialize returns no session identifier",
                                response.status == 200 and
                                response.headers.get("Mcp-Session-Id") is None))
            recovered = asyncio.run(reinitialize_and_verify(policy.url))
            verified = asyncio.run(reinitialize_and_verify(
                policy.url, expected_manifest_sha256=recovered["manifest_sha256"]))
            results.append(("fresh client reinitializes and verifies listed manifest",
                            verified["manifest_matches_expected"] is True and
                            verified["tool_count"] == 1))
            wd.run_once()
            results.append(("first real MCP recovery probe remains RECOVERING",
                            wd.state.state == "RECOVERING"))
            wd.run_once()
            results.append(("second real MCP initialize/tools-list confirms HEALTHY",
                            wd.state.state == "HEALTHY" and wd.state.tool_count == 1))
            results.append(("real manifest digest is available",
                            bool(wd.state.manifest_sha256)))
            results.append(("real MCP protocol and server identity captured",
                            bool(wd.state.mcp_protocol_version) and
                            bool(wd.state.mcp_server_version)))

            # A restart must create a new process and clients must initialize anew.
            previous_hash = wd.state.manifest_sha256
            old_pid = server.pid
            server.terminate()
            server.wait(timeout=5)
            server = subprocess.Popen(
                [VENV_PYTHON, str(Path(__file__).with_name("lampy_watchdog_disposable_server.py"))],
                cwd=str(Path(__file__).parent), stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
            wait_tcp()
            wd.run_once()
            wd.run_once()
            results.append(("gateway process restart accepts fresh MCP clients without stale sessions",
                            server.pid != old_pid and wd.state.state == "HEALTHY" and
                            wd.state.manifest_sha256 == previous_hash))

            # Run independent watchdog processes with a disposable Supervisor CLI stub.
            binary = root / "bin" / "supervisorctl"
            binary.parent.mkdir(parents=True, exist_ok=True)
            binary.write_text(
                "#!/usr/bin/python3\nimport sys\n"
                "a=sys.argv[1:]\n"
                "print('mcp-gateway-test RUNNING pid 99 uptime 0:01')\n"
                "sys.exit(0)\n")
            binary.chmod(0o755)
            process_config = root / "process-watchdog.json"
            process_config.write_text(json.dumps({
                "environment": "disposable", "url": policy.url,
                "snapshot_path": str(root / "process-status.json"),
                "lock_path": str(root / "process.lock"),
                "log_path": str(root / "process-events.jsonl"),
                "maintenance_path": str(root / "process-maintenance.json"),
                "supervisor_config": str(root / "supervisord.conf"),
                "supervisor_binary": str(binary),
                "supervisor_program": "mcp-gateway-test",
                "expected_tool_count": 1, "interval_seconds": 15,
                "enable_restart": False,
            }))
            first = subprocess.Popen(
                [VENV_PYTHON, str(Path(__file__).with_name("lampy_watchdog.py")),
                 "--config", str(process_config)],
                cwd=str(Path(__file__).parent), stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
            try:
                deadline = time.monotonic() + 12
                while time.monotonic() < deadline and not (root / "process-status.json").exists():
                    if first.poll() is not None:
                        raise RuntimeError("first watchdog process exited prematurely")
                    time.sleep(.1)
                results.append(("watchdog runs as an independent process",
                                (root / "process-status.json").exists()))
                duplicate = subprocess.run(
                    [VENV_PYTHON, str(Path(__file__).with_name("lampy_watchdog.py")),
                     "--config", str(process_config)],
                    cwd=str(Path(__file__).parent), capture_output=True, text=True,
                    timeout=5, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
                results.append(("second watchdog process cannot acquire controller lock",
                                duplicate.returncode != 0 and "another watchdog" in duplicate.stderr))
                before = json.loads((root / "process-status.json").read_text())["observed_at"]
                first.kill()
                first.wait(timeout=5)
                replacement_process = subprocess.Popen(
                    [VENV_PYTHON, str(Path(__file__).with_name("lampy_watchdog.py")),
                     "--config", str(process_config)],
                    cwd=str(Path(__file__).parent), stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
                try:
                    deadline = time.monotonic() + 12
                    after = before
                    while time.monotonic() < deadline and after == before:
                        try:
                            after = json.loads((root / "process-status.json").read_text())["observed_at"]
                        except Exception:
                            pass
                        time.sleep(.1)
                    results.append(("watchdog restarts after process crash and resumes snapshots",
                                    after != before))
                finally:
                    replacement_process.kill()
                    replacement_process.wait(timeout=5)
            finally:
                if first.poll() is None:
                    first.kill()
                    first.wait(timeout=5)
        finally:
            server.terminate()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait(timeout=5)

    for name, ok in results:
        print(("PASS " if ok else "FAIL ") + name)
    failed = [name for name, ok in results if not ok]
    print(f"SUMMARY total={len(results)} pass={len(results)-len(failed)} fail={len(failed)}")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
