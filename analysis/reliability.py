"""Agreement between the primary coding and outside model coders. Run: python3 analysis/reliability.py"""
import csv, json, pathlib, collections
root = pathlib.Path(__file__).resolve().parents[1]
me = {r["id"]: r for r in csv.DictReader(open(root / "data" / "incidents.csv"))}
def load(name):
    out = {}
    for line in open(root / "data" / "reliability" / name):
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if c and c[0].startswith("I") and c[0][1:].isdigit():
            out[c[0]] = {"autonomy": c[1], "human_influence": c[2], "headline_level": "" if c[3] == "-" else c[3]}
    return out
coders = {"primary": {k: {"autonomy": v["autonomy"], "human_influence": v["human_influence"], "headline_level": v["headline_level"]} for k, v in me.items()},
          "gemini": load("gemini_codes.md"), "chatgpt": load("chatgpt_codes.md")}
lv = lambda a: int(a[1])
def kappa(a, b, cats, weight=None):
    n = len(a); idx = {c: i for i, c in enumerate(cats)}; k = len(cats)
    W = lambda i, j: (0 if i == j else 1) if weight is None else (abs(i - j) / (k - 1)) ** (1 if weight == "linear" else 2)
    obs = sum(W(idx[x], idx[y]) for x, y in zip(a, b)) / n
    pa = collections.Counter(a); pb = collections.Counter(b)
    exp = sum(pa[ci] * pb[cj] * W(i, j) for i, ci in enumerate(cats) for j, cj in enumerate(cats)) / n / n
    return round(1 - obs / exp, 3) if exp else None
A = ["A0", "A1", "A2", "A3", "A4", "A5"]; H = ["none", "setup", "during", "directed"]
res = {}
ids = sorted(me)
for x, y in [("primary", "gemini"), ("primary", "chatgpt"), ("gemini", "chatgpt")]:
    a = [coders[x][i]["autonomy"] for i in ids]; b = [coders[y][i]["autonomy"] for i in ids]
    h1 = [coders[x][i]["human_influence"] for i in ids]; h2 = [coders[y][i]["human_influence"] for i in ids]
    hid = [i for i in ids if coders[x][i]["headline_level"] and coders[y][i]["headline_level"]]
    res[f"{x}_vs_{y}"] = {
        "autonomy_exact": f"{sum(p == q for p, q in zip(a, b))}/{len(ids)}",
        "autonomy_within_1": f"{sum(abs(lv(p) - lv(q)) <= 1 for p, q in zip(a, b))}/{len(ids)}",
        "autonomy_kappa": kappa(a, b, A),
        "autonomy_weighted_kappa_quadratic": kappa(a, b, A, "quadratic"),
        "influence_exact": f"{sum(p == q for p, q in zip(h1, h2))}/{len(ids)}",
        "influence_kappa": kappa(h1, h2, H),
        "headline_exact": f"{sum(coders[x][i]['headline_level'] == coders[y][i]['headline_level'] for i in hid)}/{len(hid)}",
        "disagree_autonomy": {i: [coders[x][i]["autonomy"], coders[y][i]["autonomy"]] for i in ids if coders[x][i]["autonomy"] != coders[y][i]["autonomy"]},
    }
# hype gap under each coder's own codes
hyp = {}
H9 = [i for i in ids if me[i]["headline_level"]]
for c in coders:
    g = [lv(coders[c][i]["headline_level"]) - lv(coders[c][i]["autonomy"]) for i in H9 if coders[c][i]["headline_level"]]
    hyp[c] = {"n": len(g), "inflated": sum(x > 0 for x in g), "mean_gap": round(sum(g) / len(g), 2)}
res["hype_gap_by_coder"] = hyp
# level distributions
res["levels_by_coder"] = {c: dict(sorted(collections.Counter(coders[c][i]["autonomy"] for i in ids).items())) for c in coders}
json.dump(res, open(root / "analysis" / "reliability.json", "w"), indent=2)
print(json.dumps(res, indent=1))
