import sqlite3
import tempfile
import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import legacy_identities as li

class LegacyIdentityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.con = sqlite3.connect(Path(self.tmp.name) / "prototype.db")
        self.con.row_factory = sqlite3.Row
        li.initialize(self.con)
        self.sha = "a" * 64
        self.identity = li.record_identity(self.con, source_system="legacy-tracker",
            source_instance="snapshot:sha256:abc", source_record_key="QA-0008",
            source_artifact_locator="file:///snapshot.db", source_artifact_sha256=self.sha,
            actor="test", mapping_state="CANDIDATE")

    def tearDown(self):
        self.con.close(); self.tmp.cleanup()

    def test_identity_requires_full_source_namespace(self):
        self.assertTrue(li.resolve_identity(self.con, source_system="legacy-tracker",
            source_instance="snapshot:sha256:abc", source_record_key="QA-0008")["found"])
        self.assertFalse(li.resolve_identity(self.con, source_system="legacy-tracker",
            source_instance="other-snapshot", source_record_key="QA-0008")["found"])

    def test_public_id_token_is_not_implicitly_mapped(self):
        result = li.resolve_identity(self.con, source_system="legacy-tracker",
            source_instance="snapshot:sha256:abc", source_record_key="QA-0008")
        self.assertEqual(result["targets"], [])

    def test_candidate_is_not_resolvable_until_relation_and_identity_verified(self):
        rel = li.propose_relation(self.con, identity_pk=self.identity, canonical_public_id="QA-0042",
            relation_type="ALIASES", rationale="pending review", reviewer="reviewer",
            source_evidence_locator="evidence.md", source_evidence_sha256=self.sha)
        li.verify_relation(self.con, relation_pk=rel, reviewer="independent-reviewer",
                           rationale="source and target provenance verified")
        self.assertEqual(li.resolve_identity(self.con, source_system="legacy-tracker",
            source_instance="snapshot:sha256:abc", source_record_key="QA-0008")["targets"], [])
        li.change_identity_state(self.con, identity_pk=self.identity, to_state="VERIFIED",
                                 actor="owner", rationale="independent source adjudication")
        result = li.resolve_identity(self.con, source_system="legacy-tracker",
            source_instance="snapshot:sha256:abc", source_record_key="QA-0008")
        self.assertEqual(result["targets"], ["QA-0042"])

    def test_event_revisions_are_monotonic_across_multiple_relations(self):
        for target in ("QA-0042", "QA-0043"):
            rel = li.propose_relation(self.con, identity_pk=self.identity, canonical_public_id=target,
                relation_type="SPLIT_INTO", rationale="split candidate", reviewer="reviewer",
                source_evidence_locator="evidence.md", source_evidence_sha256=self.sha)
            li.verify_relation(self.con, relation_pk=rel, reviewer="independent-reviewer", rationale="verified")
        revisions = [r[0] for r in self.con.execute(
            "SELECT identity_revision FROM legacy_identity_events WHERE identity_pk=? ORDER BY event_pk",
            (self.identity,)).fetchall()]
        self.assertEqual(revisions, list(range(1, len(revisions) + 1)))

    def test_new_relation_must_start_as_candidate(self):
        with self.assertRaises(ValueError):
            li.propose_relation(self.con, identity_pk=self.identity, canonical_public_id="QA-0042",
                relation_type="ALIASES", rationale="direct verified insert forbidden", reviewer="reviewer",
                source_evidence_locator="evidence.md", source_evidence_sha256=self.sha,
                relation_state="VERIFIED")

    def test_duplicate_source_key_rejected(self):
        with self.assertRaises(sqlite3.IntegrityError):
            li.record_identity(self.con, source_system="legacy-tracker", source_instance="snapshot:sha256:abc",
                source_record_key="QA-0008", source_artifact_locator="file:///snapshot.db",
                source_artifact_sha256=self.sha, actor="test")

    def test_identity_and_events_are_append_only(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.con.execute("UPDATE legacy_identities SET mapping_state='VERIFIED' WHERE identity_pk=?", (self.identity,))
        with self.assertRaises(sqlite3.IntegrityError):
            self.con.execute("DELETE FROM legacy_identity_events WHERE identity_pk=?", (self.identity,))

    def test_multiple_verified_targets_fail_closed(self):
        for target in ("QA-0042", "QA-0043"):
            rel = li.propose_relation(self.con, identity_pk=self.identity, canonical_public_id=target,
                relation_type="SPLIT_INTO", rationale="split candidate", reviewer="reviewer",
                source_evidence_locator="evidence.md", source_evidence_sha256=self.sha)
            li.verify_relation(self.con, relation_pk=rel, reviewer="independent-reviewer", rationale="verified")
        li.change_identity_state(self.con, identity_pk=self.identity, to_state="VERIFIED",
                                 actor="owner", rationale="reviewed")
        result = li.resolve_identity(self.con, source_system="legacy-tracker",
            source_instance="snapshot:sha256:abc", source_record_key="QA-0008")
        self.assertEqual(result["mapping_state"], "AMBIGUOUS")
        self.assertEqual(result["targets"], [])

    def test_chain_projection_contains_identity_relations_and_events(self):
        rel = li.propose_relation(self.con, identity_pk=self.identity, canonical_public_id="QA-0042",
            relation_type="ALIASES", rationale="pending", reviewer="reviewer",
            source_evidence_locator="evidence.md", source_evidence_sha256=self.sha)
        objects = li.chain_projection(self.con, self.identity)
        kinds = {o["object_type"] for o in objects}
        self.assertEqual(kinds, {"legacy_identity", "legacy_identity_relation", "legacy_identity_event"})
        self.assertTrue(all(li.canonical_json(o) for o in objects))

    def test_bad_digest_rejected(self):
        with self.assertRaises(ValueError):
            li.record_identity(self.con, source_system="s", source_instance="i", source_record_key="k",
                source_artifact_locator="artifact", source_artifact_sha256="bad", actor="test")

if __name__ == "__main__":
    unittest.main()
