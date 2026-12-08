#!/usr/bin/env python3
"""Independent Lampy MCP watchdog. Production control is disabled by default.

Only an explicitly disposable configuration may enable Supervisor restarts.
"""
from __future__ import annotations

import asyncio
import contextlib
import concurrent.futures
import fcntl
import hashlib
import json
import os
import random
import re
import socket
import subprocess
import tempfile
import time
from collections import deque
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable, Protocol

from release_manifest import (canonical_manifest_document, canonical_json,
                              manifest_digest, verify_release_metadata)
from urllib.parse import urlsplit

try:
    from mcp import ClientSession
    from mcp.client.streamable_http import streamablehttp_client
except ImportError:  # unit tests can exercise policy without installing MCP
    ClientSession = None
    streamablehttp_client = None


FAILURES = {
    "PROCESS_STOPPED", "TCP_UNAVAILABLE", "MCP_INITIALIZE_FAILED",
    "MCP_TOOLS_LIST_FAILED", "MALFORMED_RESPONSE",
    "MANIFEST_INCONSISTENCY", "PROBE_AUTHORIZATION_FAILED",
    "PROBE_INFRASTRUCTURE_FAILURE",
}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def canonical_manifest(tools: list[dict],
                       release_identity: dict | None = None) -> tuple[str, str]:
    document = canonical_manifest_document(tools, release_identity)
    payload = canonical_json(document)
    return payload, manifest_digest(document)


@dataclass
class Policy:
    environment: str
    url: str
    snapshot_path: Path
    lock_path: Path
    log_path: Path
    supervisor_program: str
    supervisor_config: Path = Path("/tmp/lampy-watchdog-disposable/supervisord.conf")
    supervisor_binary: Path = Path("/tmp/lampy-watchdog-disposable/bin/supervisorctl")
    expected_manifest_sha256: str | None = None
    expected_tool_count: int | None = None
    release_id: str | None = None
    release_identity: dict | None = None
    release_metadata_path: Path | None = None
    git_sha: str | None = None
    build_timestamp: str | None = None
    mcp_protocol_version: str | None = None
    configuration_schema_version: int | None = None
    gateway_process_start_time: str | None = None
    probe_token_env: str | None = None
    interval_seconds: int = 15
    suspect_failures: int = 2
    restart_failure_threshold: int = 3
    restart_budget_count: int = 3
    restart_window_seconds: int = 900
    healthy_reset_seconds: int = 1800
    maintenance_max_seconds: int = 86400
    circuit_poll_seconds: int = 30
    restart_backoff_seconds: tuple[int, ...] = (60, 120, 240, 600)
    retry_jitter_fraction: float = 0.10
    tcp_timeout_seconds: float = 2.0
    request_timeout_seconds: float = 5.0
    full_probe_timeout_seconds: float = 8.0
    startup_timeout_seconds: int = 30
    maintenance_path: Path | None = None
    log_max_bytes: int = 1_000_000
    log_backup_count: int = 3
    enable_restart: bool = False

    def validate(self) -> None:
        if self.expected_manifest_sha256 is not None and not re.fullmatch(
                r"[0-9a-f]{64}", self.expected_manifest_sha256):
            raise ValueError("expected manifest digest must be a 64-character lowercase SHA256")
        if self.expected_tool_count is not None and (
                isinstance(self.expected_tool_count, bool) or self.expected_tool_count < 0):
            raise ValueError("expected tool count must be a nonnegative integer")
        u = urlsplit(self.url)
        if self.environment != "disposable":
            raise ValueError("watchdog refuses non-disposable environment")
        if u.scheme != "http" or u.hostname not in {"127.0.0.1", "localhost"}:
            raise ValueError("primary probe must use local loopback HTTP")
        if not u.port or u.port in {8765, 8899}:
            raise ValueError("disposable probe must use a dedicated non-production port")
        if self.supervisor_program != "mcp-gateway-test":
            raise ValueError("disposable Supervisor target must be mcp-gateway-test")
        sandbox_root = Path("/tmp/lampy-watchdog-disposable").resolve()
        for candidate in (self.snapshot_path, self.lock_path, self.log_path,
                          self.supervisor_config, self.supervisor_binary,
                          self.maintenance_path, self.release_metadata_path):
            if candidate is None:
                continue
            try:
                candidate.resolve().relative_to(sandbox_root)
            except ValueError as e:
                raise ValueError("watchdog files must stay under /tmp/lampy-watchdog-disposable") from e
        if self.enable_restart and self.environment != "disposable":
            raise ValueError("restart authority is restricted to disposable tests")
        if not (1 <= self.interval_seconds <= 3600 and
                1 <= self.suspect_failures < self.restart_failure_threshold and
                self.restart_budget_count >= 1 and self.restart_window_seconds >= 1 and
                self.healthy_reset_seconds >= 1 and self.maintenance_max_seconds >= 1 and
                self.circuit_poll_seconds >= 1 and self.restart_backoff_seconds and
                all(isinstance(x, int) and x >= 1 for x in self.restart_backoff_seconds) and
                0 <= self.retry_jitter_fraction <= 0.5):
            raise ValueError("watchdog thresholds are invalid")
        if not (1 <= self.request_timeout_seconds <= 5 and
                1 <= self.full_probe_timeout_seconds <= 8 and
                1 <= self.tcp_timeout_seconds <= 2 and self.startup_timeout_seconds >= 0):
            raise ValueError("probe deadlines exceed policy")


