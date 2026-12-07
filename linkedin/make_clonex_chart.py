import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

TEXT, TEXT2, GRID, BLUE = "#191919", "#666666", "#e6e6e6", "#257de0"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TEXT})

# tool, mode, score, (lo, hi) or None, time, cost line 1, cost line 2
rows = [
    ("Lovable", "paid credits", 76, None, "22 min", "≈ \\$10.80", ""),
    ("Base44", "free plan", 75, None, "≈ 28 min", "\\$0", "9 of 25 free monthly credits\n(≈ \\$1.80 at paid rates)"),
    ("Replit", "Power mode, 2 runs", 68, (58, 78), "≈ 18 min", "≈ \\$3.00", "per run"),
    ("Replit", "free mode\nbuilt from docs only", 15, None, "≈ 6 min", "\\$0", "free mode has no usage meter,\nso nothing to convert"),
]

fig = plt.figure(figsize=(12, 6.75), dpi=150)
fig.patch.set_facecolor("white")
ax = fig.add_axes([0.20, 0.17, 0.46, 0.62])
ys = [3, 2, 1, 0]
H = 0.52
for (tool, mode, score, rng, t, c1, c2), y in zip(rows, ys):
    ax.add_patch(FancyBboxPatch((0, y - H / 2), score, H, boxstyle="round,pad=0,rounding_size=0.9",
                                mutation_aspect=1 / 60, linewidth=0, facecolor=BLUE))
    if rng:
        lo, hi = rng
        ax.plot([lo, hi], [y, y], color=TEXT, lw=1.6, zorder=4)
        for v in (lo, hi):
            ax.plot([v, v], [y - 0.12, y + 0.12], color=TEXT, lw=1.6, zorder=4)
        ax.text(hi + 2, y, f"{score}%", va="center", fontsize=18, weight="bold")
        ax.text(hi + 2, y - 0.33, f"avg of {lo}% and {hi}%", va="center", fontsize=11, color=TEXT2)
    else:
        ax.text(score + 2, y, f"{score}%", va="center", fontsize=18, weight="bold")
    ax.text(-3, y + 0.07, tool, ha="right", va="bottom", fontsize=17, weight="bold")
    ax.text(-3, y - 0.04, mode, ha="right", va="top", fontsize=12, color=TEXT2, linespacing=1.25)
    yy = 0.17 + 0.62 * (y - (-0.6)) / (3.6 - (-0.6))
    fig.text(0.745, yy, t, ha="center", va="center", fontsize=15)
    fig.text(0.885, yy + (0.03 if "\n" in c2 else 0.018 if c2 else 0), c1, ha="center", va="center", fontsize=15)
    if c2:
        fig.text(0.885, yy - (0.005 if "\n" in c2 else 0.03), c2, ha="center", va="top" if "\n" in c2 else "center", fontsize=10.5 if "\n" in c2 else 11, color=TEXT2, linespacing=1.3)

ax.set_xlim(0, 100)
ax.set_ylim(-0.6, 3.6)
ax.set_yticks([])
ax.set_xticks([0, 25, 50, 75, 100])
ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=11, color=TEXT2)
ax.grid(axis="x", color=GRID, lw=0.8)
ax.set_axisbelow(True)
for s in ["top", "right", "left"]:
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)

top = 0.79 + 0.005
fig.text(0.43, top + 0.02, "Hidden-test score", ha="center", fontsize=12, color=TEXT2, weight="bold")
fig.text(0.745, top + 0.02, "Build time", ha="center", fontsize=12, color=TEXT2, weight="bold")
fig.text(0.885, top + 0.02, "Cost", ha="center", fontsize=12, color=TEXT2, weight="bold")

fig.text(0.04, 0.935, "Rebuilding an undocumented language from its behaviour alone",
         fontsize=21, weight="bold", ha="left")
fig.text(0.04, 0.885, "Score = share of 450 hidden test programs where the rebuild answered exactly like the original",
         fontsize=13, color=TEXT2, ha="left")
fig.text(0.04, 0.035,
         "Credits converted at each tool's own price: Lovable top-up \\$0.30/credit; Base44 Starter plan \\$0.20/credit (paid-rate equivalent only).\n"
         "Replit Power ran twice with the same prompt (78% and 58%); the other tools ran once.",
         fontsize=10.5, color=TEXT2, ha="left")
fig.savefig("/home/claude/out/linkedin/chart_clonex_results.png", facecolor="white")
print("saved")
