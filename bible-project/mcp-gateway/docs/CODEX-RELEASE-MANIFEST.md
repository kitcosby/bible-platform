# Canonical Release Manifest

`release_manifest.py` creates a stable canonical tool manifest and immutable release metadata. The manifest sorts tools by name and serializes JSON with sorted keys and compact separators. It includes every tool description and full input schema, manifest schema version, and release identity. The digest is SHA256 over that canonical document.

The digest changes when a tool is added or removed, its description or input schema changes, or release identity changes. Metadata contains semantic version, Git SHA, UTC build timestamp, MCP protocol version, expected tool count, manifest digest, configuration schema version, and migration notes. It embeds the manifest so it can verify its count, identity, and digest.

## Build and compare a release

```sh
python3 release_manifest.py build \
  --tools tools-list.json \
  --version 1.2.3 \
  --git-sha <40-or-64-character-commit-sha> \
  --protocol-version 2025-03-26 \
  --config-schema-version 1 \
  --migration-note "Describe any configuration or behavior migration" \
  --output release-1.2.3.json

python3 release_manifest.py preflight \
  --previous release-current.json \
  --proposed release-1.2.3.json \
  --output release-preflight.json
```

The output path is create-once and refuses overwrite. Preflight lists added/removed tools, description/schema changes, count/hash changes, compatibility concerns, and connector refresh guidance. Neither command deploys or reconnects a connector.

## Reconciliation status

At the initial reconnaissance, repository source had 19 tools and deployed source had 24. Commit `c7eab67` resolves that source-level mismatch. Current branch source and deployed source have identical sets of 24 tool names; AST source comparison confirms identity for the five ported handlers and six helpers.

No production release record was generated or deployed. A release identity still needs to be generated and reviewed through the authorized release process. Tool-set parity at branch scope does not prove connector cache freshness, OAuth, production deployment, or end-to-end connector behavior.
