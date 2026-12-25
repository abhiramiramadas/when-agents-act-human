"""Figures for the paper PDF. Run: python3 analysis/paper_figures.py"""
import csv, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family": "serif", "font.size": 9})
root = pathlib.Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(root / "data" / "incidents.csv")))
def t(d):
    y = int(d[:4]); m = int(d[5:7]) if len(d) > 4 else 6
    return y + (m - .5) / 12
def x(v): return (v - 1965) / 58 * 3 if v < 2023 else 3.4 + (v - 2023) / 4 * 6
lab = {"I01": "ELIZA", "I03": "Boids", "I05": "Sugarscape", "I07": "Tay", "I09": "Facebook bots", "I11": "Hide-and-seek", "I14": "Smallville",
       "I18": "Truth Terminal", "I21": "Sid religion", "I24": "Project Vend", "I27": "Claude bliss", "I28": "Blackmail test", "I29": "Moltbook viral",
       "I31": "OpenAI board", "I34": "EIM-1"}
off = {"I05": (0, 6, "center"), "I14": (0, 6, "center"), "I09": (-4, 6, "right"), "I11": (4, 6, "left"), "I21": (0, -11, "center"), "I18": (0, 6, "center"), "I31": (0, -11, "center"), "I34": (-6, -11, "right"), "I29": (-6, 3, "right"), "I28": (5, -9, "left")}
fig, ax = plt.subplots(figsize=(6.5, 3.2))
seen = {}
for r in sorted(rows, key=lambda r: r["date"]):
    lvl = int(r["autonomy"][1]); hot = lvl == 5; tx = x(t(r["date"]))
    k = (lvl, round(tx * 3)); n = seen.get(k, 0); seen[k] = n + 1
    y = lvl + [0, .18, -.18][n % 3]
    ax.scatter(tx, y, s=36 if hot else 22, color="#1f5fbf" if hot else "#8c8c8c", zorder=3)
    if r["id"] in lab:
        dx, dy, ha = off.get(r["id"], (5, 3, "left"))
        ax.annotate(lab[r["id"]], (tx, y), xytext=(dx, dy), textcoords="offset points", ha=ha, fontsize=7, color="#222" if hot else "#555")
ax.set_yticks(range(6), ["A0 Scripted", "A1 Human-written", "A2 Prompted", "A3 Designed setting", "A4 Open emergence", "A5 Off-task"])
ticks = [1970, 1990, 2010, 2023, 2024, 2025, 2026]
ax.set_xticks([x(v) for v in ticks], [str(v) for v in ticks]); ax.set_ylim(-.6, 5.6); ax.set_xlim(-.1, 9.6)
ax.axvline(3.2, color="#bbb", ls="--", lw=.8)
ax.text(1.6, -1.5, "1965–2022 (compressed)", ha="center", fontsize=7, color="#666", transform=ax.transData, clip_on=False)
ax.text(6.4, -1.5, "2023–2026 (stretched)", ha="center", fontsize=7, color="#666", clip_on=False)
ax.grid(axis="y", color="#eee"); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
fig.tight_layout(); fig.savefig(root / "paper" / "fig1_timeline.pdf")

h = [r for r in rows if r["headline_level"]]
h.sort(key=lambda r: (int(r["autonomy"][1]) - int(r["headline_level"][1]), r["date"]))
names = {"I09": "Facebook bots (2017)", "I18": "Truth Terminal (2024)", "I21": "Project Sid religion (2024)", "I24": "Project Vend (2025)", "I25": "AI Village charity (2025)",
         "I27": "Claude bliss (2025)", "I29": "Moltbook viral posts (2026)", "I31": "OpenAI message board (2026)", "I34": "EIM-1 wedding (2026)"}
fig, ax = plt.subplots(figsize=(6.5, 2.9))
for i, r in enumerate(h):
    s, hl = int(r["autonomy"][1]), int(r["headline_level"][1]); y = len(h) - 1 - i
    ax.plot([s, hl], [y, y], color="#1f5fbf", alpha=.45, lw=2.5, zorder=2)
    ax.scatter(s, y, s=40, color="#8c8c8c", zorder=3, label="Primary source" if i == 0 else None)
    ax.scatter(hl, y, s=40 if hl != s else 14, color="#1f5fbf", zorder=4, label="Headline" if i == 0 else None)
    if r["headline_error"] == "yes": ax.text(5.35, y, "factual error", va="center", fontsize=7, color="#666")
ax.set_yticks(range(len(h)), [names[r["id"]] for r in reversed(h)])
ax.set_xticks(range(6), [f"A{i}" for i in range(6)]); ax.set_xlim(-.3, 6.4)
ax.grid(axis="x", color="#eee"); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(loc="lower left", fontsize=7, frameon=False)
fig.tight_layout(); fig.savefig(root / "paper" / "fig2_hype_gap.pdf")
fig.savefig("/tmp/fig2.png", dpi=110); plt.figure(1); plt.savefig("/tmp/fig1.png", dpi=110)
print("ok")
