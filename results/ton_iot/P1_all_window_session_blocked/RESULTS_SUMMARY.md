# CAMID re-run: results summary

Generated 2026-12-07 23:50 on NVIDIA RTX PRO 6000 Blackwell Server Edition; total time 90.5 min.

## Data
* Window = 6 × 5 s; 140016 windows; classes: normal, backdoor, ddos, dos, injection, mitm, password, ransomware, scanning, xss.
* Clock offsets (min): {'network': 0, 'linux': 0, 'windows': 0, 'iot': 420, 'gt': 0}.
* Windows with all three modalities: 11227.
* Weak-label windows dropped: 0; ambiguous windows: 8836.

## Main comparison (macro-F1, mean ± sd over runs)
* Network-only: 0.7069 ± 0.0312  (FPR 0.0016 ± 0.0005, MCC 0.9227 ± 0.0272)
* Host-only: 0.6584 ± 0.0850  (FPR 0.0080 ± 0.0063, MCC 0.7922 ± 0.0798)
* Context-only: 0.4265 ± 0.0478  (FPR 0.0050 ± 0.0016, MCC 0.5237 ± 0.0118)
* Naive early fusion: 0.8202 ± 0.0483  (FPR 0.0045 ± 0.0016, MCC 0.9074 ± 0.0656)
* Naive late fusion (avg. softmax): 0.7315 ± 0.0283  (FPR 0.0058 ± 0.0028, MCC 0.8894 ± 0.0417)
* Naive late fusion (majority vote): 0.7073 ± 0.0318  (FPR 0.0048 ± 0.0023, MCC 0.8614 ± 0.0456)
* Random forest (flattened): 0.8970 ± 0.0217  (FPR 0.0010 ± 0.0004, MCC 0.9653 ± 0.0217)
* Gradient boosting (flattened): 0.8821 ± 0.0218  (FPR 0.0007 ± 0.0003, MCC 0.9670 ± 0.0213)
* Concatenation fusion: 0.7758 ± 0.0400  (FPR 0.0049 ± 0.0028, MCC 0.9217 ± 0.0340)
* Attention, no context: 0.7528 ± 0.0663  (FPR 0.0078 ± 0.0063, MCC 0.9073 ± 0.0400)
* Attention + context token: 0.7939 ± 0.0411  (FPR 0.0075 ± 0.0056, MCC 0.9233 ± 0.0225)
* CAMID (FiLM + attention): 0.7774 ± 0.0755  (FPR 0.0051 ± 0.0031, MCC 0.9012 ± 0.0515)

## CAMID vs key baselines (paired over runs)
* vs Network-only: Δ macro-F1 = +0.0705 (95% CI -0.0335 to +0.1744), paired t p = 0.133, McNemar significant in 4/5 runs
* vs Concatenation fusion: Δ macro-F1 = +0.0016 (95% CI -0.0665 to +0.0697), paired t p = 0.951, McNemar significant in 5/5 runs
* vs Attention, no context: Δ macro-F1 = +0.0246 (95% CI -0.0682 to +0.1174), paired t p = 0.502, McNemar significant in 4/5 runs
* vs Attention + context token: Δ macro-F1 = -0.0165 (95% CI -0.1172 to +0.0842), paired t p = 0.673, McNemar significant in 5/5 runs

## Leakage controls
* time-only classifier (hour, day, minute): 0.4672 ± 0.0503
* context-only gradient boosting: 0.3080 ± 0.0467
* context-only neural model: 0.4195 ± 0.0196
* CAMID, context shuffled across test windows: 0.6836 ± 0.0609
* CAMID, intact (reference): 0.8017 ± 0.0950
* CAMID (FiLM + attention), RANDOM window split: 0.9383 ± 0.0087
* CAMID (FiLM + attention), blocked session split (reference): 0.8017 ± 0.0950
* Network-only, RANDOM window split: 0.8984 ± 0.0099
* Network-only, blocked session split (reference): 0.6921 ± 0.0247

All tables are in tables/ (CSV, LaTeX, Markdown) and ALL_TABLES.xlsx; all figures in figures/ (PNG 300 dpi + PDF).