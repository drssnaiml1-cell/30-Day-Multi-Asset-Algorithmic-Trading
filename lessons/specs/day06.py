"""Day 06 lesson spec: performance and risk metrics (Project P1 done)."""

SPEC = {
    "day": 6,
    "slug": "Performance_and_Risk_Metrics",
    "short": "Performance and risk metrics",
    "kicker": "WEEK 1 · FOUNDATIONS · DAY 06 OF 30 · PROJECT P1",
    "title1": "Performance and",
    "title2": "risk metrics",
    "subtitle": "Measure markets the way risk desks do",
    "plan": [("Returns: simple, log, annualised", "15 min"),
             ("Volatility, Sharpe, Sortino", "20 min"),
             ("Drawdown, Calmar, VaR and Expected Shortfall", "20 min"),
             ("Live coding: metrics table and correlations", "25 min"),
             ("Tests, pitfalls, lab brief", "10 min")],
    "outcomes": ["Compute simple and log returns and annualise them correctly (252 vs 365)",
                 "Compute CAGR, volatility, Sharpe, Sortino, max drawdown, Calmar, VaR and ES",
                 "Report when the worst drawdown started and ended",
                 "Build a correlation matrix across five markets on aligned dates",
                 "Run and extend the metric tests in `tests/test_metrics.py`"],
    "slides": [
        ("table", "Returns and annualisation", ["Quantity", "Formula", "Note"], [
            ("Simple return", "r = P_t / P_(t−1) − 1", "adds across assets in a portfolio"),
            ("Log return", "ln(P_t / P_(t−1))", "adds across time"),
            ("CAGR", "(Π(1 + r))^(N/n) − 1", "N = periods per year, n = observations"),
            ("Annual volatility", "std(r) × √N", "N = 252 for markets, 365 for crypto"),
            ("Equity curve", "Π(1 + r)", "growth of Rs 1"),
        ], "Mixing 252 and 365 is a classic bug: crypto trades every day, NSE about 250 days a year.", [3.2, 4.4, None]),
        ("table", "Risk-adjusted performance", ["Metric", "Formula", "Reads as"], [
            ("Sharpe", "mean(r − r_f) / std(r) × √N", "return per unit of total volatility"),
            ("Sortino", "mean(r − r_f) / downside std × √N", "only bad volatility is penalised"),
            ("Max drawdown", "min(equity / running peak − 1)", "worst peak-to-trough loss"),
            ("Calmar", "CAGR / |max drawdown|", "return per unit of worst pain"),
            ("VaR 95%", "5th percentile of daily returns", "a bad day you see once a month"),
            ("Expected Shortfall 95%", "mean of returns below VaR", "how bad the bad days are"),
        ], "All are in `src/algolab/metrics.py`; `summary(returns, periods)` returns them together.", [3.6, 4.6, None]),
        ("bullets", "Drawdown: the metric traders feel", [
            "**Drawdown(t) = equity(t) / max(equity up to t) − 1.**",
            "Max drawdown has a **peak date**, a **trough date** and a **recovery date** (if any): report all three.",
            "Time under water often hurts more than depth: a 35% drawdown that takes 3 years to recover is a career risk.",
            "Recovery needs more than the loss: −50% needs **+100%** to get back.",
        ], ("Recovery maths", "Loss L needs a gain of L / (1 − L): −10% → +11.1%, −20% → +25%, −50% → +100%.", "down")),
        ("code", "Live coding 1: one metrics table for five markets", """
from algolab import metrics

SERIES = {"NIFTY 50": "^NSEI", "S&P 500": "^GSPC", "Gold": "GC=F",
          "USD/INR": "USDINR=X", "Bitcoin": "BTC/USDT"}
rows = {}
for name, sym in SERIES.items():
    px = load_close(sym)                     # from your Day 5 DuckDB
    r = metrics.to_returns(px)
    rows[name] = metrics.summary(r, periods=365 if sym.endswith("USDT") else 252)
table = pd.DataFrame(rows).T
table[["CAGR", "AnnVol", "Sharpe", "Sortino", "MaxDD", "Calmar", "VaR95", "ES95"]]
""", ["Annualise crypto with 365 periods, markets with 252.",
      "`MaxDD_peak` and `MaxDD_trough` give the drawdown dates."]),
        ("code", "Live coding 2: correlations on aligned dates", """
rets = pd.DataFrame({n: metrics.to_returns(load_close(s))
                     for n, s in SERIES.items()})
common = rets.dropna()                       # only dates where all five traded
corr = common.corr()

import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(corr, vmin=-1, vmax=1, cmap="RdYlGn")
ax.set_xticks(range(5), corr.columns, rotation=45, ha="right")
ax.set_yticks(range(5), corr.index)
for i in range(5):
    for j in range(5):
        ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center")
fig.colorbar(im)
fig.savefig(OUT / "correlation.png", dpi=150, bbox_inches="tight")
""", ["Returns first, then align: never compute returns across a forward-filled weekend."]),
        ("two", "Pitfalls that fool beginners", "Calculation traps", [
            "Annualising crypto with 252 days (or NSE with 365)",
            "Computing returns after forward-filling missing days",
            "Mixing simple and log returns in one formula",
            "Using population std (ddof=0) in one place and sample std in another",
        ], "Interpretation traps", [
            "A high Sharpe over 1 year is mostly noise",
            "Correlations jump towards 1 in a crisis",
            "VaR says nothing about how bad the tail is: report ES too",
            "Past drawdown is a floor, not a ceiling, for future drawdown",
        ]),
        ("code", "Tests keep metrics honest", """
# tests/test_metrics.py (already in the repository)
def test_max_drawdown_and_dates():
    idx = pd.date_range("2026-01-01", periods=5)
    r = pd.Series([0.10, -0.20, -0.10, 0.05, 0.30], index=idx)
    mdd, peak, trough = m.max_drawdown(r)
    assert mdd == pytest.approx(0.8 * 0.9 - 1)
    assert peak == idx[0] and trough == idx[2]

# run them
#   pytest -q tests/test_metrics.py
""", ["Tests use tiny hand-made return series with known answers: these are **checks of the formula**, not market data.",
      "Add a test for every metric you change."]),
        ("quiz", ("drawdown", "A strategy falls 40% from its peak. What gain does it need to recover?",
                  ["40%", "50%", "66.7%", "80%"], 3,
                  "Gain needed = 0.40 / (1 − 0.40) = **66.7%**. Losses hurt more than equal gains help.")),
        ("quiz", ("annualisation", "Daily Bitcoin returns have a standard deviation of 3%. What is the annualised volatility?",
                  ["3% × √252 ≈ 47.6%", "3% × √365 ≈ 57.3%", "3% × 365 ≈ 1,095%", "3% × 12 = 36%"], 2,
                  "Crypto trades every day, so use **√365**: 0.03 × 19.1 ≈ 57.3%.")),
    ],
    "notebook": [
        ("md", "## 1 · Load closes from your Day 5 database\n\nIf the database is missing, the loader falls back to a direct download (and records it in provenance)."),
        ("code", """from algolab import metrics

DB = ROOT / "data" / "market.duckdb"
SERIES = {"NIFTY 50": "^NSEI", "S&P 500": "^GSPC", "Gold": "GC=F", "USD/INR": "USDINR=X", "Bitcoin": "BTC/USDT"}
START = (pd.Timestamp.now(IST) - pd.DateOffset(years=3)).strftime("%Y-%m-%d")


def load_close(sym: str) -> pd.Series:
    if DB.exists():
        import duckdb
        with duckdb.connect(str(DB), read_only=True) as con:
            df = con.execute("SELECT date, close FROM prices WHERE symbol = ? ORDER BY date", [sym]).df()
        if len(df):
            return df.set_index(pd.to_datetime(df["date"]))["close"].rename(sym)
    if sym.endswith("USDT"):
        from algolab import data
        df, src = data.crypto_ohlcv(sym, timeframe="1d", limit=1000)
        sources.append(src)
        s = df["close"]
        s.index = s.index.tz_localize(None).normalize()
        return s.rename(sym)
    import yfinance as yf
    df = yf.download(sym, start=START, interval="1d", auto_adjust=True, progress=False)
    sources.append(provenance.source("yfinance", "delayed", [sym], len(df), "download 1d"))
    close = df["Close"]
    return (close.iloc[:, 0] if isinstance(close, pd.DataFrame) else close).rename(sym)


closes = {name: load_close(sym) for name, sym in SERIES.items()}
if DB.exists():
    sources.append(provenance.source("day05-duckdb", "delayed", list(SERIES.values()),
                                     sum(map(len, closes.values())), "data/market.duckdb (Day 5 pipeline)"))
{k: (v.index.min().date(), v.index.max().date(), len(v)) for k, v in closes.items()}"""),
        ("md", "## 2 · Metrics table\n\nCrypto is annualised with 365 periods, everything else with 252."),
        ("code", """rows = {}
for name, sym in SERIES.items():
    r = metrics.to_returns(closes[name])
    rows[name] = metrics.summary(r, periods=365 if sym.endswith("USDT") else 252)
table = pd.DataFrame(rows).T
num = ["CAGR", "AnnVol", "Sharpe", "Sortino", "MaxDD", "Calmar", "VaR95", "ES95"]
table[num] = table[num].astype(float)
table[num].round(3)"""),
        ("code", """dd = table[["MaxDD", "MaxDD_peak", "MaxDD_trough"]].copy()
dd["peak"] = pd.to_datetime(dd["MaxDD_peak"]).dt.date
dd["trough"] = pd.to_datetime(dd["MaxDD_trough"]).dt.date
dd["days_peak_to_trough"] = (pd.to_datetime(dd["MaxDD_trough"]) - pd.to_datetime(dd["MaxDD_peak"])).dt.days
worst = dd["MaxDD"].astype(float).idxmin()
print(f"Worst drawdown: {worst} {dd.loc[worst, 'MaxDD']:.1%} from {dd.loc[worst, 'peak']} to {dd.loc[worst, 'trough']}")
dd[["MaxDD", "peak", "trough", "days_peak_to_trough"]]"""),
        ("md", "## 3 · Equity curves and drawdowns"),
        ("code", """import matplotlib.pyplot as plt

fig, (a1, a2) = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
for name in SERIES:
    r = metrics.to_returns(closes[name])
    a1.plot(metrics.equity_curve(r), label=name, lw=1.4)
    a2.plot(metrics.drawdown(r), label=name, lw=1.0)
a1.set_title("Growth of 1 (log scale)")
a1.set_yscale("log")
a1.legend(ncol=5, fontsize=8)
a2.set_title("Drawdown")
a2.yaxis.set_major_formatter(plt.matplotlib.ticker.PercentFormatter(1.0))
fig.tight_layout()
fig.savefig(OUT / "equity_drawdown.png", dpi=150)"""),
        ("md", "## 4 · Correlation matrix on aligned dates\n\nCompute returns per market first, then keep only dates where all five traded."),
        ("code", """rets = pd.DataFrame({n: metrics.to_returns(s) for n, s in closes.items()})
rets.index = pd.to_datetime(rets.index).tz_localize(None) if getattr(rets.index, "tz", None) else pd.to_datetime(rets.index)
common = rets.dropna()
corr = common.corr()
print("aligned days:", len(common))

fig, ax = plt.subplots(figsize=(6.5, 5.5))
im = ax.imshow(corr, vmin=-1, vmax=1, cmap="RdYlGn")
ax.set_xticks(range(len(corr)), corr.columns, rotation=45, ha="right")
ax.set_yticks(range(len(corr)), corr.index)
for i in range(len(corr)):
    for j in range(len(corr)):
        ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=9)
fig.colorbar(im, fraction=0.046)
ax.set_title("Daily return correlations")
fig.savefig(OUT / "correlation.png", dpi=150, bbox_inches="tight")"""),
        ("md", "## 5 · Rolling volatility\n\nRisk is not constant: 60-day rolling annualised volatility."),
        ("code", """fig, ax = plt.subplots(figsize=(11, 4))
for name, sym in SERIES.items():
    r = metrics.to_returns(closes[name])
    n = 365 if sym.endswith("USDT") else 252
    ax.plot(r.rolling(60).std() * n ** 0.5, label=name, lw=1.2)
ax.set_title("60-day rolling annualised volatility")
ax.legend(ncol=5, fontsize=8)
ax.yaxis.set_major_formatter(plt.matplotlib.ticker.PercentFormatter(1.0))
fig.savefig(OUT / "rolling_vol.png", dpi=150, bbox_inches="tight")"""),
        ("md", "## 6 · Run the metric tests\n\nThe tests in `tests/test_metrics.py` use tiny hand-made series with known answers to check the formulas."),
        ("code", """import subprocess

res = subprocess.run([sys.executable, "-m", "pytest", "-q", "tests/test_metrics.py"], cwd=ROOT, capture_output=True, text=True)
print(res.stdout[-600:])"""),
        ("code", """table.to_csv(OUT / "metrics_table.csv")
path = provenance.write(6, sources, OUT)
print("saved metrics_table.csv, correlation.png, equity_drawdown.png, rolling_vol.png and", path)"""),
    ],
    "nb_summary": "closes from the Day 5 database, CAGR, volatility, Sharpe, Sortino, max drawdown with dates, Calmar, VaR and ES for five markets, equity and drawdown charts, aligned correlation matrix, rolling volatility, metric tests",
    "your_turn": ["Answer in `REPORT.md`: which asset had the worst drawdown, when did it start and end, and has it recovered?",
                  "Which pair of markets is least correlated? What does that suggest for a multi-asset portfolio?",
                  "Add one new test to `tests/test_metrics.py` (for example Calmar on a known series).",
                  "Run `pytest -q` and push on branch `day-06`. P1 is complete: tag it in your PR description."],
    "takeaways": ["Annualise with the right calendar: 252 for markets, 365 for crypto.",
                  "Sharpe and Sortino measure return per unit of risk; neither is meaningful on a short sample.",
                  "Report max drawdown with its peak, trough and recovery dates.",
                  "VaR says how often; Expected Shortfall says how bad.",
                  "Compute returns per market, then align dates before correlating."],
    "next": "Day 07 · Week-1 review and release v0.1.",
    "hw_time": ["1 h", "1.5–2 h", "2–3 h"],
    "homework": [
        ("Level 1 · Foundation", 30, "Everyone", "metrics report with tests",
         "Make the metrics trustworthy and readable.",
         ["Add two tests to `tests/test_metrics.py`: Calmar and Sortino on small hand-made series with answers worked out by hand (formula checks only).",
          "Produce `homework/metrics_report.md` from the real-data table: one paragraph per asset on return, risk and worst drawdown with dates.",
          "Explain in 3 lines why Sharpe over one year is unreliable."],
         [("Two correct formula tests", 10), ("Clear per-asset report on real data", 15), ("Sound explanation", 5)],
         "Work the expected values on paper first; then assert with a tolerance such as 1e-9."),
        ("Level 2 · Intermediate", 40, "Everyone who finishes Level 1", "rolling and regime metrics",
         "Show that risk changes over time.",
         ["Compute rolling 1-year Sharpe and rolling 60-day correlation of NIFTY with S&P 500, gold and Bitcoin.",
          "Mark the three largest NIFTY drawdowns on the charts.",
          "In `REPORT.md`, 6 lines on how correlations behaved during the worst NIFTY drawdown."],
         [("Correct rolling metrics on real data", 15), ("Clear annotated charts", 15), ("Insightful interpretation", 10)],
         "`rets[\"NIFTY 50\"].rolling(60).corr(rets[\"Gold\"])` after aligning on common dates."),
        ("Level 3 · Advanced", 30, "Stretch goal", "how uncertain is a Sharpe ratio?",
         "Put error bars on performance.",
         ["Bootstrap each asset's Sharpe ratio (resample **blocks** of 20 days of real returns, 2,000 times) and report the 95% interval.",
          "Compare with the rule-of-thumb standard error √((1 + 0.5 × SR²) / years).",
          "In `REPORT.md`: which assets have a Sharpe ratio distinguishable from zero over this sample?"],
         [("Correct block bootstrap on real returns", 10), ("Comparison with the analytic error", 10), ("Honest conclusion", 10)],
         "Use `np.random.default_rng(42)` to choose block start dates: resampling real returns is allowed; inventing prices is not."),
    ],
    "interview": [
        (0, "Simple vs log returns?", "Simple: P_t / P_(t−1) − 1; adds across assets in a portfolio. Log: ln(P_t / P_(t−1)); adds across time. For small moves they are nearly equal."),
        (0, "How do you annualise daily volatility?", "Multiply by √N, where N is trading periods per year: about 252 for NSE and US markets, 365 for crypto."),
        (0, "What is the Sharpe ratio?", "Average excess return divided by the standard deviation of returns, annualised: return per unit of total risk."),
        (0, "How does Sortino differ from Sharpe?", "Sortino divides by downside deviation only, so upside volatility is not penalised."),
        (0, "What is maximum drawdown?", "The largest peak-to-trough fall of the equity curve, as a percentage of the peak."),
        (0, "What is Value at Risk (95%, one day)?", "A loss level that daily returns fall below on about 5% of days: the 5th percentile of returns."),
        (0, "What is Expected Shortfall?", "The average return on the days worse than VaR: how bad the tail is, not just where it starts."),
        (1, "A fund lost 25%. What gain recovers it?", "0.25 / 0.75 = 33.3%."),
        (1, "Why compute returns before aligning crypto and stock data?", "If you align prices first and forward-fill weekends, stocks get artificial zero returns and the Friday-to-Monday move is mis-assigned, biasing volatility and correlation."),
        (1, "Calmar ratio?", "CAGR divided by the absolute maximum drawdown."),
        (1, "Why does Sharpe over one year say little about skill?", "Its standard error is roughly √((1 + SR²/2) / years): about 1 for one year, so a Sharpe of 1 is not distinguishable from zero."),
        (1, "Write the drawdown series in pandas.", "`curve = (1 + r).cumprod(); dd = curve / curve.cummax() - 1`."),
        (1, "Why might historical VaR underestimate risk?", "It only knows the sample: calm periods give small VaR, and it ignores tail severity and regime changes. Use ES, stress tests and longer windows."),
        (1, "How do you unit-test a max-drawdown function?", "Use a tiny hand-made return series with a known answer (for example +10%, −50%, +20% gives −50%) and assert the value and the peak and trough dates."),
        (2, "How do you compare strategies with different volatilities fairly?", "Scale them to the same target volatility, then compare returns and drawdowns, or compare risk-adjusted metrics with their confidence intervals over the same period."),
        (2, "Correlations look low in calm years. Why can they fail you in a crisis?", "Correlations rise sharply in sell-offs as investors de-risk together, so diversification shrinks exactly when you need it. Stress-test with crisis-period correlations."),
        (2, "How would you build a daily risk report for a five-asset book?", "Positions to rupee exposures, volatility and correlation estimates, portfolio VaR and ES, contribution by asset, drawdown versus limits, stress scenarios, and changes since yesterday, automatically every evening."),
        (2, "What is the effect of autocorrelated returns on annualised volatility?", "Positive autocorrelation makes √N scaling understate true volatility (and inflates Sharpe); negative autocorrelation overstates it. Use variance-ratio or Newey–West adjustments."),
        (2, "Why use a block bootstrap for time-series metrics?", "Returns have volatility clustering and some autocorrelation; resampling blocks keeps that structure, unlike resampling single days."),
        (2, "How should a metrics function handle a zero-volatility series?", "Return NaN (or raise) instead of dividing by zero, and document it; tests should cover the case."),
        (3, "Daily mean 0.05%, daily std 1%, 252 days. Approximate annual Sharpe?", "0.0005 / 0.01 × √252 ≈ 0.05 × 15.87 ≈ 0.79."),
        (3, "Two assets with volatility 20% each and correlation 0.2, held 50/50. Portfolio volatility?", "√(0.25 × 0.04 + 0.25 × 0.04 + 2 × 0.25 × 0.2 × 0.04) = √0.024 ≈ 15.5%."),
        (3, "If daily returns are normal, roughly how often does a 3σ down day happen?", "About 0.13% of days, roughly once every 3 years of trading days. Real markets show them far more often (fat tails)."),
        (3, "Standard error of a Sharpe ratio of 1.5 measured over 4 years?", "√((1 + 0.5 × 2.25) / 4) = √(2.125 / 4) ≈ 0.73."),
        (3, "−20% then +20%: net result?", "0.8 × 1.2 = 0.96, a 4% loss: volatility drag."),
    ],
}
