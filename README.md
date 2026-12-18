# my-garden

Small harvest tally by Maya Morgan, Mataram. Python 3.9+, standard library only.

## Notes

Keep harvests in a UTF-8 CSV, for example `harvest.csv`:

```csv
crop,grams
tomato,120
basil,15
tomato,80
```

Run:

```sh
python app.py harvest.csv
```

Prints JSON totals in grams, sorted by crop name. The example gives basil: 15 and tomato: 200.

- UTF-8 files with or without a leading byte order mark (BOM) are supported.
- Required columns: `crop`, `grams`; each must appear exactly once. Extra columns are ignored.
- Crop names are trimmed and case-sensitive.
- Weights must be nonnegative whole grams.
- Invalid rows stop processing with an error; no partial totals are printed.
- A header-only file produces `{}`.
- Reads the CSV without changing it.

## Tests

```sh
python -m unittest -v
```

Tests use temporary files and do not depend on the clock or timezone.
