# Regenerates the figures of the article from the result tables in results/.
# Run from the repository root: python analysis/make_paper_figures.py
import numpy as np, pandas as pd, matplotlib as mpl, matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from PIL import Image
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,
                     'savefig.dpi':300,'savefig.bbox':'tight','axes.grid':True,'grid.alpha':0.25,'legend.frameon':False})
F='paper_figures/'
import os; os.makedirs(F, exist_ok=True)
C = dict(blue='#3B6FB6', red='#C0392B', grey='#8C8C8C', green='#2E8B57', orange='#E08E2B', purple='#7D5BA6', light='#EEF2F8')

def box(ax, x, y, w, h, text, fc, ec='#333333', fs=8, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.01,rounding_size=0.015', fc=fc, ec=ec, lw=0.8))
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=fs, fontweight='bold' if bold else 'normal', wrap=True)
def arrow(ax, a, b, **kw):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle='-|>', mutation_scale=9, lw=0.9, color='#333333', **kw))

# ---------- Fig 1: study design ----------
fig, ax = plt.subplots(figsize=(8.0, 4.6)); ax.set_xlim(-0.01, 1.01); ax.set_ylim(0, 1); ax.axis('off')
fs = 6.6
box(ax, 0.00, 0.66, 0.21, 0.28, 'TON_IoT (Processed)\nnetwork flows\nLinux / Windows telemetry\nIoT sensor readings\nsecurity-event ground truth', '#DCE6F5', fs=fs)
box(ax, 0.00, 0.33, 0.21, 0.28, 'X-IIoTID\nper-flow records with\nnetwork, host-resource\nand log/alert views', '#DCE6F5', fs=fs)
box(ax, 0.25, 0.66, 0.19, 0.28, 'Clock-offset\ncalibration and\ntime-bin alignment\n(30-s windows,\n6 bins of 5 s)', '#F6E7D5', fs=fs)
box(ax, 0.25, 0.33, 0.19, 0.28, 'Timestamp repair,\nplaceholder handling,\nidentifier fields\nremoved', '#F6E7D5', fs=fs)
box(ax, 0.48, 0.33, 0.25, 0.61, 'Evaluation protocols\n\nTON_IoT\nP1  session-blocked split\nP2  + view-coverage control\nP3  + network-observable labels,\n       purge gap, strict-session check\n(two clock alignments)\n\nX-IIoTID\nrandom · within-class blocked ·\nwithin-class forward · global\nchronological (unseen attacks)', '#E3F1E5', fs=fs)
box(ax, 0.77, 0.66, 0.23, 0.28, 'Models\nsingle-view baselines\nearly / late fusion\nconcatenation, attention\nCAMID (FiLM)\nrandom forest, GBDT', '#EFE3F3', fs=fs)
box(ax, 0.77, 0.33, 0.23, 0.28, 'Controls and analyses\ntime-only, context-only,\ncontext shuffle,\nmissing views (RQ3),\nedge benchmark (RQ4)', '#EFE3F3', fs=fs)
box(ax, 0.10, 0.03, 0.80, 0.18, 'Reported: macro-F1, MCC, FPR, TPR at fixed FPR, PR-AUC, ECE (5 runs); paired t-tests with Holm correction;\nTOST equivalence tests; Clopper–Pearson intervals; inflation = random-split score − time-aware score', '#F2F2F2', fs=fs)
for y in (0.80, 0.47):
    arrow(ax, (0.21, y), (0.25, y)); arrow(ax, (0.44, y), (0.48, y)); arrow(ax, (0.73, y), (0.77, y))
arrow(ax, (0.605, 0.33), (0.55, 0.21)); arrow(ax, (0.885, 0.33), (0.80, 0.21))
fig.savefig(F+'fig1_study_design.png'); plt.close(fig)

