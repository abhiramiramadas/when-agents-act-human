"""Summary statistics for the paper. Run: python3 analysis/summarise.py"""
import csv, collections, json, pathlib

root = pathlib.Path(__file__).resolve().parents[1]
rows = sorted(csv.DictReader(open(root / "data" / "incidents.csv")), key=lambda r: r["date"])
L = lambda a: int(a[1])
out = {}

def era(d):
    y = int(d[:4])
    return "1966-2016" if y < 2017 else "2017-2022" if y < 2023 else "2023-2024" if y < 2025 else "2025-2026"

out["n"] = len(rows)
out["by_level"] = dict(sorted(collections.Counter(r["autonomy"] for r in rows).items()))
out["by_era_level"] = {}
for r in rows:
    out["by_era_level"].setdefault(era(r["date"]), collections.Counter())[r["autonomy"]] += 1
out["by_era_level"] = {k: dict(sorted(v.items())) for k, v in out["by_era_level"].items()}
out["by_influence"] = dict(collections.Counter(r["human_influence"] for r in rows))
out["rate_reported"] = sum(r["rate_reported"] == "yes" for r in rows)
lm = [r for r in rows if int(r["date"][:4]) >= 2023]
out["lm_era_n"] = len(lm)
out["lm_rate_reported"] = sum(r["rate_reported"] == "yes" for r in lm)
cats = collections.Counter(c for r in rows for c in r["categories"].split(";"))
out["categories"] = dict(cats.most_common())
out["confidence"] = dict(collections.Counter(r["confidence"] for r in rows))

h = [r for r in rows if r["headline_level"]]
gaps = [L(r["headline_level"]) - L(r["autonomy"]) for r in h]
out["hype"] = {
    "n": len(h),
    "gaps": {r["id"]: L(r["headline_level"]) - L(r["autonomy"]) for r in h},
    "mean_gap_descriptive": round(sum(gaps) / len(gaps), 2),
    "median_gap": sorted(gaps)[len(gaps) // 2],
    "gap_distribution": dict(sorted(collections.Counter(gaps).items())),
    "inflated": sum(g > 0 for g in gaps),
    "accurate": sum(g == 0 for g in gaps),
    "deflated": sum(g < 0 for g in gaps),
    "factual_errors": sum(r["headline_error"] == "yes" for r in h),
}
# viral (press-covered) vs not: mean source level
out["mean_level_press_covered"] = round(sum(L(r["autonomy"]) for r in h) / len(h), 2)
nh = [r for r in rows if not r["headline_level"]]
out["mean_level_not_covered"] = round(sum(L(r["autonomy"]) for r in nh) / len(nh), 2)

json.dump(out, open(root / "analysis" / "summary.json", "w"), indent=2)
print(json.dumps(out, indent=2))
