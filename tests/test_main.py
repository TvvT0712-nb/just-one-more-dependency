import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))

from main import LINE, write_entry


class EntryTest(unittest.TestCase):
    def test_line_fits_gate(self):
        self.assertTrue(1 <= len(LINE) <= 200)
        self.assertNotIn("\n", LINE)
        self.assertEqual(LINE.strip(), LINE)

    def test_line_is_on_subject_with_punchline_last(self):
        self.assertIn("one more dependency", LINE)
        self.assertTrue(LINE.endswith("adopted my entire codebase."))

    def test_write_entry_writes_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = pathlib.Path(tmp) / "nested" / "entry.txt"
            write_entry(target)
            self.assertEqual(target.read_text(encoding="utf-8"), LINE)


if __name__ == "__main__":
    unittest.main()
