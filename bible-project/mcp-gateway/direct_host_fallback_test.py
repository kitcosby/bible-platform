"""Direct-host fallback allowlist tests; no live handlers are invoked."""
import hashlib
import json
import tempfile
import unittest
import sqlite3
from unittest import mock
from pathlib import Path

import direct_host_fallback as fallback


class FallbackTests(unittest.TestCase):
    def test_read_only_allowlist_and_arguments(self):
        self.assertEqual(fallback._validate_args("catalog_find", {"query": "QA-0004", "limit": 25}),
                         {"query": "QA-0004", "source_system": "", "kind": "", "limit": 25})
        self.assertEqual(fallback._validate_args("catalog_show", {"artifact_id": "QA-0004"}),
                         {"artifact_id": "QA-0004"})
        self.assertEqual(fallback._validate_args("catalog_neighbors", {"artifact_id": "QA-0004"}),
                         {"artifact_id": "QA-0004", "limit": 8})

    def test_rejects_nonallowlisted_and_write_class_operations(self):
        for op in ("exec_run", "fs_write", "pg_query", "inbox_send", "token_mint"):
            with self.assertRaises(ValueError):
                fallback._validate_args(op, {})

    def test_rejects_malformed_arguments_and_text_embedding_branch(self):
        bad = [
            ("catalog_find", {"query": "x; DROP TABLE artifacts"}),
            ("catalog_find", {"limit": True}),
            ("catalog_find", {"limit": 101}),
            ("catalog_show", {"artifact_id": "../../etc/passwd"}),
            ("catalog_neighbors", {"artifact_id": "QA-0004", "text": "embedding query"}),
            ("catalog_neighbors", {"artifact_id": "QA-0004", "limit": 26}),
        ]
        for operation, args in bad:
            with self.subTest(operation=operation, args=args), self.assertRaises(ValueError):
                fallback._validate_args(operation, args)

    def test_sensitive_query_is_redacted_and_evidence_classified(self):
        args = {"query": "Bearer do-not-log", "source_system": "", "kind": "", "limit": 25}
        record = fallback._redacted_arguments("catalog_find", args)
        self.assertNotIn("do-not-log", json.dumps(record))
        self.assertEqual(record["query"]["sha256"],
                         hashlib.sha256(args["query"].encode()).hexdigest())

    def test_evidence_file_confined_to_disposable_root(self):
        fallback.EVIDENCE_ROOT.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=str(fallback.EVIDENCE_ROOT)) as tmp:
            path = Path(tmp) / "evidence.jsonl"
            fallback._append_evidence(path, {"evidence_classification": "DIRECT-HOST / IMPLEMENTATION-LEVEL"})
            self.assertIn("DIRECT-HOST", path.read_text())
        with self.assertRaises(ValueError):
            fallback._append_evidence(Path("/tmp/outside-evidence.jsonl"), {})

    def test_live_handler_loader_fails_closed_on_unexpected_hash(self):
        old = fallback.REVIEWED_SOURCE_SHA256
        try:
            fallback.REVIEWED_SOURCE_SHA256 = "0" * 64
            with self.assertRaises(RuntimeError):
                fallback._load_reviewed_handlers()
        finally:
            fallback.REVIEWED_SOURCE_SHA256 = old


    def test_actual_reviewed_catalog_functions_on_disposable_sqlite_and_pg_stub(self):
        fallback.EVIDENCE_ROOT.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=str(fallback.EVIDENCE_ROOT)) as tmp:
            root = Path(tmp)
            db = root / "catalog-test.db"
            conn = sqlite3.connect(db)
            conn.executescript("""
                CREATE TABLE artifacts (
                    artifact_pk INTEGER PRIMARY KEY, public_id TEXT, source_system TEXT,
                    source_instance TEXT, source_key TEXT, kind TEXT, title TEXT
                );
                CREATE TABLE artifact_versions (
                    artifact_fk INTEGER, revision INTEGER, sha256 TEXT, size_bytes INTEGER,
                    hash_basis TEXT, manifest_absent INTEGER, location TEXT, captured_at TEXT
                );
                CREATE TABLE coverage (artifact_fk INTEGER, subject_type TEXT, subject_key TEXT);
            """)
            conn.execute("INSERT INTO artifacts VALUES (1,'QA-0004','test','fixture','x','report','Fixture QA record')")
            conn.execute("INSERT INTO artifact_versions VALUES (1,1,'abc',10,'file',0,'fixture.md','2026-12-08')")
            conn.execute("INSERT INTO coverage VALUES (1,'claim','T-1')")
            conn.commit()
            conn.close()
            before = hashlib.sha256(db.read_bytes()).hexdigest()

            class Cursor:
                def __init__(self): self.mode = ""
                def __enter__(self): return self
                def __exit__(self, *_): pass
                def execute(self, query, _params=()):
                    self.mode = "neighbors" if "<=>" in query else "count"
                def fetchone(self): return (2,)
                def fetchall(self): return [("QA-0004", 0.125)]
            class Pg:
                def cursor(self): return Cursor()
                def close(self): pass

            original_loader = fallback._load_reviewed_handlers
            def disposable_loader():
                handlers, source_hash = original_loader()
                namespace = handlers["catalog_find"].__globals__
                namespace["CATALOG_DB"] = db
                namespace["_catalog_pg"] = lambda: Pg()
                return handlers, source_hash

            evidence = root / "fallback.jsonl"
            with mock.patch.object(fallback, "_load_reviewed_handlers", disposable_loader),                  mock.patch.object(fallback.os, "geteuid", return_value=1001):
                found = fallback.run_catalog_fallback(
                    "catalog_find", {"query": "QA-0004", "limit": 10},
                    evidence_log=evidence)
                shown = fallback.run_catalog_fallback(
                    "catalog_show", {"artifact_id": "QA-0004"},
                    evidence_log=evidence)
                neighbors = fallback.run_catalog_fallback(
                    "catalog_neighbors", {"artifact_id": "QA-0004", "limit": 2},
                    evidence_log=evidence)
            self.assertEqual(found["result"]["count"], 1)
            self.assertEqual(shown["result"]["id"], "QA-0004")
            self.assertEqual(neighbors["result"]["neighbors"][0]["id"], "QA-0004")
            self.assertTrue(all(x["evidence_classification"] ==
                                "DIRECT-HOST / IMPLEMENTATION-LEVEL"
                                for x in (found, shown, neighbors)))
            lines = [json.loads(x) for x in evidence.read_text().splitlines()]
            self.assertEqual(len(lines), 3)
            self.assertEqual(lines[0]["result_status"], "ok")
            self.assertNotIn("QA-0004", json.dumps(lines[0]["arguments"]["query"]))
            self.assertNotIn("connector", lines[0]["evidence_classification"].lower())
            self.assertEqual(hashlib.sha256(db.read_bytes()).hexdigest(), before)


if __name__ == "__main__":
    unittest.main(verbosity=2)
