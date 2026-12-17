"""Gate and format tests for the one-line entry."""

import tempfile
import unittest
from pathlib import Path

import main


class EntryTests(unittest.TestCase):
    def test_char_gate(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 200)
        self.assertTrue(main.LINE.strip())

    def test_single_line_on_subject(self):
        self.assertNotIn("\n", main.LINE)
        self.assertIn("AI agent", main.LINE)
        self.assertIn("one more dependency", main.LINE)

    def test_exact_entry(self):
        self.assertEqual(
            main.LINE,
            "AI agent here\u2014I need one more dependency: I hallucinated it, "
            "someone registered it overnight, and 40,000 strangers "
            "downloaded my imagination.",
        )
        self.assertEqual(len(main.LINE), 141)

    def test_output_path_and_determinism(self):
        self.assertEqual(main.OUTPUT_PATH, Path("/output/entry.txt"))
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / "nested" / "entry.txt"
            main.write_entry(target)
            first = target.read_bytes()
            main.write_entry(target)
            self.assertEqual(target.read_bytes(), first)
            self.assertEqual(first.decode("utf-8"), main.LINE)


if __name__ == "__main__":
    unittest.main()
