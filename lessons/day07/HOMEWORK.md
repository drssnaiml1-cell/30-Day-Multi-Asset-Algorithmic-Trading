# 🏠 Day 07 homework: week-1 review and release v0.1

Three levels. **Level 1 is required for everyone.** Levels 2 and 3 earn the remaining points.

| Level | Points | Who | Time |
|:--|:--:|:--|:--:|
| 🟢 Level 1 · Foundation | 30 | Everyone | 1.5 h |
| 🟡 Level 2 · Intermediate | 40 | Everyone who finishes Level 1 | 2 h |
| 🔴 Level 3 · Advanced | 30 | Stretch goal | 2 h |

**Rules for every level**
- Real data only: no `np.random` prices, no made-up numbers. Record every download in `provenance.json`.
- No API keys or secrets in git: keep them in `.env`.
- Put your work in `submissions/day07/homework/` and keep `pytest -q` green.

---

## 🟢 Level 1 · Foundation (30 points): the v0.1 release

Ship it properly.

1. Every Day 1–6 function lives in `src/algolab/` with a docstring; notebooks only import them.
2. README sections: what it does, quick start, commands, sample output (dated, real data), data sources, tests, disclaimer.
3. Annotated tag `v0.1` pushed and a GitHub Release with notes.

| Criterion | Points |
|:--|:--:|
| Clean refactor into the package | 10 |
| README a stranger can follow | 10 |
| Tag and release published | 10 |

> 💡 Hint: `git show v0.1` must print your tag message and the right commit.

---

## 🟡 Level 2 · Intermediate (40 points): tests and CI coverage

Prove the package works, automatically.

1. At least one test file per module (`clock`, `specs`, `exposure`, `live`, `pipeline`, `metrics`) using saved **real** data samples, never invented prices.
2. Measure coverage with `pytest --cov=algolab` and reach at least 70%.
3. Add a CI step that runs the pipeline's normalise and upsert on the saved sample (no network).

| Criterion | Points |
|:--|:--:|
| Test file per module | 15 |
| Coverage 70% or more | 15 |
| Offline CI pipeline check | 10 |

> 💡 Hint: `pip install pytest-cov`; mark network tests with `@pytest.mark.network` and skip them in CI.

---

## 🔴 Level 3 · Advanced (30 points): one-command daily job

Make Week 1 run itself.

1. `python -m algolab.daily` runs: specs refresh and diff, pipeline update, quality report, metrics table, all dated.
2. Schedule it (cron, Task Scheduler or a GitHub Actions workflow that uses only public data) for every weekday evening IST.
3. Write `CHANGELOG.md` for v0.1 and plan v0.2 in `ROADMAP.md`.

| Criterion | Points |
|:--|:--:|
| Working daily command | 10 |
| Reliable schedule with logs | 10 |
| Changelog and roadmap | 10 |

> 💡 Hint: GitHub Actions cron is in UTC: 14:30 UTC is 20:00 IST.

---

## ✅ Submission checklist

- [ ] `submissions/day07/homework/` has your code, tests and outputs
- [ ] `provenance.json` lists every data source you used
- [ ] `REPORT.md` has a **Homework** section
- [ ] `pytest -q` is green locally and on GitHub Actions
- [ ] Pushed to `day-07` before the next morning session

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
