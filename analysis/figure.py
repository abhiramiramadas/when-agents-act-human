"""Draws figures/timeline.svg from the database. Run: python3 analysis/figure.py"""
import csv, pathlib
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
root = pathlib.Path(__file__).resolve().parents[1]
rows = list(csv.DictReader(open(root / "data" / "incidents.csv")))
def t(d):
    y = int(d[:4]); m = int(d[5:7]) if len(d) > 4 else 6
    return y + (m - .5) / 12
def x(v):  # compress 1965-2022, stretch 2023-2026
    return (v - 1965) / 58 * 3 if v < 2023 else 3.4 + (v - 2023) / 4 * 6
fig, ax = plt.subplots(figsize=(10, 4.2), dpi=100)
for r in rows:
    lvl = int(r["autonomy"][1]); hot = lvl == 5
    ax.scatter(x(t(r["date"])), lvl, s=70 if hot else 40, color="#1f6feb" if hot else "#9ca3af", zorder=3)
ax.set_yticks(range(6), ["A0 Scripted", "A1 Human-written", "A2 Prompted", "A3 Designed setting", "A4 Open emergence", "A5 Off-task"])
ticks = [1970, 1990, 2010, 2023, 2024, 2025, 2026]
ax.set_xticks([x(v) for v in ticks], [str(v) for v in ticks])
ax.axvline(3.2, color="#d1d5db", ls="--", lw=1)
ax.grid(axis="y", color="#eee"); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.set_title("Off-task emergence appears only in 2025 and 2026 (34 incidents)", loc="left", fontsize=12, fontweight="bold")
ax.text(1.6, -0.9, "1965-2022 compressed", ha="center", fontsize=8, color="#6b7280")
ax.text(6.4, -0.9, "2023-2026 stretched", ha="center", fontsize=8, color="#6b7280")
fig.tight_layout(); fig.savefig(root / "figures" / "timeline.svg"); fig.savefig(root / "figures" / "timeline.png")
print("saved")
