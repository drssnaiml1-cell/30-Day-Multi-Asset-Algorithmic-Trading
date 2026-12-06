"""Data provenance: every submission records where its real data came from.

provenance.json schema
----------------------
{
  "day": 5,
  "synthetic_data": false,
  "sources": [
    {"name": "yfinance", "type": "delayed", "symbols": ["^NSEI"],
     "fetched_at_utc": "2027-01-15T10:32:00Z", "rows": 494,
     "api_or_url": "yfinance.download"}
  ]
}
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

VALID_TYPES = {"realtime", "delayed", "eod"}
REQUIRED_SOURCE_KEYS = {"name", "type", "symbols", "fetched_at_utc", "rows"}


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def source(name: str, type_: str, symbols: list[str], rows: int, api_or_url: str = "") -> dict:
    """Build one source record at fetch time."""
    return {"name": name, "type": type_, "symbols": list(symbols), "fetched_at_utc": now_utc(),
            "rows": int(rows), "api_or_url": api_or_url}


def write(day: int, sources: list[dict], folder: str | Path | None = None) -> Path:
    folder = Path(folder or f"submissions/day{day:02d}")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "provenance.json"
    path.write_text(json.dumps({"day": day, "synthetic_data": False, "sources": sources}, indent=2))
    return path


def validate(doc: dict) -> list[str]:
    """Return a list of problems; empty list means valid."""
    errs: list[str] = []
    if not isinstance(doc.get("day"), int) or not 1 <= doc["day"] <= 30:
        errs.append("'day' must be an integer 1-30")
    if doc.get("synthetic_data") is not False:
        errs.append("'synthetic_data' must be false: real market data only")
    srcs = doc.get("sources")
    if not isinstance(srcs, list) or not srcs:
        errs.append("'sources' must be a non-empty list")
        return errs
    for i, s in enumerate(srcs):
        missing = REQUIRED_SOURCE_KEYS - set(s)
        if missing:
            errs.append(f"source {i}: missing {sorted(missing)}")
            continue
        if s["type"] not in VALID_TYPES:
            errs.append(f"source {i}: type must be one of {sorted(VALID_TYPES)}")
        if not s["symbols"]:
            errs.append(f"source {i}: 'symbols' is empty")
        if not isinstance(s["rows"], int) or s["rows"] <= 0:
            errs.append(f"source {i}: 'rows' must be a positive integer")
        try:
            datetime.strptime(s["fetched_at_utc"], "%Y-%m-%dT%H:%M:%SZ")
        except (TypeError, ValueError):
            errs.append(f"source {i}: 'fetched_at_utc' must look like 2027-01-15T10:32:00Z")
    return errs


def validate_file(path: str | Path) -> list[str]:
    try:
        doc = json.loads(Path(path).read_text())
    except json.JSONDecodeError as e:
        return [f"invalid JSON: {e}"]
    return validate(doc)
