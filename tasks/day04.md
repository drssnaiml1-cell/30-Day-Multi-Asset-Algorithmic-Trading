<div align="center">

# Day 04 · Broker and exchange APIs

**Week 1 — Foundations: markets, rules, data**

[← Day 03](day03.md) &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; [Day 05 →](day05.md)

</div>

> 🎯 **Goal:** Connect to live data the way production systems do.

<p align="center">
  <a href="../lessons/day04/Day04_Broker_and_Exchange_APIs_Slides.pdf"><img src="https://img.shields.io/badge/🎞️_Slides-0B1F3A?style=for-the-badge" alt="Day04_Broker_and_Exchange_APIs_Slides.pdf"></a>
  <a href="../lessons/day04/Day04_Broker_and_Exchange_APIs.ipynb"><img src="https://img.shields.io/badge/📓_Notebook-2BB673?style=for-the-badge" alt="Day04_Broker_and_Exchange_APIs.ipynb"></a>
  <a href="../lessons/day04/INTERVIEW_QUESTIONS.md"><img src="https://img.shields.io/badge/🎤_Interview_Qs-C9A227?style=for-the-badge" alt="INTERVIEW_QUESTIONS.md"></a>
  <a href="../lessons/day04/HOMEWORK.md"><img src="https://img.shields.io/badge/🏠_Homework-E2655A?style=for-the-badge" alt="HOMEWORK.md"></a>
</p>

## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
| Broker API (Upstox / Dhan / Angel SmartAPI; Kite Connect if subscribed) | 🟢 real-time | LTP and market depth for 10 NIFTY 50 stocks |
| ccxt (Binance / OKX / Kraken public API) | 🟢 real-time | BTC/USDT trades streamed or polled for 10 minutes |

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.

## 📚 Lesson pack

| | Material | |
|:--:|:--|:--|
| 🎞️ | [**Slides (PDF)**](../lessons/day04/Day04_Broker_and_Exchange_APIs_Slides.pdf) | live-session deck |
| 🖨️ | [**Handout (PDF)**](../lessons/day04/Day04_Broker_and_Exchange_APIs_Handout.pdf) | one page per slide |
| 📓 | [**Notebook**](../lessons/day04/Day04_Broker_and_Exchange_APIs.ipynb) | guided lab on real data |
| 🎤 | [**Interview questions**](../lessons/day04/INTERVIEW_QUESTIONS.md) | with model answers |
| 🏠 | [**Homework**](../lessons/day04/HOMEWORK.md) | three levels with rubrics |

All files: [lessons/day04](../lessons/day04/README.md)

## 🛠️ Tasks

- [ ] Create a broker API app (free with Upstox, Dhan or Angel). Store keys only in `.env`.
- [ ] Fetch live quotes for 10 NIFTY 50 stocks during market hours; save timestamped snapshots every 30 seconds for 10 minutes.
- [ ] Collect 10 minutes of live BTC trades; compute trades per second and average trade size.
- [ ] If you have no broker account yet, use yfinance for NSE and say so in the provenance file (type = delayed).

## 📦 Deliverables

- `submissions/day04/REPORT.md` — what you did, results, what surprised you
- `submissions/day04/provenance.json` — every data source, symbols and fetch time
- `submissions/day04/live_quotes.py`
- `submissions/day04/crypto_trades.py`
- snapshots sample (first 200 rows as CSV)

## ✅ Acceptance checks

- No secrets in git history
- Snapshots have exchange timestamps, not only local time
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-04
python scripts/new_day.py 4          # creates submissions/day04/ from the template
# ... work, then:
pytest -q
git add submissions/day04 src tests
git commit -m "day04: broker and exchange apis"
git push -u origin day-04            # open a pull request into main
```
