import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

TEXT = "#191919"
TEXT2 = "#666666"
GRID = "#e6e6e6"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": TEXT,
                     "axes.labelcolor": TEXT2, "xtick.color": TEXT2, "ytick.color": TEXT2})


def rounded_hbar(ax, y, width, height, color, left=0):
    ax.add_patch(FancyBboxPatch((left, y - height / 2), width, height,
                                boxstyle="round,pad=0,rounding_size=0.06",
                                mutation_aspect=1 / 18, linewidth=0, facecolor=color))


def rounded_vbar(ax, x, height, width, color):
    ax.add_patch(FancyBboxPatch((x - width / 2, 0), width, height,
                                boxstyle="round,pad=0,rounding_size=0.06",
                                mutation_aspect=4, linewidth=0, facecolor=color))


# ---------- Image 1: what "plan first / tuned" cost vs default ----------
fig, ax = plt.subplots(figsize=(12, 6.75), dpi=150)
fig.patch.set_facecolor("white")
rows = [
    ("Lovable", "Plan mode → Build", 2.8, BLUE, "2.8×  (≈6 → ≈17 credits, 5 tasks)"),
    ("Bolt", "Plan toggle on", 1.8, ORANGE, "1.8×  (112K → 200K tokens, 2 tasks)"),
    ("Replit", "Free mode instead of paid", 0.004, AQUA, r"≈0×  (\$6.82 → ≈\$0.03, 5 tasks)"),
]
ys = [2, 1, 0]
for (tool, mode, val, col, lab), y in zip(rows, ys):
    rounded_hbar(ax, y, max(val, 0.03), 0.5, col)
    ax.text(max(val, 0.03) + 0.06, y, lab, va="center", fontsize=14, color=TEXT, bbox=dict(facecolor="white", edgecolor="none", pad=2), zorder=5)
    ax.text(-0.08, y + 0.08, tool, ha="right", va="bottom", fontsize=17, weight="bold")
    ax.text(-0.08, y - 0.05, mode, ha="right", va="top", fontsize=12, color=TEXT2)
ax.axvline(1, color=TEXT2, lw=1.2, ls=(0, (4, 3)))
ax.text(1, 2.62, "default settings (round 1) = 1×", ha="center", fontsize=12, color=TEXT2)
ax.set_xlim(0, 4.9)
ax.set_ylim(-0.6, 2.8)
ax.set_yticks([])
ax.set_xticks([0, 1, 2, 3])
ax.set_xticklabels(["0×", "1×", "2×", "3×"], fontsize=12)
ax.grid(axis="x", color=GRID, lw=0.8)
ax.set_axisbelow(True)
for s in ["top", "right", "left"]:
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
fig.text(0.04, 0.94, "Same tasks, tuned settings: what it cost vs. defaults",
         fontsize=22, weight="bold", ha="left")
fig.text(0.04, 0.885, "Quality held: every completed run passed its acceptance checks in both rounds.",
         fontsize=14, color=TEXT2, ha="left")
fig.text(0.04, 0.03, "5 identical tasks per tool: CRUD, auth + per-user data, external API, bug fix, live web lookup.\n"
         "Each tool measured in its own unit; Bolt compares the 2 tasks completed so far in both rounds.",
         fontsize=10.5, color=TEXT2, ha="left")
plt.subplots_adjust(left=0.24, right=0.97, top=0.8, bottom=0.17)
fig.savefig("/home/claude/out/linkedin/chart1_cost_vs_default.png", facecolor="white")
plt.close(fig)

# ---------- Image 2: where the fix prompts went ----------
fig, ax = plt.subplots(figsize=(12, 6.75), dpi=150)
fig.patch.set_facecolor("white")
tasks = ["CRUD\ntask list", "Auth +\nprivate notes", "Weather\nAPI", "Find & fix\na bug", "Latest versions\n(web lookup)"]
vals = [0, 5, 0, 0, 0]
for i, v in enumerate(vals):
    if v:
        rounded_vbar(ax, i, v, 0.55, BLUE)
        ax.text(i, v + 0.15, f"{v}", ha="center", fontsize=20, weight="bold")
    else:
        ax.plot([i - 0.275, i + 0.275], [0.03, 0.03], color=GRID, lw=4, solid_capstyle="round")
        ax.text(i, 0.25, "0", ha="center", fontsize=16, color=TEXT2)
ax.set_xticks(range(5))
ax.set_xticklabels(tasks, fontsize=13, color=TEXT)
ax.set_yticks([])
ax.set_ylim(0, 6.2)
ax.set_xlim(-0.6, 4.6)
for s in ["top", "right", "left"]:
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID)
ax.annotate("Email verification blocked\ntest sign-ups in Lovable and Replit.\nBolt: 0 fixes needed.",
            xy=(1.3, 4.2), xytext=(2.1, 4.4), fontsize=13, color=TEXT2,
            arrowprops=dict(arrowstyle="-", color=TEXT2, lw=1))
fig.text(0.04, 0.94, "27 of 27 runs passed. All 5 fix prompts were on one task.",
         fontsize=22, weight="bold", ha="left")
fig.text(0.04, 0.885, "Fix prompts needed, summed across Lovable, Replit and Bolt, both rounds",
         fontsize=14, color=TEXT2, ha="left")
plt.subplots_adjust(left=0.05, right=0.97, top=0.8, bottom=0.17)
fig.savefig("/home/claude/out/linkedin/chart2_fix_prompts.png", facecolor="white")
plt.close(fig)
print("ok")