class Supervisor(Protocol):
    def state(self) -> str: ...
    def restart(self, program: str) -> None: ...


class LocalSupervisor:
    def __init__(self, config: Path, binary: Path):
        self.binary = str(binary)
        self.config = config
        self.process_start_time: str | None = None

    def state(self) -> str:
        p = subprocess.run([self.binary, "-c", str(self.config),
                            "status", "mcp-gateway-test"],
                           capture_output=True, text=True, timeout=2, check=False)
        status_tokens = p.stdout.split()
        running = (p.returncode == 0 and self.config is not None and
                   self.config.exists() and "mcp-gateway-test" in status_tokens and
                   "RUNNING" in status_tokens)
        self.process_start_time = self._process_start_time(p.stdout) if running else None
        return "RUNNING" if running else "STOPPED"

    @staticmethod
    def _process_start_time(status_output: str) -> str | None:
        match = re.search(r"\bpid\s+(\d+)", status_output)
        if not match:
            return None
        try:
            pid = int(match.group(1))
            stat_fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
            start_ticks = int(stat_fields[19])
            boot_line = next(x for x in Path("/proc/stat").read_text().splitlines()
                             if x.startswith("btime "))
            boot_epoch = int(boot_line.split()[1])
            started = boot_epoch + start_ticks / os.sysconf("SC_CLK_TCK")
            return datetime.fromtimestamp(started, timezone.utc).isoformat()
        except Exception:
            return None

    def restart(self, program: str) -> None:
        if program != "mcp-gateway-test":
            raise ValueError("refusing unexpected Supervisor program")
        subprocess.run([self.binary, "-c", str(self.config),
                        "restart", program], capture_output=True, text=True,
                       timeout=5, check=True)


class BoundedLog:
    def __init__(self, path: Path, max_bytes: int, backups: int):
        self.path, self.max_bytes, self.backups = path, max_bytes, backups

    def write(self, event: dict) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        line = json.dumps(event, sort_keys=True, separators=(",", ":")) + "\n"
        if self.path.exists() and self.path.stat().st_size + len(line) > self.max_bytes:
            for n in range(self.backups, 0, -1):
                src = self.path.with_suffix(self.path.suffix + (f".{n}" if n > 1 else ""))
                dst = self.path.with_suffix(self.path.suffix + f".{n + 1}")
                if src.exists():
                    if n == self.backups:
                        src.unlink()
                    else:
                        src.replace(dst)
            self.path.replace(self.path.with_suffix(self.path.suffix + ".1"))
        with self.path.open("a", encoding="utf-8") as f:
            f.write(line)
            f.flush()
            os.fsync(f.fileno())


