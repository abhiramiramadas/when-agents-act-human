"""Checks that the database follows the codebook. Run: python3 -m pytest tests"""
import csv, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(root / "data" / "incidents.csv")))
CATS = {"social relationships", "family", "communication", "culture", "religion", "politics", "economics",
        "cooperation", "conflict", "identity", "creativity", "self-preservation"}
LEVELS = {f"A{i}" for i in range(6)}

def test_ids_unique():
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids))

def test_categories_valid():
    for r in rows:
        for c in r["categories"].split(";"):
            assert c in CATS, (r["id"], c)

def test_levels_valid():
    for r in rows:
        assert r["autonomy"] in LEVELS, r["id"]
        assert r["headline_level"] in LEVELS | {""}, r["id"]
        assert (r["headline"] == "") == (r["headline_level"] == ""), r["id"]

def test_fields_valid():
    for r in rows:
        assert r["human_influence"] in {"none", "setup", "during", "directed"}, r["id"]
        assert r["confidence"] in {"high", "medium", "low"}, r["id"]
        assert r["rate_reported"] in {"yes", "no"}, r["id"]
        assert r["primary_source"], r["id"]

def test_datasets_link_to_incidents():
    ids = {r["id"] for r in rows}
    for d in csv.DictReader(open(root / "data" / "datasets.csv")):
        assert d["incident_id"] in ids, d["dataset_id"]