# ---------- Fig 2: CAMID architecture ----------
fig, ax = plt.subplots(figsize=(7.6, 3.4)); ax.set_xlim(-0.01, 1.01); ax.set_ylim(0.02, 0.95); ax.axis('off')
box(ax, 0.00, 0.72, 0.15, 0.18, 'Traffic view\n$X^N\\in\\mathbb{R}^{T\\times d_N}$', '#DCE6F5', fs=7)
box(ax, 0.00, 0.41, 0.15, 0.18, 'Host view\n$X^S\\in\\mathbb{R}^{T\\times d_S}$', '#DCE6F5', fs=7)
box(ax, 0.00, 0.10, 0.15, 0.18, 'Context view\n$x^C\\in\\mathbb{R}^{d_C}$', '#F6E7D5', fs=7)
box(ax, 0.20, 0.72, 0.17, 0.18, '1D-CNN +\n1-layer Transformer\n→ $h_N$', '#FFFFFF', fs=7)
box(ax, 0.20, 0.41, 0.17, 0.18, 'GRU encoder\n→ $h_S$', '#FFFFFF', fs=7)
box(ax, 0.20, 0.10, 0.17, 0.18, 'Linear encoder\n→ $h_C$', '#FFFFFF', fs=7)
box(ax, 0.43, 0.56, 0.17, 0.34, 'FiLM conditioning\n$\\tilde h_m=\\gamma_m(h_C)\\odot h_m$\n$+\\,\\beta_m(h_C)$\n$\\gamma_m=1+\\Delta\\gamma_m$\n(zero-initialised)', '#E3F1E5', fs=7)
box(ax, 0.66, 0.56, 0.15, 0.34, 'Cross-modal\nself-attention\nover $[\\tilde h_N,\\tilde h_S]$\n+ projection → $z$', '#EFE3F3', fs=7)
box(ax, 0.86, 0.62, 0.13, 0.22, 'Classifier\nsoftmax over\nclasses', '#F2F2F2', fs=7)
box(ax, 0.43, 0.10, 0.56, 0.30, 'Missing or dropped view (modality dropout, p = 0.2):\n$h_m$ is replaced by a learned embedding $e_m$,\nso FiLM outputs a learned default modulation', '#FBF3D9', fs=7)
for y in (0.81, 0.50, 0.19):
    arrow(ax, (0.15, y), (0.20, y))
arrow(ax, (0.37, 0.81), (0.43, 0.81)); arrow(ax, (0.37, 0.50), (0.43, 0.64))
arrow(ax, (0.37, 0.19), (0.515, 0.56), connectionstyle='arc3,rad=-0.25')
arrow(ax, (0.60, 0.73), (0.66, 0.73)); arrow(ax, (0.81, 0.73), (0.86, 0.73))
fig.savefig(F+'fig2_camid_architecture.png'); plt.close(fig)

# ---------- crop reused figures ----------
def crop_top(src, dst, frac):
    im = Image.open(src); w, h = im.size; im.crop((0, int(h*frac), w, h)).save(dst)
crop_top('results/ton_iot/P3_recorded_clock_reference_main/figures/S2_source_coverage_timeline.png', F+'fig3_toniot_coverage.png', 0.045)
Image.open('results/ton_iot/P2_coverage_controlled/figures/F1b_label_ambiguity.png').save(F+'fig4_label_ambiguity.png')

# ---------- Fig 5: X-IIoTID timeline (regenerated, no title) ----------
# Needs the X-IIoTID CSV (not redistributed): set XIIOTID_CSV to its path.
XCSV = os.environ.get('XIIOTID_CSV', 'data/X-IIoTID dataset.csv')
if os.path.exists(XCSV):
    df = pd.read_csv(XCSV, usecols=['Timestamp', 'class1'], low_memory=False)
    t = pd.to_numeric(df['Timestamp'], errors='coerce'); df = df.assign(t=t)[t.notna()]
    order = df.groupby('class1')['t'].min().sort_values().index
    fig, ax = plt.subplots(figsize=(7.2, 4.0)); rng = np.random.default_rng(0)
    for i, c in enumerate(order):
        tt = df.loc[df.class1 == c, 't'].values; tt = rng.choice(tt, min(len(tt), 3000), replace=False)
        ax.scatter(pd.to_datetime(tt, unit='s'), np.full(len(tt), i), s=4, alpha=0.5, color=C['blue'] if c == 'Normal' else C['red'], lw=0)
    n_ = df['class1'].value_counts()
    ax.set_yticks(range(len(order)), [f'{c} (n={n_[c]:,})' for c in order], fontsize=6.5); ax.invert_yaxis()
    ax.tick_params(axis='x', labelsize=7); fig.autofmt_xdate()
    fig.savefig(F+'fig5_xiiotid_timeline.png'); plt.close(fig)
