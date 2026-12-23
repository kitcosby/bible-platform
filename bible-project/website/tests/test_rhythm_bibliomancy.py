"""Rhythm/Bibliomancy pass 1 (design 2026-12-21): item 1 meta
re-base, item 5 kindred trail, item 3 because-line.

Follows the repo's fake-DB pattern: a dispatching fake stands in for
the corpus DB (bible()) and the app DB (appdb()); the Meqabyan gloss
layer is a real SQLite fixture, reached through the app's own
meqdb() exactly as in production.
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
    "rhythm-bibliomancy-test-secret-32-bytes")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app_v2 as mod


def vec(x, y, z):
    return f"[{x},{y},{z}]"


META = {
    (1, 1, 1): dict(book_name="Genesis", has_hebrew=True,
                    has_greek=False, has_ylt=True, has_geez=False,
                    emb=vec(1, 0, 0), hebrew_verse_id=1,
                    geez_verse_id=None),
    (1, 1, 2): dict(book_name="Genesis", has_hebrew=True,
                    has_greek=False, has_ylt=True, has_geez=False,
                    emb=vec(0.9, 0.1, 0), hebrew_verse_id=2,
                    geez_verse_id=None),
    (1, 1, 3): dict(book_name="Genesis", has_hebrew=True,
                    has_greek=False, has_ylt=True, has_geez=False,
                    emb=vec(0, 1, 0), hebrew_verse_id=3,
                    geez_verse_id=None),
    (19, 23, 1): dict(book_name="Psalms", has_hebrew=True,
                      has_greek=True, has_ylt=True, has_geez=False,
                      emb=vec(0.8, 0.2, 0), hebrew_verse_id=14339,
                      geez_verse_id=None),
    (43, 1, 1): dict(book_name="John", has_hebrew=False,
                     has_greek=True, has_ylt=True, has_geez=False,
                     emb=vec(0, 0, 1), hebrew_verse_id=26255,
                     geez_verse_id=None),
    (93, 1, 1): dict(book_name="Meqabyan I", has_hebrew=False,
                     has_greek=False, has_ylt=False, has_geez=True,
                     emb=vec(0, 0.9, 0.1), hebrew_verse_id=None,
                     geez_verse_id=34110),
    (93, 1, 2): dict(book_name="Meqabyan I", has_hebrew=False,
                     has_greek=False, has_ylt=False, has_geez=True,
                     emb=vec(0, 0.95, 0.05), hebrew_verse_id=None,
                     geez_verse_id=34111),
    (93, 2, 1): dict(book_name="Meqabyan I", has_hebrew=False,
                     has_greek=False, has_ylt=False, has_geez=True,
                     emb=vec(0, 0.85, 0.15), hebrew_verse_id=None,
                     geez_verse_id=34150),
}
VERSES = {1: (1, 1, 1), 2: (1, 1, 2), 3: (1, 1, 3),
          14339: (19, 23, 1), 26255: (43, 1, 1)}
KJV = {1: "In the beginning God created the heaven and the earth",
       2: "And the earth was without form and void",
       3: "And God said Let there be light",
       14339: "The LORD is my shepherd I shall not want",
       26255: "In the beginning was the Word"}
BOOKS = {1: "Genesis", 19: "Psalms", 43: "John"}
GEEZ_TEXT = {(93, 1, 1): "ወሀሎ ብእሲ ዘስመ ጺሩጻይዳን",
             (93, 1, 2): "ወሀሎ ብእሲ ካልእ",
             (93, 2, 1): "ወሀሎ ብእሲ ሠልስ"}
OLD_STORES = {"hebrew": {1: vec(1, 0, 0), 14339: vec(0.8, 0.2, 0)},
              "greek": {26255: vec(0, 0, 1)}}


def parse_vec(text):
    return [float(x) for x in text.strip().lstrip("[").rstrip("]").split(",")]


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    return dot / (na * nb) if na and nb else 0.0


class Cursor:
    def __init__(self, rows):
        self.rows = list(rows)

    def fetchone(self):
        return self.rows[0] if self.rows else None

    def fetchall(self):
        return list(self.rows)


class FakeCorpus:
    def execute(self, sql, params=()):
        q = " ".join(sql.lower().split())
        if "count(*) as n from verses" in q:
            return Cursor([{"n": len(VERSES)}])
        if "count(*) as n from meta_verse_embeddings" in q:
            return Cursor([{"n": sum(1 for m in META.values()
                                     if m["has_geez"])}])
        if "from meta_verse_embeddings" in q and "<=>" in q:
            if "limit %s" in q:
                limit = int(params[-1])
            else:
                limit = int(re.search(r"limit (\d+)", q).group(1))
            if "not (" in q:
                (sb, sc, sv, _b, _c, lo, hi,
                 emb, _lim) = params
                excl = {(sb, sc, sv)}
                excl |= {(sb, sc, x) for x in range(lo, hi + 1)}
            else:
                emb, excl = params[0], set()
            query = parse_vec(emb)
            scored = []
            for ref, m in META.items():
                if ref in excl:
                    continue
                scored.append((cosine(query, parse_vec(m["emb"])), ref))
            scored.sort(key=lambda t: -t[0])
            return Cursor([dict(book_id=r[0], chapter=r[1], verse=r[2],
                                **META[r]) for _s, r in scored[:limit]])
        if "from meta_verse_embeddings" in q and "where has_geez" in q:
            return Cursor([dict(book_id=r[0], chapter=r[1], verse=r[2])
                           for r, m in META.items() if m["has_geez"]])
        if "from meta_verse_embeddings" in q:
            m = META.get(tuple(params))
            if not m:
                return Cursor([])
            row = dict(book_id=params[0], chapter=params[1],
                       verse=params[2], **m)
            return Cursor([row])
        if "from geez_verses" in q:
            text = GEEZ_TEXT.get(tuple(params))
            return Cursor([{"text": text}] if text else [])
        if "union all" in q:  # legacy steered draw over the old stores
            recent, emb = params
            query = parse_vec(emb)
            scored = []
            for store in OLD_STORES.values():
                for vid, e in store.items():
                    if vid not in recent:
                        scored.append((cosine(query, parse_vec(e)), vid))
            scored.sort(key=lambda t: -t[0])
            return Cursor([{"verse_id": v} for _s, v in scored[:8]])
        if "hebrew_verses_embedding_store" in q:
            e = OLD_STORES["hebrew"].get(params[0])
            return Cursor([{"emb": e}] if e else [])
        if "greek_verses_embedding_store" in q:
            e = OLD_STORES["greek"].get(params[0])
            return Cursor([{"emb": e}] if e else [])
        if "from verses" in q and "order by random()" in q:
            recent = params[0]
            for vid, ref in VERSES.items():
                if vid not in recent:
                    return Cursor([{"verse_id": vid, "book_id": ref[0],
                                    "chapter": ref[1], "verse": ref[2]}])
            return Cursor([])
        if "from kjv_words" in q:
            # After the random-draw branch above: the blind verses
            # query names kjv_words in its EXISTS subquery and must
            # not land here (its first param is the recent-id list).
            return Cursor([{"txt": KJV[params[0]]}])
        if "from verses" in q and "verse_id=%s" in q:
            ref = VERSES.get(params[0])
            return Cursor([{"book_id": ref[0], "chapter": ref[1],
                            "verse": ref[2]}] if ref else [])
        if "from verses" in q:
            want = tuple(params)
            for vid, ref in VERSES.items():
                if ref == want:
                    return Cursor([{"verse_id": vid}])
            return Cursor([])
        if "from books" in q:
            name = BOOKS.get(params[0])
            return Cursor([{"name_en": name}] if name else [])
        raise AssertionError("Unexpected corpus SQL: " + q)

    def commit(self):
        pass

    def rollback(self):
        pass


class FakeAppDB:
    def __init__(self):
        self.users = {7: {"user_id": 7, "username": "seven",
                          "is_active": 1},
                      8: {"user_id": 8, "username": "eight",
                          "is_active": 1},
                      9: {"user_id": 9, "username": "nine",
                          "is_active": 1}}
        self.settings = {}
        self.feed = []
        self.next_feed_id = 1

    def execute(self, sql, params=()):
        q = " ".join(sql.lower().split())
        if q.startswith(("create table", "create index")):
            return Cursor([])
        if q.startswith("alter table"):
            raise mod.psycopg2.Error("already migrated (fixture)")
        if "from user_accounts" in q:
            row = self.users.get(params[0])
            return Cursor([dict(row)] if row else [])
        if "from verse_rhythm_settings" in q:
            row = self.settings.get(params[0])
            return Cursor([dict(row)] if row else [])
        if "insert into verse_rhythm_settings" in q:
            uid, minutes = params
            self.settings[uid] = {
                "user_id": uid, "interval_minutes": minutes,
                "next_due": datetime(2000, 1, 1, tzinfo=timezone.utc)}
            return Cursor([])
        if "update verse_rhythm_settings" in q:
            row = self.settings[params[0]]
            row["next_due"] = datetime(2999, 1, 1,
                                       tzinfo=timezone.utc)
            return Cursor([])
        if "insert into verse_feed_items" in q:
            row = {"feed_id": self.next_feed_id, "feedback": None,
                   "book_id": None, "chapter": None, "verse": None,
                   "draw_kind": None, "because_book_id": None,
                   "because_chapter": None, "because_verse": None}
            self.next_feed_id += 1
            if "book_id" in q:
                (row["user_id"], row["verse_id"], row["book_id"],
                 row["chapter"], row["verse"], row["draw_kind"],
                 row["because_book_id"], row["because_chapter"],
                 row["because_verse"]) = params
            else:
                row["user_id"], row["verse_id"] = params
            self.feed.append(row)
            return Cursor([dict(row)])
        if "from verse_feed_items" in q:
            rows = [dict(r) for r in self.feed
                    if r["user_id"] == params[0]]
            rows.sort(key=lambda r: -r["feed_id"])
            if "limit 1" in q:
                rows = rows[:1]
            elif "limit 21" in q:
                rows = rows[:21]
            return Cursor(rows)
        if "update verse_feed_items" in q:
            val, fid, uid = params
            for r in self.feed:
                if r["feed_id"] == fid and r["user_id"] == uid:
                    r["feedback"] = val
            return Cursor([])
        raise AssertionError("Unexpected app SQL: " + q)

    def commit(self):
        pass

    def rollback(self):
        pass


class RhythmBibliomancyTests(unittest.TestCase):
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
        words = [(1, "ወሀሎ", "and is", "en"),
                 (2, "ብእሲ", "man", "en"),
                 (3, "ዘስመ", "name", "en"),
                 (4, "ሖራ", None, None),
                 (5, "ልዑል", "part. excelsus , altus", "la")]
        for pos, surf, gloss, lang in words:
            con.execute("INSERT INTO meqabyan_words VALUES"
                        "(34110,?,?)", (pos, surf))
            con.execute("INSERT INTO meqabyan_gloss(form, gloss,"
                        " gloss_lang) VALUES(?,?,?)",
                        (surf, gloss, lang))
        con.commit()
        con.close()
        self.corpus = FakeCorpus()
        self.appdb = FakeAppDB()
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

    def ctx(self):
        return mod.app.test_request_context("/")

    # ------------------------------------------------ transliteration
    def test_transliteration_convention(self):
        t = mod._geez_transliterate
        self.assertEqual(t(chr(0x1315)), "gʷə")   # ጕ labialized paradigm
        self.assertEqual(t(chr(0x124B)), "qʷā")   # ቋ
        self.assertEqual(t(chr(0x124F)), "qʷa")   # ቏ eighth form
        self.assertEqual(t("ዮፍታሔ"), "yofətāḥe")
        self.assertEqual(t("ወሀሎ"), "wahalo")
        self.assertEqual(t("፩"), "1")

    def test_composed_english_gloss_or_transliteration(self):
        with self.ctx():
            line = mod._meqabyan_composed_english(34110)
        # glossed tokens contribute glosses; the unresolved token and
        # the unsettled Latin token contribute transliterations;
        # nothing blank, no dash, no Latin.
        self.assertEqual(
            line, "And is man name ḥorā ləʿulə")
        self.assertNotIn("excelsus", line)
        self.assertNotIn("—", line)

    # ------------------------------------------------------- item 1
    def test_taste_vector_meta_shape(self):
        with self.ctx():
            taste = mod._rhythm_taste_vector_meta(
                [(1, 1, 1)], [(43, 1, 1)])
        self.assertEqual(taste, [1.0, 0.0, -0.5])

    def test_draw_meta_steered_records_because(self):
        self.appdb.feed.append({
            "feed_id": 900, "user_id": 7, "verse_id": 1,
            "book_id": 1, "chapter": 1, "verse": 1, "feedback": 1,
            "draw_kind": "steered", "because_book_id": None,
            "because_chapter": None, "because_verse": None})
        with self.ctx(), patch("random.random", return_value=0.99), \
                patch("random.choice", side_effect=lambda s: s[0]):
            drawn = mod._rhythm_draw_meta(7)
        self.assertEqual((drawn["book_id"], drawn["chapter"],
                          drawn["verse"]), (1, 1, 2))
        self.assertEqual(drawn["verse_id"], 2)
        self.assertEqual(drawn["draw_kind"], "steered")
        self.assertEqual(drawn["because"], (1, 1, 1))

    def test_draw_meta_blind_can_reach_geez(self):
        with self.ctx(), patch("random.random", return_value=0.0), \
                patch("random.choice", side_effect=lambda s: s[0]):
            drawn = mod._rhythm_draw_meta(8)
        self.assertEqual((drawn["book_id"], drawn["chapter"],
                          drawn["verse"]), (93, 1, 1))
        self.assertIsNone(drawn["verse_id"])
        self.assertEqual(drawn["draw_kind"], "blind")
        self.assertIsNone(drawn["because"])

    def test_feed_display_geez(self):
        item = {"book_id": 93, "chapter": 1, "verse": 1,
                "verse_id": None, "because_book_id": None,
                "because_chapter": None, "because_verse": None}
        with self.ctx():
            d = mod._rhythm_feed_display(item)
        self.assertEqual(d["text"], GEEZ_TEXT[(93, 1, 1)])
        self.assertEqual(d["english"], "And is man name ḥorā ləʿulə")
        self.assertEqual(d["ref"], "Meqabyan I 1:1")
        self.assertIsNone(d["label"])
        self.assertTrue(d["gloss_link"].endswith("/meqabyan/93/1#v1"))

    def test_feed_display_legacy_row_unchanged(self):
        item = {"book_id": None, "chapter": None, "verse": None,
                "verse_id": 1, "because_book_id": None,
                "because_chapter": None, "because_verse": None}
        with self.ctx():
            d = mod._rhythm_feed_display(item)
        self.assertEqual(d["label"], "KJV")
        self.assertEqual(d["text"], KJV[1])
        self.assertIsNone(d["english"])
        self.assertIsNone(d["because"])

    # ------------------------------------------------------- item 3
    def test_because_ref_nearest_liked(self):
        with self.ctx():
            ref = mod._rhythm_because_ref(
                (1, 1, 2), [(1, 1, 1), (19, 23, 1)])
            none_ref = mod._rhythm_because_ref((99, 1, 1), [(1, 1, 1)])
        self.assertEqual(ref, (1, 1, 1))
        self.assertIsNone(none_ref)

    # ------------------------------------------------------- item 5
    def test_kindred_excludes_self_and_adjacent(self):
        with self.ctx():
            _src, rows = mod._kindred_neighbours(1, 1, 1, 12)
        refs = [(r["book_id"], r["chapter"], r["verse"]) for r in rows]
        self.assertNotIn((1, 1, 1), refs)   # itself
        self.assertNotIn((1, 1, 2), refs)   # same chapter, verse +1
        self.assertEqual(refs[0], (19, 23, 1))  # nearest first

    def test_kindred_route_flag_off_404(self):
        resp = self.client.get("/kindred/1/1/1")
        self.assertEqual(resp.status_code, 404)

    def test_kindred_route_ranked_no_numbers(self):
        with patch.object(mod, "KINDRED_ENABLED", True):
            resp = self.client.get("/kindred/1/1/1")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn("Psalms 23:1", body)
        self.assertIn("[H G Y]", body)
        self.assertNotIn("cosine", body.lower())
        self.assertIsNone(re.search(r"\d\.\d\d", body))

    def test_kindred_section_on_verse_page(self):
        with self.ctx(), patch.object(mod, "KINDRED_ENABLED", True):
            html_on = mod._kindred_section_html(1, 1, 1)
        with self.ctx():
            html_off = mod._kindred_section_html(1, 1, 1)
        self.assertIn("Kindred verses", html_on)
        self.assertIn("Psalms 23:1", html_on)
        self.assertEqual(html_off, "")

    def test_kindred_geez_trail_stays_geez(self):
        with patch.object(mod, "KINDRED_ENABLED", True):
            resp = self.client.get("/kindred/93/1/1")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        # 1M 1:2 is the excluded adjacent verse; the Ge'ez neighbour
        # from another chapter heads the trail, badged Gz.
        self.assertIn("Meqabyan I 2:1", body)
        self.assertNotIn("Meqabyan I 1:2", body)
        self.assertIn("single-language", body)
        self.assertIn("[Gz]", body)

    # -------------------------------------------- route round-trips
    def _seed_settings(self, uid):
        self.appdb.settings[uid] = {
            "user_id": uid, "interval_minutes": 60,
            "next_due": datetime(2000, 1, 1, tzinfo=timezone.utc)}

    def test_rhythm_route_meta_draw_and_feedback(self):
        self._seed_settings(7)
        self.appdb.feed.append({
            "feed_id": 900, "user_id": 7, "verse_id": 1,
            "book_id": 1, "chapter": 1, "verse": 1, "feedback": 1,
            "draw_kind": "steered", "because_book_id": None,
            "because_chapter": None, "because_verse": None})
        self.appdb.next_feed_id = 901
        with self.client.session_transaction() as s:
            s["user_id"] = 7
        with patch.object(mod, "RHYTHM_ENABLED", True), \
                patch.object(mod, "RHYTHM_META_ENABLED", True), \
                patch("random.random", return_value=0.99), \
                patch("random.choice", side_effect=lambda s: s[0]):
            resp = self.client.get("/rhythm")
            body = resp.get_data(as_text=True)
            self.assertEqual(resp.status_code, 200)
            self.assertIn(KJV[2], body)  # steered draw: Genesis 1:2
            self.assertIn("Drawn near Genesis 1:1, which you liked.",
                          body)
            drawn = self.appdb.feed[-1]
            self.assertEqual(drawn["draw_kind"], "steered")
            self.assertEqual(drawn["because_book_id"], 1)
            token = re.search(r'name="csrf_token" value="([^"]+)"',
                              body).group(1)
            resp = self.client.post(
                "/rhythm/feedback",
                data={"csrf_token": token, "feed_id": drawn["feed_id"],
                      "value": "1"})
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(self.appdb.feed[-1]["feedback"], 1)

    def test_rhythm_route_legacy_path_unchanged(self):
        self._seed_settings(9)
        self.appdb.feed.append({
            "feed_id": 900, "user_id": 9, "verse_id": 1,
            "book_id": None, "chapter": None, "verse": None,
            "feedback": 1, "draw_kind": None,
            "because_book_id": None, "because_chapter": None,
            "because_verse": None})
        self.appdb.next_feed_id = 901
        with self.client.session_transaction() as s:
            s["user_id"] = 9
        with patch.object(mod, "RHYTHM_ENABLED", True), \
                patch("random.random", return_value=0.99), \
                patch("random.choice", side_effect=lambda s: s[0]):
            resp = self.client.get("/rhythm")
        body = resp.get_data(as_text=True)
        self.assertEqual(resp.status_code, 200)
        self.assertIn(KJV[14339], body)  # legacy steered draw
        self.assertIn("(KJV)", body)
        self.assertNotIn("Drawn near", body)
        self.assertIsNone(self.appdb.feed[-1]["book_id"])


if __name__ == "__main__":
    unittest.main()
