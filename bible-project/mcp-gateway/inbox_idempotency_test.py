#!/usr/bin/env python3
"""Function-level battery for CR-005: inbox_send idempotency.

Drives the keyed inbox_send path and the inbox_send_status readback
directly against scratch queue directories:

- keyed send publishes exactly one message and stores its result;
- same key + same payload replays the stored result (same id, same
  path, idempotent_replay true) and publishes nothing new;
- same key + different payload (body, type, slug or task) is a
  deterministic conflict and publishes nothing;
- concurrent same-key calls (threads) produce exactly one message
  and identical results; concurrent different-key calls all land;
- a marker left 'reserved' (simulated crash after reservation, before
  publish) is reconciled by the next same-key call: the reserved
  content is published once under the reserved id;
- a marker left 'reserved' with the message already published
  (simulated crash after publish, before finalize) is finalized by
  the next same-key call without a second publish;
- a 'reserved' marker whose outbox file carries different bytes is a
  reconciliation conflict, never silently accepted;
- inbox_send_status reports found/state/file presence/content match
  and verifies a completed send end to end;
- invalid keys are refused; unkeyed sends keep the legacy behavior
  (two identical unkeyed sends publish two messages);
- a keyed send against an unwritable queue dir fails closed and
  publishes nothing.

The gateway module is imported once with MCPGW_QUEUE_DIR pointed at a
bootstrap scratch; scenarios rebind the module's queue globals to
their own scratch trees (the same pattern as inbox_tools_test.py).
Write-scope enforcement is bypassed by patching _require_data_write
(the real scope path is exercised over HTTP by the E2E round trip).

Prints one line per check and a SUMMARY; exit 1 on any failure.
"""
import json
import os
import sqlite3
import sys
import tempfile
import threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = []


def record(name, ok, detail=""):
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + (f"  [{detail}]" if detail else ""))


def expect_value_error(name, fn, needle):
    try:
        fn()
    except ValueError as e:
        record(name, needle in str(e), str(e)[:160])
        return
    except Exception as e:  # noqa: BLE001
        record(name, False, f"wrong exception {type(e).__name__}: {e}")
        return
    record(name, False, "no error raised")


# ---------------------------------------------------------------- setup
BOOT = Path(tempfile.mkdtemp(prefix="cr005-boot-"))
os.environ["MCPGW_QUEUE_DIR"] = str(BOOT / "gpt-queue")
sys.path.insert(0, str(HERE))
import gateway  # noqa: E402

gateway.AUDIT_LOG = BOOT / "audit.jsonl"
gateway._require_data_write = lambda: None
gateway._current_token_id = lambda: "test-token-1"


def bind_queue(tag):
    qdir = Path(tempfile.mkdtemp(prefix=f"cr005-{tag}-")) / "gpt-queue"
    (qdir / "inbox" / "acks").mkdir(parents=True, exist_ok=True)
    (qdir / "outbox").mkdir(parents=True, exist_ok=True)
    gateway.QUEUE_DIR = qdir
    gateway.INBOX_DIR = qdir / "inbox"
    gateway.ACKS_DIR = qdir / "inbox" / "acks"
    gateway.OUTBOX_DIR = qdir / "outbox"
    return qdir


def outbox_messages(qdir):
    return sorted(p.name for p in (qdir / "outbox").glob("*.md"))


def marker(qdir, key):
    db = qdir / gateway.IDEMPOTENCY_STORE_NAME
    if not db.is_file():
        return None
    conn = sqlite3.connect(str(db))
    try:
        return conn.execute(
            "SELECT key, payload_hash, message_id, state, result_json"
            " FROM inbox_send_keys WHERE key = ?", (key,)).fetchone()
    finally:
        conn.close()


# ------------------------------------------------------- registration
names = sorted(t.name for t in gateway.mcp._tool_manager.list_tools())
record("registration: inbox_send_status is registered",
       "inbox_send_status" in names, f"{len(names)} tools")
import inspect  # noqa: E402
params = list(inspect.signature(gateway.inbox_send).parameters)
record("registration: inbox_send signature gains key, keeps order",
       params == ["type", "slug", "body", "task", "key"], str(params))

# ------------------------------------------------- basic keyed send
q = bind_queue("basic")
r1 = gateway.inbox_send("note", "cr005-probe", "First body.", "none",
                        key="cr005-basic-0001")
msgs = outbox_messages(q)
record("keyed send: returns id/path/key, replay flag false",
       r1["id"] and r1["path"].endswith(r1["id"] + ".md")
       and r1["key"] == "cr005-basic-0001"
       and r1["idempotent_replay"] is False, json.dumps(r1)[:120])
