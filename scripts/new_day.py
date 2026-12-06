"""Create submissions/dayNN/ from the template.   Usage: python scripts/new_day.py 5"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    if len(sys.argv) != 2 or not sys.argv[1].isdigit() or not 1 <= int(sys.argv[1]) <= 30:
        sys.exit("usage: python scripts/new_day.py <day 1-30>")
    n = int(sys.argv[1])
    dest = ROOT / "submissions" / f"day{n:02d}"
    if dest.exists():
        sys.exit(f"{dest} already exists")
    shutil.copytree(ROOT / "submissions" / "_template", dest)
    for f in dest.iterdir():
        if f.suffix in {".md", ".json", ".py"}:
            f.write_text(f.read_text().replace("{{DAY}}", str(n)).replace("{{NN}}", f"{n:02d}"))
    print(f"created {dest.relative_to(ROOT)}  ->  task: tasks/day{n:02d}.md")


if __name__ == "__main__":
    main()
