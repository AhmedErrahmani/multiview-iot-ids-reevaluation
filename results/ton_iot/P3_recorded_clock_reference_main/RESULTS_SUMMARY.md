# CAMID re-run: results summary

Generated 2026-12-08 13:34 on NVIDIA RTX PRO 6000 Blackwell Server Edition; total time 43.4 min.

## Data
* Window = 6 × 5 s; 14130 windows; classes: normal, backdoor, ddos, injection, mitm, password, ransomware, scanning, xss.
* Clock offsets (min): {'network': 0, 'linux': 0, 'windows': 0, 'iot': 0, 'gt': 0}.
* Windows with all three modalities: 14130.
* Weak-label windows dropped: 83; ambiguous windows: 0; guard-dropped windows: 76.
* Label sources: ['network']; guard sources: ['linux', 'windows', 'iot', 'gt']; purge gap: 4 windows.

## Main comparison (macro-F1, mean ± sd over runs)
* Network-only: 0.9498 ± 0.0475  (FPR 0.0029 ± 0.0023, MCC 0.9938 ± 0.0036)
* Host-only: 0.8937 ± 0.0637  (FPR 0.0086 ± 0.0050, MCC 0.9697 ± 0.0109)
* Context-only: 0.9180 ± 0.0404  (FPR 0.0126 ± 0.0060, MCC 0.9568 ± 0.0313)
* Naive early fusion: 0.9643 ± 0.0365  (FPR 0.0049 ± 0.0033, MCC 0.9958 ± 0.0015)
* Naive late fusion (avg. softmax): 0.9536 ± 0.0493  (FPR 0.0080 ± 0.0052, MCC 0.9952 ± 0.0024)
* Naive late fusion (majority vote): 0.9588 ± 0.0345  (FPR 0.0077 ± 0.0054, MCC 0.9929 ± 0.0022)
* Random forest (flattened): 0.9447 ± 0.0351  (FPR 0.0049 ± 0.0026, MCC 0.9830 ± 0.0187)
* Gradient boosting (flattened): 0.9703 ± 0.0362  (FPR 0.0046 ± 0.0036, MCC 0.9967 ± 0.0011)
* Concatenation fusion: 0.9545 ± 0.0508  (FPR 0.0052 ± 0.0022, MCC 0.9956 ± 0.0020)
* Attention, no context: 0.9576 ± 0.0463  (FPR 0.0040 ± 0.0012, MCC 0.9958 ± 0.0017)
* Attention + context token: 0.9622 ± 0.0387  (FPR 0.0052 ± 0.0013, MCC 0.9960 ± 0.0007)
* CAMID (FiLM + attention): 0.9553 ± 0.0471  (FPR 0.0043 ± 0.0014, MCC 0.9947 ± 0.0030)

## CAMID vs key baselines (paired over runs)
* vs Network-only: Δ macro-F1 = +0.0054 (95% CI -0.0074 to +0.0182), paired t p = 0.305, McNemar significant in 0/5 runs
* vs Concatenation fusion: Δ macro-F1 = +0.0007 (95% CI -0.0084 to +0.0099), paired t p = 0.838, McNemar significant in 1/5 runs
* vs Attention, no context: Δ macro-F1 = -0.0023 (95% CI -0.0067 to +0.0020), paired t p = 0.215, McNemar significant in 0/5 runs
* vs Attention + context token: Δ macro-F1 = -0.0069 (95% CI -0.0259 to +0.0121), paired t p = 0.369, McNemar significant in 0/5 runs

## Leakage controls
* time-only classifier (hour, day, minute): 0.9376 ± 0.0321
* context-only gradient boosting: 0.8687 ± 0.0383
* context-only neural model: 0.9216 ± 0.0553
* CAMID, context shuffled across test windows: 0.9452 ± 0.0552
* CAMID, intact (reference): 0.9536 ± 0.0583
* CAMID (FiLM + attention), RANDOM window split: 0.9683 ± 0.0077
* CAMID (FiLM + attention), blocked split with purge (main setting): 0.9536 ± 0.0583
* CAMID (FiLM + attention), STRICT whole-session split: 0.9608 ± 0.0351
* Concatenation fusion, RANDOM window split: 0.9752 ± 0.0034
* Concatenation fusion, blocked split with purge (main setting): 0.9541 ± 0.0581
* Concatenation fusion, STRICT whole-session split: 0.9685 ± 0.0304
* Network-only, RANDOM window split: 0.9640 ± 0.0047
* Network-only, blocked split with purge (main setting): 0.9454 ± 0.0590
* Network-only, STRICT whole-session split: 0.9615 ± 0.0309
* Gradient boosting, STRICT whole-session split: 0.9709 ± 0.0206
* Gradient boosting, blocked split with purge (main setting): 0.9758 ± 0.0373

All tables are in tables/ (CSV, LaTeX, Markdown) and ALL_TABLES.xlsx; all figures in figures/ (PNG 300 dpi + PDF).