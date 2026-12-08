# CODEX Implementation Report — Lampy Access-Path Robustness

**Status:** Implemented in isolation; Muse review was PASS-WITH-NOTES at disposable scope. Documentation and reconciliation notes were refreshed after that review. Independent review of the refreshed package remains pending. No production approval is implied.
**Repository:** `kitcosby/bible-platform`
**Base:** `f3297ed92af41d6865a68720da10f08c0fbd8848`
**Branch:** `codex/lampy-access-path-robustness`
**Current source tip at review:** `c7eab679a301f47257e7479b7fc9674cd4d7e5bd`

## Work completed

- Phase 0 source reconnaissance and addendum are recorded in `CODEX-SOURCE-RECONNAISSANCE.md`.
- P0-A implements a separate watchdog with local TCP and MCP initialize/tools/list checks, bounded requests, failure categories, atomic snapshots, bounded logs, single-instance locking, configurable recovery policy, maintenance expiry, backoff, and circuit breaking.
- P0-B extends `svc_probe` additively, preserving its existing input schema and `tcp`/`http` output fields while reporting independent watchdog state and stale/unavailable conditions.
- P1-A implements deterministic tool manifests, immutable release metadata verification, hash comparison, and connector-refresh preflight.
- P1-B implements bounded drain/deadline behavior and stateless fresh-client recovery. Calls are never automatically replayed; timeout/cancellation is reported as `AMBIGUOUS_OUTCOME`.
- P1-C implements a fail-closed direct-host allowlist for three catalog reads with argument validation, source pinning, redaction, and implementation-level evidence.
- Commit `c7eab67` ports the two legacy inbox readers, three catalog tools, and six helpers into repository `gateway.py`.

## Reconciliation evidence

- **VERIFIED:** AST inspection finds 24 registered tool names in both repository and deployed gateway source; the sorted name sets are identical.
- **VERIFIED:** AST source-segment comparison confirms the five ported handlers and six supporting functions are identical to the deployed definitions.
- **REPORTED BY KIT / NOT REPEATED HERE:** disposable live calls matched the deployed results for the cited catalog and legacy-inbox examples.
- Repository source/deployment tool-set reconciliation is closed at branch scope. A deployment/release decision and production-parity acceptance remain Kit-authorized.

## Verification rerun after the port

All following commands completed with exit code 0 on the c7eab67 branch:

- `/usr/bin/python3 -m unittest -v release_manifest_test lampy_watchdog_test` — 25 tests.
- `/home/mcpgw/gateway/.venv/bin/python -m unittest -v gateway_lifecycle_test direct_host_fallback_test` — 11 tests.
- `/home/mcpgw/gateway/.venv/bin/python lampy_watchdog_drill_test.py` — 13/13 checks.
- `/usr/bin/python3 svc_probe_status_test.py` — passed.
- `/usr/bin/python3 audit_tail_test.py` — passed.
- `/usr/bin/python3 toctou_test.py` — 29/29 checks.

Detailed commands, classifications, and boundaries are in `CODEX-TEST-EVIDENCE.md`.

## Remaining limitations

- No actual Supervisor service integration test was installed or run; recovery drills use a harmless fake CLI adapter.
- The available Lampy general execution path runs as root. Live direct-host execution remains blocked because the wrapper refuses root and no non-root runner is verified.
- Public Funnel status and an independent external alert route remain unverified.
- No connector end-to-end refresh test was run. The server cannot inspect the GPT connector's cached tool list; a refresh/reconnect test requires Kit.
- No production-sensitive legacy tests were run.
- Release metadata was not generated or deployed. Tool-source parity at branch scope does not equal deployment acceptance.

## Safety and review state

Production services, Supervisor configuration, credentials/tokens/grants, databases, connector settings, queues, and deployments were not changed. The test MCP listener used loopback port 18765 and disposable resources. The branch remains unpushed and undeployed.

**Result:** IMPLEMENTED IN ISOLATION — AWAITING INDEPENDENT REVIEW. Kit retains all production authorization decisions.
