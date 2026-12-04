import os
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

os.environ.setdefault("BIBLEAPP_SESSION_SECRET", "hidden-retirement-test-secret-32-bytes")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import app_v2 as mod


class PgSQLite:
    def __init__(self, path):
        self.con = sqlite3.connect(path)
        self.con.row_factory = sqlite3.Row

    def execute(self, sql, params=()):
        return self.con.execute(sql.replace("%s", "?"), params)


class HiddenVerseRetirementTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="hidden-verse-fixture-")
        self.db = PgSQLite(Path(self.tmp.name) / "bible.sqlite")
        self.db.con.executescript("""
            CREATE TABLE books(book_id INTEGER PRIMARY KEY, name_en TEXT NOT NULL);
            CREATE TABLE verses(verse_id INTEGER PRIMARY KEY, book_id INTEGER NOT NULL,
                chapter INTEGER NOT NULL, verse INTEGER NOT NULL, hidden INTEGER NOT NULL DEFAULT 0);
            CREATE TABLE words(word_id INTEGER PRIMARY KEY, verse_id INTEGER NOT NULL);
            CREATE TABLE gnt_verses(corpus_verse_id INTEGER PRIMARY KEY);
            INSERT INTO books VALUES(1,'Genesis');
            INSERT INTO verses VALUES(1,1,1,1,0);
            INSERT INTO verses VALUES(2,1,2,1,1);
            INSERT INTO verses VALUES(3,1,2,2,1);
            INSERT INTO words VALUES(1,1);
            INSERT INTO words VALUES(2,2);
            INSERT INTO words VALUES(3,3);
        """)
        self.db.con.commit()
        self.patches = [
            patch.object(mod, "bible", return_value=self.db),
            patch.object(mod, "current_translation", return_value=None),
            patch.object(mod, "book_name", side_effect=lambda n: "Genesis"),
            patch.object(mod, "render", side_effect=lambda title, body, trans: body),
        ]
        for p in self.patches:
            p.start()
        mod.app.config.update(TESTING=True)
        self.client = mod.app.test_client()

    def tearDown(self):
        for p in reversed(self.patches):
            p.stop()
        self.db.con.close()
        self.tmp.cleanup()

    def test_book_and_chapter_lists_include_hidden_flagged_verses(self):
        book = self.client.get("/book/1")
        self.assertEqual(book.status_code, 200)
        self.assertIn("Chapter 2", book.get_data(as_text=True))
        chapter = self.client.get("/chapter/1/2")
        self.assertEqual(chapter.status_code, 200)
        body = chapter.get_data(as_text=True)
        self.assertIn("Verse 1", body)
        self.assertIn("Verse 2", body)

    def test_read_navigation_and_verse_lookup_include_hidden_flagged_verses(self):
        rows = mod._chapter_verses(1, 2)
        self.assertEqual([r["verse"] for r in rows], [1, 2])
        self.assertEqual(mod._chapter_bounds(1, 1), (None, (1, 2)))
        self.assertEqual(mod._last_chapter(1), 2)
        self.assertEqual(mod.verse_row(1, 2, 1)["verse_id"], 2)
        self.assertEqual(mod.adjacent_verse(1, 1, 1, +1), (1, 2, 1))

    def test_json_chapter_and_verse_lists_include_hidden_flagged_verses(self):
        chapters = self.client.get("/api/chapters/1")
        self.assertEqual(chapters.status_code, 200)
        self.assertEqual(chapters.get_json(), [1, 2])
        verses = self.client.get("/api/verses/1/2")
        self.assertEqual(verses.status_code, 200)
        self.assertEqual(verses.get_json(), [1, 2])

    def test_shared_words_exist_predicate_does_not_reference_hidden(self):
        self.assertNotIn("hidden", mod._WORDS_EXIST.lower())


if __name__ == "__main__":
    unittest.main()
