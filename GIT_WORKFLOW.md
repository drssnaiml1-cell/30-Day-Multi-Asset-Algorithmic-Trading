# 🔁 Daily GitHub Workflow

Every day ends with a push. By Day 30 your repository is a public record of 30 days of real work.

## One-time setup

```bash
# 1. Click "Use this template" (or fork) -> name it  algo-30d-<your-name>
git clone https://github.com/<you>/algo-30d-<your-name>.git
cd algo-30d-<your-name>
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt && pip install -e .
cp .env.example .env                                    # add your API keys here, never commit .env
pytest -q                                               # all green before you start
```

Add your instructor as a collaborator (Settings → Collaborators) so they can review your pull requests.

## Every day

```mermaid
gitGraph
   commit id: "start"
   branch day-01
   checkout day-01
   commit id: "fetch real data"
   commit id: "build + test"
   checkout main
   merge day-01 id: "PR #1 ✓"
   branch day-02
   checkout day-02
   commit id: "day02 work"
   checkout main
   merge day-02 id: "PR #2 ✓"
   commit id: "tag v0.1" tag: "v0.1"
```

```bash
git checkout main && git pull
git checkout -b day-05
python scripts/new_day.py 5            # creates submissions/day05/ from the template
# ... fetch real data, write code, REPORT.md, provenance.json
pytest -q && ruff check .
git add submissions/day05 src tests
git commit -m "day05: market data pipeline"
git push -u origin day-05              # open a pull request into main; merge when CI is green
```

**Deadline:** 23:59 IST each day. Late pushes are visible in history.

## Releases

| Day | Tag | Meaning |
|:-:|:-:|---|
| 7 | `v0.1` | Data pipeline and metrics working |
| 14 | `v0.2` | Backtester and robustness tests |
| 30 | `v1.0` | Live capstone and final README |

```bash
git tag -a v0.1 -m "Week 1: pipeline + metrics" && git push origin v0.1
```

## Commit message style

`dayNN: short summary` for daily work · `fix: ...` · `docs: ...` · `test: ...`

## Never commit
- `.env`, API keys, passwords, broker tokens
- Large raw data files (`data/`, `*.parquet`, `*.duckdb`)
