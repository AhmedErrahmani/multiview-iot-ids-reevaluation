"""Corrected resampled t-test (Nadeau & Bengio, 2003) and two one-sided equivalence tests (TOST)
for the paired macro-F1 differences between CAMID and each baseline (Table 7 of the article).

The per-run paired differences are summarised in T5_significance_vs_CAMID.csv (mean difference and
95% t-interval over five runs); the standard deviation of the differences is recovered from the interval.
Run from the repository root:  python analysis/corrected_equivalence_tests.py
"""
import numpy as np
import pandas as pd
from scipy import stats

N_RUNS = 5
SETTINGS = {  # dataset: (folder with T5, n_test / n_train)
    'TON_IoT': ('results/ton_iot/P3_recorded_clock_reference_main/tables/', 0.15 / 0.70),
    'X-IIoTID': ('results/x_iiotid/global_chronological_split/tables/', 0.20 / 0.70),
}
MARGINS = (0.01, 0.02, 0.03)          # primary margin: 0.02 macro-F1

t975 = stats.t.ppf(0.975, N_RUNS - 1)
t95 = stats.t.ppf(0.95, N_RUNS - 1)
rows = []
for name, (folder, ratio) in SETTINGS.items():
    t5 = pd.read_csv(folder + 'T5_significance_vs_CAMID.csv')
    for _, r in t5.iterrows():
        d = r['mean difference']
        sd = (r['95% CI high'] - r['95% CI low']) / (2 * t975) * np.sqrt(N_RUNS)
        se = sd * np.sqrt(1 / N_RUNS + ratio)              # Nadeau-Bengio corrected standard error
        lo, hi = d - t95 * se, d + t95 * se                # 90% CI -> TOST at alpha = 0.05
        row = dict(dataset=name, baseline=r['baseline'], mean_difference=d,
                   p_paired_t=r['paired t p'], p_wilcoxon=r['Wilcoxon p'],
                   p_corrected_resampled_t=2 * stats.t.sf(abs(d) / se, N_RUNS - 1),
                   ci90_corrected_low=lo, ci90_corrected_high=hi)
        for m in MARGINS:
            row[f'equivalent_corrected_{m}'] = bool(lo > -m and hi < m)
        rows.append(row)
out = pd.DataFrame(rows).round(4)
out.to_csv('results/T7b_corrected_resampled_TOST.csv', index=False)
print(out.to_string(index=False))
