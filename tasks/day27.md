<div align="center">

# Day 27 · Production architecture (Project P10 start)

**Week 5 — Live deployment**

[← Day 26](day26.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 28 →](day28.md)

</div>

> 🎯 **Goal:** Run the full stack on live data for a whole session.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | Live feed for your chosen strategy |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | Live feed if your strategy is crypto |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Wire data feed -> signal -> risk engine -> order manager -> broker (paper mode).
- [ ] Add structured logging and Telegram alerts.
- [ ] Package with Docker; write `make run`.
- [ ] Run one full live session with no manual help.

## 📦 Deliverables

- `submissions/day27/REPORT.md` — what you did, results, what surprised you
- `submissions/day27/provenance.json` — every data source, symbols and fetch time
- `docker/Dockerfile`
- run logs
- `submissions/day27/architecture.png`

## ✅ Acceptance checks

- Restarts cleanly after a crash
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-27
python scripts/new_day.py 27          # creates submissions/day27/ from the template
# ... work, then:
pytest -q
git add submissions/day27 src tests
git commit -m "day27: production architecture (project p10 start)"
git push -u origin day-27            # open a pull request into main
```
