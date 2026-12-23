"""Suggest-a-scripture (Kit, 2026-12-22): the on-demand draw from
the user's like profile, POST /rhythm/suggest.

Reuses the fake-DB harness from test_rhythm_bibliomancy (same META /
VERSES / KJV fixtures); the app-DB fake is subclassed to accept the
legacy path's three-parameter feed insert (user_id, verse_id,
draw_kind) and to count verse_rhythm_settings updates, so a test can
prove a suggestion leaves the schedule untouched.
"""
import os
import re
import sqlite3
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault(
    "BIBLEAPP_SESSION_SECRET",
    "rhythm-suggest-test-secret-32-bytes!!")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
try:
    from .test_rhythm_bibliomancy import (
        BOOKS, Cursor, FakeAppDB, FakeCorpus, KJV, META, mod)
except ImportError:  # direct script execution
    from test_rhythm_bibliomancy import (
        BOOKS, Cursor, FakeAppDB, FakeCorpus, KJV, META, mod)


class SuggestFakeAppDB(FakeAppDB):
    def __init__(self):
        super().__init__()
        self.settings_updates = 0

    def execute(self, sql, params=()):
        q = " ".join(sql.lower().split())
        if "update verse_rhythm_settings" in q:
            self.settings_updates += 1
        if ("insert into verse_feed_items" in q
                and "book_id" not in q and "draw_kind" in q):
            row = {"feed_id": self.next_feed_id, "feedback": None,
                   "book_id": None, "chapter": None, "verse": None,
                   "draw_kind": None, "because_book_id": None,
                   "because_chapter": None, "because_verse": None}
            self.next_feed_id += 1
            (row["user_id"], row["verse_id"],
             row["draw_kind"]) = params
            self.feed.append(row)
            return Cursor([dict(row)])
        return super().execute(sql, params)


class RhythmSuggestTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="meq-fixture-")
        meq_path = Path(self.tmp.name) / "meq.sqlite"
        con = sqlite3.connect(meq_path)
        con.executescript("""
            CREATE TABLE books(book_id INTEGER PRIMARY KEY,
                               name_en TEXT);
            CREATE TABLE verses(verse_id INTEGER PRIMARY KEY,
                book_id INTEGER, chapter INTEGER, verse INTEGER);
            CREATE TABLE meqabyan_words(verse_id INTEGER,
                position INTEGER, surface TEXT);
            CREATE TABLE meqabyan_gloss(form TEXT PRIMARY KEY,
                tokens INTEGER, bucket TEXT, gloss TEXT,
                gloss_lang TEXT, route TEXT, target TEXT,
                entry_n TEXT, evidence TEXT, proper_name INTEGER,
                gloss_brief TEXT);
            INSERT INTO books VALUES(93,'Meqabyan I');
            INSERT INTO verses VALUES(34110,93,1,1);
            INSERT INTO verses VALUES(34111,93,1,2);
        """)
        con.commit()
        con.close()
        self.corpus = FakeCorpus()
        self.appdb = SuggestFakeAppDB()
        self.patches = [
            patch.object(mod, "bible", return_value=self.corpus),
            patch.object(mod, "appdb", return_value=self.appdb),
            patch.object(mod, "render",
                         side_effect=lambda title, body, trans=None: body),
            patch.object(mod, "current_translation", return_value=None),
            patch.object(mod, "MEQABYAN_DB", str(meq_path)),
        ]
        for p in self.patches:
            p.start()
        mod.app.config.update(TESTING=True)
        self.client = mod.app.test_client()

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()
        self.tmp.cleanup()

    # ------------------------------------------------------------ util
    def _login(self, uid):
        with self.client.session_transaction() as s:
            s["user_id"] = uid

    def _seed_settings_future(self, uid):
        # next_due far in the future: a plain GET /rhythm draws
        # nothing, so any new feed row after that is the suggestion's.
        self.appdb.settings[uid] = {
            "user_id": uid, "interval_minutes": 60,
            "next_due": datetime(2999, 1, 1, tzinfo=timezone.utc)}

    def _seed_liked_meta_row(self, uid):
        self.appdb.feed.append({
            "feed_id": 900, "user_id": uid, "verse_id": 1,
            "book_id": 1, "chapter": 1, "verse": 1, "feedback": 1,
            "draw_kind": "steered", "because_book_id": None,
            "because_chapter": None, "because_verse": None})
        self.appdb.next_feed_id = 901

    def _token(self):
        resp = self.client.get("/rhythm")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        return body, re.search(
            r'name="csrf_token" value="([^"]+)"', body).group(1)

    # ------------------------------------------------------------ page
    def test_suggest_button_on_rhythm_page(self):
        self._seed_settings_future(7)
        self._seed_liked_meta_row(7)
        self._login(7)
        with patch.object(mod, "RHYTHM_ENABLED", True):
            body, _token = self._token()
        self.assertIn("Suggest a scripture", body)
        self.assertIn("rhythm/suggest", body)

    # ------------------------------------------------------- meta mode
    def test_suggest_meta_steered_from_like_profile(self):
        self._seed_settings_future(7)
        self._seed_liked_meta_row(7)
        self._login(7)
        with patch.object(mod, "RHYTHM_ENABLED", True), \
                patch.object(mod, "RHYTHM_META_ENABLED", True), \
                patch("random.random", return_value=0.99), \
                patch("random.choice", side_effect=lambda s: s[0]):
            _body, token = self._token()
            resp = self.client.post(
                "/rhythm/suggest", data={"csrf_token": token})
            self.assertEqual(resp.status_code, 302)
            row = self.appdb.feed[-1]
            self.assertEqual(row["user_id"], 7)
            self.assertEqual((row["book_id"], row["chapter"],
                              row["verse"]), (1, 1, 2))
            self.assertEqual(row["verse_id"], 2)
            self.assertEqual(row["draw_kind"], "suggested")
            self.assertEqual(
                (row["because_book_id"], row["because_chapter"],
                 row["because_verse"]), (1, 1, 1))
            # The schedule is untouched: no settings update at all.
            self.assertEqual(self.appdb.settings_updates, 0)
            # And it displays as the current verse, because-line and
            # all, on the redirect back to /rhythm.
            body = self.client.get(
                "/rhythm").get_data(as_text=True)
            self.assertIn(KJV[2], body)
            self.assertIn("Drawn near Genesis 1:1, which you liked.",
                          body)

    def test_suggest_no_likes_gets_blind_draw(self):
        self._seed_settings_future(8)
        self._login(8)
        with patch.object(mod, "RHYTHM_ENABLED", True), \
                patch.object(mod, "RHYTHM_META_ENABLED", True), \
                patch("random.random", return_value=0.99):
            _body, token = self._token()
            resp = self.client.post(
                "/rhythm/suggest", data={"csrf_token": token})
        self.assertEqual(resp.status_code, 302)
        # The token GET itself made the user's first-ever scheduled
        # draw (feed was empty); the suggestion is the second row.
        self.assertEqual(len(self.appdb.feed), 2)
        self.assertEqual(self.appdb.feed[0]["draw_kind"], "blind")
        row = self.appdb.feed[-1]
        self.assertEqual(row["user_id"], 8)
        self.assertEqual((row["book_id"], row["chapter"],
                          row["verse"]), (1, 1, 2))
        self.assertEqual(row["draw_kind"], "suggested")
        self.assertIsNone(row["because_book_id"])

    # ----------------------------------------------------- legacy mode
    def test_suggest_legacy_v1_path(self):
        self._seed_settings_future(9)
        self.appdb.feed.append({
            "feed_id": 900, "user_id": 9, "verse_id": 1,
            "book_id": None, "chapter": None, "verse": None,
            "feedback": 1, "draw_kind": None,
            "because_book_id": None, "because_chapter": None,
            "because_verse": None})
        self.appdb.next_feed_id = 901
        self._login(9)
        with patch.object(mod, "RHYTHM_ENABLED", True), \
                patch("random.random", return_value=0.99), \
                patch("random.choice", side_effect=lambda s: s[0]):
            _body, token = self._token()
            resp = self.client.post(
                "/rhythm/suggest", data={"csrf_token": token})
        self.assertEqual(resp.status_code, 302)
        row = self.appdb.feed[-1]
        self.assertEqual(row["verse_id"], 14339)  # nearest the liked
        self.assertEqual(row["draw_kind"], "suggested")
        self.assertIsNone(row["book_id"])
        self.assertEqual(self.appdb.settings_updates, 0)

    # ------------------------------------------------------------ gates
    def test_suggest_flag_off_404(self):
        self._login(7)
        resp = self.client.post(
            "/rhythm/suggest", data={"csrf_token": "whatever"})
        self.assertEqual(resp.status_code, 404)
        self.assertEqual(self.appdb.feed, [])

    def test_suggest_logged_out_redirects_to_login(self):
        with patch.object(mod, "RHYTHM_ENABLED", True):
            resp = self.client.post(
                "/rhythm/suggest", data={"csrf_token": "whatever"})
        self.assertEqual(resp.status_code, 302)
        self.assertIn("/login", resp.headers["Location"])
        self.assertEqual(self.appdb.feed, [])

    def test_suggest_bad_csrf_400(self):
        self._seed_settings_future(7)
        self._login(7)
        with patch.object(mod, "RHYTHM_ENABLED", True):
            resp = self.client.post(
                "/rhythm/suggest", data={"csrf_token": "bogus"})
        self.assertEqual(resp.status_code, 400)
        self.assertEqual(self.appdb.feed, [])


if __name__ == "__main__":
    unittest.main()
