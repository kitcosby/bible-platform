#!/usr/bin/env python3
"""Battery for the James mail tools (mail_list / mail_get / mail_send).

Function-level, in the style of inbox_tools_test.py: the candidate
gateway module is imported once; token context, the token store, and
the mail secret files are rebound to scratch fixtures; IMAP and SMTP
are faked in-process so identity resolution, the kit/claude
hard-refusal, recipient-domain refusal, header parsing, newest-first
ordering, and the body cap are all exercised without a server. The
real James round-trip is covered separately over HTTP against a
disposable candidate instance (see the build report).

Prints one line per check and a SUMMARY; exit 1 on any failure.
"""
import email as email_lib
import json
import smtplib
import sys
import tempfile
from email.message import EmailMessage
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

RESULTS = []


def record(name, ok, detail=""):
    RESULTS.append((name, ok))
    print(("PASS " if ok else "FAIL ") + name
          + (f"  [{detail}]" if detail else ""))


def expect_value_error(name, fn, needle):
    try:
        fn()
    except ValueError as e:
        record(name, needle in str(e), str(e)[:140])
        return
    except Exception as e:  # noqa: BLE001
        record(name, False, f"wrong exception {type(e).__name__}: {e}")
        return
    record(name, False, "no error raised")


import gateway as gw  # noqa: E402

SCRATCH = Path(tempfile.mkdtemp(prefix="mail-tools-test-"))

PASSWORDS = {"gpt": "pw-gpt", "gemini": "pw-gemini", "gwen": "pw-gwen",
             "kit": "pw-kit", "Muse": "pw-Muse", "grok": "pw-grok",
             "keystore": "not-an-account", "created": "2026-12-09"}
(SCRATCH / "mail_passwords.json").write_text(json.dumps(PASSWORDS))
gw.MAIL_PASSWORDS_FILE = SCRATCH / "mail_passwords.json"

CLIENTS = {"clients": {
    "mcpgwc_testgpt": {"client_name": "ChatGPT", "mail_identity": "gpt"},
    "mcpgwc_testgem": {"client_name": "Google", "mail_identity": "gemini"},
    "mcpgwc_testkit": {"client_name": "Evil", "mail_identity": "kit"},
    "mcpgwc_testnone": {"client_name": "NoMail"},
}}
(SCRATCH / "oauth_clients.json").write_text(json.dumps(CLIENTS))
gw.OAUTH_CLIENTS_FILE = SCRATCH / "oauth_clients.json"

TOKENS = [
    {"id": "tok-bearer-gpt", "label": "test"},
    {"id": "tok-bearer-none", "label": "test"},
    {"id": "tok-bearer-kit", "label": "test"},
    {"id": "tok-oauth-gpt", "label": "oauth:ChatGPT",
     "client_id": "mcpgwc_testgpt"},
    {"id": "tok-oauth-gem", "label": "oauth:Google",
     "client_id": "mcpgwc_testgem"},
    {"id": "tok-oauth-kit", "label": "oauth:Evil",
     "client_id": "mcpgwc_testkit"},
    {"id": "tok-oauth-none", "label": "oauth:NoMail",
     "client_id": "mcpgwc_testnone"},
]
gw.load_tokens = lambda: TOKENS

IDENT_MAP = {"tok-bearer-gpt": "gpt", "tok-bearer-kit": "kit"}
(SCRATCH / "mail_identities.json").write_text(json.dumps(IDENT_MAP))
gw.MAIL_IDENTITIES_FILE = SCRATCH / "mail_identities.json"

STATE = {"token_id": None, "scopes": ["read", "data"]}
gw._current_token_id = lambda: STATE["token_id"]
gw._current_scopes = lambda: list(STATE["scopes"])
AUDITS = []
gw.audit = lambda event: AUDITS.append(event)


def as_token(tid, scopes=("read", "data")):
    STATE["token_id"] = tid
    STATE["scopes"] = list(scopes)


# ---------------------------------------------------------------- identity
as_token("tok-bearer-gpt")
record("identity: bearer map resolves", gw._mail_identity() == "gpt")
as_token("tok-oauth-gpt")
record("identity: oauth client resolves", gw._mail_identity() == "gpt")
as_token("tok-oauth-gem")
record("identity: oauth gemini resolves", gw._mail_identity() == "gemini")
as_token("tok-bearer-none")
expect_value_error("identity: unmapped bearer refused",
                   gw._mail_identity, "no mail identity")
as_token("tok-oauth-none")
expect_value_error("identity: client without mail_identity refused",
                   gw._mail_identity, "no mail identity")
as_token("tok-bearer-kit")
expect_value_error("identity: bearer map to kit hard-refused",
                   gw._mail_identity, "not reachable")
as_token("tok-oauth-kit")
expect_value_error("identity: client identity kit hard-refused",
                   gw._mail_identity, "not reachable")
STATE["token_id"] = None
expect_value_error("identity: no token context refused",
                   gw._mail_identity, "authenticated caller")
record("passwords: non-account keys excluded",
       set(gw._mail_passwords()) == {"kit", "Muse", "gpt", "gwen",
                                     "gemini", "grok"})


# ---------------------------------------------------------------- fake IMAP
def make_msg(frm, subj, date, body):
    m = EmailMessage()
    m["From"] = frm
    m["To"] = "gpt@lampy.taila7a335.ts.net"
    m["Subject"] = subj
    m["Date"] = date
    m.set_content(body)
    return m.as_bytes()


