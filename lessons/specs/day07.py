"""Day 07 lesson spec: Week-1 review and release v0.1."""

SPEC = {
    "day": 7,
    "slug": "Week1_Review_and_Release",
    "short": "Week-1 review and release v0.1",
    "kicker": "WEEK 1 · FOUNDATIONS · DAY 07 OF 30 · RELEASE v0.1",
    "title1": "Week-1 review",
    "title2": "and release v0.1",
    "subtitle": "Ship a working tool, not just notebooks",
    "plan": [("Week 1 in one picture", "10 min"),
             ("From notebooks to a package: refactoring", "20 min"),
             ("README, tests, reproducibility", "20 min"),
             ("Tags, releases and semantic versioning", "15 min"),
             ("Week-1 quiz and lab brief", "25 min")],
    "outcomes": ["Refactor Days 1–6 code into functions in `src/algolab/` that notebooks only call",
                 "Write a README a stranger can follow: what, how to run, sample output",
                 "Prove reproducibility: fresh clone, install, run the pipeline, tests green",
                 "Tag and publish release `v0.1` on GitHub with release notes",
                 "Review the week's key ideas and close gaps before Week 2"],
    "slides": [
        ("flow", "Week 1 in one picture", [
            ("Day 1", "one IST clock"),
            ("Day 2", "live contract specs"),
            ("Day 3", "rules & exposure"),
            ("Day 4", "broker & crypto APIs"),
            ("Days 5–6", "pipeline + metrics (P1)"),
        ], "Today: package it, prove it runs anywhere, and release v0.1."),
        ("two", "Notebook vs package", "Notebooks are for", [
            "Exploring data and ideas",
            "Charts and explanations",
            "Teaching and reports",
            "Calling functions, not defining them",
        ], "The package is for", [
            "Reusable, tested functions in `src/algolab/`",
            "One command-line entry point per job",
            "Code that strategies and CI import",
            "Code reviewers can read in a pull request",
        ]),
        ("table", "Where Week-1 code should live", ["Module", "Functions", "From"], [
            ("algolab/clock.py", "session_ist, is_open, overlap_hours", "Day 1"),
            ("algolab/specs.py", "load_specs, nearest_contracts, diff_specs", "Day 2"),
            ("algolab/exposure.py", "notional, lots_for_risk", "Day 3"),
            ("algolab/live.py", "get_quotes, poll_trades", "Day 4"),
            ("algolab/pipeline.py", "download, normalise, upsert, quality_report, main", "Day 5"),
            ("algolab/metrics.py", "summary, drawdown, correlations", "Day 6"),
        ], "Each module gets tests in `tests/`; notebooks import from `algolab`.", [3.6, 6.0, None]),
        ("code", "Refactor pattern: notebook cell → tested function", """
# src/algolab/exposure.py
def lots_for_risk(capital: float, risk_pct: float,
                  stop_points: float, units_per_lot: float) -> int:
    \"\"\"Lots allowed so a stop-out loses at most capital * risk_pct.\"\"\"
    if stop_points <= 0 or units_per_lot <= 0:
        raise ValueError("stop and lot size must be positive")
    return int(capital * risk_pct // (stop_points * units_per_lot))

# tests/test_exposure.py
def test_lots_round_down():
    assert lots_for_risk(100_000, 0.01, 30, 25) == 1     # 1000 // 750
""", ["Type hints, a docstring and input checks.",
      "The notebook now does `from algolab.exposure import lots_for_risk`."]),
        ("table", "A README a stranger can follow", ["Section", "What it contains"], [
            ("What it does", "one paragraph: a multi-market data and metrics toolkit"),
            ("Quick start", "clone, `pip install -r requirements.txt`, one command, expected output"),
            ("Commands", "`python -m algolab.pipeline --start 2024-12-01` and others"),
            ("Sample output", "a small table or chart from real data, with the date"),
            ("Data sources", "yfinance (delayed), ccxt (real-time), broker API; licence notes"),
            ("Tests", "`pytest -q`; what CI checks"),
            ("Disclaimer", "educational; not SEBI-registered; no tips"),
        ], None, [3.4, None]),
        ("code", "Reproducibility check: the fresh-clone test", """
cd /tmp && rm -rf v01-check
git clone https://github.com/<you>/<repo>.git v01-check && cd v01-check
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m algolab.pipeline --start 2024-12-01     # builds data/market.duckdb
pytest -q                                         # all green
""", ["If any step needs a file that is not in git (except `.env` and `data/`), the release is not ready.",
      "Pin versions that matter in `requirements.txt` once a library change breaks you."], "bash"),
        ("code", "Tag and release v0.1", """
git checkout main && git pull
git tag -a v0.1 -m "v0.1: Week-1 foundations (clock, specs, pipeline, metrics)"
git push origin v0.1
# then on GitHub: Releases > Draft a new release > choose tag v0.1
#   title: v0.1 Week-1 foundations
#   notes: what works, how to run, known limitations
""", ["An **annotated** tag (`-a`) stores author, date and message.",
      "Tags are immutable references: a release points to exact code."], "bash"),
        ("table", "Semantic versioning: MAJOR.MINOR.PATCH", ["Bump", "When", "Our plan"], [
            ("PATCH 0.1.1", "bug fixes, no new features", "fix a pipeline bug in Week 2"),
            ("MINOR 0.2.0", "new features, backward compatible", "v0.2 after Week 2: strategies and backtester"),
            ("MAJOR 1.0.0", "stable public interface", "v1.0 on Day 30: live system"),
        ], "Versions below 1.0 signal that interfaces may still change.", [3.0, 5.2, None]),
        ("cards", "Week-1 review: what must be solid", [
            ("Data", "Real data only, tz-aware IST/UTC, provenance on every file, idempotent pipeline, quality report.", "up"),
            ("Risk", "Notional per lot, numeric personal limits, position size from a stop, keys only in `.env`.", "gold"),
            ("Engineering", "Functions in `src/algolab/`, tests green in CI, README, tagged release v0.1.", "down"),
        ], "Week 2 builds strategies and a backtester on top of exactly this foundation."),
        ("quiz", ("versions", "You fix a bug in the pipeline after releasing v0.1, with no new features. What is the next version?",
                  ["v0.2.0", "v0.1.1", "v1.0.0", "v0.1-fix"], 2,
                  "A backward-compatible **bug fix** bumps PATCH: **v0.1.1**.")),
        ("quiz", ("week 1", "Which pair is correct for annualising volatility?",
                  ["NSE √365, crypto √252", "NSE √252, crypto √365", "Both √12", "Both √252"], 2,
                  "NSE trades about **252** days a year; crypto trades every day, **365**.")),
    ],
    "notebook": [
        ("md", "## 1 · Release checklist, run as code\n\nThis notebook checks that your repository is ready for `v0.1`. Fix every ❌ before you tag."),
        ("code", """import importlib
import json
import subprocess

checks = []


def check(name: str, ok: bool, detail: str = "") -> None:
    checks.append((name, ok, detail))
    print(("✅" if ok else "❌"), name, ("- " + detail) if detail else "")


for mod in ["clock", "specs", "exposure", "live", "pipeline", "metrics"]:
    try:
        importlib.import_module(f"algolab.{mod}")
        check(f"module algolab.{mod} imports", True)
    except Exception as e:
        check(f"module algolab.{mod} imports", False, type(e).__name__)"""),
        ("code", """res = subprocess.run(["git", "check-ignore", "-q", ".env"], cwd=ROOT)
check(".env is git-ignored", res.returncode == 0)
tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
check("no .env or data files tracked", not any(f == ".env" or f.startswith("data/") for f in tracked))
leak = subprocess.run(["git", "grep", "-n", "-E", r"(API_KEY|API_SECRET|ACCESS_TOKEN)\\s*=\\s*[A-Za-z0-9]{12,}"],
                      cwd=ROOT, capture_output=True, text=True).stdout
check("no key-like values in tracked files", not leak.strip(), leak.strip()[:120])"""),
        ("code", """from algolab.provenance import validate

for d in range(1, 7):
    p = ROOT / "submissions" / f"day{d:02d}" / "provenance.json"
    if p.exists():
        problems = validate(json.loads(p.read_text()))
        check(f"day{d:02d} provenance valid", not problems, "; ".join(problems))
    else:
        check(f"day{d:02d} provenance exists", False, "missing")"""),
        ("code", """res = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
check("pytest green", res.returncode == 0, res.stdout.strip().splitlines()[-1] if res.stdout else "")
res = subprocess.run(["ruff", "check", "."], cwd=ROOT, capture_output=True, text=True)
check("ruff clean", res.returncode == 0)"""),
        ("md", "## 2 · Re-run the pipeline on today's data\n\nThe task asks you to refresh the Day 1–6 sources today. This calls your Day 5 pipeline (`algolab.pipeline.main`)."),
        ("code", """try:
    from algolab import pipeline
    start = (pd.Timestamp.now(IST) - pd.DateOffset(years=2)).strftime("%Y-%m-%d")
    pipeline.main(["--start", start])
    check("pipeline runs on today's data", True)
    sources.append(provenance.source("algolab.pipeline", "delayed", ["universe"], 0, f"python -m algolab.pipeline --start {start}"))
except Exception as e:
    check("pipeline runs on today's data", False, f"{type(e).__name__}: {e}")"""),
        ("md", "## 3 · Sample output for the README\n\nA small, dated table from real data. Paste it into your README's *Sample output* section."),
        ("code", """try:
    import duckdb
    with duckdb.connect(str(ROOT / "data" / "market.duckdb"), read_only=True) as con:
        sample = con.execute(\"\"\"SELECT symbol, max(date) AS last_date, last(close ORDER BY date) AS last_close,
            count(*) AS rows FROM prices GROUP BY symbol ORDER BY symbol\"\"\").df()
    print(f"Sample output ({pd.Timestamp.now(IST):%d %b %Y}):")
    print(sample.to_markdown(index=False))
except Exception as e:
    print("database not available:", e)"""),
        ("md", "## 4 · Week-1 self-quiz\n\nAnswer in your head, then run the cell to see the answers."),
        ("code", """QUIZ = [
    ("NYSE open in IST in January?", "20:00 IST (19:00 from mid-March to early November)"),
    ("tz_localize vs tz_convert?", "localize attaches a zone to naive times; convert moves aware times to another zone"),
    ("Tick value formula?", "tick size x lot size x multiplier"),
    ("Notional of one lot?", "price x lot size x multiplier"),
    ("RBI LRS yearly limit per resident?", "USD 250,000 (not for margin trading abroad)"),
    ("Latency?", "receive time minus exchange time, on synchronised clocks"),
    ("Idempotent pipeline?", "re-running gives the same rows, no duplicates (primary key + upsert)"),
    ("Annualisation days?", "252 for NSE/US markets, 365 for crypto"),
    ("Gain to recover a 50% drawdown?", "100%"),
    ("Where do API keys live?", "only in a git-ignored .env file"),
]
for i, (q, a) in enumerate(QUIZ, 1):
    print(f"{i:2d}. {q}\\n    -> {a}")"""),
        ("code", """failed = [c for c in checks if not c[1]]
print(f"{len(checks) - len(failed)} / {len(checks)} checks passed")
(OUT / "release_checklist.md").write_text("# v0.1 release checklist\\n\\n" + "\\n".join(
    f"- [{'x' if ok else ' '}] {name}{(' - ' + d) if d else ''}" for name, ok, d in checks))
path = provenance.write(7, sources, OUT) if sources else None
print("saved release_checklist.md", path or "")"""),
    ],
    "nb_summary": "release checklist as code (modules import, secrets, provenance, pytest, ruff), pipeline refresh on today's data, README sample output, Week-1 self-quiz",
    "your_turn": ["Fix every ❌ in the checklist, then update your repository README (what, quick start, commands, sample output, data sources, tests, disclaimer).",
                  "Run the fresh-clone test from the slides on a clean folder.",
                  "Take the Week-1 quiz from the instructor link.",
                  "Tag `v0.1`, push the tag and publish a GitHub Release with notes and known limitations."],
    "takeaways": ["Notebooks call functions; the package holds tested code.",
                  "A README must let a stranger run your tool in five minutes.",
                  "Reproducibility is proven by a fresh clone, not assumed.",
                  "Annotated tags and releases point to exact code; follow semantic versioning.",
                  "Week 2 builds strategies on this foundation: fix gaps now."],
    "next": "Day 08 · Indicator library (Project P2 starts).",
    "hw_time": ["1.5 h", "2 h", "2 h"],
    "homework": [
        ("Level 1 · Foundation", 30, "Everyone", "the v0.1 release",
         "Ship it properly.",
         ["Every Day 1–6 function lives in `src/algolab/` with a docstring; notebooks only import them.",
          "README sections: what it does, quick start, commands, sample output (dated, real data), data sources, tests, disclaimer.",
          "Annotated tag `v0.1` pushed and a GitHub Release with notes."],
         [("Clean refactor into the package", 10), ("README a stranger can follow", 10), ("Tag and release published", 10)],
         "`git show v0.1` must print your tag message and the right commit."),
        ("Level 2 · Intermediate", 40, "Everyone who finishes Level 1", "tests and CI coverage",
         "Prove the package works, automatically.",
         ["At least one test file per module (`clock`, `specs`, `exposure`, `live`, `pipeline`, `metrics`) using saved **real** data samples, never invented prices.",
          "Measure coverage with `pytest --cov=algolab` and reach at least 70%.",
          "Add a CI step that runs the pipeline's normalise and upsert on the saved sample (no network)."],
         [("Test file per module", 15), ("Coverage 70% or more", 15), ("Offline CI pipeline check", 10)],
         "`pip install pytest-cov`; mark network tests with `@pytest.mark.network` and skip them in CI."),
        ("Level 3 · Advanced", 30, "Stretch goal", "one-command daily job",
         "Make Week 1 run itself.",
         ["`python -m algolab.daily` runs: specs refresh and diff, pipeline update, quality report, metrics table, all dated.",
          "Schedule it (cron, Task Scheduler or a GitHub Actions workflow that uses only public data) for every weekday evening IST.",
          "Write `CHANGELOG.md` for v0.1 and plan v0.2 in `ROADMAP.md`."],
         [("Working daily command", 10), ("Reliable schedule with logs", 10), ("Changelog and roadmap", 10)],
         "GitHub Actions cron is in UTC: 14:30 UTC is 20:00 IST."),
    ],
    "interview": [
        (0, "Why move code from notebooks into a package?", "To reuse it, test it, review it and run it from the command line or CI; notebooks then document and call it."),
        (0, "What is a git tag?", "A named reference to a specific commit, used to mark releases such as v0.1."),
        (0, "Annotated vs lightweight tag?", "An annotated tag (`git tag -a`) is a full object with author, date and message; a lightweight tag is just a pointer. Releases should use annotated tags."),
        (0, "What does semantic versioning's MAJOR.MINOR.PATCH mean?", "MAJOR for incompatible changes, MINOR for backward-compatible features, PATCH for backward-compatible fixes."),
        (0, "What belongs in a README?", "What the project does, how to install and run it, example output, data sources, tests, licence or disclaimer, and contacts."),
        (0, "What is CI?", "Continuous integration: automatically running checks such as tests and linting on every push or pull request."),
        (0, "Why is `requirements.txt` important?", "It lists the packages needed so anyone can recreate the environment; pinning versions makes results reproducible."),
        (1, "How do you prove a project is reproducible?", "Fresh clone into an empty folder, new virtual environment, install requirements, run the main command and tests; everything must work with only `.env` and data rebuilt locally."),
        (1, "What makes a function easy to test?", "Pure inputs and outputs, no hidden global state, injected dependencies (such as the HTTP session or database connection), and clear errors for bad input."),
        (1, "How do you test code that downloads data without hitting the network in CI?", "Save small real samples, inject them in place of the download function or mock the client, and mark true network tests to skip in CI."),
        (1, "What is test coverage, and what does 70% not tell you?", "The share of code lines run by tests. It does not tell you whether assertions are meaningful or edge cases are covered."),
        (1, "When should you bump MINOR instead of PATCH?", "When you add backward-compatible features (a new command or function), not just fix bugs."),
        (1, "What should release notes contain?", "What is new, how to run it, breaking changes, known limitations and the data or dependency versions it was tested with."),
        (1, "Why should notebooks not define core logic?", "Logic hidden in cells is hard to test, review and reuse, and cell order can silently change results."),
        (2, "Design the folder structure for a research-to-production trading repository.", "`src/<package>/` for code by domain (data, signals, backtest, risk, execution), `tests/` mirroring it, `notebooks/` or `lessons/` for exploration, `config/` for parameters, `scripts/` for entry points, `.github/workflows/` for CI, `data/` git-ignored."),
        (2, "How do you keep secrets out of a repository's whole history?", "Git-ignore `.env`, use pre-commit secret scanning and CI checks, review diffs, and if a secret lands, revoke it and rewrite history; prevention is better than cleanup."),
        (2, "Your release works on your laptop but fails on a fresh clone. Common causes?", "Files not committed, absolute paths, unpinned dependency versions, environment variables not documented, data assumed present, or code depending on notebook state."),
        (2, "How do you schedule a daily data job reliably?", "A scheduler (cron, Airflow, GitHub Actions) with logs, retries, alerts on failure, idempotent steps, a run lock, and a dated output per run."),
        (2, "What is a changelog, and who reads it?", "A dated list of changes per version. Users and reviewers read it to see what changed and whether upgrading is safe."),
        (2, "How do you decide that v1.0 is ready?", "The public interface is stable, documented and tested, the system runs reliably end to end, and breaking changes will now need a MAJOR bump."),
        (3, "A test suite has 120 tests; each has a 0.5% chance of a flaky failure. Chance a CI run is fully green?", "0.995^120 ≈ 0.548, about 55%: flaky tests must be fixed."),
        (3, "Your pipeline takes 4 minutes for 60 symbols, linear in symbols. Estimate for 500 symbols.", "4 × 500 / 60 ≈ 33 minutes, before any parallelism."),
        (3, "You release every week with a 10% chance of a breaking bug each time. Chance of at least one in 8 weeks?", "1 − 0.9^8 ≈ 0.57, about 57%: why tests and staged releases matter."),
        (3, "Coverage goes from 62% to 74% after adding 300 lines of tests to a 2,000-line package. Roughly how many more lines are now covered?", "12% of 2,000 = about 240 lines."),
        (3, "Semantic versioning: from v0.4.3 you add a feature and fix two bugs. Next version?", "v0.5.0: a feature bumps MINOR and resets PATCH."),
    ],
}