record("keyed send: exactly one message published",
       msgs == [r1["id"] + ".md"], str(msgs))
body_on_disk = (q / "outbox" / (r1["id"] + ".md")).read_text()
record("keyed send: published content carries the body + headers",
       "First body." in body_on_disk
       and f"id: {r1['id']}" in body_on_disk
       and "from: gpt" in body_on_disk)
m = marker(q, "cr005-basic-0001")
record("keyed send: marker finalized 'sent' with stored result",
       m is not None and m[3] == "sent" and m[2] == r1["id"]
       and json.loads(m[4])["id"] == r1["id"])

# ------------------------------------------------------------- replay
r2 = gateway.inbox_send("note", "cr005-probe", "First body.", "none",
                        key="cr005-basic-0001")
record("replay: same key+payload returns original id/path",
       r2["id"] == r1["id"] and r2["path"] == r1["path"]
       and r2["idempotent_replay"] is True)
record("replay: nothing new published",
       outbox_messages(q) == [r1["id"] + ".md"])

# ----------------------------------------------------------- conflict
expect_value_error(
    "conflict: same key, different body refused",
    lambda: gateway.inbox_send("note", "cr005-probe", "Other body.",
                               "none", key="cr005-basic-0001"),
    "idempotency key conflict")
expect_value_error(
    "conflict: same key, different type refused",
    lambda: gateway.inbox_send("urgent", "cr005-probe", "First body.",
                               "none", key="cr005-basic-0001"),
    "idempotency key conflict")
expect_value_error(
    "conflict: same key, different task refused",
    lambda: gateway.inbox_send("note", "cr005-probe", "First body.",
                               "task-9", key="cr005-basic-0001"),
    "idempotency key conflict")
record("conflict: still exactly one message published",
       outbox_messages(q) == [r1["id"] + ".md"])

# --------------------------------------------------------- readback
st = gateway.inbox_send_status("cr005-basic-0001")
record("readback: completed send verifies end to end",
       st["found"] is True and st["state"] == "sent"
       and st["id"] == r1["id"] and st["file_present"] is True
       and st["content_matches"] is True and st["verified"] is True,
       json.dumps(st)[:160])
st_missing = gateway.inbox_send_status("cr005-never-used")
record("readback: unknown key reports found=false",
       st_missing == {"found": False, "key": "cr005-never-used"})
expect_value_error(
    "readback: malformed key refused",
    lambda: gateway.inbox_send_status("bad key!"),
    "invalid idempotency key")

# -------------------------------------------------------- key hygiene
for bad in ("short", "has space in it", "-leading-dash", "x" * 129, ""):
    if bad == "":
        continue  # empty key is the legacy unkeyed path, tested below
    expect_value_error(
        f"key hygiene: {bad[:20]!r} refused",
        lambda b=bad: gateway.inbox_send("note", "x", "body", "none",
                                         key=b),
        "invalid idempotency key")
record("key hygiene: refused keys published nothing",
       outbox_messages(q) == [r1["id"] + ".md"])

# ---------------------------------------------------- legacy behavior
q2 = bind_queue("legacy")
a = gateway.inbox_send("note", "legacy-probe", "Same body.", "none")
b = gateway.inbox_send("note", "legacy-probe", "Same body.", "none")
record("legacy: unkeyed sends are not deduplicated",
       a["id"] != b["id"] and len(outbox_messages(q2)) == 2
       and "key" not in a)
record("legacy: no marker store created by unkeyed sends",
       not (q2 / gateway.IDEMPOTENCY_STORE_NAME).exists())

# --------------------------------------------------------- concurrency
q3 = bind_queue("race")
results, errors = [], []


def race_same_key():
    try:
        results.append(gateway.inbox_send(
            "note", "race-probe", "Race body.", "none",
            key="cr005-race-0001"))
    except Exception as e:  # noqa: BLE001
        errors.append(e)


threads = [threading.Thread(target=race_same_key) for _ in range(8)]
for t in threads:
    t.start()
for t in threads:
    t.join()
record("concurrency: 8 same-key callers, no errors", not errors,
       str(errors[:1])[:120])
record("concurrency: 8 same-key callers, exactly one message",
       len(outbox_messages(q3)) == 1, str(outbox_messages(q3)))
record("concurrency: all callers received the same id",
       len({r["id"] for r in results}) == 1 and len(results) == 8)
record("concurrency: exactly one caller was the original send",
       sum(1 for r in results if not r["idempotent_replay"]) == 1,
       str([r["idempotent_replay"] for r in results]))

q4 = bind_queue("racekeys")
results2, errors2 = [], []


