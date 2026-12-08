| model                    | condition    | macro_f1        | fpr               | detection_rate   |
|:-------------------------|:-------------|:----------------|:------------------|:-----------------|
| Attention, no context    | clean        | 0.7481 ± 0.0829 | 0.00970 ± 0.00787 | 0.9796 ± 0.0100  |
| Attention, no context    | loss10_jit1s | 0.7441 ± 0.0830 | 0.00972 ± 0.00790 | 0.9809 ± 0.0101  |
| Attention, no context    | loss20_jit2s | 0.7477 ± 0.0916 | 0.00960 ± 0.00789 | 0.9803 ± 0.0106  |
| CAMID (FiLM + attention) | clean        | 0.8017 ± 0.0950 | 0.00441 ± 0.00209 | 0.9839 ± 0.0064  |
| CAMID (FiLM + attention) | loss10_jit1s | 0.8014 ± 0.0968 | 0.00438 ± 0.00217 | 0.9842 ± 0.0059  |
| CAMID (FiLM + attention) | loss20_jit2s | 0.8012 ± 0.1019 | 0.00435 ± 0.00211 | 0.9850 ± 0.0073  |
| Concatenation fusion     | clean        | 0.7855 ± 0.0492 | 0.00570 ± 0.00359 | 0.9881 ± 0.0100  |
| Concatenation fusion     | loss10_jit1s | 0.7829 ± 0.0476 | 0.00572 ± 0.00356 | 0.9882 ± 0.0099  |
| Concatenation fusion     | loss20_jit2s | 0.7746 ± 0.0518 | 0.00577 ± 0.00358 | 0.9873 ± 0.0092  |
| Network-only             | clean        | 0.6921 ± 0.0247 | 0.00145 ± 0.00064 | 0.9595 ± 0.0153  |
| Network-only             | loss10_jit1s | 0.6946 ± 0.0249 | 0.00133 ± 0.00076 | 0.9600 ± 0.0140  |
| Network-only             | loss20_jit2s | 0.6871 ± 0.0241 | 0.00152 ± 0.00089 | 0.9579 ± 0.0170  |