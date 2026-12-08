# CAMID re-run: results summary

Generated 2026-12-08 06:58 on NVIDIA RTX PRO 6000 Blackwell Server Edition; total time 19.6 min.

## Data
* Window = 6 × 5 s; 11225 windows; classes: normal, backdoor, ddos, mitm, password, ransomware, scanning, xss.
* Clock offsets (min): {'network': 0, 'linux': 0, 'windows': 0, 'iot': 420, 'gt': 0}.
* Windows with all three modalities: 11225.
* Weak-label windows dropped: 0; ambiguous windows: 5677.

## Main comparison (macro-F1, mean ± sd over runs)
* Network-only: 0.8306 ± 0.0350  (FPR 0.0116 ± 0.0073, MCC 0.9163 ± 0.0252)
* Host-only: 0.8318 ± 0.0304  (FPR 0.0230 ± 0.0115, MCC 0.9242 ± 0.0131)
* Context-only: 0.8187 ± 0.0392  (FPR 0.0845 ± 0.0342, MCC 0.8664 ± 0.0161)
* Naive early fusion: 0.9248 ± 0.0312  (FPR 0.0119 ± 0.0072, MCC 0.9653 ± 0.0280)
* Naive late fusion (avg. softmax): 0.8956 ± 0.0196  (FPR 0.0233 ± 0.0114, MCC 0.9493 ± 0.0079)
* Naive late fusion (majority vote): 0.8792 ± 0.0170  (FPR 0.0223 ± 0.0105, MCC 0.9342 ± 0.0092)
* Random forest (flattened): 0.9412 ± 0.0149  (FPR 0.0131 ± 0.0081, MCC 0.9752 ± 0.0058)
* Gradient boosting (flattened): 0.9581 ± 0.0136  (FPR 0.0042 ± 0.0034, MCC 0.9844 ± 0.0061)
* Concatenation fusion: 0.9411 ± 0.0116  (FPR 0.0109 ± 0.0034, MCC 0.9765 ± 0.0079)
* Attention, no context: 0.8589 ± 0.0374  (FPR 0.0077 ± 0.0063, MCC 0.9296 ± 0.0251)
* Attention + context token: 0.9348 ± 0.0200  (FPR 0.0129 ± 0.0094, MCC 0.9704 ± 0.0139)
* CAMID (FiLM + attention): 0.9310 ± 0.0247  (FPR 0.0109 ± 0.0050, MCC 0.9734 ± 0.0115)

## CAMID vs key baselines (paired over runs)
* vs Network-only: Δ macro-F1 = +0.1004 (95% CI +0.0300 to +0.1708), paired t p = 0.0167, McNemar significant in 4/5 runs
* vs Concatenation fusion: Δ macro-F1 = -0.0101 (95% CI -0.0293 to +0.0091), paired t p = 0.217, McNemar significant in 0/5 runs
* vs Attention, no context: Δ macro-F1 = +0.0720 (95% CI +0.0071 to +0.1370), paired t p = 0.037, McNemar significant in 4/5 runs
* vs Attention + context token: Δ macro-F1 = -0.0039 (95% CI -0.0408 to +0.0331), paired t p = 0.786, McNemar significant in 2/5 runs

## Leakage controls
* time-only classifier (hour, day, minute): 0.7582 ± 0.0872
* context-only gradient boosting: 0.8630 ± 0.0737
* context-only neural model: 0.8015 ± 0.0416
* CAMID, context shuffled across test windows: 0.7971 ± 0.0313
* CAMID, intact (reference): 0.9266 ± 0.0325
* CAMID (FiLM + attention), RANDOM window split: 0.9517 ± 0.0120
* CAMID (FiLM + attention), blocked session split (reference): 0.9266 ± 0.0325
* Network-only, RANDOM window split: 0.8621 ± 0.0246
* Network-only, blocked session split (reference): 0.8462 ± 0.0376

All tables are in tables/ (CSV, LaTeX, Markdown) and ALL_TABLES.xlsx; all figures in figures/ (PNG 300 dpi + PDF).