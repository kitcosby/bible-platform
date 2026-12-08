# CODEX Source Reconnaissance — Lampy Access-Path Robustness

**Date:** 2026-12-08
**Scope:** Phase 0 for the Lampy access-path robustness assignment.
**Evidence labels:** VERIFIED, DEMONSTRATED, INFERRED, BLOCKED.

## Repository and design identity

- **VERIFIED** — Canonical repository is `kitcosby/bible-platform`, default branch `main`. At reconnaissance, `main` was `f3297ed92af41d6865a68720da10f08c0fbd8848`.
- **VERIFIED** — An isolated clone was created at `/home/mcpgw/projects/lampy-access-path-dev` and branch `codex/lampy-access-path-robustness` was created at that base commit. No changes to `main`, no push, and no deployment were made.
- **VERIFIED** — The architecture package at `/home/mcpgw/projects/gpt-queue/outbox/20261208T113144Z-lampy-access-path-robustness-design/` passed `sha256sum -c MANIFEST.sha256` when checked from its expected parent.
- **VERIFIED** — The repository source path is `bible-project/mcp-gateway/`; relevant files include `gateway.py`, `README.md`, `oauth_as.py`, `gw_admin.py`, the test scripts, and `docs/`.

## Deployed-source reconciliation

- **VERIFIED** — The active deployment is `/home/mcpgw/gateway/gateway.py`, SHA-256 `0f637290bbdf06b17f2a1ee0b2e2cb7c7e3567ab64b6a928a4129c1501412c1d`, 66,426 bytes. `/home/mcpgw/gateway` is not a Git repository.
- **VERIFIED** — Bible Platform `main` tracks `bible-project/mcp-gateway/gateway.py` at 55,035 bytes with 19 registered tools. The deployed source has 24 decorated tools. The five deployed-only names are `inbox_legacy_status`, `inbox_legacy_read`, `catalog_find`, `catalog_show`, and `catalog_neighbors`.
- **VERIFIED** — The repository README still describes an older 11-tool read-only gateway, while its tracked source has 19 registered tool handlers. It does not describe the 24-tool deployed source.
- **INFERRED** — The deployment contains local changes not yet represented in Bible Platform `main`. The exact provenance and review status of those five handlers is not established here.
- **BLOCKED** — P0-B/P1-A production parity cannot be certified until the deployed-only handlers are reconciled with the canonical repository/release source. This report does not import or alter them.

## Transport, sessions, and deadlines

- **VERIFIED** — Both tracked and deployed gateway source construct FastMCP with Streamable HTTP, `stateless_http=True`, and run Uvicorn on loopback `127.0.0.1:8765` at `/mcp`.
- **VERIFIED** — The installed deployment MCP SDK is version 1.30.0. Its stateless HTTP session manager creates a transport per request and sets no MCP session ID.
- **INFERRED** — The design’s old-session-ID-after-restart case does not apply directly to the current stateless deployment. Client reset/reinitialize behavior should be tested using a fresh stateless client; no live restart was attempted.
- **VERIFIED** — Source defines some per-operation timeouts (including subprocess, network, and database connection timeouts), but no general MCP request deadline was found.
- **BLOCKED** — No live MCP `initialize`/`tools/list` call was made against loopback. Existing test scripts use a production token file or mint/revoke credentials and were not run.
- **INFERRED** — A blocked operation or worker-pool exhaustion could leave a listener accepting TCP while functional MCP requests fail. This was not reproduced; it requires a disposable failure-injection test.

## Health, Supervisor, and authorization

- **DEMONSTRATED** — Read-only Supervisor status reported `mcp-gateway RUNNING` (PID 1035407 during inspection). The active program name is `mcp-gateway`, configured in `/etc/supervisor/conf.d/lampy.conf`, running as `mcpgw` from `/home/mcpgw/gateway/gateway.py`. No restart or config change was issued.
- **VERIFIED** — `svc_probe` performs fixed TCP/HTTP checks and returns an audit-tail check. It does not probe the MCP listener, run MCP lifecycle requests, read a watchdog snapshot, or report manifest identity.
- **DEMONSTRATED** — The connected GPT account named Lampy Primary successfully invoked the existing `svc_probe`. It reported the checked service ports open, two HTTP 200 responses, one HTTP 403 response, and audit-tail status `ok`. This demonstrates that this connector call succeeded at that observation time; it does not independently certify loopback MCP behavior or connector-cache freshness.
- **VERIFIED** — Auth uses opaque bearer tokens whose secret portion is stored hashed. Requests require `read`; write-class handlers also require `write`.
- **BLOCKED** — No dedicated least-privilege watchdog probe identity was confirmed. Token files were not opened, copied, or logged. Provisioning or changing production credentials is outside this assignment.

