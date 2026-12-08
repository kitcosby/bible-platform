# P1-C Direct-Host Fallback — Guardrails and Remaining Blocker

## Reviewed operation surface

**VERIFIED by source inspection:** the active deployment gateway source examined during reconnaissance had SHA-256 `0f637290bbdf06b17f2a1ee0b2e2cb7c7e3567ab64b6a928a4129c1501412c1d`.

- `catalog_find` uses parameterized SQLite queries through `mode=ro`, clamps result count, returns catalog references, and appends a gateway audit event.
- `catalog_show` reads the SQLite catalog and PostgreSQL embedding count using the `mcp_ro` role with a read-only transaction; it appends an audit event.
- `catalog_neighbors` with `artifact_id` queries PostgreSQL read-only and appends an audit event. Its text mode calls the embedding service and is excluded.
- Commit `c7eab67` now includes the two legacy inbox readers and the three catalog handlers in Bible Platform source. AST inspection found all 24 tool names match the deployed gateway and the five handlers plus six helpers have identical source segments.

## Guarded implementation and disposable evidence

`direct_host_fallback.py` permits only the three named catalog functions, validates arguments, refuses root execution, verifies the inspected source hash, extracts only reviewed function definitions without importing or starting the gateway, and never invokes a shell. It excludes text embedding and every write, queue, service, token, migration, GitHub, and deployment operation.

Each result carries `DIRECT-HOST / IMPLEMENTATION-LEVEL`, function identity, working directory, source path/hash/release identity, redacted arguments, timestamp, result status, and output hash. Search text is represented by length and SHA-256 rather than logged verbatim. The evidence record explicitly says connector transport, OAuth, tool discovery, and connector sessions were not tested.

Tests exercised the reviewed function bodies against temporary read-only SQLite data and a fake read-only PostgreSQL adapter; the SQLite data hash was unchanged. The fallback unit suite passed again after the handler port. No production data or credential was read.

## Remaining blockers

**BLOCKED for live direct-host enablement:** the available Lampy general execution tool runs as root and the wrapper intentionally refuses root. No non-root direct-host runner is verified. The fake PostgreSQL adapter does not establish actual production PostgreSQL role/transaction behavior. Source-tool parity is now resolved at branch scope, but this is not production authorization.
