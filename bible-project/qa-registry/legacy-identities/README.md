# Legacy identifier aliasing prototype

Maintained repository prototype for preserving and resolving identifiers imported from historical trackers and other source systems. Separate from Bible corpus data and the live QA registry runtime.

## Status
- Prototype: isolated SQLite component implemented.
- Live integration: not installed or enabled.
- Canonical registry migration: not run.
- Historical QA-0008 / QA-0009 collision: not adjudicated or mapped.
- Hash-chain integration: logical event projections are specified; live chain allow-list and checkpoint coverage still require reviewed integration.

## Layout
- `schema.sql` — version-1 schema and append-only triggers.
- `legacy_identities.py` — explicit-connection API; no implicit database path.
- `tests/` — isolated SQLite tests.
- `DESIGN.md` — identity, relation, state, migration, and chain contract.

## Run tests

```sh
python3 -m unittest discover -s tests -v
```

Only the Python standard library is required. Tests create temporary databases and never connect to Lampy or a production registry.

## Safety boundary

Do not point this prototype at a live registry. Do not infer a mapping from a reused public-looking token (for example `QA-0008`) alone. A source identity must include source system, source instance, and source record key; a canonical target must be independently verified. Unknown or conflicting identities remain unresolved. Canonical record state is never changed by alias lookup or relation creation.
