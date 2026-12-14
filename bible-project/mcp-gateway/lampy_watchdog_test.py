"""Disposable policy and failure-transition tests for lampy_watchdog."""
import json
import fcntl
import tempfile
import time
import time
import unittest
from pathlib import Path

from lampy_watchdog import (Policy, Watchdog, ProbeError, canonical_manifest,
                             read_status_snapshot, load_config, activate_maintenance)
from release_manifest import create_release_metadata, write_immutable


TOOLS = [{"name": "probe", "description": "safe", "inputSchema": {"type": "object"}}]
PROBE_RESULT = {"tools": TOOLS, "mcp_protocol_version": "2025-03-26", "mcp_server_version": "test-1"}


class FakeSupervisor:
    def __init__(self, status="RUNNING"):
        self.status = status
        self.restarts = []
        self.events = []
        self.fail_restart = False
        self.fail_state = False

    def state(self):
        self.events.append("state")
        if self.fail_state:
            raise OSError("disposable process-state failure")
        return self.status

    def restart(self, program):
        self.events.append("restart")
        if self.fail_restart:
            raise RuntimeError("disposable restart failure")
        self.restarts.append(program)


class FakeClock:
    def __init__(self):
        self.value = 1000.0

    def __call__(self):
        return self.value

    def advance(self, seconds):
        self.value += seconds


class WatchdogTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        base = Path("/tmp/lampy-watchdog-disposable")
        base.mkdir(parents=True, exist_ok=True)
        self.tmp.cleanup()
        self.tmp = tempfile.TemporaryDirectory(prefix="test-", dir=str(base))
        root = Path(self.tmp.name)
        self.clock = FakeClock()
        self.sup = FakeSupervisor()
        self.policy = Policy(
            environment="disposable", url="http://127.0.0.1:18765/mcp",
            snapshot_path=root / "status.json", lock_path=root / "watchdog.lock",
            log_path=root / "watchdog.jsonl", supervisor_program="mcp-gateway-test",
            supervisor_binary=root / "bin" / "supervisorctl",
            expected_tool_count=1, enable_restart=True, maintenance_path=root / "maintenance.json")
        self.wd = Watchdog(self.policy, self.sup, probe=lambda: PROBE_RESULT,
                           clock=self.clock, sleep=lambda _: None, random_fn=lambda: .5)

    def tearDown(self):
        self.tmp.cleanup()

    def test_maintenance_activation_is_bounded_and_records_actor_reason_time(self):
        record = activate_maintenance(
            self.policy, actor="test-owner", reason="planned service test",
            duration_seconds=30)
        stored = json.loads(self.policy.maintenance_path.read_text())
        self.assertEqual(stored, record)
        self.assertEqual(stored["actor"], "test-owner")
        self.assertIn("planned service test", stored["reason"])
        secret_record = activate_maintenance(
            self.policy, actor="test-owner", reason="Bearer dummy-token password=hidden",
            duration_seconds=30)
        self.assertNotIn("dummy-token", secret_record["reason"])
        self.assertNotIn("hidden", secret_record["reason"])
        self.assertTrue(stored["started_at"])
        self.assertGreater(stored["expires_epoch"], time.time())
        with self.assertRaises(ValueError):
            activate_maintenance(self.policy, actor="test", reason="long",
                                 duration_seconds=self.policy.maintenance_max_seconds + 1)

    def test_thresholds_are_configurable_and_invalid_thresholds_rejected(self):
        customized = Policy(**{**self.policy.__dict__, "suspect_failures": 1,
                               "restart_failure_threshold": 2,
                               "restart_budget_count": 2,
                               "restart_window_seconds": 300,
                               "healthy_reset_seconds": 600,
                               "maintenance_max_seconds": 3600,
                               "restart_backoff_seconds": (10, 20),
                               "retry_jitter_fraction": 0.2})
        customized.validate()
        invalid = Policy(**{**self.policy.__dict__, "retry_jitter_fraction": 0.8})
        with self.assertRaises(ValueError):
            invalid.validate()
        invalid = Policy(**{**self.policy.__dict__, "suspect_failures": 3,
                            "restart_failure_threshold": 2})
        with self.assertRaises(ValueError):
            invalid.validate()

    def test_refuses_production_target_and_default_restart(self):
        bad = Policy(**{**self.policy.__dict__, "environment": "production"})
        with self.assertRaises(ValueError):
            bad.validate()
        bad = Policy(**{**self.policy.__dict__, "url": "http://127.0.0.1:8765/mcp"})
        with self.assertRaises(ValueError):
            bad.validate()
        bad = Policy(**{**self.policy.__dict__, "snapshot_path": Path("/home/mcpgw/status.json")})
        with self.assertRaises(ValueError):
            bad.validate()

    def test_manifest_is_stable_and_schema_sensitive(self):
        _, d1 = canonical_manifest(TOOLS)
        _, d2 = canonical_manifest(list(reversed(TOOLS)))
        _, d3 = canonical_manifest([{"name": "probe", "description": "safe",
                                    "inputSchema": {"type": "object", "additionalProperties": False}}])
        self.assertEqual(d1, d2)
        self.assertNotEqual(d1, d3)
        with self.assertRaises(ValueError):
            canonical_manifest(TOOLS + TOOLS)

    def test_two_successes_required_for_healthy(self):
        self.wd.run_once()
        self.assertEqual(self.wd.state.state, "RECOVERING")
        self.wd.run_once()
        self.assertEqual(self.wd.state.state, "HEALTHY")
        snap = json.loads(self.policy.snapshot_path.read_text())
        self.assertEqual(snap["manifest_status"], "MATCH")
        self.assertEqual(snap["registered_tool_count"], 1)
        self.assertEqual(snap["mcp_protocol_version"], "2025-03-26")
        self.assertEqual(snap["mcp_server_version"], "test-1")

    def test_failures_suspect_and_diagnostics_precede_restart(self):
        self.wd.probe = lambda: (_ for _ in ()).throw(ProbeError("TCP_UNAVAILABLE"))
        self.wd.run_once()
        self.assertEqual(self.wd.state.state, "DEGRADED")
        self.wd.run_once()
        self.assertEqual(self.wd.state.state, "SUSPECT")
        self.wd.run_once()
        self.assertEqual(self.sup.restarts, ["mcp-gateway-test"])
        events = [json.loads(x)["event"] for x in self.policy.log_path.read_text().splitlines()]
        self.assertLess(events.index("restart_diagnostics"), events.index("restart_initiated"))

    def test_authorization_failure_is_categorized_without_restart(self):
        self.wd.probe = lambda: (_ for _ in ()).throw(ProbeError("PROBE_AUTHORIZATION_FAILED"))
        for _ in range(3):
            self.wd.run_once()
        self.assertEqual(self.wd.state.last_failure_category, "PROBE_AUTHORIZATION_FAILED")
        self.assertEqual(self.sup.restarts, [])

    def test_manifest_drift_is_separate_failure(self):
        self.wd.probe = lambda: TOOLS + [{"name": "extra", "description": "x",
                                          "inputSchema": {"type": "object"}}]
        self.wd.run_once()
        self.assertEqual(self.wd.state.manifest_status, "DRIFT")
        self.assertEqual(self.wd.state.last_failure_category, "MANIFEST_INCONSISTENCY")

    def test_maintenance_suppresses_restart_and_expires(self):
        self.policy.maintenance_path.write_text(json.dumps({
            "actor": "test-owner", "reason": "drill", "started_at": "test",
            "expires_epoch": time.time() + 30}))
        self.wd.probe = lambda: (_ for _ in ()).throw(ProbeError("TCP_UNAVAILABLE"))
        for _ in range(3):
            self.wd.run_once()
        self.assertFalse(self.sup.restarts)
        data = json.loads(self.policy.maintenance_path.read_text())
        data["expires_epoch"] = time.time() - 1
        self.policy.maintenance_path.write_text(json.dumps(data))
        self.wd.run_once()
        self.assertFalse(self.policy.maintenance_path.exists())

    def test_restart_budget_opens_circuit(self):
        self.wd.probe = lambda: (_ for _ in ()).throw(ProbeError("TCP_UNAVAILABLE"))
        delays = (60, 120, 240)
        for incident in range(4):
            for _ in range(3):
                self.wd.run_once()
            if incident < 3:
                self.clock.advance(delays[incident])
        self.assertEqual(len(self.sup.restarts), 3)
        self.assertTrue(self.wd.state.circuit_breaker)
        self.assertEqual(self.wd.state.state, "CIRCUIT_OPEN")

    def test_lock_contention_blocks_duplicate_controller(self):
        with self.policy.lock_path.open("w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with self.assertRaises(RuntimeError):
                self.wd.run(stop=lambda: True)

    def test_os_releases_lock_after_controller_process_exits(self):
        with self.policy.lock_path.open("w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        # Closing the file descriptor models process exit and releases flock.
        self.wd.run(stop=lambda: True)

    def test_restart_failure_is_recorded_without_claiming_restart(self):
        self.sup.fail_restart = True
        self.wd.probe = lambda: (_ for _ in ()).throw(ProbeError("TCP_UNAVAILABLE"))
        for _ in range(3):
            self.wd.run_once()
        events = [json.loads(x)["event"] for x in self.policy.log_path.read_text().splitlines()]
        self.assertIn("restart_failed", events)
        self.assertEqual(self.wd.state.restart_count, 0)

    def test_stale_snapshot_is_not_reported_current(self):
        self.wd.run_once()
        snap = read_status_snapshot(self.policy.snapshot_path, now=time.time() + 61)
        self.assertEqual(snap["snapshot_status"], "STALE")
        self.assertEqual(snap["local_mcp_state"], "STALE")

    def test_release_metadata_drives_expected_manifest_identity(self):
        metadata = create_release_metadata(
            tools=TOOLS, semantic_version="1.2.3", git_sha="c" * 40,
            build_timestamp_utc="2026-12-08T12:00:00Z",
            mcp_protocol_version="2025-03-26", configuration_schema_version=1)
        metadata_path = self.policy.snapshot_path.parent / "release.json"
        write_immutable(metadata_path, metadata)
        config_path = self.policy.snapshot_path.parent / "watchdog.json"
        config_path.write_text(json.dumps({
            "environment": "disposable",
            "url": "http://127.0.0.1:18765/mcp",
            "snapshot_path": str(self.policy.snapshot_path),
            "lock_path": str(self.policy.lock_path),
            "log_path": str(self.policy.log_path),
            "maintenance_path": str(self.policy.maintenance_path),
            "supervisor_config": str(self.policy.supervisor_config),
            "supervisor_binary": str(self.policy.supervisor_binary),
            "supervisor_program": "mcp-gateway-test",
            "release_metadata_path": str(metadata_path),
        }))
        watchdog = load_config(config_path)
        watchdog.supervisor = self.sup
        self.assertEqual(watchdog.p.expected_manifest_sha256,
                         metadata["canonical_manifest_sha256"])
        self.assertEqual(watchdog.p.expected_tool_count, 1)
        self.assertEqual(watchdog.p.release_id, metadata["release_id"])
        conflict = json.loads(config_path.read_text())
        conflict["expected_tool_count"] = 99
        config_path.write_text(json.dumps(conflict))
        with self.assertRaises(ValueError):
            load_config(config_path)
        watchdog._success({"tools": TOOLS, "mcp_protocol_version": "2025-03-26",
                           "mcp_server_version": "test"}, 0.1)
        self.assertEqual(watchdog.state.manifest_status, "MATCH")

    def test_supervisor_observation_failure_does_not_kill_watchdog(self):
        self.sup.fail_state = True
        self.wd.run_once()
        self.assertEqual(self.wd.state.last_failure_category, "PROBE_INFRASTRUCTURE_FAILURE")
        snapshot = json.loads(self.policy.snapshot_path.read_text())
        self.assertEqual(snapshot["gateway_process_state"], "UNKNOWN")

    def test_bounded_log_failure_is_observable_without_stopping_probes(self):
        self.wd.log.write = lambda _event: (_ for _ in ()).throw(OSError("test log full"))
        self.wd.probe = lambda: (_ for _ in ()).throw(ProbeError("TCP_UNAVAILABLE"))
        self.wd.run_once()
        self.assertTrue(self.wd.log_failed)
        snapshot = json.loads(self.policy.snapshot_path.read_text())
        self.assertEqual(snapshot["watchdog_log_state"], "DEGRADED")

    def test_notification_failure_does_not_break_monitoring(self):
        def fail(_):
            raise OSError("test alert failure")
        self.wd.notifier = fail
        self.wd.probe = lambda: (_ for _ in ()).throw(ProbeError("TCP_UNAVAILABLE"))
        self.wd.run_once()
        events = [json.loads(x)["event"] for x in self.policy.log_path.read_text().splitlines()]
        self.assertIn("notification_failed", events)
        self.assertEqual(self.wd.state.state, "DEGRADED")


if __name__ == "__main__":
    unittest.main(verbosity=2)