## Manifest, release, status, logging, and fallback

- **VERIFIED** — Tool schemas are generated from FastMCP registrations. Neither tracked nor deployed source contains a canonical manifest digest or immutable release identity.
- **VERIFIED** — The ChatGPT connector’s cached tool list is not readable by the gateway. The design’s 14-tool cache is treated as a design observation, not independently verified in this run.
- **VERIFIED** — Existing filesystem tool roots are `projects`, `bible-website`, and `bible-data`; the suggested `/run/lampy/...` snapshot path is not currently exposed by `fs_read`.
- **VERIFIED** — Gateway audit records are appended to `/home/mcpgw/logs/audit.jsonl`. The audit helper suppresses write errors; it is not an independently durable watchdog alert mechanism.
- **VERIFIED** — No gateway watchdog or bounded maintenance mode was found. Existing inbox/outbox conventions are potential notification paths, but no watchdog alert delivery, deduplication, or retry behavior is established.
- **VERIFIED** — `catalog_find`, `catalog_show`, and `catalog_neighbors` are read-oriented handlers in the deployed source; they also create audit entries, and text-based neighbor search calls the embedding service. `exec_run` is a write-scoped general command tool and is not an acceptable fallback allowlist.
- **BLOCKED** — No direct-host fallback allowlist exists. Any new allowlist must constrain functions and arguments explicitly and run only against disposable test data during this assignment.

## Dependencies and existing tests

- **VERIFIED** — The deployed virtual environment contains MCP 1.30.0, Starlette 1.7.0, and Uvicorn 0.54.0. No requirements/lock file was found in the deployed gateway directory or the inspected gateway source directory.
- **VERIFIED** — The repository uses standalone Python test scripts, not a discovered pytest configuration. Existing scripts cover auth, MCP client operations, OAuth, write tools, and gateway remediation.
- **VERIFIED** — Several existing scripts are unsafe for production use: some read the deployed token file, mint/revoke tokens, or exercise write/execution operations. They were not run. No watchdog, manifest-drift, or restart-recovery drills are present in the inspected source.

## Stop-gate findings and implementation risks

1. **VERIFIED discrepancy:** deployed gateway code is unversioned and differs from Bible Platform `main` by five registered tools.
2. **VERIFIED discrepancy:** deployed stateless transport does not issue MCP session IDs, so stateful session invalidation requirements need an explicit compatible interpretation.
3. **VERIFIED gap:** no dedicated probe credential, immutable release manifest, watchdog status snapshot, or independent alert channel is present.
4. **INFERRED risk:** building a deployment manifest from repository `main` alone would report 19 tools and would not represent the 24-tool deployment.
5. **BLOCKED:** connector end-to-end refresh/staleness cannot be certified without comparing the server identity to the live tool inventory actually exposed to a connector session.

## Questions for architecture/acceptance authority

- Should the five deployed-only handlers be ported into Bible Platform before P0-B/P1-A acceptance, or tracked as a separate deployment-source reconciliation?
- Confirm the P1-B acceptance mapping for stateless HTTP: no session IDs are generated, so validate fresh-client recovery and bounded requests rather than requiring a server-side expired-session response.
- A test-only credential may be created only inside the disposable test configuration; production probe identity provisioning remains outside scope.

## Current change boundary

**No production changes, credentials, token stores, databases, Supervisor settings, or services were modified.** No MCP initialize/tools-list probe or existing production test battery was run during initial reconnaissance. Subsequent implementation remained on `codex/lampy-access-path-robustness` and used disposable ports, data, and supervisor/test doubles.

## Post-reconnaissance addendum — commit c7eab67

**VERIFIED:** The ported gateway source now registers the same 24 tool names as `/home/mcpgw/gateway/gateway.py`. A static AST comparison returned identical sorted sets.

**VERIFIED:** AST source-segment comparison confirms that the two legacy inbox readers, three catalog handlers, and six supporting functions are identical to the deployed-source definitions.

**REPORTED IN THE 2026-12-08 Lampy inbox addendum, not independently repeated here:** disposable live calls through the branch returned the cited matching deployed results. The addendum reports all branch suites passed and production remained untouched.

The original 19-versus-24 discrepancy describes the reconnaissance snapshot before c7eab67. Repository-source parity is resolved at branch scope. Follow-up comparison against deployed behavior also found and fixed three compatibility gaps: optional microsecond timestamps in MESSAGE_ID_RE, queue-age parsing from the validated created header, and preserving qa0006_audit_tail in svc_probe while adding watchdog status. Regression suites passed after these fixes. Deployment, release, and connector acceptance remain separate Kit-controlled decisions.
