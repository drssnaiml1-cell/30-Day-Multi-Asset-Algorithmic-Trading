"""Day 03 lesson spec: regulation, compliance and exposure per contract."""

SPEC = {
    "day": 3,
    "slug": "Regulation_and_Exposure",
    "short": "Regulation and exposure",
    "kicker": "WEEK 1 · FOUNDATIONS · DAY 03 OF 30",
    "title1": "Regulation, compliance",
    "title2": "and exposure",
    "subtitle": "Know the rules, and how much money one contract really controls",
    "plan": [("Why rules come before strategies", "10 min"),
             ("SEBI retail algo framework, RBI LRS, crypto tax, US PDT", "25 min"),
             ("Notional, margin and leverage per contract", "20 min"),
             ("Live coding: exposure table on real prices", "20 min"),
             ("Personal limits, secrets in .env, lab brief", "15 min")],
    "outcomes": ["Summarise the SEBI retail algo framework and link it to the official circular",
                 "State the RBI LRS limit and why it matters for overseas trading",
                 "Explain India's crypto tax and the US pattern-day-trader rule",
                 "Compute the notional value of one lot for each of our five markets",
                 "Write numeric personal risk limits and keep API keys out of git"],
    "slides": [
        ("bullets", "Why rules come before strategies", [
            "SEBI's 2024 study: about **93% of over one crore individual F&O traders lost money** between FY22 and FY24, an average loss of about Rs 2 lakh each.",
            "A strategy that breaks a rule can be **shut down by your broker** or the exchange, whatever its returns.",
            "Every rule has an **official source**: SEBI circular, RBI master direction, Income Tax Act, FINRA rule. Link it, date it.",
            "Rules change: re-check before every new market or product.",
        ], ("Today's deliverable", "`compliance.md`: every rule with its official link, plus your personal limits as numbers.", "gold")),
        ("table", "SEBI framework for retail algo trading", ["Element", "What it means for you"], [
            ("API access through brokers", "Algos reach the exchange only through a registered broker's API; no direct exchange access for retail."),
            ("Algo ID tagging", "Every algo order carries an exchange-assigned identifier, so the exchange can trace it."),
            ("Registration threshold", "Algos above an orders-per-second threshold must be registered with the exchange through the broker."),
            ("White box vs black box", "Rule-disclosed (white box) algos differ from undisclosed (black box) ones; black-box providers must be SEBI-registered research analysts."),
            ("Security", "Static IP whitelisting, two-factor login and broker-side risk checks for API orders."),
        ], "Source: SEBI circular on safer participation of retail investors in algorithmic trading (February 2025), implemented in phases by exchanges and brokers. Check sebi.gov.in and your broker for the current status.", [3.6, None]),
        ("table", "Other rules for a multi-asset trader in India", ["Rule", "Summary", "Official source"], [
            ("RBI Liberalised Remittance Scheme", "Up to USD 250,000 per financial year per resident; not for margin or margin calls to overseas exchanges", "rbi.org.in (LRS master direction)"),
            ("TCS on LRS", "Tax collected at source on remittances above a yearly threshold", "incometaxindia.gov.in"),
            ("Crypto (VDA) tax", "30% on gains, 1% TDS on transfers, no set-off of losses", "Income Tax Act sections 115BBH, 194S"),
            ("Crypto exchanges", "Must be registered with FIU-IND for anti-money-laundering", "fiuindia.gov.in"),
            ("US pattern day trader", "4+ day trades in 5 business days in a margin account needs USD 25,000 equity", "finra.org (Rule 4210)"),
        ], "Rates, thresholds and rules change; confirm each one on the official page and write the date you checked.", [3.4, 6.4, None], "\\footnotesize"),
        ("bullets", "Notional value: how much one contract controls", [
            "**Notional = price × lot size × multiplier.** It is the market value your one contract is exposed to.",
            "**Margin** is only a deposit (often 10–20% of notional for index futures). Leverage = notional / margin.",
            "A 1% move on a Rs 15 lakh notional is **Rs 15,000**, whatever margin you posted.",
            "Options: notional of the underlying = strike or spot × lot; premium paid is the most a **buyer** can lose; a **seller's** loss is open-ended.",
        ], ("Example", "NIFTY at 24,000 with lot size 75 gives notional 24,000 × 75 = Rs 18 lakh. Lot sizes change: read yours from the Day 2 master.", "up")),
        ("table", "Exposure per contract: how to compute it", ["Contract", "Notional per lot", "Inputs"], [
            ("NIFTY / BANKNIFTY futures", "index × lot size", "yfinance ^NSEI / ^NSEBANK, Day 2 lot size"),
            ("USDINR futures", "USD/INR × USD 1,000", "yfinance USDINR=X"),
            ("MCX gold (1 kg)", "Rs per 10 g × 100", "approx. COMEX GC=F × USD/INR ÷ 31.1035 × 10 (ignores duty)"),
            ("BTC/USDT perpetual", "price × contract size × USD/INR", "ccxt last price, Day 2 contract size"),
            ("S&P 500 E-mini (reference)", "index × USD 50", "yfinance ^GSPC"),
        ], "The MCX gold figure is an approximation from COMEX; the Day 21 project builds the exact spread.", [3.6, 3.6, None]),
        ("code", "Live coding: exposure table on real prices", """
import yfinance as yf

SYMS = ["^NSEI", "^NSEBANK", "USDINR=X", "GC=F"]
px = {s: yf.Ticker(s).fast_info["last_price"] for s in SYMS}
usdinr = px["USDINR=X"]
gold_10g = px["GC=F"] * usdinr / 31.1035 * 10          # approx. INR per 10 g

rows = [("NIFTY fut", px["^NSEI"], lots["NIFTY"]),
        ("BANKNIFTY fut", px["^NSEBANK"], lots["BANKNIFTY"]),
        ("USDINR fut", usdinr, 1000),
        ("MCX GOLD 1 kg", gold_10g, 100)]
exposure = pd.DataFrame(rows, columns=["contract", "price", "units_per_lot"])
exposure["notional_inr"] = exposure["price"] * exposure["units_per_lot"]
exposure["move_1pct_inr"] = exposure["notional_inr"] * 0.01
""", ["`lots` comes from your Day 2 `contract_specs.csv`; never hard-code it.",
      "`move_1pct_inr` is what a 1% move costs or earns on one lot."]),
        ("cards", "Your personal limits: numbers, not words", [
            ("Capital", "Maximum capital for this programme's live phase, e.g. **Rs 50,000**. Never borrowed money.", "up"),
            ("Loss limits", "Max loss per day, e.g. **1.5% of capital**; per trade, e.g. **0.5%**; stop trading for the week after **4%**.", "gold"),
            ("Banned products", "What you will **not** trade, e.g. naked option selling, crypto leverage above 2×, illiquid stock options.", "down"),
        ], "These numbers go into `compliance.md` and, on Day 25, into the risk engine that blocks orders breaking them."),
        ("code", "Secrets: API keys live in .env, never in git", """
# .env  (git-ignored; never commit)
UPSTOX_API_KEY=xxxxxxxx
UPSTOX_API_SECRET=xxxxxxxx

# load it in Python
import os
from pathlib import Path

for line in Path(".env").read_text().splitlines():
    if line.strip() and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip())

# check git ignores it (prints .env if ignored)
#   git check-ignore -v .env
""", ["Leaked a key? **Revoke it at the broker immediately**; deleting the commit is not enough.",
      "CI in this repository fails if a `.env` file is committed."], "Python"),
        ("quiz", ("notional", "NIFTY is at 24,000 and the lot size is 75. A 1% fall happens. What is the loss on one long futures lot?",
                  ["Rs 240", "Rs 1,800", "Rs 18,000", "Rs 1,80,000"], 3,
                  "Notional = 24,000 × 75 = Rs 18,00,000; 1% of that is **Rs 18,000**, regardless of the margin you posted.")),
        ("quiz", ("rules", "Under India's crypto tax rules, what happens to a loss on one crypto trade?",
                  ["Set off against salary income", "Set off against other crypto gains", "Cannot be set off against other income or gains", "Carried forward 8 years"], 3,
                  "Gains on virtual digital assets are taxed at 30% and **losses cannot be set off** against other income or other VDA gains. Confirm the current rules with a tax professional.")),
    ],
    "notebook": [
        ("md", "## 1 · Lot sizes from Day 2\n\nRead lot sizes from your Day 2 `contract_specs.csv`. If it is missing, rebuild it from the live master; never type lot sizes by hand."),
        ("code", """from algolab import data

spec_file = ROOT / "submissions" / "day02" / "contract_specs.csv"
if spec_file.exists():
    specs = pd.read_csv(spec_file)
else:
    master, src = data.upstox_instruments()
    sources.append(src)
    fut = master[master["segment"].eq("NSE_FO") & master["instrument_type"].eq("FUT")]
    specs = fut[fut["name"].isin(["NIFTY", "BANKNIFTY"])][["name", "lot_size"]].drop_duplicates("name")

lots = specs[specs["name"].isin(["NIFTY", "BANKNIFTY"])].drop_duplicates("name").set_index("name")["lot_size"].to_dict()
lots"""),
        ("md", "## 2 · Latest prices\n\nyfinance gives delayed quotes; ccxt gives BTC in real time."),
        ("code", """import yfinance as yf

px = {}
for s in ["^NSEI", "^NSEBANK", "USDINR=X", "GC=F", "^GSPC"]:
    px[s] = float(yf.Ticker(s).fast_info["last_price"])
sources.append(provenance.source("yfinance", "delayed", list(px), len(px), "Ticker.fast_info last_price"))
px"""),
        ("code", """import ccxt

btc_price, contract_size = None, 0.001      # contract size: use your Day 2 value
for name in ["binance", "okx", "kraken"]:
    try:
        ex = getattr(ccxt, name)({"enableRateLimit": True})
        sym = "BTC/USDT" if name != "kraken" else "BTC/USD"
        btc_price = float(ex.fetch_ticker(sym)["last"])
        sources.append(provenance.source(f"ccxt:{name}", "realtime", [sym], 1, "fetch_ticker"))
        break
    except Exception as e:
        print(name, type(e).__name__)
btc_price"""),
        ("md", "## 3 · Notional per lot in rupees\n\nNotional = price × units per lot. MCX gold is approximated from COMEX (USD per troy ounce) × USD/INR ÷ 31.1035 g per ounce × 10, which ignores import duty and the MCX premium."),
        ("code", """usdinr = px["USDINR=X"]
gold_10g = px["GC=F"] * usdinr / 31.1035 * 10

rows = [("NIFTY futures", px["^NSEI"], lots.get("NIFTY")),
        ("BANKNIFTY futures", px["^NSEBANK"], lots.get("BANKNIFTY")),
        ("USDINR futures", usdinr, 1000),
        ("MCX GOLD (1 kg, approx.)", gold_10g, 100),
        ("S&P 500 E-mini (USD 50 x index)", px["^GSPC"] * usdinr, 50)]
if btc_price:
    rows.append(("BTC perpetual (per contract)", btc_price * usdinr, contract_size))

exposure = pd.DataFrame(rows, columns=["contract", "price_inr", "units_per_lot"]).dropna()
exposure["notional_inr"] = exposure["price_inr"] * exposure["units_per_lot"]
exposure["move_1pct_inr"] = 0.01 * exposure["notional_inr"]
exposure.round(0)"""),
        ("md", "## 4 · Leverage and what one lot means for your capital\n\nAssume index-futures margin of about 12% of notional (check your broker's margin calculator for the real figure)."),
        ("code", """CAPITAL = 50_000          # your number
MARGIN_PCT = 0.12          # assumption: check your broker

exposure["margin_est_inr"] = MARGIN_PCT * exposure["notional_inr"]
exposure["leverage_x"] = exposure["notional_inr"] / exposure["margin_est_inr"]
exposure["one_lot_pct_of_capital"] = 100 * exposure["notional_inr"] / CAPITAL
exposure[["contract", "notional_inr", "margin_est_inr", "leverage_x", "one_lot_pct_of_capital"]].round(1)"""),
        ("md", "## 5 · Position size from a stop-loss\n\nRisk per trade = capital × risk %. Lots = risk ÷ (stop distance × units per lot), rounded **down**. If the answer is 0, the contract is too big for your account."),
        ("code", """def lots_for_risk(capital: float, risk_pct: float, stop_points: float, units_per_lot: float) -> int:
    risk_rupees = capital * risk_pct
    return int(risk_rupees // (stop_points * units_per_lot))


for stop in [20, 50, 100]:
    print(f"NIFTY stop {stop:>3} points -> lots: {lots_for_risk(CAPITAL, 0.005, stop, lots.get('NIFTY', 75))}")"""),
        ("md", "## 6 · Secrets check\n\n`git check-ignore -v .env` prints the ignore rule if `.env` is safe. CI also fails if `.env` is committed."),
        ("code", """import subprocess

res = subprocess.run(["git", "check-ignore", "-v", ".env"], cwd=ROOT, capture_output=True, text=True)
print(res.stdout.strip() or "WARNING: .env is NOT ignored - add it to .gitignore before creating it")"""),
        ("code", """exposure.to_csv(OUT / "exposure.csv", index=False)
path = provenance.write(3, sources, OUT)
print("saved", OUT / "exposure.csv", "and", path)"""),
    ],
    "nb_summary": "lot sizes from Day 2, live prices (yfinance + ccxt), notional per lot in rupees, leverage, position size from a stop-loss, `.env` check, `exposure.csv`",
    "your_turn": ["Write `submissions/day03/compliance.md`: every rule from the slides with its official link and the date you checked it.",
                  "Add your personal limits as numbers: max capital, max loss per day, max loss per trade, and products you will not trade.",
                  "Move the exposure code into `submissions/day03/exposure.py`.",
                  "Confirm `.env` is git-ignored, run `pytest -q` and push on branch `day-03`."],
    "takeaways": ["Rules first: a strategy that breaks a rule gets switched off, whatever its returns.",
                  "Every rule in `compliance.md` needs an official link and the date you checked it.",
                  "Notional = price × lot × multiplier; margin is a deposit, not your risk.",
                  "Size positions from a stop-loss and a fixed % of capital; round down.",
                  "API keys live only in `.env`; a leaked key must be revoked at once."],
    "next": "Day 04 · Broker and exchange APIs.",
    "hw_time": ["1 h", "1.5–2 h", "2 h"],
    "homework": [
        ("Level 1 · Foundation", 30, "Everyone", "compliance file and limits",
         "Write the document a broker or auditor would ask for.",
         ["`compliance.md` with at least 6 rules (SEBI algo framework, RBI LRS, TCS, crypto tax, FIU registration, US PDT), each with an official link and the date checked.",
          "Your personal limits table: capital, max loss per day, per trade, per week, and at least 3 banned products, all as numbers.",
          "`homework/limits.yaml` holding the same limits in machine-readable form."],
         [("Six rules with official links and dates", 15), ("Numeric limits, consistent across files", 10), ("Clear writing", 5)],
         "Prefer the regulator's own page (sebi.gov.in, rbi.org.in, incometaxindia.gov.in, finra.org) over news articles."),
        ("Level 2 · Intermediate", 40, "Everyone who finishes Level 1", "an exposure and sizing tool",
         "Turn the notebook into a tested function.",
         ["`homework/exposure.py`: `notional(price, units_per_lot, multiplier=1)` and `lots_for_risk(capital, risk_pct, stop_points, units_per_lot)`.",
          "Tests: at least six asserts including edge cases (zero stop raises `ValueError`, result rounded down, never negative).",
          "Use live prices and Day 2 lot sizes to produce `homework/sizing.csv`: for each contract, lots allowed at 0.5% risk with stops of 0.5%, 1% and 2% of price."],
         [("Correct, tested functions", 20), ("Real-data sizing table", 15), ("Edge cases handled", 5)],
         "Express the stop as a fraction of price, then stop_points = stop_pct × price."),
        ("Level 3 · Advanced", 30, "Stretch goal", "is one lot too big for you?",
         "Use history to see what a bad day costs.",
         ["Download 3 years of daily NIFTY, BANKNIFTY, gold (GC=F) and USD/INR closes.",
          "For one lot of each, compute the rupee P&L distribution of daily moves and its 1st percentile (a 1-in-100-day loss).",
          "Compare that loss with your daily loss limit; write 6 lines in `REPORT.md` on which contracts you cannot trade even with one lot."],
         [("Correct P&L distribution on real data", 10), ("Clear chart and percentile table", 10), ("Honest conclusion", 10)],
         "Rupee P&L per lot = daily return × price × units per lot; use today's lot size and state that limitation."),
    ],
    "interview": [
        (0, "What is notional value?", "The market value a position is exposed to: price × lot size × multiplier. It, not the margin, determines how much you gain or lose per percent move."),
        (0, "What is margin in futures trading?", "A deposit the broker and exchange require to open and hold a position, a fraction of notional. Losses beyond it must be topped up."),
        (0, "What is leverage?", "Notional divided by the capital or margin used. With 8× leverage, a 1% adverse move costs 8% of the margin."),
        (0, "Why must API keys never be committed to git?", "Anyone who can read the repository or its history could trade or withdraw with your account. Deleting the commit does not remove copies; the key must be revoked."),
        (0, "What is the RBI Liberalised Remittance Scheme limit for individuals?", "USD 250,000 per financial year per resident individual, for permitted current and capital account transactions. It cannot be used for margin or margin calls to overseas exchanges."),
        (0, "How are crypto gains taxed in India?", "At 30% on gains from virtual digital assets, with 1% TDS on transfers above a threshold and no set-off of losses. Check current rules with a tax professional."),
        (0, "What is the US pattern-day-trader rule?", "Under FINRA rules, a margin-account customer making four or more day trades within five business days is a pattern day trader and must keep at least USD 25,000 equity."),
        (1, "Why does SEBI require algo orders to carry an identifier?", "So the exchange and broker can trace which algorithm sent each order, monitor its behaviour, and switch it off if it misbehaves."),
        (1, "What is the difference between a white-box and a black-box algo under SEBI's framework?", "A white-box algo discloses its logic; a black-box algo does not. Providers of black-box algos must be SEBI-registered research analysts and maintain research reports."),
        (1, "Compute the notional of one USDINR futures lot when USD/INR is 86.2.", "USD 1,000 × 86.2 = Rs 86,200."),
        (1, "How do you size a position from a stop-loss?", "Risk in rupees = capital × risk %; loss per lot at the stop = stop distance × units per lot; lots = floor(risk ÷ loss per lot). If zero, do not trade that contract."),
        (1, "An option buyer pays Rs 120 premium on a lot of 75. What is the maximum loss?", "Rs 120 × 75 = Rs 9,000 plus costs. A seller of the same option faces an open-ended loss."),
        (1, "How would you load secrets from a .env file without committing it?", "Keep `.env` in `.gitignore`, load it at runtime into environment variables (python-dotenv or a small parser), read keys with `os.environ`, and commit only a `.env.example` with placeholder names."),
        (1, "Why approximate MCX gold from COMEX only as a first step?", "MCX prices include import duty, local premium or discount and the rupee rate; the simple conversion ignores duty and basis, so it is only an estimate of notional."),
        (2, "Design a pre-trade risk check for retail algo orders.", "Before sending: validate the instrument and lot multiple, tick-valid price, price within bands, quantity within freeze limits, notional and margin within limits, daily loss limit not breached, product not on the banned list, and a kill switch. Log every rejection."),
        (2, "Your key was pushed to a public repo 10 minutes ago. What do you do?", "Revoke and rotate the key at the broker at once, check account activity, remove the file and rewrite history if needed, add secret scanning and a pre-commit hook, and record the incident."),
        (2, "How should a compliance document stay correct over time?", "Each rule links to the official source with a checked-on date, owners review it on a schedule and after every circular, and the code reads limits from one config file that changes only through reviewed commits."),
        (2, "Why is notional exposure a better risk measure than margin for a multi-asset book?", "Margin rules differ by venue and change; notional (in one currency) shows the true sensitivity to price moves and lets you add exposures across markets. Combine it with volatility for risk."),
        (2, "How would you compare risk across NIFTY, gold, USD/INR and BTC positions?", "Convert notional to rupees, multiply by each asset's daily volatility to get rupee volatility per lot, and aggregate with correlations (Day 25 risk engine)."),
        (2, "A client wants an algo that buys deep out-of-the-money options every expiry. Which rules and risks do you raise?", "Suitability and loss statistics (most F&O traders lose), premium decay, liquidity and slippage, SEBI algo registration and tagging through the broker, and position limits; document the risk in writing."),
        (3, "NIFTY daily volatility is about 1%. Roughly what one-day loss on one lot (notional Rs 18 lakh) is exceeded on 1 day in 20?", "A 1-in-20 one-sided move is about 1.65 σ, so 1.65 × 1% × 18 lakh ≈ Rs 29,700. Fat tails make the real figure larger."),
        (3, "You may lose 1.5% of Rs 50,000 a day. Can you hold one NIFTY lot overnight?", "Daily limit Rs 750. A 1σ day (about Rs 18,000 on one lot) is 24 times the limit, so no. The account is too small for index futures; use smaller instruments or paper trade."),
        (3, "If 93% of traders lose in a year, what is the chance at least one of 5 random traders made money?", "1 − 0.93^5 ≈ 1 − 0.696 = 0.30, about 30%, assuming independence."),
        (3, "A strategy risks 0.5% per trade and loses 10 trades in a row. What fraction of capital is left?", "0.995^10 ≈ 0.951, about 95.1%: fixed-fraction sizing shrinks losses as capital falls."),
        (3, "Leverage 10×, daily volatility 1%. What is the daily volatility of your margin account?", "About 10%: a 1σ move changes equity by 10% of the margin."),
    ],
}
