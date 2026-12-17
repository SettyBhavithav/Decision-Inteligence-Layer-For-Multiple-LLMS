"""Draw the paper's figures from analysis/output/results.json (no hand-typed data).
Run:  python make_figures.py <project root>
"""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = sys.argv[1]
A = os.path.join(ROOT, "journal_paper", "analysis")
FIG = os.path.join(ROOT, "journal_paper", "latex", "figures")
os.makedirs(FIG, exist_ok=True)
R = json.load(open(os.path.join(A, "output", "results.json"), encoding="utf-8"))

BLUE, ORANGE, INK, INK2, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": INK2,
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2})

# ---------- Fig. 2: paired accuracy per suite x benchmark ----------
SUITE_LABEL = {"homogeneous_llama11b": "Llama-11B", "homogeneous_nemotron30b": "Nemotron-30B",
               "heterogeneous_mixed": "Mixed"}
BENCH_LABEL = {"gsm8k": "GSM8K", "hotpotqa": "HotpotQA", "humaneval": "HumanEval", "mmlu": "MMLU"}
fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.6), sharey=True)
for ax, b in zip(axes, ["gsm8k", "hotpotqa", "humaneval", "mmlu"]):
    cells = [c for c in R["cells"].values() if c["benchmark"] == b]
    x = range(len(cells))
    w = 0.38
    bb = [100 * c["baseline_acc"] for c in cells]
    dd = [100 * c["dils_acc"] for c in cells]
    ax.bar([i - w / 2 - 0.01 for i in x], bb, w, color=BLUE, label="Baseline (worker + peer reviewer)", zorder=3)
    ax.bar([i + w / 2 + 0.01 for i in x], dd, w, color=ORANGE, hatch="///", edgecolor="white", linewidth=0,
           label="DILS (worker + gate + verifier + recovery)", zorder=3)
    for i, (p, q, c) in enumerate(zip(bb, dd, cells)):
        ax.text(i - w / 2 - 0.01, p + 1.5, f'{c["baseline_correct"]}', ha="center", va="bottom", fontsize=7, color=INK2)
        ax.text(i + w / 2 + 0.01, q + 1.5, f'{c["dils_correct"]}', ha="center", va="bottom", fontsize=7, color=INK2)
    ax.set_xticks(list(x))
    ax.set_xticklabels([SUITE_LABEL[c["suite"]] for c in cells], rotation=25, ha="right", fontsize=7.5)
    ax.set_title(BENCH_LABEL[b], fontsize=9, color=INK)
    ax.set_ylim(0, 108)
    ax.grid(axis="y", color=GRID, zorder=0)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
axes[0].set_ylabel("Accuracy (%) on 20 tasks")
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="upper center", ncol=2, frameon=False, fontsize=8, bbox_to_anchor=(0.5, 1.04))
fig.tight_layout(rect=(0, 0, 1, 0.9))
fig.savefig(os.path.join(FIG, "fig_accuracy_by_cell.png"), dpi=300)
plt.close(fig)

# ---------- Fig. 3: reliability of the DILS confidence score ----------
# Rebuild per-record pairs from the raw logs, same exclusions as compute_results.py.
RES = os.path.join(ROOT, "Datasets of previouspaper", "results", "real_external_validation")
conf, corr = [], []
for s in SUITE_LABEL:
    for b in BENCH_LABEL:
        if f"{s}/{b}" in R["excluded_cells"]:
            continue
        for r in json.load(open(os.path.join(RES, s, f"{b}_dils.json"), encoding="utf-8")):
            if r["error"]:
                continue
            conf.append(float(r["confidence"])); corr.append(1 if r["correct"] else 0)
edges = [0.75, 0.80, 0.85, 0.90, 0.95, 1.0]
mids, accs, ns = [], [], []
for lo, hi in zip(edges[:-1], edges[1:]):
    idx = [i for i, c in enumerate(conf) if lo < c <= hi]
    if idx:
        mids.append(sum(conf[i] for i in idx) / len(idx))
        accs.append(sum(corr[i] for i in idx) / len(idx))
        ns.append(len(idx))
fig, ax = plt.subplots(figsize=(3.4, 3.0))
ax.plot([0.75, 1.0], [0.75, 1.0], color=INK2, linestyle="--", linewidth=1, label="Perfect calibration", zorder=2)
ax.plot(mids, accs, color=BLUE, marker="o", markersize=6, linewidth=2, label="DILS score (all 219 runs)", zorder=3)
for m, a, n in zip(mids, accs, ns):
    ax.annotate(f"n={n}", (m, a), textcoords="offset points", xytext=(7, -3), fontsize=7, color=INK2)
ax.set_xlim(0.75, 1.0); ax.set_ylim(0.0, 1.0)
ax.set_xlabel("Mean DILS confidence score in bin")
ax.set_ylabel("Observed accuracy in bin")
ax.grid(color=GRID, zorder=0)
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=7.5, loc="upper left")
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig_confidence_reliability.png"), dpi=300)
plt.close(fig)

# ---------- Fig. 1: architecture of the supervision layer (diagram, no data) ----------
fig, ax = plt.subplots(figsize=(7.2, 2.9))
ax.set_xlim(0, 100); ax.set_ylim(0, 40); ax.axis("off")

def box(x, y, w, h, text, fc="#f4f8fe", ec=BLUE):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2", fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=7.6, color=INK, wrap=True)

