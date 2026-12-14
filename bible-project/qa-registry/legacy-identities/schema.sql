PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS legacy_schema_migrations (
 version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL,
 checksum TEXT NOT NULL CHECK(length(checksum)=64)
);
CREATE TABLE IF NOT EXISTS legacy_identities (
 identity_pk INTEGER PRIMARY KEY AUTOINCREMENT,
 source_system TEXT NOT NULL CHECK(length(trim(source_system))>0),
 source_instance TEXT NOT NULL CHECK(length(trim(source_instance))>0),
 source_record_key TEXT NOT NULL CHECK(length(trim(source_record_key))>0),
 source_artifact_locator TEXT NOT NULL CHECK(length(trim(source_artifact_locator))>0),
 source_artifact_sha256 TEXT NOT NULL CHECK(length(source_artifact_sha256)=64),
 source_revision TEXT, source_row_locator TEXT, original_title TEXT,
 original_record_type TEXT,
 mapping_state TEXT NOT NULL CHECK(mapping_state IN ('UNREVIEWED','CANDIDATE','VERIFIED','AMBIGUOUS','CONFLICT','REJECTED','SUPERSEDED')),
 created_at TEXT NOT NULL,
 UNIQUE(source_system,source_instance,source_record_key)
);
CREATE TABLE IF NOT EXISTS legacy_identity_relations (
 relation_pk INTEGER PRIMARY KEY AUTOINCREMENT,
 identity_pk INTEGER NOT NULL REFERENCES legacy_identities(identity_pk),
 canonical_public_id TEXT NOT NULL,
 relation_type TEXT NOT NULL CHECK(relation_type IN ('ALIASES','DUPLICATE_OF','SPLIT_INTO','MERGED_INTO','SUPERSEDED_BY')),
 relation_state TEXT NOT NULL CHECK(relation_state IN ('CANDIDATE','VERIFIED','REJECTED','SUPERSEDED')),
 rationale TEXT NOT NULL, reviewer TEXT NOT NULL,
 source_evidence_locator TEXT NOT NULL,
 source_evidence_sha256 TEXT NOT NULL CHECK(length(source_evidence_sha256)=64),
 created_at TEXT NOT NULL,
 UNIQUE(identity_pk,canonical_public_id,relation_type,relation_state)
);
CREATE TABLE IF NOT EXISTS legacy_identity_events (
 event_pk INTEGER PRIMARY KEY AUTOINCREMENT,
 event_id TEXT NOT NULL UNIQUE,
 identity_pk INTEGER NOT NULL REFERENCES legacy_identities(identity_pk),
 event_type TEXT NOT NULL CHECK(event_type IN ('IDENTITY_RECORDED','STATE_CHANGED','RELATION_PROPOSED','RELATION_VERIFIED','RELATION_REJECTED','PROVENANCE_SUPPLEMENTED')),
 actor TEXT NOT NULL, occurred_at TEXT NOT NULL,
 identity_revision INTEGER NOT NULL CHECK(identity_revision>=1),
 payload_json TEXT NOT NULL CHECK(json_valid(payload_json)),
 evidence_locator TEXT,
 evidence_sha256 TEXT CHECK(evidence_sha256 IS NULL OR length(evidence_sha256)=64)
);
CREATE INDEX IF NOT EXISTS idx_legacy_identity_state ON legacy_identities(mapping_state,source_system,source_instance);
CREATE INDEX IF NOT EXISTS idx_legacy_relations_target ON legacy_identity_relations(canonical_public_id,relation_state);
CREATE INDEX IF NOT EXISTS idx_legacy_events_identity ON legacy_identity_events(identity_pk,event_pk);
CREATE TRIGGER IF NOT EXISTS legacy_identity_no_update BEFORE UPDATE ON legacy_identities BEGIN SELECT RAISE(ABORT,'legacy identities are immutable; append a new event'); END;
CREATE TRIGGER IF NOT EXISTS legacy_identity_no_delete BEFORE DELETE ON legacy_identities BEGIN SELECT RAISE(ABORT,'legacy identities are retained'); END;
CREATE TRIGGER IF NOT EXISTS legacy_relation_no_update BEFORE UPDATE ON legacy_identity_relations BEGIN SELECT RAISE(ABORT,'legacy relations are immutable; append a new relation'); END;
CREATE TRIGGER IF NOT EXISTS legacy_relation_no_delete BEFORE DELETE ON legacy_identity_relations BEGIN SELECT RAISE(ABORT,'legacy relations are retained'); END;
CREATE TRIGGER IF NOT EXISTS legacy_event_no_update BEFORE UPDATE ON legacy_identity_events BEGIN SELECT RAISE(ABORT,'legacy identity events are append-only'); END;
CREATE TRIGGER IF NOT EXISTS legacy_event_no_delete BEFORE DELETE ON legacy_identity_events BEGIN SELECT RAISE(ABORT,'legacy identity events are append-only'); END;
