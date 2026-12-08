# Watchdog Policy and Disposable Configuration

The watchdog's defaults are explicit in `Policy`. They can be overridden in its JSON config and are validated at startup.

| Policy | Default |
|---|---:|
| Probe interval | 15 seconds |
| TCP connect timeout | 2 seconds |
| MCP request timeout | 5 seconds maximum |
| Whole MCP lifecycle timeout | 8 seconds maximum |
| SUSPECT threshold | 2 consecutive failed full probes |
| Restart-eligible threshold | 3 consecutive failed full probes |
| Startup wait after restart | 30 seconds |
| Restart backoff | 1, 2, 4, 10 minutes |
| Restart budget | 3 in a rolling 15-minute window |
| Circuit-breaker polling | 30 seconds |
| Healthy-operation budget reset | 30 continuous minutes |
| Maintenance maximum | 24 hours |
| Retry jitter | plus/minus 10 percent |
| Snapshot stale threshold | 60 seconds |
| Restart authority | disabled |

Probe authorization failure and probe-infrastructure failure are recorded as separate failure categories and do not trigger an automatic gateway restart. Process, TCP, MCP, malformed response, and manifest failures may become restart-eligible after the configured threshold. Maintenance suppresses restarts until its explicit expiry.

## Disposable config shape

This example is intentionally non-production and has no restart authority:

```json
{
  "environment": "disposable",
  "url": "http://127.0.0.1:18765/mcp",
  "snapshot_path": "/tmp/lampy-watchdog-disposable/status.json",
  "lock_path": "/tmp/lampy-watchdog-disposable/watchdog.lock",
  "log_path": "/tmp/lampy-watchdog-disposable/watchdog.jsonl",
  "maintenance_path": "/tmp/lampy-watchdog-disposable/maintenance.json",
  "supervisor_config": "/tmp/lampy-watchdog-disposable/supervisord.conf",
  "supervisor_binary": "/tmp/lampy-watchdog-disposable/bin/supervisorctl",
  "supervisor_program": "mcp-gateway-test",
  "expected_manifest_sha256": null,
  "expected_tool_count": 1,
  "interval_seconds": 15,
  "suspect_failures": 2,
  "restart_failure_threshold": 3,
  "restart_budget_count": 3,
  "restart_window_seconds": 900,
  "healthy_reset_seconds": 1800,
  "maintenance_max_seconds": 86400,
  "circuit_poll_seconds": 30,
  "restart_backoff_seconds": [60, 120, 240, 600],
  "retry_jitter_fraction": 0.1,
  "tcp_timeout_seconds": 2,
  "request_timeout_seconds": 5,
  "full_probe_timeout_seconds": 8,
  "startup_timeout_seconds": 30,
  "enable_restart": false
}
```

Configuration validation requires the disposable environment label, loopback URL, dedicated test port, test Supervisor program, and all state/configuration paths beneath `/tmp/lampy-watchdog-disposable`. Enabling restart control still targets only the supplied disposable Supervisor config and test program. No production Supervisor service or config is installed by this project.

To create a bounded maintenance window, use `--maintenance-start --actor NAME --reason TEXT --duration-seconds N`. The command records an explicit UTC start and expiry. Durations above the configured maintenance maximum are rejected; reason text is sanitized before being stored or logged.
