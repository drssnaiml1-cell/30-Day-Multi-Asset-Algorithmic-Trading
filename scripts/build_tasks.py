"""Generate tasks/dayNN.md and tasks/README.md from curriculum/days.py.

Run from the repo root:  python scripts/build_tasks.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from curriculum.days import DAYS, WEEKS  # noqa: E402

TYPE_BADGE = {"realtime": "🟢 real-time", "delayed": "🟡 delayed", "eod": "🔵 end-of-day"}


def day_md(d: dict) -> str:
    n = d["day"]
    nn = f"{n:02d}"
    prev_link = f"[← Day {n-1:02d}](day{n-1:02d}.md)" if n > 1 else ""
    next_link = f"[Day {n+1:02d} →](day{n+1:02d}.md)" if n < 30 else ""
    data_rows = "\n".join(f"| {src} | {TYPE_BADGE[t]} | {what} |" for src, t, what in d["data"])
    tasks = "\n".join(f"- [ ] {t}" for t in d["tasks"])
    def fmt(x: str) -> str:
        if x.startswith(("git ", "tests/", "src/", "docker/")):
            return f"- `{x}`"
        if " " in x:  # a description, not a file path
            return f"- {x}"
        return f"- `submissions/day{nn}/{x}`"

    deliver = "\n".join(fmt(x) for x in d["deliver"])
    checks = "\n".join(f"- {c}" for c in d["checks"])
    lesson = ROOT / "lessons" / f"day{nn}"
    lesson_md = ""
    badges = ""
    if lesson.exists():
        L = f"../lessons/day{nn}"
        files = {p.name: p for p in lesson.iterdir()}
        def find(suffix: str) -> str | None:
            return next((n for n in sorted(files) if n.endswith(suffix)), None)
        rows = []
        for icon, label, name, what in [
            ("🎞️", "Slides (PDF)", find("_Slides.pdf"), "live-session deck"),
            ("🖨️", "Handout (PDF)", find("_Handout.pdf"), "one page per slide"),
            ("📓", "Notebook", find(".ipynb"), "guided lab on real data"),
            ("🎤", "Interview questions", "INTERVIEW_QUESTIONS.md", "with model answers"),
            ("🏠", "Homework", "HOMEWORK.md", "three levels with rubrics"),
        ]:
            if name in files:
                rows.append(f"| {icon} | [**{label}**]({L}/{name}) | {what} |")
        badge = "https://img.shields.io/badge/{}-{}?style=for-the-badge"
        btn = [(badge.format("🎞️_Slides", "0B1F3A"), find("_Slides.pdf")),
               (badge.format("📓_Notebook", "2BB673"), find(".ipynb")),
               (badge.format("🎤_Interview_Qs", "C9A227"), "INTERVIEW_QUESTIONS.md"),
               (badge.format("🏠_Homework", "E2655A"), "HOMEWORK.md")]
        links = "\n".join(f'  <a href="{L}/{n}"><img src="{img}" alt="{n}"></a>'
                          for img, n in btn if n in files)
        badges = f'\n<p align="center">\n{links}\n</p>\n'
        lesson_md = ("\n## 📚 Lesson pack\n\n| | Material | |\n|:--:|:--|:--|\n" + "\n".join(rows)
                     + f"\n\nAll files: [lessons/day{nn}]({L}/README.md)\n")
    return f"""<div align="center">

# Day {nn} · {d['title']}

**Week {d['week']} — {WEEKS[d['week']]}**

{prev_link} &nbsp;·&nbsp; [All days](README.md) &nbsp;·&nbsp; {next_link}

</div>

> 🎯 **Goal:** {d['goal']}
{badges}
## 📡 Real data for today

| Source | Freshness | What to pull |
|---|---|---|
{data_rows}

> **Real data only.** No `np.random` prices, no made-up numbers. Record every source in `provenance.json`.
{lesson_md}
## 🛠️ Tasks

{tasks}

## 📦 Deliverables

- `submissions/day{nn}/REPORT.md` — what you did, results, what surprised you
- `submissions/day{nn}/provenance.json` — every data source, symbols and fetch time
{deliver}

## ✅ Acceptance checks

{checks}
- `pytest` and the GitHub Actions checks are green

## 🚀 Submit (by 23:59 IST)

```bash
git checkout main && git pull
git checkout -b day-{nn}
python scripts/new_day.py {n}          # creates submissions/day{nn}/ from the template
# ... work, then:
pytest -q
git add submissions/day{nn} src tests
git commit -m "day{nn}: {d['title'].lower()}"
git push -u origin day-{nn}            # open a pull request into main
```
"""


def index_md() -> str:
    out = [
        "<div align=\"center\">\n\n# 📅 30 Daily Tasks\n\n"
        "Every task uses **real market data** and ends with a **GitHub push**.\n\n</div>\n"
    ]
    for w, name in WEEKS.items():
        out.append(f"\n## Week {w} — {name}\n\n| Day | Task | Data |\n|:-:|---|---|")
        for d in DAYS:
            if d["week"] == w:
                kinds = " ".join(sorted({TYPE_BADGE[t].split()[0] for _, t, _ in d["data"]}))
                out.append(f"| [{d['day']:02d}](day{d['day']:02d}.md) | {d['title']} | {kinds} |")
    out.append("\n**Legend:** 🟢 real-time · 🟡 delayed · 🔵 end-of-day (official)\n")
    return "\n".join(out)


def main() -> None:
    tdir = ROOT / "tasks"
    tdir.mkdir(exist_ok=True)
    for d in DAYS:
        (tdir / f"day{d['day']:02d}.md").write_text(day_md(d), encoding="utf-8")
    (tdir / "README.md").write_text(index_md(), encoding="utf-8")
    print(f"wrote {len(DAYS)} task files")


if __name__ == "__main__":
    main()
