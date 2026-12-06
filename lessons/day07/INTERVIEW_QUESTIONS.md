# 🎤 Day 07 interview questions: week-1 review and release v0.1

25 questions of the kind asked in quant developer, quant researcher and trading-systems interviews, grouped by level. Try each one aloud first, then open the model answer.

| Level | Questions | What interviewers look for |
|:--|:--:|:--|
| 🟢 Foundation | 1–7 | clear definitions, no hand-waving |
| 🟡 Intermediate | 8–14 | Correct code and awareness of pitfalls |
| 🔴 Advanced | 15–20 | System design and edge cases |
| 🏆 Quant-firm style | 21–25 | Reasoning under pressure, estimation and probability |

---

## 🟢 Foundation

**1. Why move code from notebooks into a package?**
<details><summary>Model answer</summary>

To reuse it, test it, review it and run it from the command line or CI; notebooks then document and call it.
</details>

**2. What is a git tag?**
<details><summary>Model answer</summary>

A named reference to a specific commit, used to mark releases such as v0.1.
</details>

**3. Annotated vs lightweight tag?**
<details><summary>Model answer</summary>

An annotated tag (`git tag -a`) is a full object with author, date and message; a lightweight tag is just a pointer. Releases should use annotated tags.
</details>

**4. What does semantic versioning's MAJOR.MINOR.PATCH mean?**
<details><summary>Model answer</summary>

MAJOR for incompatible changes, MINOR for backward-compatible features, PATCH for backward-compatible fixes.
</details>

**5. What belongs in a README?**
<details><summary>Model answer</summary>

What the project does, how to install and run it, example output, data sources, tests, licence or disclaimer, and contacts.
</details>

**6. What is CI?**
<details><summary>Model answer</summary>

Continuous integration: automatically running checks such as tests and linting on every push or pull request.
</details>

**7. Why is `requirements.txt` important?**
<details><summary>Model answer</summary>

It lists the packages needed so anyone can recreate the environment; pinning versions makes results reproducible.
</details>

## 🟡 Intermediate

**8. How do you prove a project is reproducible?**
<details><summary>Model answer</summary>

Fresh clone into an empty folder, new virtual environment, install requirements, run the main command and tests; everything must work with only `.env` and data rebuilt locally.
</details>

**9. What makes a function easy to test?**
<details><summary>Model answer</summary>

Pure inputs and outputs, no hidden global state, injected dependencies (such as the HTTP session or database connection), and clear errors for bad input.
</details>

**10. How do you test code that downloads data without hitting the network in CI?**
<details><summary>Model answer</summary>

Save small real samples, inject them in place of the download function or mock the client, and mark true network tests to skip in CI.
</details>

**11. What is test coverage, and what does 70% not tell you?**
<details><summary>Model answer</summary>

The share of code lines run by tests. It does not tell you whether assertions are meaningful or edge cases are covered.
</details>

**12. When should you bump MINOR instead of PATCH?**
<details><summary>Model answer</summary>

When you add backward-compatible features (a new command or function), not just fix bugs.
</details>

**13. What should release notes contain?**
<details><summary>Model answer</summary>

What is new, how to run it, breaking changes, known limitations and the data or dependency versions it was tested with.
</details>

**14. Why should notebooks not define core logic?**
<details><summary>Model answer</summary>

Logic hidden in cells is hard to test, review and reuse, and cell order can silently change results.
</details>

## 🔴 Advanced

**15. Design the folder structure for a research-to-production trading repository.**
<details><summary>Model answer</summary>

`src/<package>/` for code by domain (data, signals, backtest, risk, execution), `tests/` mirroring it, `notebooks/` or `lessons/` for exploration, `config/` for parameters, `scripts/` for entry points, `.github/workflows/` for CI, `data/` git-ignored.
</details>

**16. How do you keep secrets out of a repository's whole history?**
<details><summary>Model answer</summary>

Git-ignore `.env`, use pre-commit secret scanning and CI checks, review diffs, and if a secret lands, revoke it and rewrite history; prevention is better than cleanup.
</details>

**17. Your release works on your laptop but fails on a fresh clone. Common causes?**
<details><summary>Model answer</summary>

Files not committed, absolute paths, unpinned dependency versions, environment variables not documented, data assumed present, or code depending on notebook state.
</details>

**18. How do you schedule a daily data job reliably?**
<details><summary>Model answer</summary>

A scheduler (cron, Airflow, GitHub Actions) with logs, retries, alerts on failure, idempotent steps, a run lock, and a dated output per run.
</details>

**19. What is a changelog, and who reads it?**
<details><summary>Model answer</summary>

A dated list of changes per version. Users and reviewers read it to see what changed and whether upgrading is safe.
</details>

**20. How do you decide that v1.0 is ready?**
<details><summary>Model answer</summary>

The public interface is stable, documented and tested, the system runs reliably end to end, and breaking changes will now need a MAJOR bump.
</details>

## 🏆 Quant-firm style

**21. A test suite has 120 tests; each has a 0.5% chance of a flaky failure. Chance a CI run is fully green?**
<details><summary>Model answer</summary>

0.995^120 ≈ 0.548, about 55%: flaky tests must be fixed.
</details>

**22. Your pipeline takes 4 minutes for 60 symbols, linear in symbols. Estimate for 500 symbols.**
<details><summary>Model answer</summary>

4 × 500 / 60 ≈ 33 minutes, before any parallelism.
</details>

**23. You release every week with a 10% chance of a breaking bug each time. Chance of at least one in 8 weeks?**
<details><summary>Model answer</summary>

1 − 0.9^8 ≈ 0.57, about 57%: why tests and staged releases matter.
</details>

**24. Coverage goes from 62% to 74% after adding 300 lines of tests to a 2,000-line package. Roughly how many more lines are now covered?**
<details><summary>Model answer</summary>

12% of 2,000 = about 240 lines.
</details>

**25. Semantic versioning: from v0.4.3 you add a feature and fix two bugs. Next version?**
<details><summary>Model answer</summary>

v0.5.0: a feature bumps MINOR and resets PATCH.
</details>

---

> **Disclaimer.** I am not a SEBI-registered investment adviser or research analyst. We do not provide buy or sell calls, messages, posts, recommendations or tips. Non-advisory and discretionary; no claims; all rights reserved. I am not responsible for your profit or loss. Educational purposes only.
