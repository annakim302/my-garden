import tempfile
import unittest
from pathlib import Path

from app import harvest_totals


class HarvestTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "harvest.csv"

    def write_csv(self, text):
        self.path.write_text(text, encoding="utf-8")

    def test_totals_repeated_crops_and_trims_names(self):
        self.write_csv("crop,grams\n tomato ,120\nbasil,15\ntomato,80\n")
        self.assertEqual(harvest_totals(self.path), {"tomato": 200, "basil": 15})

    def test_header_only_is_empty(self):
        self.write_csv("crop,grams\n")
        self.assertEqual(harvest_totals(self.path), {})

    def test_missing_column(self):
        self.write_csv("crop,weight\nbasil,10\n")
        with self.assertRaisesRegex(ValueError, "requires crop and grams"):
            harvest_totals(self.path)

    def test_invalid_weights(self):
        for weight in ("-1", "1.5", "many", ""):
            with self.subTest(weight=weight):
                self.write_csv(f"crop,grams\nbasil,{weight}\n")
                with self.assertRaisesRegex(ValueError, "Line 2: grams"):
                    harvest_totals(self.path)

    def test_blank_crop(self):
        self.write_csv("crop,grams\n ,10\n")
        with self.assertRaisesRegex(ValueError, "Line 2: crop is required"):
            harvest_totals(self.path)

    def test_zero_weight_and_extra_columns(self):
        self.write_csv("crop,grams,note\nbasil,0,first picking\n")
        self.assertEqual(harvest_totals(self.path), {"basil": 0})


if __name__ == "__main__":
    unittest.main()