def race_diff_key(i):
    try:
        results2.append(gateway.inbox_send(
            "note", f"race-{i}", f"Body {i}.", "none",
            key=f"cr005-race-key-{i:02d}"))
    except Exception as e:  # noqa: BLE001
        errors2.append(e)


threads = [threading.Thread(target=race_diff_key, args=(i,))
           for i in range(6)]
for t in threads:
    t.start()
for t in threads:
    t.join()
record("concurrency: 6 different-key callers all land, no errors",
       not errors2 and len(outbox_messages(q4)) == 6
       and len({r["id"] for r in results2}) == 6)

# ------------------------------------------- crash window 1: reserved,
# never published -> next call publishes the reserved content once
q5 = bind_queue("crash1")
row, mine = gateway._idem_reserve(
    "cr005-crash-0001",
    gateway._idem_payload_hash("note", "crash-probe", "none",
                               "Crash body."),
    "note", "crash-probe", "none", "Crash body.")
record("crash1 setup: reservation committed, nothing published",
       mine is True and row[7] == "reserved"
       and outbox_messages(q5) == [])
st = gateway.inbox_send_status("cr005-crash-0001")
record("crash1: readback shows reserved + file absent, unverified",
       st["found"] is True and st["state"] == "reserved"
       and st["file_present"] is False and st["verified"] is False)
r = gateway.inbox_send("note", "crash-probe", "Crash body.", "none",
                       key="cr005-crash-0001")
record("crash1: next call publishes reserved id exactly once",
       r["id"] == row[2] and r["idempotent_replay"] is True
       and outbox_messages(q5) == [row[2] + ".md"])
record("crash1: published bytes are the reserved content",
       (q5 / "outbox" / (row[2] + ".md")).read_text() == row[6])
m = marker(q5, "cr005-crash-0001")
record("crash1: marker finalized after reconciliation",
       m is not None and m[3] == "sent")

# ------------------------------------------- crash window 2: reserved,
# published, never finalized -> next call finalizes, no second publish
q6 = bind_queue("crash2")
row, mine = gateway._idem_reserve(
    "cr005-crash-0002",
    gateway._idem_payload_hash("note", "crash2-probe", "none",
                               "Crash2 body."),
    "note", "crash2-probe", "none", "Crash2 body.")
gateway._publish_outbox_message(row[2], row[6])
before = outbox_messages(q6)
r = gateway.inbox_send("note", "crash2-probe", "Crash2 body.", "none",
                       key="cr005-crash-0002")
record("crash2: next call finalizes without a second publish",
       r["id"] == row[2] and outbox_messages(q6) == before
       and len(before) == 1)
st = gateway.inbox_send_status("cr005-crash-0002")
record("crash2: readback verifies after reconciliation",
       st["verified"] is True and st["state"] == "sent")

# ------------------------------------------- crash window 3: reserved,
# but the outbox file carries different bytes -> hard conflict
q7 = bind_queue("crash3")
row, mine = gateway._idem_reserve(
    "cr005-crash-0003",
    gateway._idem_payload_hash("note", "crash3-probe", "none",
                               "Crash3 body."),
    "note", "crash3-probe", "none", "Crash3 body.")
(q7 / "outbox" / (row[2] + ".md")).write_text("tampered content\n")
expect_value_error(
    "crash3: mismatched file bytes are a reconciliation conflict",
    lambda: gateway.inbox_send("note", "crash3-probe", "Crash3 body.",
                               "none", key="cr005-crash-0003"),
    "reconciliation conflict")
st = gateway.inbox_send_status("cr005-crash-0003")
record("crash3: readback flags content mismatch, unverified",
       st["file_present"] is True and st["content_matches"] is False
       and st["verified"] is False)

# --------------------------------------------------------- fail closed
# Point QUEUE_DIR at a regular file: the marker store path under it
# can never be opened, whatever the uid (works as root, unlike mode
# bits). OUTBOX_DIR stays a real, writable scratch outbox, so only
# the store is unavailable.
q8 = bind_queue("closed")
fake_root = Path(tempfile.mkdtemp(prefix="cr005-fakeroot-")) / "afile"
fake_root.write_text("not a directory")
gateway.QUEUE_DIR = fake_root
expect_value_error(
    "fail-closed: keyed send with unavailable store refuses",
    lambda: gateway.inbox_send("note", "x", "body", "none",
                               key="cr005-closed-01"),
    "refusing to send")
record("fail-closed: nothing published", outbox_messages(q8) == [])

# ------------------------------------------------------------- summary
failed = [n for n, ok in RESULTS if not ok]
print(f"SUMMARY: {len(RESULTS) - len(failed)}/{len(RESULTS)} passed")
if failed:
    print("FAILED: " + "; ".join(failed))
    sys.exit(1)
