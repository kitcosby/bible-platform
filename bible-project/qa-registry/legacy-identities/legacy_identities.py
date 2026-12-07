"""Isolated append-only legacy identifier aliasing prototype.

Callers supply an explicit SQLite connection. This module never chooses or
opens a database path and never mutates canonical registry records.
"""
from __future__ import annotations
import hashlib
import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = 1
VALID_STATES = {"UNREVIEWED", "CANDIDATE", "VERIFIED", "AMBIGUOUS", "CONFLICT", "REJECTED", "SUPERSEDED"}
VALID_RELATIONS = {"ALIASES", "DUPLICATE_OF", "SPLIT_INTO", "MERGED_INTO", "SUPERSEDED_BY"}


def utcnow() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def initialize(con: sqlite3.Connection, schema_path: str | Path | None = None) -> None:
    """Install tables in the caller's explicitly supplied database."""
    if con.in_transaction:
        raise RuntimeError("initialize requires no open transaction")
    path = Path(schema_path) if schema_path else Path(__file__).with_name("schema.sql")
    sql = path.read_text(encoding="utf-8")
    checksum = hashlib.sha256(sql.encode("utf-8")).hexdigest()
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys=ON")
    if con.execute("PRAGMA foreign_keys").fetchone()[0] != 1:
        raise RuntimeError("SQLite foreign-key enforcement unavailable")
    con.executescript("BEGIN IMMEDIATE;\n" + sql)
    prior = con.execute("SELECT checksum FROM legacy_schema_migrations WHERE version=?", (SCHEMA_VERSION,)).fetchone()
    if prior and prior[0] != checksum:
        con.rollback()
        raise RuntimeError("schema version checksum conflict")
    if not prior:
        con.execute("INSERT INTO legacy_schema_migrations VALUES(?,?,?)", (SCHEMA_VERSION, utcnow(), checksum))
    con.commit()


