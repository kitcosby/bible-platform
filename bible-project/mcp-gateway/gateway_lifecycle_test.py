"""ASGI lifecycle contract tests using in-memory fake applications."""
import asyncio
import json
import signal
import unittest

from gateway_lifecycle import AccessLifecycleMiddleware, GatewayLifecycle, make_uvicorn_server


async def invoke(app):
    sent = []
    async def receive():
        return {"type": "http.request", "body": b"", "more_body": False}
    async def send(message):
        sent.append(message)
    await app({"type": "http", "method": "POST", "path": "/mcp",
               "headers": []}, receive, send)
    return sent


class LifecycleTests(unittest.TestCase):
    def test_draining_rejects_new_request_with_retry_after(self):
        lifecycle = GatewayLifecycle()
        lifecycle.begin_drain()
        async def app(*_): raise AssertionError("draining request reached gateway")
        sent = asyncio.run(invoke(AccessLifecycleMiddleware(app, lifecycle, .1)))
        self.assertEqual(sent[0]["status"], 503)
        self.assertIn((b"retry-after", b"2"), sent[0]["headers"])
        self.assertIn(b"retryable", sent[1]["body"])

    def test_deadline_returns_ambiguous_outcome_without_replay(self):
        calls = []
        async def app(scope, receive, send):
            calls.append("started")
            await asyncio.sleep(1)
        lifecycle = GatewayLifecycle()
        events = []
        sent = asyncio.run(invoke(AccessLifecycleMiddleware(
            app, lifecycle, .01, on_ambiguous=lambda: events.append("AMBIGUOUS_OUTCOME"))))
        self.assertEqual(sent[0]["status"], 504)
        headers = dict(sent[0]["headers"])
        self.assertEqual(headers[b"x-mcp-operation-outcome"], b"AMBIGUOUS_OUTCOME")
        self.assertEqual(json.loads(sent[1]["body"])["outcome"], "AMBIGUOUS_OUTCOME")
        self.assertEqual(calls, ["started"])
        self.assertEqual(events, ["AMBIGUOUS_OUTCOME"])
        self.assertEqual(lifecycle.active_requests, 0)

    def test_uvicorn_signal_marks_draining_and_uses_ten_second_grace(self):
        lifecycle = GatewayLifecycle()
        async def app(scope, receive, send):
            return None
        server = make_uvicorn_server(app, lifecycle, host="127.0.0.1", port=18766,
                                     request_timeout_seconds=120,
                                     graceful_shutdown_seconds=10)
        self.assertEqual(server.config.timeout_graceful_shutdown, 10)
        server.handle_exit(signal.SIGTERM, None)
        self.assertTrue(lifecycle.draining)

    def test_successful_request_decrements_inflight_counter(self):
        async def app(scope, receive, send):
            await send({"type": "http.response.start", "status": 200, "headers": []})
            await send({"type": "http.response.body", "body": b"ok"})
        lifecycle = GatewayLifecycle()
        sent = asyncio.run(invoke(AccessLifecycleMiddleware(app, lifecycle, .1)))
        self.assertEqual(sent[0]["status"], 200)
        self.assertEqual(lifecycle.active_requests, 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
