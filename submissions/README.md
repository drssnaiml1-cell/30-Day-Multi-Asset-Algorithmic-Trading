# Submissions

One folder per day: `submissions/dayNN/`. Create it with `python scripts/new_day.py NN`.

Each folder must contain:

| File | Why |
|---|---|
| `REPORT.md` | What you did, results, what surprised you |
| `provenance.json` | Every real data source: name, freshness, symbols, rows, UTC fetch time |
| `*.py` or `*.ipynb` | Your code |

GitHub Actions rejects a folder whose `provenance.json` is missing, invalid, or has `"synthetic_data": true`.
Keep raw data out of git (see `.gitignore`); commit small samples only.
