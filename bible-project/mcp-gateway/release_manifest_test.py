"""Release manifest and preflight tests; standard library only."""
import tempfile
import unittest
from pathlib import Path

from release_manifest import (
    canonical_manifest_document, manifest_digest, create_release_metadata,
    compare_releases, verify_release_metadata, write_immutable,
    compare_visible_manifest,
)

SHA = "a" * 40
TOOLS = [
    {"name": "zeta", "description": "second", "inputSchema": {"type": "object"}},
    {"name": "alpha", "description": "first", "inputSchema": {
        "type": "object", "properties": {"q": {"type": "string"}}}},
]

def release(tools=TOOLS, version="1.0.0", sha=SHA):
    return create_release_metadata(
        tools=tools, semantic_version=version, git_sha=sha,
        build_timestamp_utc="2026-12-08T12:00:00Z",
        mcp_protocol_version="2025-03-26", configuration_schema_version=1)

class ReleaseManifestTests(unittest.TestCase):
    def test_stable_sort_and_serialization(self):
        a = canonical_manifest_document(TOOLS, {"release_id": "1.0.0"})
        b = canonical_manifest_document(list(reversed(TOOLS)), {"release_id": "1.0.0"})
        self.assertEqual(manifest_digest(a), manifest_digest(b))

    def test_add_remove_description_schema_and_release_identity_change_digest(self):
        base = release()
        mutations = [
            release(TOOLS + [{"name": "new", "description": "x", "inputSchema": {"type": "object"}}]),
            release(TOOLS[:-1]),
            release([{**TOOLS[0], "description": "changed"}, TOOLS[1]]),
            release([{**TOOLS[0], "inputSchema": {"type": "object", "required": ["v"]}}, TOOLS[1]]),
            release(version="1.0.1", sha="b" * 40),
        ]
        for changed in mutations:
            self.assertNotEqual(base["canonical_manifest_sha256"],
                                changed["canonical_manifest_sha256"])

    def test_release_metadata_verifies(self):
        metadata = release()
        verify_release_metadata(metadata)
        damaged = dict(metadata)
        damaged["canonical_manifest_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            verify_release_metadata(damaged)

    def test_preflight_reports_all_change_types(self):
        previous = release()
        proposed_tools = [
            {**TOOLS[0], "description": "new description",
             "inputSchema": {"type": "object", "required": ["x"]}},
            {"name": "new", "description": "added", "inputSchema": {"type": "object"}},
        ]
        proposed = release(proposed_tools, "1.1.0", "b" * 40)
        report = compare_releases(previous, proposed)
        self.assertEqual(report["added_tools"], ["new"])
        self.assertEqual(report["removed_tools"], ["alpha"])
        self.assertEqual(report["changed_descriptions"], ["zeta"])
        self.assertEqual(report["changed_input_schemas"], ["zeta"])
        self.assertTrue(report["manifest_hash_changed"])
        self.assertTrue(report["compatibility_concerns"])

    def test_simulated_stale_connector_inventory_detects_14_to_15_and_schema_drift(self):
        identity = {"release_id": "1.0.0+" + SHA[:12]}
        visible14 = [
            {"name": f"tool_{i:02d}", "description": f"tool {i}",
             "inputSchema": {"type": "object", "properties": {}}}
            for i in range(14)
        ]
        server15 = visible14 + [{"name": "harmless_test_tool", "description": "test",
                                 "inputSchema": {"type": "object", "properties": {}}}]
        server_hash = manifest_digest(canonical_manifest_document(server15, identity))
        stale = compare_visible_manifest(visible14, server_hash, identity)
        self.assertEqual(stale["status"], "CONNECTOR_MANIFEST_STALE")
        self.assertEqual(stale["visible_tool_count"], 14)
        refreshed = compare_visible_manifest(server15, server_hash, identity)
        self.assertEqual(refreshed["status"], "MATCH")
        schema_changed = [dict(x) for x in server15]
        schema_changed[0] = {**schema_changed[0], "inputSchema": {
            "type": "object", "required": ["new_field"], "properties": {}}}
        self.assertNotEqual(manifest_digest(canonical_manifest_document(schema_changed, identity)),
                            server_hash)

    def test_immutable_write_refuses_overwrite(self):
        metadata = release()
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "release.json"
            write_immutable(path, metadata)
            self.assertEqual(path.read_text().strip(), __import__("release_manifest").canonical_json(metadata))
            with self.assertRaises(FileExistsError):
                write_immutable(path, metadata)

    def test_duplicate_names_and_invalid_schemas_rejected(self):
        duplicate = TOOLS + [TOOLS[0]]
        with self.assertRaises(ValueError):
            canonical_manifest_document(duplicate)
        with self.assertRaises(ValueError):
            canonical_manifest_document([{"name": "bad", "inputSchema": []}])

if __name__ == "__main__":
    unittest.main(verbosity=2)