def _text(value: str, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{label} must be a non-empty string")
    return value.strip()


def _hash(value: str, label: str) -> str:
    if not isinstance(value, str) or len(value) != 64 or any(c not in "0123456789abcdef" for c in value.lower()):
        raise ValueError(f"{label} must be a 64-character SHA-256 hex digest")
    return value.lower()


def _next_revision(con, identity_pk):
    return con.execute("SELECT COALESCE(MAX(identity_revision),0)+1 FROM legacy_identity_events WHERE identity_pk=?",
                       (identity_pk,)).fetchone()[0]


def _event(con, identity_pk, event_type, actor, revision, payload, now, locator=None, digest=None):
    con.execute("""INSERT INTO legacy_identity_events
      (event_id,identity_pk,event_type,actor,occurred_at,identity_revision,payload_json,evidence_locator,evidence_sha256)
      VALUES(?,?,?,?,?,?,?,?,?)""",
      (str(uuid.uuid4()), identity_pk, event_type, actor, now, revision,
       json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")), locator, digest))


def record_identity(con: sqlite3.Connection, *, source_system: str, source_instance: str,
                    source_record_key: str, source_artifact_locator: str,
                    source_artifact_sha256: str, actor: str, original_title: str | None = None,
                    original_record_type: str | None = None, source_revision: str | None = None,
                    source_row_locator: str | None = None, mapping_state: str = "UNREVIEWED",
                    occurred_at: str | None = None) -> int:
    """Record an immutable namespaced source identity; duplicate keys fail."""
    if mapping_state not in VALID_STATES:
        raise ValueError("invalid mapping_state")
    values = {"source_system": source_system, "source_instance": source_instance,
              "source_record_key": source_record_key, "source_artifact_locator": source_artifact_locator,
              "actor": actor}
    values = {k: _text(v, k) for k, v in values.items()}
    digest = _hash(source_artifact_sha256, "source_artifact_sha256")
    now = occurred_at or utcnow()
    payload = {"source_system": values["source_system"], "source_instance": values["source_instance"],
      "source_record_key": values["source_record_key"], "source_artifact_locator": values["source_artifact_locator"],
      "source_artifact_sha256": digest, "source_revision": source_revision,
      "source_row_locator": source_row_locator, "original_title": original_title,
      "original_record_type": original_record_type, "mapping_state": mapping_state}
    with con:
        cur = con.execute("""INSERT INTO legacy_identities
          (source_system,source_instance,source_record_key,source_artifact_locator,source_artifact_sha256,
           source_revision,source_row_locator,original_title,original_record_type,mapping_state,created_at)
          VALUES(?,?,?,?,?,?,?,?,?,?,?)""",
          (values["source_system"], values["source_instance"], values["source_record_key"],
           values["source_artifact_locator"], digest, source_revision, source_row_locator,
           original_title, original_record_type, mapping_state, now))
        pk = int(cur.lastrowid)
        _event(con, pk, "IDENTITY_RECORDED", values["actor"], 1, payload, now)
    return pk


def propose_relation(con: sqlite3.Connection, *, identity_pk: int, canonical_public_id: str,
                     relation_type: str, rationale: str, reviewer: str,
                     source_evidence_locator: str, source_evidence_sha256: str,
                     relation_state: str = "CANDIDATE", occurred_at: str | None = None) -> int:
    """Append a relation proposal. A proposal is never a resolved mapping."""
    if relation_type not in VALID_RELATIONS:
        raise ValueError("invalid relation_type")
    if relation_state != "CANDIDATE":
        raise ValueError("new relations must begin as CANDIDATE")
    target = _text(canonical_public_id, "canonical_public_id")
    reviewer = _text(reviewer, "reviewer")
    rationale = _text(rationale, "rationale")
    locator = _text(source_evidence_locator, "source_evidence_locator")
    digest = _hash(source_evidence_sha256, "source_evidence_sha256")
    now = occurred_at or utcnow()
    with con:
        cur = con.execute("""INSERT INTO legacy_identity_relations
          (identity_pk,canonical_public_id,relation_type,relation_state,rationale,reviewer,
           source_evidence_locator,source_evidence_sha256,created_at)
          VALUES(?,?,?,?,?,?,?,?,?)""",
          (identity_pk, target, relation_type, relation_state, rationale, reviewer, locator, digest, now))
        pk = int(cur.lastrowid)
        _event(con, identity_pk, "RELATION_PROPOSED", reviewer, _next_revision(con, identity_pk),
          {"relation_pk": pk, "canonical_public_id": target, "relation_type": relation_type,
           "relation_state": relation_state, "rationale": rationale,
           "source_evidence_locator": locator, "source_evidence_sha256": digest}, now, locator, digest)
    return pk


def verify_relation(con: sqlite3.Connection, *, relation_pk: int, reviewer: str,
                    rationale: str, occurred_at: str | None = None) -> int:
    """Append a VERIFIED successor relation while retaining the candidate."""
    row = con.execute("SELECT * FROM legacy_identity_relations WHERE relation_pk=?", (relation_pk,)).fetchone()
    if row is None:
        raise LookupError("relation not found")
    if row["relation_state"] != "CANDIDATE":
        raise ValueError("only candidate relations can be verified")
    reviewer, rationale = _text(reviewer, "reviewer"), _text(rationale, "rationale")
    now = occurred_at or utcnow()
    with con:
        cur = con.execute("""INSERT INTO legacy_identity_relations
          (identity_pk,canonical_public_id,relation_type,relation_state,rationale,reviewer,
           source_evidence_locator,source_evidence_sha256,created_at)
          VALUES(?,?,?,'VERIFIED',?,?,?,?,?)""",
          (row["identity_pk"], row["canonical_public_id"], row["relation_type"], rationale,
           reviewer, row["source_evidence_locator"], row["source_evidence_sha256"], now))
        verified_pk = int(cur.lastrowid)
        _event(con, row["identity_pk"], "RELATION_VERIFIED", reviewer, _next_revision(con, row["identity_pk"]),
          {"candidate_relation_pk": relation_pk, "verified_relation_pk": verified_pk,
           "canonical_public_id": row["canonical_public_id"], "relation_type": row["relation_type"],
           "rationale": rationale}, now, row["source_evidence_locator"], row["source_evidence_sha256"])
    return verified_pk


def resolve_identity(con: sqlite3.Connection, *, source_system: str,
                     source_instance: str, source_record_key: str) -> dict:
    """Resolve only a full source key with an explicitly VERIFIED identity/relation."""
    row = con.execute("""SELECT * FROM legacy_identities
      WHERE source_system=? AND source_instance=? AND source_record_key=?""",
      (source_system, source_instance, source_record_key)).fetchone()
    if row is None:
        return {"found": False, "mapping_state": "UNRESOLVED", "targets": []}
    rels = con.execute("SELECT canonical_public_id,relation_state FROM legacy_identity_relations WHERE identity_pk=? ORDER BY relation_pk",
                       (row["identity_pk"],)).fetchall()
    verified_targets = sorted({r["canonical_public_id"] for r in rels if r["relation_state"] == "VERIFIED"})
    state_row = con.execute("SELECT payload_json FROM legacy_identity_events WHERE identity_pk=? AND event_type='STATE_CHANGED' ORDER BY event_pk DESC LIMIT 1",
                            (row["identity_pk"],)).fetchone()
    state = json.loads(state_row[0])["to_state"] if state_row else row["mapping_state"]
    targets = verified_targets if state == "VERIFIED" and len(verified_targets) == 1 else []
    if len(verified_targets) > 1 and state == "VERIFIED":
        state = "AMBIGUOUS"
    if state in {"CONFLICT", "AMBIGUOUS", "REJECTED", "SUPERSEDED"}:
        targets = []
    return {"found": True, "identity_pk": row["identity_pk"], "mapping_state": state, "targets": targets}



def change_identity_state(con: sqlite3.Connection, *, identity_pk: int, to_state: str,
                          actor: str, rationale: str, occurred_at: str | None = None) -> None:
    """Append an auditable state transition; the identity row itself is immutable."""
    if to_state not in VALID_STATES:
        raise ValueError("invalid target state")
    row = con.execute("SELECT mapping_state FROM legacy_identities WHERE identity_pk=?", (identity_pk,)).fetchone()
    if row is None:
        raise LookupError("identity not found")
    current_row = con.execute("SELECT payload_json FROM legacy_identity_events WHERE identity_pk=? AND event_type='STATE_CHANGED' ORDER BY event_pk DESC LIMIT 1", (identity_pk,)).fetchone()
    current = json.loads(current_row[0])["to_state"] if current_row else row[0]
    if current == to_state:
        raise ValueError("identity is already in requested state")
    if current in {"REJECTED", "SUPERSEDED"}:
        raise ValueError("terminal identity state cannot transition")
    now = occurred_at or utcnow()
    revision = _next_revision(con, identity_pk)
    with con:
        _event(con, identity_pk, "STATE_CHANGED", _text(actor, "actor"), revision,
               {"from_state": current, "to_state": to_state, "rationale": _text(rationale, "rationale")}, now)

def chain_projection(con: sqlite3.Connection, identity_pk: int) -> list[dict]:
    """Return logical objects for future chain integration; not live chain proof."""
    identity = con.execute("SELECT * FROM legacy_identities WHERE identity_pk=?", (identity_pk,)).fetchone()
    if identity is None:
        raise LookupError("identity not found")
    objects = [{"object_type": "legacy_identity", "object_id": str(identity_pk),
                "object_revision": 1, "canonical_object": dict(identity)}]
    for table, kind, key, rev in (("legacy_identity_relations", "legacy_identity_relation", "relation_pk", 1),
                                  ("legacy_identity_events", "legacy_identity_event", "event_id", "identity_revision")):
        for row in con.execute(f"SELECT * FROM {table} WHERE identity_pk=? ORDER BY {key}", (identity_pk,)):
            objects.append({"object_type": kind, "object_id": str(row[key]),
                            "object_revision": row[rev] if isinstance(rev, str) else rev,
                            "canonical_object": dict(row)})
    return objects


def canonical_json(value: object) -> bytes:
    """Deterministic prototype JSON; explicitly not RFC 8785 JCS."""
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")