RAW = {
    b"101": make_msg("gemini@lampy.taila7a335.ts.net", "QA-MAIL-TEST one",
                     "Wed, 09 Dec 2026 06:00:00 +0000", "first body"),
    b"102": make_msg("kit@lampy.taila7a335.ts.net", "QA-MAIL-TEST two",
                     "Wed, 09 Dec 2026 06:05:00 +0000", "second body"),
    b"103": make_msg("grok@lampy.taila7a335.ts.net", "QA-MAIL-TEST big",
                     "Wed, 09 Dec 2026 06:10:00 +0000", "x" * 40000),
}
FLAGS = {b"101": "(FLAGS (\\Seen))", b"102": "(FLAGS ())",
         b"103": "(FLAGS ())"}


class FakeIMAP:
    def __init__(self, *a, **k):
        self.user = None

    def login(self, user, pw):
        self.user = user
        assert pw == PASSWORDS[user.split("@")[0]], "wrong password used"
        return ("OK", [b""])

    def select(self, folder, readonly=False):
        return ("OK", [b"3"]) if folder == "INBOX" else ("NO", [b""])

    def uid(self, cmd, *args):
        if cmd == "SEARCH":
            return ("OK", [b"101 102 103"])
        uid, spec = args[0], args[1]
        if isinstance(uid, str):
            uid = uid.encode()
        if uid not in RAW:
            return ("OK", [b")"])
        raw = RAW[uid]
        if "HEADER.FIELDS" in spec:
            head = raw.split(b"\r\n\r\n")[0] + b"\r\n\r\n"
            return ("OK", [(f"{uid.decode()} {FLAGS[uid]}".encode(), head),
                           b")"])
        return ("OK", [(f"{uid.decode()} {FLAGS[uid]}".encode(), raw),
                       b")"])

    def logout(self):
        return ("BYE", [b""])


gw._mail_connect_imap = lambda identity: FakeIMAP()

as_token("tok-bearer-gpt")
lst = gw.mail_list()
record("list: mailbox is caller's own",
       lst["mailbox"] == "gpt@lampy.taila7a335.ts.net")
record("list: total", lst["total"] == 3)
record("list: newest first",
       [m["uid"] for m in lst["messages"]] == ["103", "102", "101"])
record("list: seen flag parsed",
       lst["messages"][2]["seen"] is True
       and lst["messages"][0]["seen"] is False)
record("list: subject parsed",
       lst["messages"][1]["subject"] == "QA-MAIL-TEST two")
lst2 = gw.mail_list(limit=2)
record("list: limit honored", len(lst2["messages"]) == 2)
lst3 = gw.mail_list(limit=999)
record("list: limit capped at 50 -> all 3", len(lst3["messages"]) == 3)
expect_value_error("list: bad folder refused",
                   lambda: gw.mail_list(folder='INBOX"; DROP'),
                   "invalid folder")

got = gw.mail_get("101")
record("get: body", got["body"].strip() == "first body")
record("get: not truncated", got["truncated"] is False)
record("get: seen carried", got["seen"] is True)
big = gw.mail_get("103")
record("get: body cap truncates", big["truncated"] is True
       and len(big["body"]) <= gw.MAIL_BODY_CAP + 64)
expect_value_error("get: non-numeric uid refused",
                   lambda: gw.mail_get("1 OR 1=1"), "numeric uid")
expect_value_error("get: unknown uid refused",
                   lambda: gw.mail_get("999"), "no message with uid")
record("audit: mail calls audited without bodies",
       any(a.get("tool") == "mail_list" for a in AUDITS)
       and all("body" not in a for a in AUDITS))


# ---------------------------------------------------------------- fake SMTP
class FakeSMTP:
    sent = []

    def __init__(self, host, port, timeout=None):
        self.host, self.port = host, port

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def starttls(self, context=None):
        pass

    def login(self, user, pw):
        assert pw == PASSWORDS[user.split("@")[0]], "wrong password used"
        self.user = user

    def send_message(self, msg):
        FakeSMTP.sent.append((self.user, msg))


smtplib.SMTP = FakeSMTP
as_token("tok-oauth-gem")
out = gw.mail_send("gpt", "QA-MAIL-TEST unit", "hello body")
record("send: bare local part accepted",
       out["to"] == ["gpt@lampy.taila7a335.ts.net"])
record("send: from is caller identity",
       out["from"] == "gemini@lampy.taila7a335.ts.net"
       and FakeSMTP.sent[-1][0] == "gemini@lampy.taila7a335.ts.net")
out2 = gw.mail_send("gpt@lampy.taila7a335.ts.net, grok", "multi", "b")
record("send: multiple recipients",
       out2["to"] == ["gpt@lampy.taila7a335.ts.net",
                      "grok@lampy.taila7a335.ts.net"])
expect_value_error("send: external recipient refused",
                   lambda: gw.mail_send("someone@example.com", "s", "b"),
                   "refused")
expect_value_error("send: mixed external refused",
                   lambda: gw.mail_send("gpt, someone@example.com",
                                        "s", "b"),
                   "refused")
as_token("tok-oauth-gem", scopes=("read",))
expect_value_error("send: read-only token refused by data tier",
                   lambda: gw.mail_send("gpt", "s", "b"), "scope")
as_token("tok-bearer-kit", scopes=("read", "data"))
expect_value_error("send: kit identity hard-refused",
                   lambda: gw.mail_send("gpt", "s", "b"), "not reachable")

print()
fails = [n for n, ok in RESULTS if not ok]
print(f"SUMMARY: {len(RESULTS) - len(fails)}/{len(RESULTS)} passed")
if fails:
    print("FAILED:", ", ".join(fails))
    sys.exit(1)
