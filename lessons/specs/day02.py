"""Day 02 lesson spec: contract specifications from live instrument masters."""

SPEC = {
    "day": 2,
    "slug": "Contract_Specifications",
    "short": "Contract specifications",
    "kicker": "WEEK 1 · FOUNDATIONS · DAY 02 OF 30",
    "title1": "Contract",
    "title2": "specifications",
    "subtitle": "Read specs from live instrument masters, not from memory",
    "plan": [("What a contract spec is and why it decides P&L", "10 min"),
             ("Futures, options, currency, commodity and perpetual specs", "20 min"),
             ("Instrument masters: Upstox public file, broker masters", "15 min"),
             ("Live coding: filter the master, build one spec table", "30 min"),
             ("Crypto perpetual specs with ccxt; lab brief", "15 min")],
    "outcomes": ["Name the seven fields every contract spec has and what each one changes",
                 "Download a real instrument master and filter it with pandas",
                 "Find the current-month NIFTY, BANKNIFTY, USDINR, gold and silver contracts",
                 "Read a BTC perpetual's contract size, tick size and leverage limits via ccxt",
                 "Compute tick value and spot a spec that changed"],
    "slides": [
        ("bullets", "What is a contract specification?", [
            "The exchange's **rule sheet** for one tradable instrument.",
            "It fixes: **lot size** (units per contract), **tick size** (smallest price step), **expiry**, **settlement** (cash or physical), **trading hours**, **price bands** and **margin**.",
            "Your position size, P&L per tick, rollover dates and risk limits all come from it.",
            "Specs **change**: SEBI and exchanges revise lot sizes, expiries and ticks by circular.",
        ], ("Golden rule", "Never hard-code a lot size from a blog or a textbook. Read it from today's instrument master and store the fetch date.", "gold")),
        ("table", "The seven fields that decide your P&L", ["Field", "Meaning", "Why it matters"], [
            ("Lot size", "units per contract", "position size, notional, margin"),
            ("Tick size", "smallest price step", "P&L per tick, slippage floor"),
            ("Expiry", "last trading day", "roll dates, time decay"),
            ("Instrument type", "FUT, CE, PE, perpetual", "pay-off shape, Greeks"),
            ("Settlement", "cash or physical delivery", "close before expiry or deliver"),
            ("Strike", "option exercise price", "moneyness, Greeks"),
            ("Multiplier / contract size", "value of one point", "notional = price × lot × multiplier"),
        ], "Plus trading hours, price bands, freeze quantity (maximum order size) and margin, which you will meet on Days 3 and 4.", [3.0, 4.0, None]),
        ("table", "Spec examples across our five markets", ["Contract", "Exchange", "Unit", "Settlement", "Expiry rule"], [
            ("NIFTY / BANKNIFTY futures", "NSE F&O", "index points × lot", "cash", "monthly; check current calendar"),
            ("NIFTY options", "NSE F&O", "premium × lot", "cash", "weekly and monthly"),
            ("USDINR futures", "NSE currency", "USD 1,000 per lot", "cash in INR", "monthly"),
            ("Gold futures", "MCX", "1 kg (GOLD), 100 g (GOLDM)", "physical / cash, per contract", "bi-monthly series"),
            ("BTC/USDT perpetual", "crypto exchange", "contract size from the API", "USDT margined", "no expiry; funding every 8 h"),
        ], "Lot sizes are deliberately not printed here: read them from the live master in the lab, and record the date.", [3.4, 2.0, 2.9, 2.5, None], "\\footnotesize"),
        ("flow", "Where do specs come from?", [
            ("Exchange", "circulars, contract spec pages"),
            ("Instrument master", "one file, every contract"),
            ("Your loader", "filter, parse, validate"),
            ("Spec table", "CSV + fetch date"),
            ("Strategy & risk", "sizing, rolls, limits"),
        ], "Upstox publishes a public instrument master (no login) with lot size, tick size and expiry for NSE, BSE and MCX."),
        ("code", "Live coding 1: load the instrument master", """
from algolab import data, provenance

master, src = data.upstox_instruments()     # public file, no login
sources.append(src)
print(master.shape)
print(master.columns.tolist())

fo = master[master["segment"].isin(["NSE_FO", "NCD_FO", "MCX_FO"])]
fo["segment"].value_counts()
""", ["`segment` tells you the market: NSE F&O, NSE currency (NCD), MCX.",
      "`expiry` arrives as epoch milliseconds: convert to IST dates.",
      "Print the columns first: vendors rename fields."]),
        ("code", "Live coding 2: pick the current-month contracts", """
def nearest(df, names, types=("FUT",)):
    key = df["name"].str.upper()
    m = key.isin(names) & df["instrument_type"].isin(types)
    x = df[m].copy()
    exp = pd.to_datetime(x["expiry"], unit="ms", utc=True)
    x["expiry"] = exp.dt.tz_convert(IST).dt.date
    x = x[x["expiry"] >= pd.Timestamp.now(IST).date()]
    return x.sort_values("expiry").groupby("name").head(1)

futs = pd.concat([nearest(fo, ["NIFTY", "BANKNIFTY"]),
                  nearest(fo, ["USDINR"]),
                  nearest(fo, ["GOLD", "SILVER"])])
futs[["trading_symbol", "segment", "lot_size", "tick_size", "expiry"]]
""", None),
        ("code", "Live coding 3: a crypto perpetual's spec with ccxt", """
import ccxt

ex = ccxt.binanceusdm({"enableRateLimit": True})   # or okx / kraken futures
ex.load_markets()
m = ex.market("BTC/USDT:USDT")
spec = {"symbol": m["symbol"], "type": m["type"], "linear": m["linear"],
        "contract_size": m["contractSize"], "tick_size": m["precision"]["price"],
        "min_qty": m["limits"]["amount"]["min"],
        "max_leverage": (m["limits"].get("leverage") or {}).get("max")}
spec
""", ["`BTC/USDT:USDT` is ccxt's name for a USDT-margined perpetual.",
      "Linear: P&L in USDT. Inverse contracts pay in BTC.",
      "Leverage limits can depend on position size (tiers)."]),
        ("bullets", "Tick value: what one tick is worth", [
            "**Tick value = tick size × lot size × multiplier.** It is the P&L of a one-tick move on one contract.",
            "It sets the **minimum** cost of crossing the spread and the granularity of your stops.",
            "Check units: some masters store tick size in paise, not rupees. Compare one contract with the exchange's spec page before trusting a whole column.",
            "Write a unit test: one known contract must give the tick value you expect.",
        ], ("Exercise", "From your table, which contract has the largest tick value in rupees? Which has the smallest? Convert BTC's tick value to rupees with today's USD/INR.", "up")),
        ("two", "Specs change: how to stay safe", "What changes", [
            "Lot sizes (SEBI raised minimum index-derivative contract values in 2024)",
            "Weekly expiry days and the number of weekly index expiries",
            "Tick sizes and price bands",
            "Margin rates and freeze quantities",
        ], "What you do", [
            "Fetch the master **every trading day** before the open",
            "Store the fetch date with every spec row",
            "Alert when a lot size or tick size differs from yesterday",
            "Never size a position from a cached constant",
        ]),
        ("quiz", ("tick value", "A futures contract has tick size Rs 0.05 and lot size 75. What is one tick worth on one lot?",
                  ["Rs 0.05", "Rs 3.75", "Rs 75", "Rs 37.50"], 2,
                  "Tick value = 0.05 × 75 = **Rs 3.75** per lot. A 20-tick move on 4 lots is 20 × 3.75 × 4 = Rs 300.")),
        ("quiz", ("data", "The `expiry` column in the master shows 1769680800000. What is it?",
                  ["A strike price in paise", "Epoch milliseconds (UTC)", "A contract ID", "Seconds since 2000"], 2,
                  "It is a Unix timestamp in **milliseconds**: `pd.to_datetime(x, unit=\"ms\", utc=True)` then convert to IST.")),
    ],
    "notebook": [
        ("md", "## 1 · Download the instrument master\n\nUpstox publishes a public master file (no login) listing every NSE, BSE and MCX instrument with its lot size, tick size and expiry. Print the columns first: vendors rename fields."),
        ("code", """from algolab import data

master, src = data.upstox_instruments()
sources.append(src)
print(master.shape)
print(master.columns.tolist())
master.head()"""),
        ("md", "## 2 · Keep only derivatives segments\n\n`NSE_FO` is NSE equity derivatives, `NCD_FO` NSE currency derivatives, `MCX_FO` MCX commodity derivatives."),
        ("code", """fo = master[master["segment"].isin(["NSE_FO", "NCD_FO", "MCX_FO"])].copy()
fo["expiry"] = pd.to_datetime(fo["expiry"], unit="ms", utc=True).dt.tz_convert(IST).dt.date
print(fo["segment"].value_counts())
print(fo["instrument_type"].value_counts().head(10))"""),
        ("md", "## 3 · Current-month contracts\n\nThe nearest expiry on or after today, per underlying. Options: count the strikes available for the nearest expiry."),
        ("code", """TODAY = pd.Timestamp.now(IST).date()


def nearest(df: pd.DataFrame, names: list[str], types=("FUT",)) -> pd.DataFrame:
    key = df["name"].astype(str).str.upper()
    x = df[key.isin(names) & df["instrument_type"].isin(types) & (df["expiry"] >= TODAY)]
    first = x.groupby("name")["expiry"].transform("min")
    return x[x["expiry"] == first]


futs = pd.concat([nearest(fo, ["NIFTY", "BANKNIFTY"]), nearest(fo, ["USDINR"]), nearest(fo, ["GOLD", "SILVER"])])
opts = nearest(fo, ["NIFTY", "BANKNIFTY"], types=("CE", "PE"))
print("futures:", len(futs), " options (nearest expiry):", len(opts))
futs[["trading_symbol", "segment", "instrument_type", "lot_size", "tick_size", "expiry"]]"""),
        ("md", "## 4 · One clean spec table\n\nKeep one row per future plus one representative at-the-money call and put for NIFTY and BANKNIFTY. Add the fetch date."),
        ("code", """cols = ["trading_symbol", "name", "segment", "instrument_type", "lot_size", "tick_size", "expiry", "strike_price"]
cols = [c for c in cols if c in fo.columns]

reps = []
for _und, grp in opts.groupby("name"):
    mid = grp["strike_price"].median()                     # a strike near the middle of the chain
    atm = grp.iloc[(grp["strike_price"] - mid).abs().argsort()[:2]]
    reps.append(atm)
specs = pd.concat([futs, *reps])[cols].reset_index(drop=True)
specs["fetched_on"] = TODAY.isoformat()
specs"""),
        ("md", "## 5 · Crypto perpetual spec via ccxt\n\n`BTC/USDT:USDT` is ccxt's name for a USDT-margined perpetual swap. If Binance is blocked on your network, try `okx` (`BTC/USDT:USDT`) or `krakenfutures`."),
        ("code", """import ccxt

for name in ["binanceusdm", "okx"]:
    try:
        ex = getattr(ccxt, name)({"enableRateLimit": True})
        ex.load_markets()
        m = ex.market("BTC/USDT:USDT")
        lev = (m["limits"].get("leverage") or {}).get("max")
        crypto = {"trading_symbol": m["symbol"], "name": "BTC", "segment": f"{name}:swap",
                  "instrument_type": "PERP", "lot_size": m["contractSize"],
                  "tick_size": m["precision"]["price"], "expiry": None, "max_leverage": lev}
        sources.append(provenance.source(f"ccxt:{name}", "realtime", ["BTC/USDT:USDT"], 1, "load_markets"))
        print(crypto)
        break
    except Exception as e:
        print(name, type(e).__name__, e)"""),
        ("md", "## 6 · Tick value and a sanity check\n\nTick value = tick size × lot size. **Check units** on one contract against the exchange's specification page: some masters store tick size in paise."),
        ("code", """specs = pd.concat([specs, pd.DataFrame([crypto])], ignore_index=True)
specs["tick_value"] = specs["tick_size"] * specs["lot_size"]
specs[["trading_symbol", "lot_size", "tick_size", "tick_value", "expiry"]]"""),
        ("code", """assert len(specs) >= 8, "need at least 8 contracts"
assert specs["segment"].nunique() >= 4, "need 4 asset classes"
specs.to_csv(OUT / "contract_specs.csv", index=False)
path = provenance.write(2, sources, OUT)
print("saved", OUT / "contract_specs.csv", "and", path)"""),
    ],
    "nb_summary": "Upstox public instrument master, current-month NIFTY/BANKNIFTY/USDINR/GOLD/SILVER contracts, ATM options, BTC perpetual spec via ccxt, tick values, `contract_specs.csv`",
    "your_turn": ["Move the code into `submissions/day02/contract_specs.py` so it runs end to end.",
                  "In `REPORT.md`, list any spec that differs from what a textbook or website says, with today's date.",
                  "Which contract has the largest tick value in rupees? Convert BTC's tick value using today's USD/INR.",
                  "Run `pytest -q` and push on branch `day-02`."],
    "takeaways": ["A contract spec decides position size, P&L per tick, roll dates and margin.",
                  "Read specs from the **live instrument master** every trading day; store the fetch date.",
                  "Tick value = tick size × lot size × multiplier; check units on one known contract.",
                  "Perpetuals have no expiry but have funding, contract size and leverage tiers.",
                  "Specs change by circular: alert on any difference from yesterday."],
    "next": "Day 03 · Regulation, compliance and exposure per contract.",
    "hw_time": ["1 h", "1.5–2 h", "2–3 h"],
    "homework": [
        ("Level 1 · Foundation", 30, "Everyone", "a validated spec loader",
         "Turn the notebook into a reusable loader with tests.",
         ["`homework/specs.py`: `load_specs(names, segments) -> DataFrame` returning symbol, segment, type, lot size, tick size, expiry (as dates) and fetch date.",
          "`tests/test_day02_specs.py`: at least five asserts on a small saved sample of the **real** master (save 50 rows to `homework/master_sample.csv`): expiry parsed as dates, lot size positive integers, tick size positive, no duplicate symbols.",
          "In `REPORT.md`: 3 lines on which fields you validate and why."],
         [("Loader returns the right columns and dtypes", 10), ("Five meaningful tests on real sample data", 10), ("Clear explanation", 10)],
         "`pd.to_datetime(s, unit=\"ms\", utc=True).dt.tz_convert(\"Asia/Kolkata\").dt.date` converts the expiry column."),
        ("Level 2 · Intermediate", 40, "Everyone who finishes Level 1", "an expiry calendar and spec-change alert",
         "Build the tools a desk uses every morning.",
         ["List every NIFTY and BANKNIFTY expiry date in the master for the next three months; save `homework/expiry_calendar.csv` and plot it as a timeline.",
          "Write `diff_specs(old, new)` that compares two saved spec tables and reports changed lot sizes, tick sizes or new and removed contracts.",
          "Fetch the master on two different days (or use the Day 2 file and today's), run `diff_specs`, and paste the result in `REPORT.md`."],
         [("Correct expiry calendar from real data", 15), ("`diff_specs` catches lot, tick and contract changes", 15), ("Real two-day comparison reported", 10)],
         "Merge on `trading_symbol` with `indicator=True` to find added and removed contracts."),
        ("Level 3 · Advanced", 30, "Stretch goal", "the option chain's shape",
         "Use the master to describe the NIFTY option chain for the nearest expiry.",
         ["Count strikes per expiry and the strike spacing (step between strikes) for NIFTY and BANKNIFTY.",
          "Plot the number of listed strikes against distance from the median strike.",
          "Compare the BTC perpetual's tick value in rupees with NIFTY futures' tick value; explain in 5 lines what that means for stop placement and slippage."],
         [("Correct strike counts and spacing", 10), ("Clear chart", 10), ("Insightful comparison", 10)],
         "`np.diff(np.sort(strikes))` gives the spacing; its mode is the standard strike step."),
    ],
    "interview": [
        (0, "What is a lot size, and why do exchanges set it?", "The number of units in one contract. It sets the minimum trade size and the notional value per contract; exchanges and SEBI use it to keep derivatives above a minimum contract value and to control retail risk."),
        (0, "What is a tick size?", "The smallest allowed price change. A price can only move in multiples of it, so it sets the minimum P&L step and the smallest possible spread."),
        (0, "Futures vs options: which one gives the right, but not the obligation?", "Options. The buyer of a call or put has the right to buy or sell at the strike; a futures position is an obligation for both sides."),
        (0, "What is cash settlement?", "At expiry the contract is closed at the final settlement price and only the difference is paid in cash; no underlying asset is delivered. NIFTY options and futures are cash-settled."),
        (0, "What is a perpetual swap?", "A crypto derivative with no expiry. Its price is kept near spot by a funding payment exchanged between longs and shorts every few hours."),
        (0, "What is an instrument master?", "A file or API listing every tradable contract with its identifiers and specs (symbol, token, lot size, tick size, expiry, strike, type). Trading systems load it daily."),
        (0, "Why store the fetch date with each spec?", "Specs change. With the date you can reproduce an old backtest, audit a trade and detect changes."),
        (1, "How do you compute the tick value of a futures contract?", "Tick size × lot size × multiplier (if prices are quoted per unit and the multiplier is 1, just tick size × lot size). Check the units of tick size first."),
        (1, "The master stores expiry as 1769680800000. Convert it to an IST date in pandas.", "`pd.to_datetime(x, unit=\"ms\", utc=True).tz_convert(\"Asia/Kolkata\").date()`."),
        (1, "How do you find the current-month future for each underlying?", "Filter type FUT and expiry on or after today, then take the minimum expiry per underlying (groupby + transform(\"min\"), or sort and take the first row)."),
        (1, "Your backtest uses a constant lot size from 2023. What can go wrong?", "Lot sizes change. Position sizes, notional, margin and P&L will be wrong for periods after the change; use the lot size in force on each date."),
        (1, "What is the difference between linear and inverse perpetuals?", "Linear contracts are margined and settled in the quote currency (USDT), so P&L is linear in price. Inverse contracts are margined in the base coin (BTC), so P&L in USD is non-linear."),
        (1, "How would you detect that a lot size changed overnight?", "Store yesterday's spec table, merge with today's on symbol, compare lot and tick columns, and alert on differences or added and removed contracts."),
        (1, "Why might a vendor's tick size differ from the exchange's page?", "Different units (paise versus rupees), a stale file, or a recent change. Validate one known contract before trusting the column."),
        (1, "What is freeze quantity?", "The maximum quantity allowed in a single order for a contract; larger orders must be split. It matters for execution algorithms."),
        (2, "Design a daily job that keeps contract specs correct for a multi-asset system.", "Before the open: download each venue's master, validate schema and ranges, diff against yesterday, alert and block trading on unexplained changes, store versioned tables with the fetch date, and expose specs through one function used by sizing, risk and order code."),
        (2, "A strategy trades NIFTY weekly options. Which spec fields does it need, and when?", "Lot size and tick size for sizing and orders; expiry dates for roll and Greeks; strikes and strike step for selection; freeze quantity for order splitting; trading hours and price bands for order validity; all refreshed daily."),
        (2, "How do you compare the risk of one NIFTY future and one BTC perpetual contract?", "Convert both to the same currency notional (price × lot × multiplier, BTC in rupees via USD/INR), then compare notional, tick value and daily volatility per contract."),
        (2, "How should an order router handle a price that is not a multiple of the tick size?", "Round it to a valid tick in the conservative direction (down for buys, up for sells) or reject it; never send an invalid price."),
        (2, "Why are physically settled commodity futures dangerous to hold into expiry for a retail algo?", "You may be obliged to take or make delivery, with extra margin, storage and logistics. Systems must close or roll before the delivery period."),
        (2, "What is a continuous futures series, and why does it need the spec table?", "A series stitched from successive contracts. You need the expiry dates to know when to roll and the specs to adjust prices (difference or ratio) at each roll."),
        (3, "A contract has tick 0.05 and lot 75. Price moves 120 ticks against your 3 lots. What is the loss?", "Tick value 0.05 × 75 = Rs 3.75; loss = 120 × 3.75 × 3 = Rs 1,350."),
        (3, "Roughly how many strikes does an option chain have if strikes span ±10% around 24,000 with a 50-point step?", "Range 2,400 × 2 = 4,800 points; 4,800 / 50 = 96 intervals, so about 97 strikes per option type, about 194 calls and puts."),
        (3, "If 1% of contracts in a master change specs per month, what is the chance a 20-contract portfolio sees at least one change in a month?", "1 − 0.99^20 ≈ 1 − 0.818 = 0.18, about 18% (assuming independence)."),
        (3, "BTC tick 0.1 USDT, contract size 0.001 BTC, USD/INR 86. What is one tick worth in rupees per contract?", "For a linear contract, tick value = 0.1 × 0.001 = 0.0001 USDT ≈ Rs 0.0086. Tiny ticks are why crypto position sizes use many contracts."),
    ],
}
