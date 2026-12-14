"""Canonical Lampy tool manifests, immutable release metadata, and release preflight."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

MANIFEST_SCHEMA_VERSION = 1
RELEASE_METADATA_SCHEMA_VERSION = 1
SHA_RE = re.compile(r"^[0-9a-f]{40,64}$")


def _tool_record(tool: Any) -> dict:
    if isinstance(tool, Mapping):
        name = tool.get("name")
        description = tool.get("description") or ""
        schema = tool.get("inputSchema", tool.get("input_schema"))
    else:
        name = getattr(tool, "name", None)
        description = getattr(tool, "description", None) or ""
        schema = getattr(tool, "inputSchema", None)
    if not isinstance(name, str) or not name:
        raise ValueError("tool name must be a nonempty string")
    if not isinstance(description, str):
        raise ValueError(f"description for {name} must be a string")
    if not isinstance(schema, dict):
        raise ValueError(f"input schema for {name} must be an object")
    return {"name": name, "description": description, "inputSchema": schema}


def canonical_manifest_document(tools: list[Any],
                               release_identity: Mapping[str, Any] | None = None) -> dict:
    records = [_tool_record(t) for t in tools]
    names = [x["name"] for x in records]
    if len(names) != len(set(names)):
        raise ValueError("tool names must be unique")
    identity = dict(release_identity or {})
    return {
        "manifest_schema_version": MANIFEST_SCHEMA_VERSION,
        "release_identity": identity,
        "tools": sorted(records, key=lambda x: x["name"]),
    }


def canonical_json(document: Mapping[str, Any]) -> str:
    return json.dumps(document, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False)


def manifest_digest(document: Mapping[str, Any]) -> str:
    return hashlib.sha256(canonical_json(document).encode("utf-8")).hexdigest()



def compare_visible_manifest(visible_tools: list[Any], server_manifest_sha256: str,
                             release_identity: Mapping[str, Any] | None = None) -> dict:
    """Compare a connector/client inventory with the server's manifest digest."""
    document = canonical_manifest_document(visible_tools, release_identity)
    digest = manifest_digest(document)
    return {
        "status": "MATCH" if digest == server_manifest_sha256 else "CONNECTOR_MANIFEST_STALE",
        "visible_tool_count": len(document["tools"]),
        "visible_manifest_sha256": digest,
        "server_manifest_sha256": server_manifest_sha256,
    }

def create_release_metadata(*, tools: list[Any], semantic_version: str,
                            git_sha: str, build_timestamp_utc: str,
                            mcp_protocol_version: str,
                            configuration_schema_version: int,
                            migration_notes: list[str] | None = None) -> dict:
    if not semantic_version or not re.fullmatch(r"\d+\.\d+\.\d+(?:[-+][0-9A-Za-z.-]+)?",
                                                 semantic_version):
        raise ValueError("semantic_version must be a valid semver string")
    if not SHA_RE.fullmatch(git_sha):
        raise ValueError("git_sha must be a 40-64 character lowercase hex SHA")
    if not mcp_protocol_version:
        raise ValueError("MCP protocol version is required")
    if not isinstance(configuration_schema_version, int) or configuration_schema_version < 1:
        raise ValueError("configuration schema version must be a positive integer")
    timestamp = datetime.fromisoformat(build_timestamp_utc.replace("Z", "+00:00"))
    if timestamp.tzinfo is None:
        raise ValueError("build timestamp must include a timezone")
    timestamp = timestamp.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")
    release_id = f"{semantic_version}+{git_sha[:12]}"
    identity = {
        "release_id": release_id,
        "semantic_version": semantic_version,
        "git_sha": git_sha,
        "build_timestamp_utc": timestamp,
        "mcp_protocol_version": mcp_protocol_version,
        "configuration_schema_version": configuration_schema_version,
    }
    manifest = canonical_manifest_document(tools, identity)
    digest = manifest_digest(manifest)
    notes = list(migration_notes or [])
    if any(not isinstance(note, str) or not note.strip() for note in notes):
        raise ValueError("migration notes must be nonempty strings")
    return {
        "release_metadata_schema_version": RELEASE_METADATA_SCHEMA_VERSION,
        **identity,
        "expected_tool_count": len(manifest["tools"]),
        "canonical_manifest_sha256": digest,
        "migration_notes": notes,
        "canonical_manifest": manifest,
    }


