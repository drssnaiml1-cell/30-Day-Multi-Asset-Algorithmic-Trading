"""Every submission folder must contain a REPORT.md and a valid provenance.json
recording real market data. Runs on every push and pull request."""
from pathlib import Path

import pytest

from algolab.provenance import validate, validate_file

ROOT = Path(__file__).resolve().parents[1]
DAY_DIRS = sorted(p for p in (ROOT / "submissions").glob("day[0-3][0-9]") if p.is_dir())


@pytest.mark.parametrize("folder", DAY_DIRS, ids=[p.name for p in DAY_DIRS])
def test_submission_has_report_and_valid_provenance(folder):
    assert (folder / "REPORT.md").is_file(), "REPORT.md missing"
    prov = folder / "provenance.json"
    assert prov.is_file(), "provenance.json missing"
    errs = validate_file(prov)
    assert not errs, "; ".join(errs)
    assert any(folder.glob("*.py")) or any(folder.glob("*.ipynb")), "no code (.py or .ipynb) in folder"


def test_validator_rejects_synthetic_data():
    doc = {"day": 3, "synthetic_data": True, "sources": [
        {"name": "x", "type": "eod", "symbols": ["A"], "fetched_at_utc": "2027-01-01T00:00:00Z", "rows": 1}]}
    assert any("real market data" in e for e in validate(doc))


def test_validator_accepts_good_record():
    doc = {"day": 3, "synthetic_data": False, "sources": [
        {"name": "yfinance", "type": "delayed", "symbols": ["^NSEI"],
         "fetched_at_utc": "2027-01-05T09:30:00Z", "rows": 250}]}
    assert validate(doc) == []