@dataclass
class State:
    state: str = "STARTING"
    gateway_process_state: str = "UNKNOWN"
    last_success: str | None = None
    consecutive_failures: int = 0
    restart_count: int = 0
    circuit_breaker: bool = False
    manifest_status: str = "UNAVAILABLE"
    manifest_sha256: str | None = None
    tool_count: int | None = None
    last_failure_category: str | None = None
    latency_ms: int | None = None
    mcp_protocol_version: str | None = None
    mcp_server_version: str | None = None
    restart_times: deque = field(default_factory=deque)
    healthy_since: float | None = None
    backoff_index: int = 0
    recovery_successes: int = 0
    last_restart_attempt: float | None = None


async def mcp_probe(url: str, timeout: float, token: str | None,
                    overall_timeout: float = 8.0) -> list[dict]:
    if ClientSession is None:
        raise RuntimeError("MCP SDK unavailable")
    headers = {"Authorization": f"Bearer {token}"} if token else {}

    async def request() -> list[dict]:
        async with streamablehttp_client(url, headers=headers, timeout=timeout) as (read, write, _):
            async with ClientSession(read, write) as session:
                try:
                    info = await asyncio.wait_for(session.initialize(), timeout=timeout)
                except Exception as e:
                    raise ProbeError("MCP_INITIALIZE_FAILED") from e
                if not getattr(info, "serverInfo", None):
                    raise ProbeError("MALFORMED_RESPONSE")
                try:
                    response = await asyncio.wait_for(session.list_tools(), timeout=timeout)
                except Exception as e:
                    raise ProbeError("MCP_TOOLS_LIST_FAILED") from e
                tools = getattr(response, "tools", None)
                if not isinstance(tools, list):
                    raise ProbeError("MALFORMED_RESPONSE")
                records = []
                for tool in tools:
                    records.append({
                        "name": getattr(tool, "name", None),
                        "description": getattr(tool, "description", None) or "",
                        "inputSchema": getattr(tool, "inputSchema", None),
                    })
                server_info = getattr(info, "serverInfo", None)
                return {
                    "tools": records,
                    "mcp_protocol_version": getattr(info, "protocolVersion", None),
                    "mcp_server_version": getattr(server_info, "version", None),
                }

    # asyncio.wait_for supports the deployment's Python 3.10 runtime.
    try:
        return await asyncio.wait_for(request(), timeout=min(8.0, overall_timeout))
    except asyncio.TimeoutError as e:
        raise ProbeError("MCP_INITIALIZE_FAILED") from e


class ProbeError(Exception):
    def __init__(self, category: str):
        super().__init__(category)
        self.category = category