def write_immutable(path: Path, metadata: Mapping[str, Any]) -> None:
    """Create a release record atomically and refuse overwrite."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (canonical_json(metadata) + "\n").encode("utf-8")
    fd, temp_name = tempfile.mkstemp(prefix=path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(payload)
            f.flush()
            os.fsync(f.fileno())
        # Link creation is atomic and fails if the immutable destination exists.
        os.link(temp_name, path)
        os.unlink(temp_name)
        dir_fd = os.open(path.parent, os.O_RDONLY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
    finally:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass


def verify_release_metadata(metadata: Mapping[str, Any]) -> None:
    manifest = metadata.get("canonical_manifest")
    if not isinstance(manifest, dict):
        raise ValueError("release metadata has no canonical manifest")
    if metadata.get("canonical_manifest_sha256") != manifest_digest(manifest):
        raise ValueError("release metadata manifest digest does not verify")
    if metadata.get("expected_tool_count") != len(manifest.get("tools", [])):
        raise ValueError("release metadata tool count does not verify")
    identity = manifest.get("release_identity", {})
    expected = {
        "release_id": metadata.get("release_id"),
        "semantic_version": metadata.get("semantic_version"),
        "git_sha": metadata.get("git_sha"),
        "build_timestamp_utc": metadata.get("build_timestamp_utc"),
        "mcp_protocol_version": metadata.get("mcp_protocol_version"),
        "configuration_schema_version": metadata.get("configuration_schema_version"),
    }
    if identity != expected:
        raise ValueError("manifest release identity differs from release metadata")


def compare_releases(previous: Mapping[str, Any], proposed: Mapping[str, Any]) -> dict:
    verify_release_metadata(previous)
    verify_release_metadata(proposed)
    old = {x["name"]: x for x in previous["canonical_manifest"]["tools"]}
    new = {x["name"]: x for x in proposed["canonical_manifest"]["tools"]}
    added = sorted(new.keys() - old.keys())
    removed = sorted(old.keys() - new.keys())
    changed_descriptions = []
    changed_schemas = []
    for name in sorted(old.keys() & new.keys()):
        if old[name]["description"] != new[name]["description"]:
            changed_descriptions.append(name)
        if canonical_json(old[name]["inputSchema"]) != canonical_json(new[name]["inputSchema"]):
            changed_schemas.append(name)
    changed = bool(added or removed or changed_descriptions or changed_schemas)
    concerns = []
    if removed:
        concerns.append("Tool removal can break clients that still call the removed tool.")
    if changed_schemas:
        concerns.append("Input schema changes may invalidate cached client arguments.")
    if changed_descriptions:
        concerns.append("Description changes can alter model tool selection.")
    if added:
        concerns.append("Added tools may require connector manifest refresh before discovery.")
    return {
        "previous_release_id": previous["release_id"],
        "proposed_release_id": proposed["release_id"],
        "added_tools": added,
        "removed_tools": removed,
        "changed_descriptions": changed_descriptions,
        "changed_input_schemas": changed_schemas,
        "previous_tool_count": previous["expected_tool_count"],
        "proposed_tool_count": proposed["expected_tool_count"],
        "tool_count_changed": previous["expected_tool_count"] != proposed["expected_tool_count"],
        "previous_manifest_sha256": previous["canonical_manifest_sha256"],
        "proposed_manifest_sha256": proposed["canonical_manifest_sha256"],
        "manifest_hash_changed": previous["canonical_manifest_sha256"] != proposed["canonical_manifest_sha256"],
        "compatibility_concerns": concerns,
        "required_connector_action": (
            "Refresh/re-discover tools and compare server manifest identity before use."
            if changed else
            "No tool inventory/schema refresh indicated; verify server release identity."
        ),
    }


def _cli() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build")
    build.add_argument("--tools", type=Path, required=True, help="JSON array from tools/list")
    build.add_argument("--version", required=True)
    build.add_argument("--git-sha", required=True)
    build.add_argument("--protocol-version", required=True)
    build.add_argument("--config-schema-version", type=int, required=True)
    build.add_argument("--migration-note", action="append", default=[])
    build.add_argument("--output", type=Path, required=True)
    preflight = sub.add_parser("preflight")
    preflight.add_argument("--previous", type=Path, required=True)
    preflight.add_argument("--proposed", type=Path, required=True)
    preflight.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.command == "build":
        tools = json.loads(args.tools.read_text(encoding="utf-8"))
        if not isinstance(tools, list):
            raise SystemExit("tools input must be a JSON array")
        metadata = create_release_metadata(
            tools=tools, semantic_version=args.version, git_sha=args.git_sha,
            build_timestamp_utc=datetime.now(timezone.utc).isoformat(),
            mcp_protocol_version=args.protocol_version,
            configuration_schema_version=args.config_schema_version,
            migration_notes=args.migration_note)
        write_immutable(args.output, metadata)
        print(json.dumps({key: metadata[key] for key in (
            "release_id", "expected_tool_count", "canonical_manifest_sha256")},
            sort_keys=True))
        return 0
    previous = json.loads(args.previous.read_text(encoding="utf-8"))
    proposed = json.loads(args.proposed.read_text(encoding="utf-8"))
    report = compare_releases(previous, proposed)
    rendered = json.dumps(report, sort_keys=True, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(_cli())
