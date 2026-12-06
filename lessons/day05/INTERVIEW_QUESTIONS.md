# 🎤 Day 05 interview questions: market data pipeline (project p1 start)

25 questions of the kind asked in quant developer, quant researcher and trading-systems interviews, grouped by level. Try each one aloud first, then open the model answer.

| Level | Questions | What interviewers look for |
|:--|:--:|:--|
| 🟢 Foundation | 1–7 | clear definitions, no hand-waving |
| 🟡 Intermediate | 8–14 | Correct code and awareness of pitfalls |
| 🔴 Advanced | 15–20 | System design and edge cases |
| 🏆 Quant-firm style | 21–25 | Reasoning under pressure, estimation and probability |

---

## 🟢 Foundation

**1. What is a data pipeline in trading?**
<details><summary>Model answer</summary>

Code that repeatedly downloads, cleans, validates and stores market data in a consistent schema so every strategy and report uses the same trusted data.
</details>

**2. What does idempotent mean for a pipeline?**
<details><summary>Model answer</summary>

Running it once or many times for the same inputs gives the same stored result, with no duplicates.
</details>

**3. Long format vs wide format?**
<details><summary>Model answer</summary>

Long: one row per (symbol, date) with value columns. Wide: one column per symbol. Long is easier to store and extend; wide is handy for analysis.
</details>

**4. Why Parquet instead of CSV?**
<details><summary>Model answer</summary>

Parquet is columnar, compressed and typed, so files are smaller, faster to read and keep dates and numbers as proper types.
</details>

**5. What is DuckDB?**
<details><summary>Model answer</summary>

An embedded analytical SQL database that runs inside your Python process, with fast queries on local tables and Parquet files.
</details>

**6. What are adjusted prices?**
<details><summary>Model answer</summary>

Prices corrected for splits, bonuses and (often) dividends so returns across those events are correct.
</details>

**7. Why keep a source and fetch time on every row?**
<details><summary>Model answer</summary>

For reproducibility and auditing: you can trace any number to where and when it came from.
</details>

## 🟡 Intermediate

**8. How do you make an upsert idempotent in DuckDB?**
<details><summary>Model answer</summary>

Declare a primary key on (symbol, date) and use `INSERT OR REPLACE` (or `INSERT ... ON CONFLICT DO UPDATE`).
</details>

**9. Write the SQL idea for detecting daily moves above 20%.**
<details><summary>Model answer</summary>

Compute `close / LAG(close) OVER (PARTITION BY symbol ORDER BY date) - 1` and filter `abs(ret) > 0.2` (DuckDB `QUALIFY`).
</details>

**10. Why do FX pairs and indices show zero volume in yfinance?**
<details><summary>Model answer</summary>

Spot FX has no central exchange volume and indices are calculated values, so the vendor reports zero or missing volume; do not treat it as an error.
</details>

**11. How do crypto and NSE calendars differ, and why does it matter when joining?**
<details><summary>Model answer</summary>

Crypto trades every day; NSE only on its trading days. Joining on dates gives NaNs or forward-filled values; compute returns per market first and align carefully.
</details>

**12. How do you make a pipeline incremental?**
<details><summary>Model answer</summary>

Read the latest stored date per symbol and download only newer dates (plus a small overlap to catch revisions), then upsert.
</details>

**13. Why should the database file not be committed to git?**
<details><summary>Model answer</summary>

It is large, changes often, may contain licensed data, and can be rebuilt from code. Commit code, schemas and small samples.
</details>

**14. What checks belong in a daily data-quality report?**
<details><summary>Model answer</summary>

Coverage and missing days, duplicates, OHLC consistency, zero or missing volume, large jumps, stale prices, and schema or type changes.
</details>

## 🔴 Advanced

**15. Design a pipeline that serves research and live trading.**
<details><summary>Model answer</summary>

Separate raw (immutable, as received) from clean (validated, adjusted) layers; schedule loads after each market's close; validate and alert; version datasets; expose one query API; record provenance; backfill and reprocess on corrections.
</details>

**16. How do you build a continuous futures series?**
<details><summary>Model answer</summary>

Choose a roll rule (days before expiry, or volume or open-interest crossover), stitch contracts, and back-adjust earlier prices by the roll gap (difference) or ratio so returns are not distorted.
</details>

**17. Difference vs ratio adjustment: trade-offs?**
<details><summary>Model answer</summary>

Difference keeps point moves correct but can make old prices negative and distort percentage returns; ratio keeps percentage returns correct but changes point distances. Use ratio for return-based signals.
</details>

**18. A vendor revises yesterday's close. How does your pipeline handle it?**
<details><summary>Model answer</summary>

Re-download a recent overlap window on each run and upsert, so revisions replace old values; log changed rows.
</details>

**19. How would you detect survivorship bias in a stock universe?**
<details><summary>Model answer</summary>

Check whether the universe uses today's index constituents for past dates. Use point-in-time constituent lists, including stocks that were later removed or delisted.
</details>

**20. How would you test a pipeline without network access in CI?**
<details><summary>Model answer</summary>

Save small real samples, inject them in place of downloader functions, and test normalisation, upsert idempotency and quality checks against expected outputs.
</details>

## 🏆 Quant-firm style

**21. Two years of daily bars for 60 symbols: roughly how many rows?**
<details><summary>Model answer</summary>

About 250 trading days × 2 × 58 non-crypto symbols ≈ 29,000, plus 2 × 365 × 2 crypto ≈ 1,460: about 30,500 rows.
</details>

**22. A 2-for-1 split and an unadjusted series: what return does the split day show?**
<details><summary>Model answer</summary>

About −50%, which is a false loss; the adjusted series shows only the true market move.
</details>

**23. If each of 50 stocks independently has a 1% chance of a vendor error on a day, what is the chance of at least one error that day?**
<details><summary>Model answer</summary>

1 − 0.99^50 ≈ 0.39, about 39%: why automated checks are needed every day.
</details>

**24. Parquet compresses a 200 MB CSV by 8×. How big is the file?**
<details><summary>Model answer</summary>

About 25 MB.
</details>

**25. A roll gap is +40 points on a contract trading at 4,000. Ratio-adjust a past price of 3,600.**
<details><summary>Model answer</summary>

Ratio = 4,040 / 4,000 = 1.01, so 3,600 × 1.01 = 3,636.
</details>

---

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
