"""Fig. 10 of the article (global chronological split on X-IIoTID) and Fig. 2 (clock calibration).
Run from the repository root:  python analysis/make_global_split_figure.py
"""
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image

plt.rcParams.update({'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 7,
                     'ytick.labelsize': 7, 'legend.fontsize': 7, 'legend.frameon': False,
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'savefig.dpi': 400, 'savefig.bbox': 'tight'})
T = 'results/x_iiotid/global_chronological_split/tables/'
OUT = 'paper_figures/'
os.makedirs(OUT, exist_ok=True)
g1 = pd.read_csv(T + 'XG1_global_cutoff_class_availability.csv')
g2 = pd.read_csv(T + 'XG2b_global_binary_per_cutoff.csv')
g3 = pd.read_csv(T + 'XG3_global_detection_rate_per_attack_type.csv')
cuts = [0.6, 0.7, 0.8]
classes = [c.replace(' (train/test)', '') for c in g1.columns if 'train/test' in c]

fig = plt.figure(figsize=(7.2, 4.0))
gs = fig.add_gridspec(1, 3, width_ratios=[1.2, 1.0, 1.3], wspace=0.95, left=0.2, right=0.98, bottom=0.3, top=0.86)
# (a) class availability
ax = fig.add_subplot(gs[0]); cols = {'both': '#9DC3E6', 'train': '#D9D9D9', 'test': '#F4B183'}
for j, c in enumerate(cuts):
    row = g1[np.isclose(g1['cutoff quantile'], c)].iloc[0]
    for i, cl in enumerate(classes):
        tr, te = map(int, str(row[cl + ' (train/test)']).split('/'))
        s = 'both' if tr > 0 and te > 0 else ('train' if tr > 0 else 'test')
        ax.add_patch(plt.Rectangle((j, i), 0.95, 0.9, color=cols[s]))
        ax.text(j + 0.475, i + 0.45, s, ha='center', va='center', fontsize=7)
ax.set_xlim(0, 3); ax.set_ylim(len(classes), 0)
ax.set_xticks(np.arange(3) + 0.475); ax.set_xticklabels([f'{int(c * 100)}%' for c in cuts])
ax.set_yticks(np.arange(len(classes)) + 0.45)
ax.set_yticklabels([c.replace('Lateral _movement', 'Lateral movement').replace('crypto-ransomware', 'Crypto-ransomware') for c in classes])
ax.set_xlabel('Cut-off (time quantile)'); ax.tick_params(length=0)
for sp in ax.spines.values(): sp.set_visible(False)
ax.set_title('Classes on each side\nof the cut-off', loc='left')
ax.text(-0.95, 1.03, 'a', transform=ax.transAxes, fontweight='bold', fontsize=10)
# (b) detection rate at FPR = 1%
models = ['Network-only', 'Concatenation fusion', 'Attention, no context', 'CAMID (FiLM + attention)',
          'Random forest (flattened)', 'Gradient boosting (flattened)']
short = ['Network-only', 'Concatenation', 'Attention, no ctx', 'CAMID', 'Random forest', 'Gradient boosting']
mk = {0.6: 'o', 0.7: 's', 0.8: '^'}
ax = fig.add_subplot(gs[1])
for i, m in enumerate(models):
    d = g2[g2.model == m]
    col = '#C0392B' if m.startswith('CAMID') else ('#2E8B57' if 'forest' in m or 'boosting' in m else '#3B6FB6')
    for c in cuts:
        ax.scatter(d[np.isclose(d.cutoff, c)]['tpr@fpr=1e-2'].iloc[0], i, marker=mk[c], s=22, facecolor='white', edgecolor=col, lw=1, zorder=3)
    ax.plot([d['tpr@fpr=1e-2'].mean()] * 2, [i - 0.3, i + 0.3], color=col, lw=2.2)
ax.set_yticks(range(len(models))); ax.set_yticklabels(short); ax.set_ylim(len(models) - 0.5, -0.5)
ax.set_xlim(0.38, 1.03); ax.set_xlabel('Detection rate at FPR = 1%')
for c in cuts:
    ax.scatter([], [], marker=mk[c], facecolor='white', edgecolor='0.3', label=f'cut-off {int(c * 100)}%')
ax.plot([], [], color='0.3', lw=2.2, label='mean of cut-offs')
ax.legend(loc='upper center', bbox_to_anchor=(0.3, -0.2), ncol=2, handletextpad=0.2, columnspacing=0.6)
ax.set_title('Detection after the\ncut-off', loc='left')
ax.text(-0.95, 1.03, 'b', transform=ax.transAxes, fontweight='bold', fontsize=10)
# (c) unseen attack types at the 60% cut-off
ax = fig.add_subplot(gs[2])
u = g3[np.isclose(g3.cutoff, 0.6) & (g3.seen_in_training == False)]
types = list(u.attack_type)
m3 = ['Network-only', 'Concatenation fusion', 'CAMID (FiLM + attention)', 'Random forest (flattened)', 'Gradient boosting (flattened)']
lab3 = ['Network-only', 'Concatenation', 'CAMID', 'Random forest', 'Gradient boosting']
c3 = ['#3B6FB6', '#9DB7DE', '#C0392B', '#2E8B57', '#93C9A8']; w = 0.16
for j, m in enumerate(m3):
    ax.barh(np.arange(len(types)) + (j - 2) * w, np.maximum(u[m].values, 0.006), height=w, color=c3[j], label=lab3[j])
ax.set_yticks(range(len(types))); ax.set_yticklabels([t.replace('crypto-ransomware', 'Crypto-\nransomware') for t in types])
ax.set_ylim(len(types) - 0.5, -0.5); ax.set_xlim(0, 1.02); ax.set_xlabel('Detection rate')
ax.legend(loc='upper center', bbox_to_anchor=(0.4, -0.2), ncol=2, handlelength=1, columnspacing=0.8)
ax.set_title('Attack types absent from\ntraining (60% cut-off)', loc='left')
ax.text(-0.62, 1.03, 'c', transform=ax.transAxes, fontweight='bold', fontsize=10)
fig.savefig(OUT + 'fig11_xiiotid_global.png'); plt.close(fig)

# Fig. 2: clock calibration (notebook figure without its panel titles)
im = Image.open('results/ton_iot/P3_recorded_clock_reference_main/figures/S1_clock_offset_calibration.png')
im.crop((0, 80, im.width, im.height)).save(OUT + 'fig12_calibration.png')
print('done')
