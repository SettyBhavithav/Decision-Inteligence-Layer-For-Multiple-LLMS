"""Draw the four result figures of the v2 paper from the dils_v2_q1 results.
Run from the dils_v2_q1 folder: python ..\\journal_paper_v2\\analysis\\make_figures_v2.py  (needs matplotlib, pydantic, scipy)
"""
import sys, json, csv, math, pathlib
sys.path.insert(0, 'analysis'); sys.path.insert(0, 'src')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
import build_tables as B
import dils
OUT = pathlib.Path(__file__).resolve().parent.parent / 'latex' / 'figures'
BLUE, ORANGE, GRID, TXT, TXT2 = '#257de0', '#f47230', '#e6e6e6', '#191919', '#666666'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': '#999999',
                     'axes.labelcolor': TXT, 'xtick.color': TXT2, 'ytick.color': TXT2, 'axes.spines.top': False,
                     'axes.spines.right': False})
T = pathlib.Path('results/tables')
rd = lambda n: list(csv.DictReader(open(T / f'{n}.csv')))

# 1. overall accuracy per method with Wilson CI
cost = [r for r in rd('table5_cost') if r['group'] == 'ALL']
names = {'single': 'Single', 'cot': 'CoT', 'self_consistency': 'Self-consistency', 'debate': 'Debate',
         'worker_reviewer': 'Worker-reviewer', 'DILS': 'DILS'}
n = 2196
fig, ax = plt.subplots(figsize=(3.4, 2.4), dpi=300)
ys = list(range(len(cost)))[::-1]
for y, r in zip(ys, cost):
    acc = float(r['acc %']) / 100; lo, hi = B.wilson(round(acc * n), n)
    ax.barh(y, acc * 100, height=0.55, color=BLUE, edgecolor='white', linewidth=1)
    ax.errorbar(acc * 100, y, xerr=[[acc * 100 - lo * 100], [hi * 100 - acc * 100]], color=TXT, lw=1, capsize=2)
    ax.text(hi * 100 + 0.6, y, f"{acc*100:.1f}%  ({float(r['calls/item']):.1f} calls)", va='center', fontsize=7, color=TXT)
ax.set_yticks(ys); ax.set_yticklabels([names[r['method']] for r in cost])
ax.set_xlim(60, 100); ax.set_xlabel('Accuracy on 2,196 test items (%)')
ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
fig.tight_layout(); fig.savefig(OUT / 'fig_v2_accuracy.png'); plt.close(fig)

# 2. routing: share and accuracy per decision (two panels, one axis each)
dec = [r for r in rd('table6_decisions') if r['group'] == 'ALL']
order = ['ACCEPT', 'VERIFY', 'RETRY', 'REGENERATE', 'REJECT']
dec = sorted(dec, key=lambda r: order.index(r['decision']))
fig, (a1, a2) = plt.subplots(1, 2, figsize=(3.4, 2.2), dpi=300, sharey=True)
ys = list(range(len(dec)))[::-1]
for y, r in zip(ys, dec):
    a1.barh(y, float(r['share %']), height=0.55, color=BLUE, edgecolor='white')
    a1.text(float(r['share %']) + 1, y, f"{float(r['share %']):.1f}", va='center', fontsize=7)
    a2.barh(y, float(r['final acc % in this bucket']), height=0.55, color=BLUE, edgecolor='white')
    a2.text(float(r['final acc % in this bucket']) + 1, y, f"{float(r['final acc % in this bucket']):.1f}", va='center', fontsize=7)
a1.set_yticks(ys); a1.set_yticklabels([r['decision'] for r in dec])
a1.set_xlim(0, 60); a1.set_xlabel('Share (%)'); a2.set_xlim(0, 110); a2.set_xlabel('Accuracy (%)')
for a in (a1, a2):
    a.xaxis.grid(True, color=GRID, lw=0.6); a.set_axisbelow(True)
fig.tight_layout(); fig.savefig(OUT / 'fig_v2_routing.png'); plt.close(fig)

# 3. heterogeneous: change in accuracy when the reviewer is swapped
het = rd('table7_hetero')
short = {'nemotron-3.5-lightning-30b': 'Lightning', 'nemotron-3-ultra': 'Ultra', 'minimax-m3.1-flash': 'MiniMax',
         'step-5-preview': 'Step 5'}
pairs = []
for r in het:
    k = f"{short[r['worker']]} ← {short[r['reviewer (hetero)']]}"
    if k not in pairs: pairs.append(k)
