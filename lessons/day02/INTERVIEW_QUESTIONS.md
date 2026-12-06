# 🎤 Day 02 interview questions: contract specifications from live masters

25 questions of the kind asked in quant developer, quant researcher and trading-systems interviews, grouped by level. Try each one aloud first, then open the model answer.

| Level | Questions | What interviewers look for |
|:--|:--:|:--|
| 🟢 Foundation | 1–7 | clear definitions, no hand-waving |
| 🟡 Intermediate | 8–15 | Correct code and awareness of pitfalls |
| 🔴 Advanced | 16–21 | System design and edge cases |
| 🏆 Quant-firm style | 22–25 | Reasoning under pressure, estimation and probability |

---

## 🟢 Foundation

**1. What is a lot size, and why do exchanges set it?**
<details><summary>Model answer</summary>

The number of units in one contract. It sets the minimum trade size and the notional value per contract; exchanges and SEBI use it to keep derivatives above a minimum contract value and to control retail risk.
</details>

**2. What is a tick size?**
<details><summary>Model answer</summary>

The smallest allowed price change. A price can only move in multiples of it, so it sets the minimum P&L step and the smallest possible spread.
</details>

**3. Futures vs options: which one gives the right, but not the obligation?**
<details><summary>Model answer</summary>

Options. The buyer of a call or put has the right to buy or sell at the strike; a futures position is an obligation for both sides.
</details>

**4. What is cash settlement?**
<details><summary>Model answer</summary>

At expiry the contract is closed at the final settlement price and only the difference is paid in cash; no underlying asset is delivered. NIFTY options and futures are cash-settled.
</details>

**5. What is a perpetual swap?**
<details><summary>Model answer</summary>

A crypto derivative with no expiry. Its price is kept near spot by a funding payment exchanged between longs and shorts every few hours.
</details>

**6. What is an instrument master?**
<details><summary>Model answer</summary>

A file or API listing every tradable contract with its identifiers and specs (symbol, token, lot size, tick size, expiry, strike, type). Trading systems load it daily.
</details>

**7. Why store the fetch date with each spec?**
<details><summary>Model answer</summary>

Specs change. With the date you can reproduce an old backtest, audit a trade and detect changes.
</details>

## 🟡 Intermediate

**8. How do you compute the tick value of a futures contract?**
<details><summary>Model answer</summary>

Tick size × lot size × multiplier (if prices are quoted per unit and the multiplier is 1, just tick size × lot size). Check the units of tick size first.
</details>

**9. The master stores expiry as 1769680800000. Convert it to an IST date in pandas.**
<details><summary>Model answer</summary>

`pd.to_datetime(x, unit="ms", utc=True).tz_convert("Asia/Kolkata").date()`.
</details>

**10. How do you find the current-month future for each underlying?**
<details><summary>Model answer</summary>

Filter type FUT and expiry on or after today, then take the minimum expiry per underlying (groupby + transform("min"), or sort and take the first row).
</details>

**11. Your backtest uses a constant lot size from 2023. What can go wrong?**
<details><summary>Model answer</summary>

Lot sizes change. Position sizes, notional, margin and P&L will be wrong for periods after the change; use the lot size in force on each date.
</details>

**12. What is the difference between linear and inverse perpetuals?**
<details><summary>Model answer</summary>

Linear contracts are margined and settled in the quote currency (USDT), so P&L is linear in price. Inverse contracts are margined in the base coin (BTC), so P&L in USD is non-linear.
</details>

**13. How would you detect that a lot size changed overnight?**
<details><summary>Model answer</summary>

Store yesterday's spec table, merge with today's on symbol, compare lot and tick columns, and alert on differences or added and removed contracts.
</details>

**14. Why might a vendor's tick size differ from the exchange's page?**
<details><summary>Model answer</summary>

Different units (paise versus rupees), a stale file, or a recent change. Validate one known contract before trusting the column.
</details>

**15. What is freeze quantity?**
<details><summary>Model answer</summary>

The maximum quantity allowed in a single order for a contract; larger orders must be split. It matters for execution algorithms.
</details>

## 🔴 Advanced

**16. Design a daily job that keeps contract specs correct for a multi-asset system.**
<details><summary>Model answer</summary>

Before the open: download each venue's master, validate schema and ranges, diff against yesterday, alert and block trading on unexplained changes, store versioned tables with the fetch date, and expose specs through one function used by sizing, risk and order code.
</details>

**17. A strategy trades NIFTY weekly options. Which spec fields does it need, and when?**
<details><summary>Model answer</summary>

Lot size and tick size for sizing and orders; expiry dates for roll and Greeks; strikes and strike step for selection; freeze quantity for order splitting; trading hours and price bands for order validity; all refreshed daily.
</details>

**18. How do you compare the risk of one NIFTY future and one BTC perpetual contract?**
<details><summary>Model answer</summary>

Convert both to the same currency notional (price × lot × multiplier, BTC in rupees via USD/INR), then compare notional, tick value and daily volatility per contract.
</details>

**19. How should an order router handle a price that is not a multiple of the tick size?**
<details><summary>Model answer</summary>

Round it to a valid tick in the conservative direction (down for buys, up for sells) or reject it; never send an invalid price.
</details>

**20. Why are physically settled commodity futures dangerous to hold into expiry for a retail algo?**
<details><summary>Model answer</summary>

You may be obliged to take or make delivery, with extra margin, storage and logistics. Systems must close or roll before the delivery period.
</details>

**21. What is a continuous futures series, and why does it need the spec table?**
<details><summary>Model answer</summary>

A series stitched from successive contracts. You need the expiry dates to know when to roll and the specs to adjust prices (difference or ratio) at each roll.
</details>

## 🏆 Quant-firm style

**22. A contract has tick 0.05 and lot 75. Price moves 120 ticks against your 3 lots. What is the loss?**
<details><summary>Model answer</summary>

Tick value 0.05 × 75 = Rs 3.75; loss = 120 × 3.75 × 3 = Rs 1,350.
</details>

**23. Roughly how many strikes does an option chain have if strikes span ±10% around 24,000 with a 50-point step?**
<details><summary>Model answer</summary>

Range 2,400 × 2 = 4,800 points; 4,800 / 50 = 96 intervals, so about 97 strikes per option type, about 194 calls and puts.
</details>

**24. If 1% of contracts in a master change specs per month, what is the chance a 20-contract portfolio sees at least one change in a month?**
<details><summary>Model answer</summary>

1 − 0.99^20 ≈ 1 − 0.818 = 0.18, about 18% (assuming independence).
</details>

**25. BTC tick 0.1 USDT, contract size 0.001 BTC, USD/INR 86. What is one tick worth in rupees per contract?**
<details><summary>Model answer</summary>

For a linear contract, tick value = 0.1 × 0.001 = 0.0001 USDT ≈ Rs 0.0086. Tiny ticks are why crypto position sizes use many contracts.
</details>

---

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
