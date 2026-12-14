"""ASGI drain and request-deadline contract for the Lampy gateway."""
from __future__ import annotations

import asyncio
import json
import signal
from typing import Any, Callable


class GatewayLifecycle:
    def __init__(self):
        self.draining = False
        self.active_requests = 0

    def begin_drain(self) -> None:
        self.draining = True


class AccessLifecycleMiddleware:
    """Reject new requests during shutdown and bound each in-flight HTTP request."""

    def __init__(self, app, lifecycle: GatewayLifecycle,
                 request_timeout_seconds: float = 120.0,
                 on_ambiguous: Callable[[], None] | None = None):
        if not 0 < request_timeout_seconds <= 300:
            raise ValueError("request timeout must be between 0 and 300 seconds")
        self.app = app
        self.lifecycle = lifecycle
        self.request_timeout_seconds = request_timeout_seconds
        self.on_ambiguous = on_ambiguous or (lambda: None)

    def _record_ambiguous(self) -> None:
        try:
            self.on_ambiguous()
        except Exception:
            # Logging failure cannot prevent the request deadline from being enforced.
            pass

    async def __call__(self, scope, receive, send):
        if scope.get("type") != "http":
            await self.app(scope, receive, send)
            return
        if self.lifecycle.draining:
            body = b'{"error":"gateway is draining","retryable":true}'
            await send({"type": "http.response.start", "status": 503, "headers": [
                (b"content-type", b"application/json"),
                (b"content-length", str(len(body)).encode()),
                (b"retry-after", b"2"),
            ]})
            await send({"type": "http.response.body", "body": body})
            return

        self.lifecycle.active_requests += 1
        started = False

        async def tracked_send(message):
            nonlocal started
            if message["type"] == "http.response.start":
                started = True
            await send(message)

        try:
            await asyncio.wait_for(
                self.app(scope, receive, tracked_send),
                timeout=self.request_timeout_seconds)
        except asyncio.TimeoutError:
            self._record_ambiguous()
            # A timed-out call may have performed a side effect before cancellation.
            # Report ambiguity conservatively; clients must reconcile, never replay
            # automatically based only on this transport timeout.
            if not started:
                body = json.dumps({
                    "error": "request deadline exceeded",
                    "outcome": "AMBIGUOUS_OUTCOME",
                    "retry": "reconcile before retry",
                }, separators=(",", ":")).encode()
                await send({"type": "http.response.start", "status": 504, "headers": [
                    (b"content-type", b"application/json"),
                    (b"content-length", str(len(body)).encode()),
                    (b"x-mcp-operation-outcome", b"AMBIGUOUS_OUTCOME"),
                ]})
                await send({"type": "http.response.body", "body": body})
            else:
                # Headers/body may already have reached the client. End the stream;
                # the explicit result is still unknown and must not be replayed.
                await send({"type": "http.response.body", "body": b"", "more_body": False})
        except asyncio.CancelledError:
            self._record_ambiguous()
            raise
        finally:
            self.lifecycle.active_requests -= 1


def make_uvicorn_server(app, lifecycle: GatewayLifecycle, *,
                        host: str, port: int,
                        request_timeout_seconds: float = 120.0,
                        graceful_shutdown_seconds: int = 10,
                        log_level: str = "warning"):
    """Create a Uvicorn server that marks the app draining as soon as a signal arrives."""
    if not (1 <= request_timeout_seconds <= 300):
        raise ValueError("request deadline must be between 1 and 300 seconds")
    if graceful_shutdown_seconds != 10:
        raise ValueError("gateway graceful shutdown is fixed at 10 seconds")
    import uvicorn

    class LifecycleServer(uvicorn.Server):
        def handle_exit(self, sig: int, frame: Any) -> None:
            lifecycle.begin_drain()
            super().handle_exit(sig, frame)

    config = uvicorn.Config(
        app, host=host, port=port, log_level=log_level,
        timeout_graceful_shutdown=graceful_shutdown_seconds)
    return LifecycleServer(config)
