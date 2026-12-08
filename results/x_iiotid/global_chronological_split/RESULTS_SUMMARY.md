# CAMID on X-IIoTID: results summary

Generated 2026-12-08 13:22 on NVIDIA RTX PRO 6000 Blackwell Server Edition; total time 32.0 min.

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
| view                               | random          | within-class blocked   |   within-class forward |   inflation random → within-class blocked |   inflation random → within-class forward |
|:-----------------------------------|:----------------|:-----------------------|-----------------------:|------------------------------------------:|------------------------------------------:|
| time only (timestamp, hour of day) | 0.5640 ± 0.0039 | 0.3356 ± 0.0788        |                 0.119  |                                    0.2284 |                                    0.445  |
| network view                       | 0.8604 ± 0.0186 | 0.8678 ± 0.0193        |                 0.8186 |                                   -0.0074 |                                    0.0419 |
| host view                          | 0.5852 ± 0.0152 | 0.3771 ± 0.0352        |                 0.4237 |                                    0.2081 |                                    0.1614 |
| logs/alerts view                   | 0.0664 ± 0.0002 | 0.0814 ± 0.0123        |                 0.0754 |                                   -0.015  |                                   -0.009  |
| network + host                     | 0.9719 ± 0.0048 | 0.8551 ± 0.0666        |                 0.8859 |                                    0.1168 |                                    0.0859 |
| all three views                    | 0.9754 ± 0.0038 | 0.9119 ± 0.0224        |                 0.8533 |                                    0.0635 |                                    0.122  |

## Neural models × split (macro-F1)
| model                                      | within-class blocked (main)   | random          |   within-class forward |
|:-------------------------------------------|:------------------------------|:----------------|-----------------------:|
| CAMID (FiLM + attention)                   | 0.9015 ± 0.0271               | 0.9750 ± 0.0085 |                 0.8046 |
| Concatenation fusion                       | 0.8924 ± 0.0510               | 0.9778 ± 0.0025 |                 0.7744 |
| Attention, no context                      | 0.8903 ± 0.0331               | 0.9755 ± 0.0115 |                 0.8089 |
| Network-only                               | 0.9145 ± 0.0468               | 0.9309 ± 0.0077 |                 0.8104 |
| CAMID (FiLM + attention), context shuffled | 0.8523 ± 0.0281               | nan             |               nan      |

## Global chronological split: binary detection of (partly unseen) attacks
| model                         | f1              | detection_rate   | fpr             | balanced_accuracy   | roc_auc         | pr_auc          | tpr@fpr=1e-2    |
|:------------------------------|:----------------|:-----------------|:----------------|:--------------------|:----------------|:----------------|:----------------|
| Network-only                  | 0.8020 ± 0.1650 | 0.7014 ± 0.2547  | 0.0244 ± 0.0015 | 0.8385 ± 0.1281     | 0.9604 ± 0.0423 | 0.9742 ± 0.0307 | 0.6943 ± 0.2610 |
| Host-only                     | 0.3335 ± 0.4427 | 0.2797 ± 0.4080  | 0.0839 ± 0.0423 | 0.5979 ± 0.2135     | 0.4743 ± 0.3629 | 0.6616 ± 0.2548 | 0.2145 ± 0.3664 |
| Context-only                  | 0.6120 ± 0.0286 | 0.5342 ± 0.0160  | 0.3917 ± 0.0289 | 0.5712 ± 0.0183     | 0.5997 ± 0.0250 | 0.7101 ± 0.0590 | 0.0014 ± 0.0015 |
| Naive early fusion            | 0.5745 ± 0.3556 | 0.4755 ± 0.4300  | 0.0058 ± 0.0022 | 0.7349 ± 0.2160     | 0.9164 ± 0.0851 | 0.9397 ± 0.0719 | 0.4867 ± 0.4285 |
| Concatenation fusion          | 0.7904 ± 0.1642 | 0.6772 ± 0.2468  | 0.0044 ± 0.0005 | 0.8364 ± 0.1237     | 0.7537 ± 0.2127 | 0.8917 ± 0.0954 | 0.7006 ± 0.2452 |
| Attention, no context         | 0.7745 ± 0.1861 | 0.6625 ± 0.2770  | 0.0075 ± 0.0011 | 0.8275 ± 0.1387     | 0.9701 ± 0.0263 | 0.9806 ± 0.0166 | 0.6744 ± 0.2703 |
| Attention + context token     | 0.7354 ± 0.1782 | 0.6060 ± 0.2459  | 0.0045 ± 0.0011 | 0.8007 ± 0.1235     | 0.8183 ± 0.1566 | 0.9107 ± 0.0792 | 0.6702 ± 0.2770 |
| CAMID (FiLM + attention)      | 0.7233 ± 0.1533 | 0.5843 ± 0.2037  | 0.0051 ± 0.0014 | 0.7896 ± 0.1024     | 0.8052 ± 0.2057 | 0.9090 ± 0.0803 | 0.6046 ± 0.2231 |
| Random forest (flattened)     | 0.7157 ± 0.1538 | 0.5740 ± 0.2005  | 0.0026 ± 0.0006 | 0.7857 ± 0.1005     | 0.9914 ± 0.0072 | 0.9939 ± 0.0049 | 0.7810 ± 0.2052 |
| Gradient boosting (flattened) | 0.7925 ± 0.1630 | 0.6795 ± 0.2456  | 0.0034 ± 0.0009 | 0.8381 ± 0.1230     | 0.8952 ± 0.1146 | 0.9454 ± 0.0509 | 0.7018 ± 0.2536 |
| Time only (gradient boosting) | 0.5173 ± 0.4491 | 0.6632 ± 0.5744  | 0.6547 ± 0.5673 | 0.5043 ± 0.0074     | 0.4712 ± 0.3138 | 0.6947 ± 0.1080 | 0.0009 ± 0.0008 |

