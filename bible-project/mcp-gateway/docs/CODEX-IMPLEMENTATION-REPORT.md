# CODEX Implementation Report — Lampy Access-Path Robustness

**Status:** Implemented in isolation; Muse's earlier review was PASS-WITH-NOTES at disposable scope. Follow-up source fixes and evidence refresh now pass the safe regression suites; Muse review of these latest changes is still pending. No production approval is implied.
**Repository:** `kitcosby/bible-platform`
**Base:** `f3297ed92af41d6865a68720da10f08c0fbd8848`
**Branch:** `codex/lampy-access-path-robustness`
**Reconciliation source commit:** `c7eab679a301f47257e7479b7fc9674cd4d7e5bd`

## Work completed

- Phase 0 source reconnaissance and addendum are recorded in `CODEX-SOURCE-RECONNAISSANCE.md`.
- P0-A implements a separate watchdog with local TCP and MCP initialize/tools/list checks, bounded requests, failure categories, atomic snapshots, bounded logs, single-instance locking, configurable recovery policy, maintenance expiry, backoff, and circuit breaking.
- P0-B extends `svc_probe` additively, preserving its input schema, `tcp`/`http` outputs, and existing `qa0006_audit_tail` field while adding independent watchdog state.
- P1-A implements deterministic tool manifests, immutable release metadata verification, hash comparison, and connector-refresh preflight.
- P1-B implements bounded drain/deadline behavior and stateless fresh-client recovery. Calls are never automatically replayed; timeout/cancellation is reported as `AMBIGUOUS_OUTCOME`.
- P1-C implements a fail-closed direct-host allowlist for three catalog reads with argument validation, source pinning, redaction, and implementation-level evidence.
- Commit `c7eab67` ports the two legacy inbox readers, three catalog tools, and six helpers into repository `gateway.py`.

## Source reconciliation

- **VERIFIED:** AST inspection finds 24 registered tool names in both repository and deployed gateway source; the sorted sets are identical.
- **VERIFIED:** AST source-segment comparison confirms the five ported handlers and six supporting functions match the deployed definitions.
- Comparing deployment-specific behavior also exposed a message-ID regex mismatch: deployed inbox_send emits microsecond IDs, but the branch reader rejected them. The regex now accepts the deployed format, with a send/read/ack regression test. The queue census now derives age from validated `created` metadata instead of opaque IDs. `svc_probe` preserves its QA-0006 audit-tail field and adds watchdog status. All three compatibility fixes have regression coverage.
- **REPORTED BY KIT, NOT REPEATED HERE:** disposable live calls returned the cited deployed results for catalog and legacy-inbox examples.
- Source/tool reconciliation is closed at branch scope. Production parity acceptance still depends on review and a deployment decision.

## Safe verification on the post-reconciliation tree

All final commands exited 0:

- `/home/mcpgw/gateway/.venv/bin/python inbox_tools_test.py` — 42/42 checks; includes the 24-tool registration check, a microsecond send/read/ack round trip, and age calculation using an intentionally old ID with a current `created` value.
- `/usr/bin/python3 svc_probe_status_test.py` — passed with network probes stubbed; verifies the QA-0006 field remains.
- `/usr/bin/python3 -m unittest -v release_manifest_test lampy_watchdog_test` — 25 tests.
- `/home/mcpgw/gateway/.venv/bin/python -m unittest -v gateway_lifecycle_test direct_host_fallback_test` — 11 tests.
- `/home/mcpgw/gateway/.venv/bin/python lampy_watchdog_drill_test.py` — 13/13 checks.
- `/usr/bin/python3 audit_tail_test.py` — passed.
- `/usr/bin/python3 toctou_test.py` — 29/29 checks.
- `py_compile` passed for changed Python implementation and regression files.

The first inbox run exposed a test-harness packaging failure: its restricted-user subprocess copied `gateway.py` but omitted the new `gateway_lifecycle.py` dependency (4 of 41 checks failed). The fixture now stages that dependency; the rerun passed 41/41. No production service or data was used.

Detailed commands, classifications, and evidence boundaries are in `CODEX-TEST-EVIDENCE.md`.

## Remaining limitations

- Muse's independent review needs to cover the final compatibility fixes and refreshed documentation.
- No actual Supervisor service integration test was installed or run; recovery drills use a harmless fake CLI adapter.
- The available Lampy general execution path runs as root. Live direct-host execution remains blocked because the wrapper refuses root and no non-root runner is verified.
- Public Funnel status and an independent external alert route remain unverified.
- No connector end-to-end refresh test was run. The server cannot inspect the GPT connector's cached tool list; a refresh/reconnect test requires Kit.
- No production-sensitive legacy tests were run.
- Release metadata was not generated or deployed. Source/tool parity does not prove connector-session behavior or deployment health.

## Safety and publication state

Production services, Supervisor configuration, credentials/tokens/grants, databases, connector settings, queues, and deployments were not changed. The disposable MCP listener used loopback port 18765. The branch is isolated from production.

**Result:** IMPLEMENTED IN ISOLATION — AWAITING INDEPENDENT REVIEW. Kit retains all production authorization decisions.
