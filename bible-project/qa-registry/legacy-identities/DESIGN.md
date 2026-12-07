# Legacy identifier aliasing: design and integration gates

## 1. Problem and scope

The current registry's `legacy_issue_map` has an integer primary key and a
unique `public_id` target. It cannot identify source namespace/instance,
represent two sources that reuse the same visible key, preserve source
artifact provenance, or model split/merge/supersession relations. It is unsafe
to extend it by guessing what a reused `QA-nnnn` token meant.

This prototype adds a namespaced source identity and append-only relation and
event ledgers. It is maintained in this repository, but remains separate from
the active Lampy registry and from Bible corpus tables.

## 2. Identity and provenance

A source identity is `(source_system, source_instance, source_record_key)`.
All three fields are required and unique together. `source_instance` should be
stable and content-addressed where possible (for example, a database snapshot
SHA-256 plus capture metadata), not a mutable label such as `latest`.

Each identity records the source artifact locator and SHA-256, optional source
revision and row/event locator, original title/type, initial mapping state,
and creation time. A digest establishes byte identity of the referenced
artifact; it does not establish that a proposed canonical mapping is correct.

## 3. Relations and mapping semantics

Relations are explicit and directional: `ALIASES`, `DUPLICATE_OF`, `SPLIT_INTO`,
`MERGED_INTO`, or `SUPERSEDED_BY`. There is no uniqueness constraint on
`canonical_public_id`: several source identities may resolve to one canonical
record, and one source identity may have multiple relations. A candidate is
never a resolved mapping. Verification appends a second immutable relation
row; the candidate and its evidence remain in history.

`resolve_identity()` requires the full source tuple, a VERIFIED identity state,
and exactly one distinct VERIFIED target. Multiple verified targets fail
closed as `AMBIGUOUS`. It never changes canonical record state and never
allocates canonical IDs. Target existence is not checked in this isolated
prototype; integration must validate it against the authoritative registry.

## 4. States and events

Identity states: `UNREVIEWED`, `CANDIDATE`, `VERIFIED`, `AMBIGUOUS`, `CONFLICT`,
`REJECTED`, `SUPERSEDED`. The identity row is immutable. State changes are
appended as `STATE_CHANGED` events; terminal `REJECTED` and `SUPERSEDED` states
cannot transition in this prototype. Relation states are `CANDIDATE`,
`VERIFIED`, `REJECTED`, `SUPERSEDED`.

This prototype does not yet enforce a full allowed-transition matrix, role-based
review authority, or a two-person approval rule. Those are integration gates,
not implied capabilities.

## 5. Historical QA-0008 / QA-0009 collision

The historical Nov-28 tracker used QA-0008 for an E4 worker-containment design
gap and QA-0009 for the C4 first-live closure evidence gap. The current
canonical registry independently uses QA-0008 and QA-0009 for two math-pipeline
findings created on Dec-06. These identifiers are not interchangeable.

Until the historical source instance and exact row provenance are recorded,
old QA-0008/QA-0009 remain unresolved historical identities. Do not map either
to the current canonical QA-0008/QA-0009. E4's bounded design work and C4's
unqualified original closure evidence remain separate dispositions. A later
replay does not recreate missing first-closure evidence.

## 6. Hash-chain integration contract

`chain_projection()` emits logical objects for each identity, relation, and
event. This is a tested data-shape adapter, not proof of live chain coverage.
The current registry chain implementation must be changed and qualified to:

1. Add `legacy_identity`, `legacy_identity_relation`, and
   `legacy_identity_event` to its ordered object allow-list.
2. Define stable primary-key, revision, and canonical-object extraction for
   each type.
3. Include all three tables in genesis/checkpoint schema coverage and backup /
   restore validation.
4. Queue and drain chain entries in the same transaction as each identity,
   relation, or event write; a failed chain append must roll back the write.
5. Test create, candidate, verify, reject, crash/restart, restore, and tamper
   cases on a copy of the registry.
6. Preserve old chain versions and verify existing v1/v2 fixtures remain
   valid. A chain version bump may be required. Merely hashing table names into
   checkpoint metadata does not provide event-level chain coverage.

The prototype's `canonical_json()` is deterministic for supported Python JSON
values but is **not RFC 8785 JCS**. Production integration must use the
registry's existing RFC 8785 serializer and versioned domain separator.

## 7. Migration and API gates

Before any live migration:

- freeze and hash the source DB/artifacts;
- assign explicit source-instance IDs to every source snapshot;
- inventory every legacy key and its complete event/evidence history;
- adjudicate collisions, splits, merges, and supersessions independently;
- rehearse migration on a byte-for-byte copy and verify foreign keys,
  append-only triggers, backup/restore, and chain continuity;
- preserve `legacy_issue_map` unchanged for backward compatibility until
  consumers are migrated;
- require all three source identity fields at lookup and fail closed on
  missing, ambiguous, conflicting, or non-verified relations;
- obtain explicit owner approval before live schema/API mutation.

No IDs are allocated and no alias rows are proposed for the known QA-0008 /
QA-0009 collision by this prototype.

## 8. Known limitations

- Full state-transition policy, role authorization, and independent-review
  enforcement are not implemented.
- Relation rejection/supersession lifecycle needs more explicit commands.
- Split/merge resolution needs relation-family grouping and an adjudication
  rule before multiple targets can be returned safely.
- Canonical target existence is not validated in this isolated component.
- Chain projection is not yet inserted into the live chain.