## Equivalence tests (TOST) vs CAMID
| baseline                          |   runs |   mean difference (CAMID - baseline) |   90% CI low |   90% CI high |   TOST p (margin 0.01) | equivalent at ±0.01   |   TOST p (margin 0.02) | equivalent at ±0.02   |   TOST p (margin 0.03) | equivalent at ±0.03   |
|:----------------------------------|-------:|-------------------------------------:|-------------:|--------------:|-----------------------:|:----------------------|-----------------------:|:----------------------|-----------------------:|:----------------------|
| Network-only                      |      5 |                               0.0127 |      -0.0247 |        0.0502 |                 0.5576 | False                 |                 0.3498 | False                 |                 0.1905 | False                 |
| Host-only                         |      5 |                               0.4462 |       0.4032 |        0.4891 |                 1      | False                 |                 1      | False                 |                 1      | False                 |
| Context-only                      |      5 |                               0.7171 |       0.6754 |        0.7588 |                 1      | False                 |                 1      | False                 |                 1      | False                 |
| Naive early fusion                |      5 |                               0.0298 |      -0.0058 |        0.0655 |                 0.8495 | False                 |                 0.7062 | False                 |                 0.4965 | False                 |
| Naive late fusion (avg. softmax)  |      5 |                               0.0213 |       0.0031 |        0.0395 |                 0.8715 | False                 |                 0.5568 | False                 |                 0.1834 | False                 |
| Naive late fusion (majority vote) |      5 |                               0.2518 |       0.2032 |        0.3004 |                 0.9998 | False                 |                 0.9997 | False                 |                 0.9997 | False                 |
| Random forest (flattened)         |      5 |                              -0.0197 |      -0.0635 |        0.0241 |                 0.6696 | False                 |                 0.4947 | False                 |                 0.3213 | False                 |
| Gradient boosting (flattened)     |      5 |                               0.0142 |      -0.0204 |        0.0489 |                 0.5964 | False                 |                 0.3707 | False                 |                 0.1938 | False                 |
| Concatenation fusion              |      5 |                               0.0195 |      -0.0059 |        0.0449 |                 0.7657 | False                 |                 0.4853 | False                 |                 0.2147 | False                 |
| Attention, no context             |      5 |                               0.0177 |      -0.0113 |        0.0467 |                 0.6985 | False                 |                 0.4362 | False                 |                 0.208  | False                 |
| Attention + context token         |      5 |                               0.0011 |      -0.0291 |        0.0312 |                 0.2804 | False                 |                 0.1254 | False                 |                 0.0549 | False                 |

All tables are in tables/ (CSV, LaTeX, Markdown) and ALL_TABLES.xlsx; all figures in figures/ (PNG 300 dpi + PDF).