class Watchdog:
    def __init__(self, policy: Policy, supervisor: Supervisor,
                 probe: Callable[[], list[dict]] | None = None,
                 notifier: Callable[[dict], None] | None = None,
                 clock: Callable[[], float] = time.monotonic,
                 sleep: Callable[[float], None] = time.sleep,
                 random_fn: Callable[[], float] = random.random):
        policy.validate()
        self.p, self.supervisor = policy, supervisor
        self.probe = probe or self._probe
        self.notifier = notifier or (lambda event: None)
        self.clock, self.sleep, self.random_fn = clock, sleep, random_fn
        self.state = State()
        self.log_failed = False
        self.maintenance_active = False
        self.maintenance_record: dict | None = None
        self.log = BoundedLog(policy.log_path, policy.log_max_bytes, policy.log_backup_count)

    def _probe(self) -> list[dict]:
        host = urlsplit(self.p.url).hostname
        port = urlsplit(self.p.url).port
        token = os.environ.get(self.p.probe_token_env) if self.p.probe_token_env else None
        start = self.clock()
        def tcp_check():
            try:
                with socket.create_connection((host, port), timeout=self.p.tcp_timeout_seconds):
                    return True
            except OSError as e:
                raise ProbeError("TCP_UNAVAILABLE") from e
        # Process-state and TCP checks run concurrently so the remaining MCP
        # lifecycle still fits inside the 8-second end-to-end budget.
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            process_future = pool.submit(self.supervisor.state)
            tcp_future = pool.submit(tcp_check)
            try:
                process_state = process_future.result(timeout=self.p.tcp_timeout_seconds)
                self.state.gateway_process_state = process_state
                if process_state != "RUNNING":
                    raise ProbeError("PROCESS_STOPPED")
                tcp_future.result(timeout=self.p.tcp_timeout_seconds)
            except concurrent.futures.TimeoutError as e:
                raise ProbeError("PROBE_INFRASTRUCTURE_FAILURE") from e
            except ProbeError:
                raise
            except Exception as e:
                raise ProbeError("PROBE_INFRASTRUCTURE_FAILURE") from e
        if process_state != "RUNNING":
            raise ProbeError("PROCESS_STOPPED")
        mcp_budget = max(1.0, self.p.full_probe_timeout_seconds - self.p.tcp_timeout_seconds)
        try:
            tools = asyncio.run(mcp_probe(self.p.url, self.p.request_timeout_seconds, token, mcp_budget))
        except ProbeError:
            raise
        except Exception as e:
            message = str(e).lower()
            if "401" in message or "403" in message or "unauthorized" in message:
                category = "PROBE_AUTHORIZATION_FAILED"
            elif ClientSession is None:
                category = "PROBE_INFRASTRUCTURE_FAILURE"
            else:
                # TCP was already proven open; SDK setup/initialize failures at this
                # point are an MCP initialize failure, not process/TCP health.
                category = "MCP_INITIALIZE_FAILED"
            raise ProbeError(category) from e
        if self.clock() - start > self.p.full_probe_timeout_seconds:
            raise ProbeError("PROBE_INFRASTRUCTURE_FAILURE")
        return tools

    def _maintenance(self) -> dict | None:
        path = self.p.maintenance_path
        if not path or not path.exists():
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            required = ("actor", "started_at", "reason", "expires_epoch")
            if any(not isinstance(data.get(key), str) or not data[key].strip()
                   for key in required[:3]) or not isinstance(data.get("expires_epoch"), (int, float)):
                raise ValueError("maintenance record requires actor, start, reason, and expiry")
            expiry = float(data["expires_epoch"])
            if expiry <= time.time():
                path.unlink(missing_ok=True)
                if self.maintenance_active:
                    self._event("maintenance_expired", actor=data.get("actor", "unknown"),
                                started_at=data.get("started_at"))
                self.maintenance_active = False
                self.maintenance_record = None
                return None
            if expiry - time.time() > self.p.maintenance_max_seconds:
                raise ValueError("maintenance window exceeds configured maximum")
            if not self.maintenance_active:
                safe_reason = _safe_maintenance_reason(data["reason"])
                self._event("maintenance_started", actor=data["actor"],
                            started_at=data["started_at"], reason=safe_reason[:200],
                            expires_epoch=expiry)
            self.maintenance_active = True
            self.maintenance_record = {"actor": data["actor"], "started_at": data["started_at"],
                                       "expires_epoch": expiry}
            return data
        except Exception:
            if not self.maintenance_active:
                self._event("maintenance_record_invalid")
            self.maintenance_active = True  # fail closed: invalid maintenance suppresses restart
            self.maintenance_record = {"invalid": True}
            return {"invalid": True}

    def _event(self, kind: str, **fields) -> None:
        event = {"timestamp": utc_now(), "event": kind, **fields}
        try:
            self.log.write(event)
        except Exception:
            # Logging failure is surfaced in snapshots, but cannot stop probes.
            self.log_failed = True
        try:
            self.notifier(event)
        except Exception:
            try:
                self.log.write({"timestamp": utc_now(), "event": "notification_failed",
                                "cause": kind})
            except Exception:
                self.log_failed = True

    def _snapshot(self) -> None:
        payload = {
            "observed_at": utc_now(), "status_source": "independent_watchdog",
            "gateway_process_state": self.state.gateway_process_state,
            "local_mcp_state": self.state.state,
            "watchdog_state": self.state.state,
            "last_successful_full_probe": self.state.last_success,
            "consecutive_failures": self.state.consecutive_failures,
            "watchdog_restart_count": self.state.restart_count,
            "circuit_breaker": self.state.circuit_breaker,
            "manifest_status": self.state.manifest_status,
            "manifest_sha256": self.state.manifest_sha256,
            "expected_manifest_sha256": self.p.expected_manifest_sha256,
            "registered_tool_count": self.state.tool_count,
            "expected_manifest_count": self.p.expected_tool_count,
            "gateway_release_id": self.p.release_id,
            "git_sha": self.p.git_sha,
            "build_timestamp": self.p.build_timestamp,
            "mcp_protocol_version": self.state.mcp_protocol_version or self.p.mcp_protocol_version,
            "mcp_server_version": self.state.mcp_server_version,
            "configuration_schema_version": self.p.configuration_schema_version,
            "gateway_process_start_time": (self.p.gateway_process_start_time or
                                            getattr(self.supervisor, "process_start_time", None)),
            "public_mcp_state": "UNAVAILABLE",
            "last_failure_category": self.state.last_failure_category,
            "latency_ms": self.state.latency_ms,
            "maintenance_active": self.maintenance_active,
            "maintenance_window": self.maintenance_record,
            "watchdog_log_state": "DEGRADED" if self.log_failed else "OK",
        }
        path = self.p.snapshot_path
        fd = None
        tmp = None
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            fd, tmp = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                fd = None
                json.dump(payload, f, sort_keys=True)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, path)
        except Exception:
            self.log_failed = True
        finally:
            if fd is not None:
                with contextlib.suppress(OSError):
                    os.close(fd)
            if tmp is not None:
                with contextlib.suppress(FileNotFoundError):
                    os.unlink(tmp)

    def _failure(self, category: str) -> None:
        if category not in FAILURES:
            category = "PROBE_INFRASTRUCTURE_FAILURE"
        s = self.state
        s.consecutive_failures += 1
        s.last_failure_category = category
        s.recovery_successes = 0
        s.healthy_since = None
        s.state = ("CIRCUIT_OPEN" if s.circuit_breaker else
                   "SUSPECT" if s.consecutive_failures >= self.p.suspect_failures else "DEGRADED")
        self._event("probe_failed", category=category,
                    consecutive_failures=s.consecutive_failures)
        restartable = category in {"PROCESS_STOPPED", "TCP_UNAVAILABLE",
                                  "MCP_INITIALIZE_FAILED", "MCP_TOOLS_LIST_FAILED",
                                  "MALFORMED_RESPONSE", "MANIFEST_INCONSISTENCY"}
        if s.consecutive_failures >= self.p.restart_failure_threshold and restartable:
            self._restart_if_eligible()
        self._snapshot()

    def _success(self, tools: list[dict] | dict, elapsed: float) -> None:
        s = self.state
        if isinstance(tools, dict):
            s.mcp_protocol_version = tools.get("mcp_protocol_version")
            s.mcp_server_version = tools.get("mcp_server_version")
            tools = tools.get("tools")
        try:
            if not isinstance(tools, list):
                raise ValueError("tools/list response did not include a tools array")
            _, digest = canonical_manifest(tools, self.p.release_identity)
        except Exception as e:
            self._failure("MALFORMED_RESPONSE")
            return
        s.manifest_sha256 = digest
        s.tool_count = len(tools)
        if ((self.p.expected_manifest_sha256 and digest != self.p.expected_manifest_sha256) or
                (self.p.expected_tool_count is not None and len(tools) != self.p.expected_tool_count)):
            s.manifest_status = "DRIFT"
            self._failure("MANIFEST_INCONSISTENCY")
            return
        s.manifest_status = "MATCH" if self.p.expected_manifest_sha256 or self.p.expected_tool_count is not None else "UNAVAILABLE"
        s.consecutive_failures = 0
        s.last_failure_category = None
        s.last_success = utc_now()
        s.latency_ms = round(elapsed * 1000)
        s.healthy_since = s.healthy_since or self.clock()
        s.recovery_successes += 1
        s.state = "RECOVERING" if s.recovery_successes < 2 else "HEALTHY"
        if s.state == "HEALTHY":
            s.backoff_index = 0
            self._event("probe_succeeded", latency_ms=s.latency_ms,
                        manifest_sha256=digest, tool_count=len(tools))
            if self.clock() - s.healthy_since >= self.p.healthy_reset_seconds:
                s.restart_times.clear()
                s.circuit_breaker = False
        self._snapshot()

    def _restart_if_eligible(self) -> None:
        s = self.state
        now = self.clock()
        while s.restart_times and now - s.restart_times[0] > self.p.restart_window_seconds:
            s.restart_times.popleft()
        if not self.p.enable_restart or s.circuit_breaker or self._maintenance():
            s.state = "MAINTENANCE" if self._maintenance() else s.state
            return
        backoff = self.p.restart_backoff_seconds
        if (s.last_restart_attempt is not None and
                now - s.last_restart_attempt < backoff[min(max(s.backoff_index - 1, 0), len(backoff) - 1)]):
            return
        if len(s.restart_times) >= self.p.restart_budget_count:
            s.circuit_breaker = True
            s.state = "CIRCUIT_OPEN"
            self._event("circuit_breaker_open", restart_count=s.restart_count)
            with contextlib.suppress(Exception):
                self.notifier({"event": "circuit_breaker_open"})
            return
        # Diagnostics are recorded before invoking the configured isolated supervisor adapter.
        self._event("restart_diagnostics", process_state=self.supervisor.state(),
                    failure_category=s.last_failure_category)
        s.last_restart_attempt = now
        try:
            self.supervisor.restart(self.p.supervisor_program)
        except Exception:
            self._event("restart_failed", program=self.p.supervisor_program)
            return
        s.restart_times.append(now)
        s.restart_count += 1
        delays = self.p.restart_backoff_seconds
        delay = delays[min(s.backoff_index, len(delays) - 1)]
        s.backoff_index += 1
        self._event("restart_initiated", program=self.p.supervisor_program,
                    restart_count=s.restart_count, next_backoff_seconds=delay)
        self.sleep(self.p.startup_timeout_seconds)
        s.recovery_successes = 0

    def run_once(self) -> None:
        started = self.clock()
        try:
            if self.probe == self._probe:
                tools = self._probe()
            else:
                process_state = self.supervisor.state()
                self.state.gateway_process_state = process_state
                if process_state != "RUNNING":
                    raise ProbeError("PROCESS_STOPPED")
                tools = self.probe()
            self._success(tools, self.clock() - started)
        except ProbeError as e:
            self._failure(e.category)
        except Exception:
            self._failure("PROBE_INFRASTRUCTURE_FAILURE")

    def run(self, stop: Callable[[], bool] = lambda: False) -> None:
        self.p.lock_path.parent.mkdir(parents=True, exist_ok=True)
        with self.p.lock_path.open("w") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError as e:
                raise RuntimeError("another watchdog instance holds the lock") from e
            while not stop():
                started = self.clock()
                self.run_once()
                jitter = 1 + (self.random_fn() * 2 * self.p.retry_jitter_fraction -
                              self.p.retry_jitter_fraction)
                interval = self.p.circuit_poll_seconds if self.state.circuit_breaker else self.p.interval_seconds
                self.sleep(max(1, interval * jitter - (self.clock() - started)))


