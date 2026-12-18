"""Summarize garden harvest weights from a CSV file."""

import argparse
import csv
import json
from pathlib import Path


def harvest_totals(path):
    """Return grams per crop. Input columns: crop, grams."""
    totals = {}
    with Path(path).open(newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        fieldnames = reader.fieldnames or []
        if not {"crop", "grams"}.issubset(fieldnames):
            raise ValueError("CSV requires crop and grams columns")
        for column in ("crop", "grams"):
            if fieldnames.count(column) > 1:
                raise ValueError(f"CSV has duplicate {column} columns")
        for row in reader:
            crop = (row.get("crop") or "").strip()
            if not crop:
                raise ValueError(f"Line {reader.line_num}: crop is required")
            try:
                grams = int(row.get("grams") or "")
            except ValueError:
                raise ValueError(
                    f"Line {reader.line_num}: grams must be an integer"
                ) from None
            if grams < 0:
                raise ValueError(f"Line {reader.line_num}: grams cannot be negative")
            totals[crop] = totals.get(crop, 0) + grams
    return totals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    args = parser.parse_args()
    try:
        totals = harvest_totals(args.csv_file)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(totals, indent=2, sort_keys=True, ensure_ascii=False))


if __name__ == "__main__":
    main()