def arrow(x1, y1, x2, y2, text=None, dx=0, dy=1.3):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.1))
    if text:
        ax.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, text, ha="center", va="bottom", fontsize=6.8, color=INK2)

box(0.5, 16, 12, 8, "Task\n(benchmark\nprompt)", fc="#ffffff", ec=INK2)
box(17, 16, 14, 8, "Worker agent\n(role-specific\nprompt)")
box(36, 16, 15, 8, "Confidence\nscore s and\ntrust T(role)")
box(56, 16, 13, 8, "Decision\ngate\nT·s ≥ τ ?")
box(74, 27, 13, 8, "Accept\n(no audit)", fc="#ffffff", ec=INK2)
box(74, 5, 13, 9, "Verifier\n(LLM judge, or\ndoctests for code)")
box(89.5, 16, 10, 8, "Final\nanswer", fc="#ffffff", ec=INK2)
box(45, 0.5, 20, 8, "Recovery: one\ncritique-guided retry,\nthen re-verify", fc="#fff3ec", ec=ORANGE)
arrow(12.9, 20, 16.6, 20)
arrow(31.4, 20, 35.6, 20)
arrow(51.4, 20, 55.6, 20)
arrow(69.4, 22, 73.6, 30, "yes", dx=-2.5, dy=0.3)
arrow(69.4, 18, 73.6, 10, "no, or always-audit", dx=-7.5, dy=-2.4)
arrow(87.4, 30, 92, 24.4)
arrow(87.4, 10, 92, 15.6, "accept", dx=2.6, dy=-1.6)
arrow(73.6, 7, 65.4, 4.5, "reject", dx=0, dy=0.6)
ax.annotate("", xy=(80.5, 4.6), xytext=(65.4, 2.5),
            arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.0, connectionstyle="arc3,rad=0.35"))
ax.text(44, 33, "Trust update after each task: T ← T + α (target − T)", fontsize=7.2, color=INK2, ha="center")
ax.annotate("", xy=(43.5, 24.6), xytext=(43.5, 32), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.9, linestyle=":"))
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig_architecture.png"), dpi=300)
plt.close(fig)

# ---------- Fig. 1a: full DILS framework (diagram of the repository's modules, no data) ----------
fig, ax = plt.subplots(figsize=(7.2, 4.3))
ax.set_xlim(0, 100); ax.set_ylim(0, 62); ax.axis("off")
GREY = "#ffffff"
# input / planning lane
box(0.5, 50, 12, 8, "User query\n(+ complexity)", fc=GREY, ec=INK2)
box(17, 50, 15, 8, "Planner agent\n(subtasks, roles,\ndependencies)")
box(36.5, 50, 15, 8, "Task scheduler\n(dependency\ngraph)")
box(55, 50, 21.5, 8, "Communication manager\n(may skip citation and\nreviewer if T·ĉ is high)")
# specialist agents
box(17, 32, 58, 10, "Specialist agents:  research  ·  writing  ·  citation  ·  reviewer\n(each returns an answer, reasoning and a self-reported confidence)")
# decision layer
ax.add_patch(FancyBboxPatch((0.8, 2.2), 76, 22, boxstyle="round,pad=0.4,rounding_size=1.5", fc="#f9fbff", ec=BLUE, lw=1.0, ls="--"))
ax.text(2.5, 22.2, "Decision Intelligence Layer", fontsize=7.6, color=BLUE, ha="left", va="center", fontweight="bold")
box(3, 6, 16, 12, "Confidence\nestimator\n(structural score +\nlogistic calibration)")
box(22, 6, 15, 12, "Trust engine\n(per-role trust,\nadaptive reward,\nescalating penalty)")
box(40, 6, 16, 12, "Decision engine\nR = T·ĉ vs.\ncomplexity-scaled\nthresholds")
box(59, 6, 16, 12, "Failure attribution\n(LLM audit of the\ntrajectory, earliest\ndecisive error)")
# right column
box(81, 32, 18, 10, "Verification\nagent\n(claims, evidence,\ncitations)")
box(81, 13, 18, 10, "Retry with\nrejection reason\n(budget 2 to 4)", fc="#fff3ec", ec=ORANGE)
box(81, 50, 18, 8, "Aggregator →\nfinal response", fc=GREY, ec=INK2)
box(81, 0.5, 18, 8, "Memory (SQLite):\nsubtasks, trust\nhistory, failures", fc=GREY, ec=INK2)
arrow(12.9, 54, 16.6, 54)
arrow(32.4, 54, 36.1, 54)
arrow(51.9, 54, 54.6, 54)
arrow(65.5, 49.6, 60, 42.4)
arrow(46, 31.6, 46, 18.4)
ax.text(47, 25.5, "answer, confidence", fontsize=6.6, color=INK2, ha="left")
arrow(56.4, 12, 58.6, 12)
arrow(75.4, 37, 80.6, 37, "VERIFY", dy=0.5)
arrow(90, 31.6, 90, 23.4, "reject", dx=3.2, dy=-0.5)
ax.annotate("", xy=(75.4, 35), xytext=(80.6, 18), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.0, connectionstyle="arc3,rad=-0.2"))
arrow(90, 42.4, 90, 49.6, "accept", dx=3.4, dy=-0.4)
arrow(75.4, 9, 80.6, 4.5)
fig.tight_layout()
fig.savefig(os.path.join(FIG, "fig_framework.png"), dpi=300)
plt.close(fig)
print("figures written to", FIG)
