<div align="center">

# Day 28 · Paper to live

**Week 5 — Live deployment**

[← Day 27](day27.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 29 →](day29.md)

</div>

> 🎯 **Goal:** Go live safely.

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | Paper / sandbox account, or Tradetron paper trading |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | Exchange testnet |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 🛠️ Tasks

- [ ] Complete the go-live checklist with instructor sign-off.
- [ ] Deploy in paper mode for a full session.
- [ ] Optional and only with sign-off: live with the smallest size (1 lot), within your Day 3 limits.
- [ ] Record every order and fill.

## 📦 Deliverables

- `submissions/day28/REPORT.md` — what you did, results, what surprised you
- `submissions/day28/provenance.json` — every data source, symbols and fetch time
- go_live_checklist.md (signed)
- `submissions/day28/orders.csv`
- `submissions/day28/fills.csv`

## ✅ Acceptance checks

- Live trading stays inside the Day 3 limits
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-28
python scripts/new_day.py 28          # creates submissions/day28/ from the template
# ... work, then:
pytest -q
git add submissions/day28 src tests
git commit -m "day28: paper to live"
git push -u origin day-28            # open a pull request into main
```
