"""Checks the headline numbers in the paper against the database."""
import json, pathlib, subprocess, sys
root = pathlib.Path(__file__).resolve().parents[1]

def test_summary_matches_paper():
    subprocess.run([sys.executable, str(root / "analysis" / "summarise.py")], check=True, capture_output=True)
    s = json.load(open(root / "analysis" / "summary.json"))
    assert s["n"] == 34
    assert sum(v for k, v in s["by_level"].items() if k in {"A0", "A1", "A2", "A3"}) == 24
    assert s["by_level"]["A5"] == 2
    assert s["rate_reported"] == 20
    assert s["hype"]["inflated"] == 6 and s["hype"]["n"] == 9
    assert s["hype"]["median_gap"] == 1