fig, ax = plt.subplots(figsize=(3.4, 2.6), dpi=300)
for j, (meth, col, off, lab) in enumerate([('DILS', BLUE, 0.15, 'DILS'), ('worker_reviewer', ORANGE, -0.15, 'Worker-reviewer')]):
    rows = [r for r in het if r['method'] == meth]
    for r in rows:
        k = f"{short[r['worker']]} ← {short[r['reviewer (hetero)']]}"
        y = len(pairs) - 1 - pairs.index(k) + off
        d = float(r['diff (pp)']); lo, hi = [float(x) for x in r['95% CI (pp)'].strip('[]').split(',')]
        ax.errorbar(d, y, xerr=[[d - lo], [hi - d]], fmt='o' if meth == 'DILS' else 's', ms=4.5, color=col,
                    mec='white', mew=0.8, lw=1.2, capsize=2, label=lab if r is rows[0] else None)
ax.axvline(0, color='#999999', lw=0.8)
ax.set_yticks(range(len(pairs))); ax.set_yticklabels(pairs[::-1], fontsize=8)
ax.set_xlabel('Accuracy change, other-company reviewer (pp)', fontsize=7.5); ax.set_xlim(-11.5, 5.5)
ax.xaxis.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True)
ax.legend(frameon=False, fontsize=7, loc='lower center', bbox_to_anchor=(0.45, 1.0), ncol=2)
fig.tight_layout(); fig.subplots_adjust(right=0.95); fig.savefig(OUT / 'fig_v2_hetero.png', bbox_inches='tight'); plt.close(fig)

# 4. reliability: pooled test items, raw agreement vs calibrated confidence
recs = B.load_records(); cal, base = dils.fit_calibrators(recs)
test = [r for r in recs if r['split'] == 'test']
raw = [r['agreement'] for r in test]; y = [r['correct']['cot'] for r in test]
calc = [cal[(r['model'], r['dataset'])](r['agreement']) for r in test]
def curve(c):
    xs, ys, ns = [], [], []
    for b in range(10):
        idx = [i for i, v in enumerate(c) if (b / 10 <= v < (b + 1) / 10) or (b == 9 and v == 1.0)]
        if len(idx) >= 20:
            xs.append(sum(c[i] for i in idx) / len(idx)); ys.append(sum(y[i] for i in idx) / len(idx)); ns.append(len(idx))
    return xs, ys
fig, ax = plt.subplots(figsize=(3.2, 2.6), dpi=300)
ax.plot([0, 1], [0, 1], color='#999999', lw=0.8, ls='--')
for c, col, lab, mk in [(raw, ORANGE, f'Raw agreement (ECE {B.ece(raw, y):.3f})', 's'),
                        (calc, BLUE, f'Calibrated (ECE {B.ece(calc, y):.3f})', 'o')]:
    xs, ys2 = curve(c); ax.plot(xs, ys2, color=col, lw=2, marker=mk, ms=4.5, mec='white', mew=0.8, label=lab)
ax.set_xlim(0, 1.02); ax.set_ylim(0, 1.02); ax.set_xlabel('Confidence'); ax.set_ylabel('Observed accuracy (CoT answer)')
ax.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True); ax.legend(frameon=False, fontsize=7, loc='upper left')
fig.tight_layout(); fig.savefig(OUT / 'fig_v2_reliability.png'); plt.close(fig)
print('pooled ECE raw', round(B.ece(raw, y), 3), 'cal', round(B.ece(calc, y), 3), 'AUROC', round(B.auroc(raw, y), 3), 'n', len(y),
      'brier raw', round(sum((a-b)**2 for a,b in zip(raw,y))/len(y),3), 'cal', round(sum((a-b)**2 for a,b in zip(calc,y))/len(y),3))

# 5. selective accuracy: release only the most confident share of items (risk-coverage view)
sel = json.load(open('results/selective_curves.json'))
fig, ax = plt.subplots(figsize=(3.4, 2.5), dpi=300)
for name, col, lab, ls in [('CoT answer, calibrated 5-sample confidence', BLUE, 'Calibrated confidence (CoT answer)', '-'),
                           ('SC-5 answer, vote share', ORANGE, 'Raw vote share (SC-5 answer)', '--')]:
    acc = sel[name]; xs = [100 * (i + 1) / len(acc) for i in range(len(acc))]
    k = max(1, len(acc) // 200)  # skip the noisy first few items
    ax.plot(xs[k * 5:], [100 * a for a in acc][k * 5:], color=col, lw=2, ls=ls, label=lab)
ax.set_xlim(0, 100); ax.set_ylim(80, 100)
ax.set_xlabel('Coverage: share of items released (%)'); ax.set_ylabel('Accuracy of released items (%)')
ax.grid(True, color=GRID, lw=0.6); ax.set_axisbelow(True); ax.legend(frameon=False, fontsize=7, loc='lower left')
fig.tight_layout(); fig.savefig(OUT / 'fig_v2_selective.png'); plt.close(fig)
