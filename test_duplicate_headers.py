import tempfile
import unittest
from pathlib import Path

from app import harvest_totals


class DuplicateHeaderTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "harvest.csv"

    def test_duplicate_required_headers_are_rejected(self):
        cases = (
            ("crop,crop,grams", "basil,tomato,10", "crop"),
            ("crop,grams,grams", "basil,10,20", "grams"),
        )
        for header, row, column in cases:
            for body in ("", row + "\n"):
                with self.subTest(column=column, header_only=not body):
                    self.path.write_text(header + "\n" + body, encoding="utf-8")
                    with self.assertRaisesRegex(
                        ValueError, f"^CSV has duplicate {column} columns$"
                    ):
                        harvest_totals(self.path)

    def test_repeated_extra_headers_remain_ignored(self):
        self.path.write_text(
            "crop,notes,grams,notes\nbasil,morning,10,fresh\n",
            encoding="utf-8",
        )
        self.assertEqual(harvest_totals(self.path), {"basil": 10})