def read_status_snapshot(path: Path, now: float | None = None) -> dict:
    """Read an independent watchdog snapshot and mark observations older than 60s stale."""
    now = time.time() if now is None else now
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        observed = datetime.fromisoformat(data["observed_at"]).timestamp()
        age = max(0, int(now - observed))
        data["snapshot_age_seconds"] = age
        data["snapshot_status"] = "STALE" if age > 60 else "CURRENT"
        if age > 60:
            data["local_mcp_state"] = "STALE"
            data["watchdog_state"] = "STALE"
        return data
    except Exception:
        return {"snapshot_status": "UNAVAILABLE", "local_mcp_state": "UNKNOWN"}


def _safe_maintenance_reason(reason: str) -> str:
    safe = re.sub(r"(?i)bearer\s+\S+", "Bearer [REDACTED]", reason)
    return re.sub(r"(?i)(token|password|secret|api[_-]?key)\s*[:=]\s*\S+",
                  r"\1=[REDACTED]", safe)[:200]


def activate_maintenance(policy: Policy, *, actor: str, reason: str,
                         duration_seconds: int) -> dict:
    policy.validate()
    if policy.maintenance_path is None:
        raise ValueError("maintenance_path must be configured")
    if not isinstance(actor, str) or not actor.strip() or len(actor) > 128:
        raise ValueError("maintenance actor must be a nonempty string of at most 128 characters")
    if not isinstance(reason, str) or not reason.strip() or len(reason) > 200:
        raise ValueError("maintenance reason must be nonempty and at most 200 characters")
    if isinstance(duration_seconds, bool) or not isinstance(duration_seconds, int) or not (
            1 <= duration_seconds <= policy.maintenance_max_seconds):
        raise ValueError("maintenance duration exceeds configured maximum")
    now = time.time()
    record = {
        "actor": actor.strip(),
        "started_at": utc_now(),
        "reason": _safe_maintenance_reason(reason.strip()),
        "expires_epoch": now + duration_seconds,
    }
    path = policy.maintenance_path
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(record, f, sort_keys=True)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    finally:
        with contextlib.suppress(FileNotFoundError):
            os.unlink(tmp)
    return record


