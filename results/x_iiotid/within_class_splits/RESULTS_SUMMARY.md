# CAMID on X-IIoTID: results summary

Generated 2026-12-08 11:24 on NVIDIA RTX PRO 6000 Blackwell Server Edition; total time 65.7 min.

## Data
* 820537 flows, label `class2`, classes: Normal, C&C, Exfiltration, Exploitation, Lateral _movement, RDOS, Reconnaissance, Tampering, Weaponization, crypto-ransomware.
* Views: network 58, host 24, logs/alerts 8 features; excluded: ['Date', 'Timestamp', 'Scr_IP', 'Scr_port', 'Des_IP', 'Des_port'].
* Main split: blocked time cross-validation (10 blocks per class), purge 60 s.

## Main comparison, blocked split (macro-F1, mean ± sd over runs)
* Network-only: 0.8986 ± 0.0411  (FPR 0.0294 ± 0.0115, MCC 0.9028 ± 0.0776)
* Host-only: 0.4651 ± 0.0483  (FPR 0.3711 ± 0.1450, MCC 0.4109 ± 0.0896)
* Context-only: 0.1942 ± 0.0429  (FPR 0.2693 ± 0.3077, MCC 0.2420 ± 0.0571)
* Naive early fusion: 0.8815 ± 0.0508  (FPR 0.0229 ± 0.0074, MCC 0.9089 ± 0.0719)
* Naive late fusion (avg. softmax): 0.8900 ± 0.0355  (FPR 0.0392 ± 0.0250, MCC 0.8843 ± 0.0890)
* Naive late fusion (majority vote): 0.6595 ± 0.0657  (FPR 0.0389 ± 0.0441, MCC 0.7444 ± 0.0909)
* Random forest (flattened): 0.9310 ± 0.0288  (FPR 0.0034 ± 0.0023, MCC 0.9595 ± 0.0245)
* Gradient boosting (flattened): 0.8971 ± 0.0278  (FPR 0.0112 ± 0.0015, MCC 0.9577 ± 0.0261)
* Concatenation fusion: 0.8918 ± 0.0361  (FPR 0.0164 ± 0.0100, MCC 0.9279 ± 0.0736)
* Attention, no context: 0.8936 ± 0.0270  (FPR 0.0260 ± 0.0131, MCC 0.9170 ± 0.0786)
* Attention + context token: 0.9102 ± 0.0396  (FPR 0.0148 ± 0.0062, MCC 0.9359 ± 0.0760)
* CAMID (FiLM + attention): 0.9113 ± 0.0279  (FPR 0.0208 ± 0.0092, MCC 0.9293 ± 0.0715)

## CAMID vs key baselines (paired over runs)
* vs Network-only: Δ macro-F1 = +0.0127 (95% CI -0.0361 to +0.0615), paired t p = 0.509, McNemar significant in 5/5 runs
* vs Host-only: Δ macro-F1 = +0.4462 (95% CI +0.3902 to +0.5021), paired t p = 2.46e-05, McNemar significant in 5/5 runs
* vs Context-only: Δ macro-F1 = +0.7171 (95% CI +0.6627 to +0.7714), paired t p = 3.31e-06, McNemar significant in 5/5 runs
* vs Naive early fusion: Δ macro-F1 = +0.0298 (95% CI -0.0166 to +0.0763), paired t p = 0.149, McNemar significant in 5/5 runs
* vs Naive late fusion (avg. softmax): Δ macro-F1 = +0.0213 (95% CI -0.0025 to +0.0451), paired t p = 0.0675, McNemar significant in 5/5 runs
* vs Naive late fusion (majority vote): Δ macro-F1 = +0.2518 (95% CI +0.1886 to +0.3151), paired t p = 0.000381, McNemar significant in 5/5 runs
* vs Random forest (flattened): Δ macro-F1 = -0.0197 (95% CI -0.0767 to +0.0373), paired t p = 0.391, McNemar significant in 4/5 runs
* vs Gradient boosting (flattened): Δ macro-F1 = +0.0142 (95% CI -0.0309 to +0.0594), paired t p = 0.431, McNemar significant in 5/5 runs
* vs Concatenation fusion: Δ macro-F1 = +0.0195 (95% CI -0.0136 to +0.0526), paired t p = 0.177, McNemar significant in 5/5 runs
* vs Attention, no context: Δ macro-F1 = +0.0177 (95% CI -0.0201 to +0.0554), paired t p = 0.264, McNemar significant in 5/5 runs
* vs Attention + context token: Δ macro-F1 = +0.0011 (95% CI -0.0382 to +0.0403), paired t p = 0.944, McNemar significant in 5/5 runs

## Gradient boosting, view × split (macro-F1)
| view                               | random          | blocked         |   forward |   inflation random → blocked |   inflation random → forward |
|:-----------------------------------|:----------------|:----------------|----------:|-----------------------------:|-----------------------------:|
| time only (timestamp, hour of day) | 0.5640 ± 0.0039 | 0.3356 ± 0.0788 |    0.119  |                       0.2284 |                       0.445  |
| network view                       | 0.8604 ± 0.0186 | 0.8678 ± 0.0193 |    0.8186 |                      -0.0074 |                       0.0419 |
| host view                          | 0.5852 ± 0.0152 | 0.3771 ± 0.0352 |    0.4237 |                       0.2081 |                       0.1614 |
| logs/alerts view                   | 0.0664 ± 0.0002 | 0.0814 ± 0.0123 |    0.0754 |                      -0.015  |                      -0.009  |
| network + host                     | 0.9719 ± 0.0048 | 0.8551 ± 0.0666 |    0.8859 |                       0.1168 |                       0.0859 |
| all three views                    | 0.9754 ± 0.0038 | 0.9119 ± 0.0224 |    0.8533 |                       0.0635 |                       0.122  |

## Neural models × split (macro-F1)
| model                                      | blocked (main)   | random          |   forward |
|:-------------------------------------------|:-----------------|:----------------|----------:|
| CAMID (FiLM + attention)                   | 0.9015 ± 0.0271  | 0.9750 ± 0.0085 |    0.8046 |
| Concatenation fusion                       | 0.8924 ± 0.0510  | 0.9778 ± 0.0025 |    0.7744 |
| Attention, no context                      | 0.8903 ± 0.0331  | 0.9755 ± 0.0115 |    0.8089 |
| Network-only                               | 0.9145 ± 0.0468  | 0.9309 ± 0.0077 |    0.8104 |
| CAMID (FiLM + attention), context shuffled | 0.8523 ± 0.0281  | nan             |  nan      |

All tables are in tables/ (CSV, LaTeX, Markdown) and ALL_TABLES.xlsx; all figures in figures/ (PNG 300 dpi + PDF).