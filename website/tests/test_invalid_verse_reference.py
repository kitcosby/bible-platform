import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app_v2 as mod


class Cursor:
    def fetchone(self):
        return None


class FakeBibleDB:
    def __init__(self):
        self.calls = []

    def execute(self, sql, params=()):
        self.calls.append((" ".join(sql.lower().split()), params))
        return Cursor()


class InvalidVerseReferenceTests(unittest.TestCase):
    def setUp(self):
        self.db = FakeBibleDB()
        self.db_patch = patch.object(mod, "bible", return_value=self.db)
        self.translation_patch = patch.object(
            mod, "current_translation", return_value=None)
        self.db_patch.start()
        self.translation_patch.start()
        mod.app.config.update(TESTING=True)
        self.client = mod.app.test_client()

    def tearDown(self):
        self.translation_patch.stop()
        self.db_patch.stop()

    def test_invalid_book_returns_not_found(self):
        response = self.client.get("/verse/999/1/1")
        self.assertEqual(response.status_code, 404)
        self.assertIn("Verse not found", response.get_data(as_text=True))
        self.assertEqual(self.db.calls[0][1], (999, 1, 1))

    def test_invalid_chapter_returns_not_found(self):
        response = self.client.get("/verse/1/999/1")
        self.assertEqual(response.status_code, 404)
        self.assertIn("Verse not found", response.get_data(as_text=True))
        self.assertEqual(self.db.calls[0][1], (1, 999, 1))

    def test_invalid_verse_returns_not_found(self):
        response = self.client.get("/verse/1/1/999")
        self.assertEqual(response.status_code, 404)
        self.assertIn("Verse not found", response.get_data(as_text=True))
        self.assertEqual(self.db.calls[0][1], (1, 1, 999))


if __name__ == "__main__":
    unittest.main()
