# 🎤 Day 03 interview questions: regulation, compliance and exposure per contract

25 questions of the kind asked in quant developer, quant researcher and trading-systems interviews, grouped by level. Try each one aloud first, then open the model answer.

| Level | Questions | What interviewers look for |
|:--|:--:|:--|
| 🟢 Foundation | 1–7 | clear definitions, no hand-waving |
| 🟡 Intermediate | 8–14 | Correct code and awareness of pitfalls |
| 🔴 Advanced | 15–20 | System design and edge cases |
| 🏆 Quant-firm style | 21–25 | Reasoning under pressure, estimation and probability |

---

## 🟢 Foundation

**1. What is notional value?**
<details><summary>Model answer</summary>

The market value a position is exposed to: price × lot size × multiplier. It, not the margin, determines how much you gain or lose per percent move.
</details>

**2. What is margin in futures trading?**
<details><summary>Model answer</summary>

A deposit the broker and exchange require to open and hold a position, a fraction of notional. Losses beyond it must be topped up.
</details>

**3. What is leverage?**
<details><summary>Model answer</summary>

Notional divided by the capital or margin used. With 8× leverage, a 1% adverse move costs 8% of the margin.
</details>

**4. Why must API keys never be committed to git?**
<details><summary>Model answer</summary>

Anyone who can read the repository or its history could trade or withdraw with your account. Deleting the commit does not remove copies; the key must be revoked.
</details>

**5. What is the RBI Liberalised Remittance Scheme limit for individuals?**
<details><summary>Model answer</summary>

USD 250,000 per financial year per resident individual, for permitted current and capital account transactions. It cannot be used for margin or margin calls to overseas exchanges.
</details>

**6. How are crypto gains taxed in India?**
<details><summary>Model answer</summary>

At 30% on gains from virtual digital assets, with 1% TDS on transfers above a threshold and no set-off of losses. Check current rules with a tax professional.
</details>

**7. What is the US pattern-day-trader rule?**
<details><summary>Model answer</summary>

Under FINRA rules, a margin-account customer making four or more day trades within five business days is a pattern day trader and must keep at least USD 25,000 equity.
</details>

## 🟡 Intermediate

**8. Why does SEBI require algo orders to carry an identifier?**
<details><summary>Model answer</summary>

So the exchange and broker can trace which algorithm sent each order, monitor its behaviour, and switch it off if it misbehaves.
</details>

**9. What is the difference between a white-box and a black-box algo under SEBI's framework?**
<details><summary>Model answer</summary>

A white-box algo discloses its logic; a black-box algo does not. Providers of black-box algos must be SEBI-registered research analysts and maintain research reports.
</details>

**10. Compute the notional of one USDINR futures lot when USD/INR is 86.2.**
<details><summary>Model answer</summary>

USD 1,000 × 86.2 = Rs 86,200.
</details>

**11. How do you size a position from a stop-loss?**
<details><summary>Model answer</summary>

Risk in rupees = capital × risk %; loss per lot at the stop = stop distance × units per lot; lots = floor(risk ÷ loss per lot). If zero, do not trade that contract.
</details>

**12. An option buyer pays Rs 120 premium on a lot of 75. What is the maximum loss?**
<details><summary>Model answer</summary>

Rs 120 × 75 = Rs 9,000 plus costs. A seller of the same option faces an open-ended loss.
</details>

**13. How would you load secrets from a .env file without committing it?**
<details><summary>Model answer</summary>

Keep `.env` in `.gitignore`, load it at runtime into environment variables (python-dotenv or a small parser), read keys with `os.environ`, and commit only a `.env.example` with placeholder names.
</details>

**14. Why approximate MCX gold from COMEX only as a first step?**
<details><summary>Model answer</summary>

MCX prices include import duty, local premium or discount and the rupee rate; the simple conversion ignores duty and basis, so it is only an estimate of notional.
</details>

## 🔴 Advanced

**15. Design a pre-trade risk check for retail algo orders.**
<details><summary>Model answer</summary>

Before sending: validate the instrument and lot multiple, tick-valid price, price within bands, quantity within freeze limits, notional and margin within limits, daily loss limit not breached, product not on the banned list, and a kill switch. Log every rejection.
</details>

**16. Your key was pushed to a public repo 10 minutes ago. What do you do?**
<details><summary>Model answer</summary>

Revoke and rotate the key at the broker at once, check account activity, remove the file and rewrite history if needed, add secret scanning and a pre-commit hook, and record the incident.
</details>

**17. How should a compliance document stay correct over time?**
<details><summary>Model answer</summary>

Each rule links to the official source with a checked-on date, owners review it on a schedule and after every circular, and the code reads limits from one config file that changes only through reviewed commits.
</details>

**18. Why is notional exposure a better risk measure than margin for a multi-asset book?**
<details><summary>Model answer</summary>

Margin rules differ by venue and change; notional (in one currency) shows the true sensitivity to price moves and lets you add exposures across markets. Combine it with volatility for risk.
</details>

**19. How would you compare risk across NIFTY, gold, USD/INR and BTC positions?**
<details><summary>Model answer</summary>

Convert notional to rupees, multiply by each asset's daily volatility to get rupee volatility per lot, and aggregate with correlations (Day 25 risk engine).
</details>

**20. A client wants an algo that buys deep out-of-the-money options every expiry. Which rules and risks do you raise?**
<details><summary>Model answer</summary>

Suitability and loss statistics (most F&O traders lose), premium decay, liquidity and slippage, SEBI algo registration and tagging through the broker, and position limits; document the risk in writing.
</details>

## 🏆 Quant-firm style

**21. NIFTY daily volatility is about 1%. Roughly what one-day loss on one lot (notional Rs 18 lakh) is exceeded on 1 day in 20?**
<details><summary>Model answer</summary>

A 1-in-20 one-sided move is about 1.65 σ, so 1.65 × 1% × 18 lakh ≈ Rs 29,700. Fat tails make the real figure larger.
</details>

**22. You may lose 1.5% of Rs 50,000 a day. Can you hold one NIFTY lot overnight?**
<details><summary>Model answer</summary>

Daily limit Rs 750. A 1σ day (about Rs 18,000 on one lot) is 24 times the limit, so no. The account is too small for index futures; use smaller instruments or paper trade.
</details>

**23. If 93% of traders lose in a year, what is the chance at least one of 5 random traders made money?**
<details><summary>Model answer</summary>

1 − 0.93^5 ≈ 1 − 0.696 = 0.30, about 30%, assuming independence.
</details>

**24. A strategy risks 0.5% per trade and loses 10 trades in a row. What fraction of capital is left?**
<details><summary>Model answer</summary>

0.995^10 ≈ 0.951, about 95.1%: fixed-fraction sizing shrinks losses as capital falls.
</details>

**25. Leverage 10×, daily volatility 1%. What is the daily volatility of your margin account?**
<details><summary>Model answer</summary>

About 10%: a 1σ move changes equity by 10% of the margin.
</details>

---

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
