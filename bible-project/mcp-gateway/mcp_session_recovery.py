"""Safe fresh-client recovery for stateless MCP transports.

This helper only initializes and lists tools. It never replays a tool call.
"""
from __future__ import annotations

import asyncio
from typing import Mapping

from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

from release_manifest import (canonical_manifest_document, manifest_digest,
                               compare_visible_manifest)


async def reinitialize_and_verify(url: str, *,
                                  headers: Mapping[str, str] | None = None,
                                  expected_manifest_sha256: str | None = None,
                                  release_identity: Mapping | None = None,
                                  request_timeout_seconds: float = 5.0) -> dict:
    if not 0 < request_timeout_seconds <= 5:
        raise ValueError("each MCP request timeout must be at most five seconds")
    async def operation():
        async with streamablehttp_client(url, headers=dict(headers or {}),
                                         timeout=request_timeout_seconds) as (read, write, _):
            async with ClientSession(read, write) as session:
                initialized = await asyncio.wait_for(
                    session.initialize(), timeout=request_timeout_seconds)
                listed = await asyncio.wait_for(
                    session.list_tools(), timeout=request_timeout_seconds)
                tools = getattr(listed, "tools", None)
                if not isinstance(tools, list):
                    raise ValueError("tools/list response is malformed")
                manifest = canonical_manifest_document(tools, release_identity)
                digest = manifest_digest(manifest)
                if expected_manifest_sha256 and digest != expected_manifest_sha256:
                    raise ValueError("server manifest differs from expected release identity")
                server_info = getattr(initialized, "serverInfo", None)
                return {
                    "server_name": getattr(server_info, "name", None),
                    "server_version": getattr(server_info, "version", None),
                    "protocol_version": getattr(initialized, "protocolVersion", None),
                    "tool_count": len(tools),
                    "manifest_sha256": digest,
                    "manifest_matches_expected": (
                        None if expected_manifest_sha256 is None else
                        digest == expected_manifest_sha256),
                }
    return await asyncio.wait_for(operation(),
                                  timeout=min(8.0, request_timeout_seconds * 2 + 1))\n