"""Compact black-and-white overview of DILS for the paper (Figure 1).
The full project flowchart (every module and file) goes in the appendix / repository.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Polygon, Rectangle

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 6.6})
fig = plt.figure(figsize=(7.2, 2.76), dpi=300); ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(-0.1, 16.1); ax.set_ylim(-1.6, 4.6); ax.axis("off"); ax.set_aspect("equal")
LW = 0.8

def box(x, y, text, w=1.9, h=0.7, bold=False):
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fill=False, lw=LW))
    ax.text(x, y, text, ha="center", va="center", fontweight="bold" if bold else "normal", linespacing=1.15)
    return dict(x=x, y=y, w=w, h=h)

def oval(x, y, text, w=1.5, h=0.75):
    ax.add_patch(Ellipse((x, y), w, h, fill=False, lw=LW))
    ax.text(x, y, text, ha="center", va="center", linespacing=1.15)
    return dict(x=x, y=y, w=w, h=h)

def diamond(x, y, text, w=1.9, h=0.95):
    ax.add_patch(Polygon([(x - w / 2, y), (x, y + h / 2), (x + w / 2, y), (x, y - h / 2)], closed=True, fill=False, lw=LW))
    ax.text(x, y, text, ha="center", va="center", linespacing=1.1)
    return dict(x=x, y=y, w=w, h=h)

def cyl(x, y, text, w=2.0, h=0.8):
    e = 0.16
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fill=False, lw=0, edgecolor="none"))
    ax.plot([x - w / 2, x - w / 2], [y - h / 2, y + h / 2], color="k", lw=LW)
    ax.plot([x + w / 2, x + w / 2], [y - h / 2, y + h / 2], color="k", lw=LW)
    ax.add_patch(Ellipse((x, y + h / 2), w, e * 2, fill=False, lw=LW))
    from matplotlib.patches import Arc
    ax.add_patch(Arc((x, y - h / 2), w, e * 2, theta1=180, theta2=360, lw=LW))
    ax.text(x, y - 0.04, text, ha="center", va="center", linespacing=1.15)
    return dict(x=x, y=y, w=w, h=h)

def L(B, side):
    x, y, w, h = B["x"], B["y"], B["w"], B["h"]
    return {"l": (x - w / 2, y), "r": (x + w / 2, y), "t": (x, y + h / 2), "b": (x, y - h / 2)}[side]

def path(pts, dashed=False, arrow=True, both=False):
    ls = (0, (3, 2)) if dashed else "-"
    xs, ys = zip(*pts)
    ax.plot(xs[:-1] + (xs[-1],), ys, color="k", lw=LW, ls=ls, solid_capstyle="butt")
    if arrow:
        ax.annotate("", xy=pts[-1], xytext=pts[-2],
                    arrowprops=dict(arrowstyle="-|>", color="k", lw=LW, mutation_scale=7, shrinkA=0, shrinkB=0))
    if both:
        ax.annotate("", xy=pts[0], xytext=pts[1],
                    arrowprops=dict(arrowstyle="-|>", color="k", lw=LW, mutation_scale=7, shrinkA=0, shrinkB=0))

def lab(x, y, t, ha="left", va="center", style="normal"):
    ax.text(x, y, t, ha=ha, va=va, fontsize=5.9, style=style)

TOP = 4.0
# ---- orchestration
q = oval(0.75, TOP, "User\nquery", w=1.2)
pl = box(2.5, TOP, "Planner\n(subtasks)", w=1.5)
sc = box(4.3, TOP, "Scheduler\n(task graph)", w=1.6)
tr = diamond(6.4, TOP, "Trusted\nrole?", w=1.7, h=0.9)
ag = box(13.45, TOP, "Aggregator", w=1.6)
fin = oval(15.35, TOP, "Final\nanswer", w=1.2)
for a, b in [(q, pl), (pl, sc), (sc, tr), (ag, fin)]:
    path([L(a, "r"), L(b, "l")])
path([L(tr, "r"), L(ag, "l")]); lab(7.5, TOP + 0.08, "yes: skip this step", va="bottom")

# ---- worker and model access
wk = box(6.4, 2.6, "Specialist agent\n(research, writing,\ncitation, review)", w=2.0, h=0.85)
llm = box(4.2, 2.6, "LLM API\n(22 models,\n10 providers)", w=1.6, h=0.85)
path([L(tr, "b"), L(wk, "t")]); lab(6.5, 3.33, "no")
path([L(llm, "r"), L(wk, "l")], dashed=True, both=True)

# ---- Decision Intelligence Layer
ax.add_patch(Rectangle((8.15, -0.05), 7.3, 3.15, fill=False, lw=0.7, ls=(0, (5, 3)), edgecolor="#444444"))
ax.text(8.25, 2.98, "Decision Intelligence Layer", ha="left", va="top", fontweight="bold", fontsize=6.8)
cf = box(9.4, 2.15, "Confidence engine\n(calibrated c)", w=2.0)
te = box(9.4, 1.05, "Trust engine\n(role trust T)", w=2.0)
de = box(11.75, 1.6, "Decision engine\nU = T·c·(1−ρ)²", w=1.8, h=0.8)
ro = diamond(13.45, 1.6, "Decision?", w=1.3, h=0.8)
vf = box(14.75, 0.45, "Verifier", w=1.0, h=0.55)
path([L(wk, "r"), (7.9, 2.6), (7.9, 2.15), L(cf, "l")])
path([L(cf, "r"), (10.62, 2.15), (10.62, 1.75), (L(de, "l")[0], 1.75)])
path([L(te, "r"), (10.62, 1.05), (10.62, 1.45), (L(de, "l")[0], 1.45)])
path([L(de, "r"), L(ro, "l")])
path([L(ro, "t"), L(ag, "b")]); lab(13.53, 2.45, "ACCEPT")
path([L(ro, "r"), (14.75, 1.6), L(vf, "t")]); lab(14.2, 1.67, "VERIFY", va="bottom")
path([L(vf, "r"), (15.65, 0.45), (15.65, 3.25), (14.0, 3.25), (14.0, TOP - 0.35)])
lab(15.72, 1.9, "correct", style="italic")

# ---- not accepted
rl = diamond(13.45, -0.75, "Retries\nleft?", w=1.3, h=0.8)
path([L(ro, "b"), L(rl, "t")]); lab(13.37, 0.5, "RETRY /\nREGENERATE /\nREJECT", ha="right")
path([L(vf, "b"), (14.75, -0.75), L(rl, "r")]); lab(14.82, -0.3, "incorrect", style="italic")
fa = box(10.8, -0.75, "Failure attribution\n+ trust penalty", w=2.1)
path([L(rl, "l"), L(fa, "r")]); lab(12.0, -0.68, "yes", va="bottom")
path([L(fa, "l"), (6.4, -0.75), L(wk, "b")]); lab(6.5, 0.75, "retry with\nfeedback", style="italic")
path([L(rl, "b"), (13.45, -1.3)], arrow=True)
lab(13.45, -1.33, "no: flag for a human", ha="center", va="top")

# ---- memory
me = cyl(4.2, 0.35, "Memory\n(trust history,\nfailures, conversations)", w=2.75, h=0.95)
path([L(fa, "b"), (10.8, -1.4), (4.2, -1.4), (4.2, 0.35 - 0.475)], dashed=True)
lab(7.4, -1.34, "log failure", va="bottom", style="italic")

fig.savefig("/home/claude/figs/fig_architecture_compact.png", bbox_inches="tight", pad_inches=0.03)
fig.savefig("/home/claude/figs/fig_architecture_compact.pdf", bbox_inches="tight", pad_inches=0.03)
fig.savefig("/home/claude/figs/fig_architecture_compact.svg", bbox_inches="tight", pad_inches=0.03)
