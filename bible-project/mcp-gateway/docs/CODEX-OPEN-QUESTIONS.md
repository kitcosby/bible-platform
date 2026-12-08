# CODEX Open Questions — Lampy Access-Path Robustness

1. **Deployment-source reconciliation — RESOLVED AT BRANCH SCOPE.** Commit `c7eab67` ports `inbox_legacy_status`, `inbox_legacy_read`, `catalog_find`, `catalog_show`, `catalog_neighbors`, and six helpers. AST inspection verifies 24-name parity and identical source segments for all eleven functions. Kit's addendum reports disposable live-result parity. Production parity acceptance remains subject to Kit's deployment decision.
2. **Stateless transport acceptance — architecture decision pending.** The current transport is stateless Streamable HTTP and emits no session IDs. The implementation tests fresh-client recovery and bounded requests rather than inventing expired-session responses.
3. **Probe identity — BLOCKED by authorization.** A least-privilege production watchdog identity is not confirmed. No credential was created or changed.
4. **Disposable Supervisor integration — BLOCKED pending fixture.** Watchdog drills use a harmless CLI stub; no Supervisor service was installed.
5. **Independent watchdog alert route — unresolved.** No safe external channel, owner, or acknowledgment contract has been established.
6. **P1-C live direct-host path — BLOCKED.** Lampy's general execution path runs as root and the wrapper refuses root. Temporary SQLite and fake PostgreSQL fixtures do not establish production PostgreSQL behavior.
7. **Production installation — not authorized.** Watchdog installation, Supervisor changes, credential provisioning, connector reconnection, and production restart remain Kit-only decisions.