def load_config(path: Path) -> Watchdog:
    config = json.loads(path.read_text(encoding="utf-8"))
    for key in ("snapshot_path", "lock_path", "log_path", "maintenance_path",
                "supervisor_config", "supervisor_binary", "release_metadata_path"):
        if config.get(key):
            config[key] = Path(config[key])
    if config.get("release_metadata_path"):
        metadata = json.loads(config["release_metadata_path"].read_text(encoding="utf-8"))
        verify_release_metadata(metadata)
        release_values = {
            "expected_manifest_sha256": metadata["canonical_manifest_sha256"],
            "expected_tool_count": metadata["expected_tool_count"],
            "release_id": metadata["release_id"],
            "git_sha": metadata["git_sha"],
            "build_timestamp": metadata["build_timestamp_utc"],
            "mcp_protocol_version": metadata["mcp_protocol_version"],
            "configuration_schema_version": metadata["configuration_schema_version"],
            "release_identity": metadata["canonical_manifest"]["release_identity"],
        }
        for key, value in release_values.items():
            if key in config and config[key] is not None and config[key] != value:
                raise ValueError(f"watchdog config {key} conflicts with verified release metadata")
            config[key] = value
    if isinstance(config.get("restart_backoff_seconds"), list):
        config["restart_backoff_seconds"] = tuple(config["restart_backoff_seconds"])
    policy = Policy(**config)
    return Watchdog(policy, LocalSupervisor(policy.supervisor_config, policy.supervisor_binary))


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--maintenance-start", action="store_true")
    ap.add_argument("--actor")
    ap.add_argument("--reason")
    ap.add_argument("--duration-seconds", type=int)
    args = ap.parse_args()
    watchdog = load_config(Path(args.config))
    if args.maintenance_start:
        if not args.actor or not args.reason or args.duration_seconds is None:
            ap.error("--maintenance-start requires --actor, --reason, and --duration-seconds")
        record = activate_maintenance(
            watchdog.p, actor=args.actor, reason=args.reason,
            duration_seconds=args.duration_seconds)
        print(json.dumps({"maintenance_started": record["started_at"],
                          "expires_epoch": record["expires_epoch"],
                          "actor": record["actor"]}, sort_keys=True))
        return 0
    watchdog.run()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