else:
    print('Fig. 5 skipped: X-IIoTID CSV not found at', XCSV)

# ---------- Fig 6: main comparison, both datasets ----------
def pm(s):
    a, b = s.split(' ± '); return float(a), float(b)
mods = ['Network-only','Host-only','Context-only','Naive early fusion','Naive late fusion (avg. softmax)','Random forest (flattened)',
        'Gradient boosting (flattened)','Concatenation fusion','Attention, no context','Attention + context token','CAMID (FiLM + attention)']
lab = ['Network-only','Host-only','Context-only','Early fusion','Late fusion (avg.)','Random forest','Gradient boosting','Concatenation','Attention, no context','Attention + ctx token','CAMID (FiLM)']
T = {k: pd.read_csv(p).set_index('model') for k, p in [('TON_IoT (P3, recorded-clock reference)', 'results/ton_iot/P3_recorded_clock_reference_main/tables/T4_main_comparison_mean_sd.csv'),
                                                     ('X-IIoTID (blocked time CV)', 'results/x_iiotid/within_class_splits/tables/T4_main_comparison_mean_sd.csv')]}
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6), sharey=True)
for ax, (name, d) in zip(axes, T.items()):
    v = [pm(d.loc[m, 'macro_f1']) for m in mods]
    cols = [C['red'] if m.startswith('CAMID') else (C['green'] if 'forest' in m or 'boosting' in m else C['blue']) for m in mods]
    ax.barh(range(len(mods)), [a for a, _ in v], xerr=[b for _, b in v], color=cols, alpha=0.85, capsize=2, error_kw=dict(lw=0.7))
    ax.set_title(name, fontsize=9); ax.set_xlim(0, 1.02); ax.set_xlabel('macro-F1 (mean ± sd, 5 runs)')
axes[0].set_yticks(range(len(mods)), lab, fontsize=7.5); axes[0].invert_yaxis()
fig.tight_layout(); fig.savefig(F+'fig6_main_comparison.png'); plt.close(fig)

# ---------- Fig 7: split inflation ----------
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.2))
ton = {'CAMID\n(FiLM)': (0.9683, 0.9536, 0.9608), 'Concat-\nenation': (0.9752, 0.9541, 0.9685), 'Network-\nonly': (0.9640, 0.9454, 0.9615), 'Gradient\nboosting': (np.nan, 0.9758, 0.9709)}
xi = {'CAMID\n(FiLM)': (0.9750, 0.9015, 0.8046), 'Concat-\nenation': (0.9778, 0.8924, 0.7744), 'Attention,\nno context': (0.9755, 0.8903, 0.8089), 'Network-\nonly': (0.9309, 0.9145, 0.8104)}
for ax, d, labs, title in ((axes[0], ton, ('random', 'blocked + purge', 'strict session'), 'TON_IoT (P3)'), (axes[1], xi, ('random', 'blocked time CV', 'forward in time'), 'X-IIoTID')):
    ks = list(d); w = 0.26
    for j, (lb, col) in enumerate(zip(labs, (C['grey'], C['blue'], C['red']))):
        ax.bar(np.arange(len(ks)) + (j - 1) * w, [d[k][j] for k in ks], w, color=col, label=lb)
    ax.set_xticks(range(len(ks)), ks, fontsize=7); ax.set_ylim(0.7, 1.0); ax.set_title(title, fontsize=9, pad=22); ax.legend(fontsize=6.5, loc='lower center', bbox_to_anchor=(0.5, 1.0), ncol=3)
axes[0].set_ylabel('macro-F1')
fig.tight_layout(); fig.savefig(F+'fig7_split_inflation.png'); plt.close(fig)

