# CODEX Test Evidence — Lampy Access-Path Robustness

**Evidence date:** 2026-12-08
**Base commit:** `f3297ed92af41d6865a68720da10f08c0fbd8848`
**Implementation checkpoint:** `744dc9fee7bef7658a396d068dc33f25a5d5fce2` plus isolated P1-C/regression changes
**Classification:** DEMONSTRATED in disposable test environments; not production evidence.

## Release and watchdog unit suites

Command:

```sh
/usr/bin/python3 -m unittest -v release_manifest_test lampy_watchdog_test
```

Exit code: 0. Twenty-five tests passed. Coverage includes release identity and tool-change hashes, metadata verification, immutable writes, preflight, simulated 14-to-15 stale connector inventory and schema drift, production-target refusal, watchdog transitions, authorization failure without restart, maintenance expiry, backoff/circuit breaker, lock contention/release, restart failure reporting, release metadata loading, stale snapshots, and notification failure isolation.

## Direct-host fallback tests

Command:

```sh
/home/mcpgw/gateway/.venv/bin/python -m unittest -v direct_host_fallback_test
```

Exit code: 0. Seven tests passed. The test loader verified the pinned active deployment source hash and extracted only the reviewed catalog function definitions. Tests ran those exact function bodies against a temporary read-only SQLite fixture, with a fake PostgreSQL read-only adapter for the two operations that need PG. The temporary SQLite file SHA256 was unchanged. Argument allowlisting, rejection of write/command operations, text-embedding exclusion, query redaction, evidence-path confinement, and source-hash fail-closed behavior passed.

This is disposable implementation-level evidence. It is not production catalog evidence and does not test connector transport, OAuth, discovery, or connector sessions. The direct-host wrapper refused root; tests used a patched effective UID only to exercise the call path. Live direct-host use remains blocked until a verified non-root path exists.

## Lifecycle unit suite

Command:

```sh
/home/mcpgw/gateway/.venv/bin/python -m unittest -v gateway_lifecycle_test
```

Exit code: 0. Four tests passed. The ASGI tests verify retryable 503 plus Retry-After while draining, bounded 504 with `AMBIGUOUS_OUTCOME` and an audit callback on timeout, in-flight cleanup, and Uvicorn signal-to-drain wiring with a 10-second graceful shutdown configuration.

## Disposable MCP and watchdog process drill

Command:

```sh
/home/mcpgw/gateway/.venv/bin/python lampy_watchdog_drill_test.py
```

Exit code: 0. Thirteen checks passed. On loopback port 18765, a disposable listener accepted TCP but left MCP initialize unanswered. Three probes categorized initialize failure; diagnostics preceded exactly one fake restart. A disposable FastMCP server then returned two successful probes. Raw initialize returned no `Mcp-Session-Id`; a fresh client reinitialized and matched its manifest. The test then restarted the disposable gateway process and confirmed fresh MCP clients recovered with the same manifest.

The harness starts the watchdog as a separate process, verifies a second process cannot acquire the lock, kills the first watchdog, and verifies a replacement resumes snapshots. Its Supervisor CLI is a harmless test stub; it does not restart a service.

## P0-B svc_probe regression and snapshot test

Command:

```sh
/usr/bin/python3 svc_probe_status_test.py
```

Exit code: 0. All estate network probes were stubbed. The test verifies unchanged no-argument schema, existing `tcp`/`http` fields, additive watchdog data, unavailable missing snapshot, and STALE status after 60 seconds.

## Existing safe regressions

Commands:

```sh
/usr/bin/python3 audit_tail_test.py
/usr/bin/python3 toctou_test.py
```

Both exited 0. Audit-tail regression passed. The TOCTOU regression passed 29/29; its own harness confines roots and subprocess file operations to a fresh temporary tree. Production-sensitive OAuth, token, queue, write-tool, and live gateway batteries were not run.

## Environment and safety

- No production URL or production MCP port was used.
- No production token was read, created, or logged.
- No production Supervisor status/restart command was issued.
- Temporary MCP service bound only to 127.0.0.1:18765 and was terminated by the test harness.
- The live gateway at 127.0.0.1:8765 and production artifact catalog were not queried by implementation tests.
- No deployment, push, merge, or connector change occurred.

## Evidence interpretation

Results establish isolated watchdog logic, manifest/preflight behavior, allowlist controls on disposable data, svc_probe compatibility under stubs, lifecycle policy, and local stateless MCP interoperability. They do not establish production health, actual Supervisor recovery, ChatGPT connector discovery, OAuth authorization, non-root direct-host access, or production recovery.

## Verification after handler port and compatibility fixes

The following commands were rerun against the post-reconciliation working tree; every final command exited 0:

- `/home/mcpgw/gateway/.venv/bin/python inbox_tools_test.py` — 42/42 checks. The test checks 24 tool registrations, reads and acknowledges a microsecond ID emitted by inbox_send, and uses an old-looking ID with a current validated `created` timestamp to prove age derives from the header.
- `/usr/bin/python3 svc_probe_status_test.py` — passed with network probes stubbed; verifies the QA-0006 audit-tail field is preserved alongside watchdog status.
- `/usr/bin/python3 -m unittest -v release_manifest_test lampy_watchdog_test` — 25 passed.
- `/home/mcpgw/gateway/.venv/bin/python -m unittest -v gateway_lifecycle_test direct_host_fallback_test` — 11 passed.
- `/home/mcpgw/gateway/.venv/bin/python lampy_watchdog_drill_test.py` — 13/13 checks passed.
- `/usr/bin/python3 audit_tail_test.py` — passed.
- `/usr/bin/python3 toctou_test.py` — 29/29 checks passed in temporary roots.
- `/usr/bin/python3 -m py_compile gateway.py gateway_lifecycle.py lampy_watchdog.py release_manifest.py direct_host_fallback.py mcp_session_recovery.py svc_probe_status_test.py inbox_tools_test.py` — passed.

The first inbox-suite attempt failed four restricted-user checks because its disposable subprocess fixture copied `gateway.py` but omitted the new `gateway_lifecycle.py` dependency. The fixture was corrected to stage that module; the repeat passed. After that, deployment-source comparison exposed and tests covered the microsecond ID, queue-age, and svc_probe compatibility fixes. The status fixture initially still asserted 19 registered tools after its sample snapshot was updated to 24; its expectation was corrected, and the final run passed 42/42.

Static AST comparison confirmed 24 identical registered tool names in the branch and deployed source. Source-segment comparison confirmed exact identity for the five ported handlers and six helpers. Review of the remaining differences found that queue-census age parsing still used the message ID and `svc_probe` replaced the QA-0006 audit-tail field. Both regressions were fixed and covered above.

Kit's Lampy inbox addendum reports disposable live-result parity for the cited catalog and legacy-inbox examples; those live calls were not repeated in this verification run. Source parity is not connector-session or production-deployment evidence.
