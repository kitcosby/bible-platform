# Stateless MCP restart and recovery contract

The inspected gateway uses FastMCP Streamable HTTP with `stateless_http=True`. MCP SDK 1.30.0 creates a new transport for every HTTP request and returns no `Mcp-Session-Id`. The desired old-session-ID invalidation behavior is therefore not applicable to this deployment. Tests verify that initialize returns no session ID and each fresh client reinitializes and lists tools. If the gateway is changed to stateful HTTP, this contract must be revisited before release.

## Server lifecycle behavior

- The Uvicorn signal handler marks the gateway as draining immediately.
- Authenticated requests received while draining return HTTP 503 with `Retry-After: 2`.
- Uvicorn stops accepting new connections and allows up to 10 seconds for active connections to finish.
- Each HTTP request has a configurable deadline (default 120 seconds, maximum 300). On a response timeout, the server returns a 504 with `AMBIGUOUS_OUTCOME`. If response headers have already started, it closes the response stream because a second status cannot safely be sent.
- A timed-out operation is never replayed by this server. A client must reconcile an uncertain write or prove idempotency before retrying it.

These behaviors cover requests that reach the ASGI middleware. Uvicorn may terminate an in-flight request after its 10-second shutdown grace period; the client then sees a transport interruption and must treat a write as ambiguous.

## Client recovery

`mcp_session_recovery.py` opens a fresh client, runs initialize and tools/list with bounded timeouts, and optionally verifies the expected manifest digest. It performs no tool calls and never retries an operation. After a transport reset, timeout, 503, or ambiguous result, callers should discard the old client, call this helper, compare release/manifest identity, and separately decide whether an operation can safely be retried.

The ChatGPT connector itself is outside this repository. This code does not claim it automatically refreshes its cache or retries safely. Server manifest identity is the signal a client can compare with its visible tool inventory.
