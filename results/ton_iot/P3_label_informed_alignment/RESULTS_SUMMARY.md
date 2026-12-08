# CAMID re-run: results summary

Generated 2026-12-08 07:54 on NVIDIA RTX PRO 6000 Blackwell Server Edition; total time 25.5 min.

## Data
* Window = 6 × 5 s; 11181 windows; classes: normal, backdoor, ddos, mitm, password, scanning, xss.
* Clock offsets (min): {'network': 0, 'linux': 0, 'windows': 0, 'iot': 420, 'gt': 0}.
* Windows with all three modalities: 11181.
* Weak-label windows dropped: 43; ambiguous windows: 0; guard-dropped windows: 3.
* Label sources: ['network']; guard sources: ['linux', 'windows', 'iot', 'gt']; purge gap: 4 windows.

## Main comparison (macro-F1, mean ± sd over runs)
* Network-only: 0.9321 ± 0.0335  (FPR 0.0030 ± 0.0015, MCC 0.9901 ± 0.0077)
* Host-only: 0.9163 ± 0.0425  (FPR 0.0106 ± 0.0042, MCC 0.9794 ± 0.0107)
* Context-only: 0.8702 ± 0.0318  (FPR 0.0726 ± 0.0453, MCC 0.9042 ± 0.0464)
* Naive early fusion: 0.9240 ± 0.0184  (FPR 0.0048 ± 0.0020, MCC 0.9863 ± 0.0209)
* Naive late fusion (avg. softmax): 0.9451 ± 0.0379  (FPR 0.0106 ± 0.0042, MCC 0.9922 ± 0.0032)
* Naive late fusion (majority vote): 0.9426 ± 0.0384  (FPR 0.0112 ± 0.0051, MCC 0.9902 ± 0.0030)
* Random forest (flattened): 0.9397 ± 0.0530  (FPR 0.0048 ± 0.0035, MCC 0.9952 ± 0.0015)
* Gradient boosting (flattened): 0.9860 ± 0.0267  (FPR 0.0018 ± 0.0025, MCC 0.9966 ± 0.0047)
* Concatenation fusion: 0.9476 ± 0.0387  (FPR 0.0030 ± 0.0030, MCC 0.9946 ± 0.0050)
* Attention, no context: 0.9543 ± 0.0384  (FPR 0.0027 ± 0.0020, MCC 0.9942 ± 0.0048)
* Attention + context token: 0.9493 ± 0.0372  (FPR 0.0030 ± 0.0022, MCC 0.9955 ± 0.0026)
* CAMID (FiLM + attention): 0.9531 ± 0.0413  (FPR 0.0036 ± 0.0033, MCC 0.9954 ± 0.0029)

## CAMID vs key baselines (paired over runs)
* vs Network-only: Δ macro-F1 = +0.0209 (95% CI -0.0118 to +0.0537), paired t p = 0.151, McNemar significant in 2/5 runs
* vs Concatenation fusion: Δ macro-F1 = +0.0055 (95% CI -0.0069 to +0.0178), paired t p = 0.286, McNemar significant in 0/5 runs
* vs Attention, no context: Δ macro-F1 = -0.0013 (95% CI -0.0182 to +0.0157), paired t p = 0.846, McNemar significant in 1/5 runs
* vs Attention + context token: Δ macro-F1 = +0.0037 (95% CI -0.0264 to +0.0338), paired t p = 0.749, McNemar significant in 0/5 runs

## Leakage controls
* time-only classifier (hour, day, minute): 0.9146 ± 0.0763
* context-only gradient boosting: 0.9471 ± 0.0142
* context-only neural model: 0.8601 ± 0.0183
* CAMID, context shuffled across test windows: 0.9000 ± 0.0690
* CAMID, intact (reference): 0.9563 ± 0.0466
* CAMID (FiLM + attention), RANDOM window split: 0.9728 ± 0.0078
* CAMID (FiLM + attention), blocked split with purge (main setting): 0.9563 ± 0.0466
* CAMID (FiLM + attention), STRICT whole-session split: 0.9504 ± 0.0608
* Concatenation fusion, RANDOM window split: 0.9801 ± 0.0106
* Concatenation fusion, blocked split with purge (main setting): 0.9516 ± 0.0498
* Concatenation fusion, STRICT whole-session split: 0.9421 ± 0.0498
* Network-only, RANDOM window split: 0.9689 ± 0.0077
* Network-only, blocked split with purge (main setting): 0.9247 ± 0.0449
* Network-only, STRICT whole-session split: 0.9367 ± 0.0704
* Gradient boosting, STRICT whole-session split: 0.9078 ± 0.0254
* Gradient boosting, blocked split with purge (main setting): 0.9973 ± 0.0035

All tables are in tables/ (CSV, LaTeX, Markdown) and ALL_TABLES.xlsx; all figures in figures/ (PNG 300 dpi + PDF).