# ---------- Fig 8: X-IIoTID view x split (GB) ----------
views = ['time only', 'network', 'host', 'logs/alerts', 'network + host', 'all three']
g = {'random': [0.5640, 0.8604, 0.5852, 0.0664, 0.9719, 0.9754], 'blocked': [0.3356, 0.8678, 0.3771, 0.0814, 0.8551, 0.9119], 'forward': [0.1190, 0.8186, 0.4237, 0.0754, 0.8859, 0.8533]}
gs = {'random': [0.0039, 0.0186, 0.0152, 0.0002, 0.0048, 0.0038], 'blocked': [0.0788, 0.0193, 0.0352, 0.0123, 0.0666, 0.0224], 'forward': [0]*6}
fig, ax = plt.subplots(figsize=(7.2, 2.8)); w = 0.26
for j, (sp, col) in enumerate(zip(g, (C['grey'], C['blue'], C['red']))):
    ax.bar(np.arange(6) + (j - 1) * w, g[sp], w, yerr=gs[sp], capsize=2, color=col, label=f'{sp} split', error_kw=dict(lw=0.7))
ax.set_xticks(range(6), views); ax.set_ylabel('macro-F1 (gradient boosting)'); ax.legend(fontsize=7)
fig.tight_layout(); fig.savefig(F+'fig8_xiiotid_view_split.png'); plt.close(fig)

# ---------- Fig 9: RQ2 heatmaps ----------
conds = ['all present', 'no network', 'no host', 'no context', 'network only', 'host only', 'context only']
rows = ['p_drop = 0', 'p_drop = 0.1', 'p_drop = 0.2', 'p_drop = 0.3', 'Concatenation']
_t = pd.read_csv('results/ton_iot/P3_recorded_clock_reference_main/tables/T11_RQ2_missing_modality_macroF1.csv').set_index('model')
ton2 = _t.loc[['CAMID, p_drop=0','CAMID, p_drop=0.1','CAMID (FiLM + attention)','CAMID, p_drop=0.3','Concatenation fusion'], conds].values.astype(float)
xi2 = np.array([[0.8906,0.2491,0.8273,0.8065,0.7436,0.2275,0.0875],[0.8855,0.5168,0.8990,0.8804,0.8942,0.4301,0.1580],[0.9015,0.4916,0.9135,0.8914,0.8937,0.4368,0.1615],[0.9035,0.5056,0.9089,0.8993,0.9016,0.4585,0.1884],[0.8924,0.5163,0.8935,0.8911,0.8807,0.4761,0.1983]])
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.7), sharey=True)
for ax, M, title in ((axes[0], ton2, 'TON_IoT (P3, recorded clock)'), (axes[1], xi2, 'X-IIoTID (blocked)')):
    im = ax.imshow(M, cmap='viridis', vmin=0, vmax=1, aspect='auto'); ax.grid(False)
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            ax.text(j, i, f'{M[i,j]:.2f}', ha='center', va='center', fontsize=6, color='white' if M[i, j] < 0.6 else 'black')
    ax.set_xticks(range(7), conds, rotation=40, ha='right', fontsize=6.5); ax.set_title(title, fontsize=9)
axes[0].set_yticks(range(5), ['CAMID, ' + r if r.startswith('p_') else r for r in rows], fontsize=7)
fig.colorbar(im, ax=axes, fraction=0.025, label='macro-F1')
fig.savefig(F+'fig9_missing_views.png'); plt.close(fig)

# ---------- Fig 10: edge ----------
var = ['Gateway\n(full CAMID)', 'Constrained\n(d=64, no Transformer)', 'Constrained\nint8']
ed = {'TON_IoT': dict(p=[606601, 155145, 51392], lat=[1.0700, 0.4333, 0.6832], f1=[0.9536, 0.9522, 0.9519]),
      'X-IIoTID': dict(p=[489354, 96522, 40448], lat=[0.4166, 0.2356, 0.2951], f1=[0.9015, 0.9016, 0.9009])}
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.5)); w = 0.38
for j, (k, col) in enumerate(zip(ed, (C['blue'], C['orange']))):
    for ax, key in zip(axes, ('p', 'lat', 'f1')):
        ax.bar(np.arange(3) + (j - 0.5) * w, np.array(ed[k][key]) / (1e3 if key == 'p' else 1), w, color=col, label=k)
for ax, t in zip(axes, ('parameters (thousands)', 'median latency (ms / sample),\nmean of 3 runs', 'macro-F1')):
    ax.set_xticks(range(3), var, fontsize=6); ax.set_title(t, fontsize=8)
axes[2].set_ylim(0.85, 1.0); axes[0].legend(fontsize=7)
fig.tight_layout(); fig.savefig(F+'fig10_edge.png'); plt.close(fig)
print('done')
