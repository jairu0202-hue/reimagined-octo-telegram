import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from dev_journal.journal import add_entry, load_entries, search_entries


class JournalTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "journal.md"

    def tearDown(self):
        self.tmp.cleanup()

    def test_add_and_load_round_trip(self):
        add_entry("Fixed the CORS error", tags=["web"], path=self.path,
                  when=datetime(2026, 12, 13, 23, 40))
        entries = load_entries(self.path)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0].text, "Fixed the CORS error")
        self.assertEqual(entries[0].tags, ["web"])

    def test_empty_entry_is_rejected(self):
        with self.assertRaises(ValueError):
            add_entry("   ", path=self.path)

    def test_search_by_text_and_tag(self):
        add_entry("git stash pop restores changes", tags=["git"], path=self.path)
        add_entry("CORS needs the right origin", tags=["web"], path=self.path)
        self.assertEqual(len(search_entries("cors", path=self.path)), 1)
        self.assertEqual(len(search_entries(tag="git", path=self.path)), 1)
        self.assertEqual(len(search_entries("missing", path=self.path)), 0)

    def test_missing_journal_is_empty(self):
        self.assertEqual(load_entries(self.path), [])


if __name__ == "__main__":
    unittest.main()
