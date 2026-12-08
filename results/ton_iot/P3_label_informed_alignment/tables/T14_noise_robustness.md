| model                    | condition    | macro_f1        | fpr               | detection_rate   |
|:-------------------------|:-------------|:----------------|:------------------|:-----------------|
| Attention, no context    | clean        | 0.9520 ± 0.0505 | 0.00302 ± 0.00154 | 0.9972 ± 0.0048  |
| Attention, no context    | loss10_jit1s | 0.9486 ± 0.0547 | 0.00302 ± 0.00154 | 0.9976 ± 0.0031  |
| Attention, no context    | loss20_jit2s | 0.9097 ± 0.0687 | 0.00253 ± 0.00178 | 0.9968 ± 0.0034  |
| CAMID (FiLM + attention) | clean        | 0.9563 ± 0.0466 | 0.00253 ± 0.00178 | 0.9968 ± 0.0045  |
| CAMID (FiLM + attention) | loss10_jit1s | 0.9530 ± 0.0521 | 0.00253 ± 0.00178 | 0.9976 ± 0.0031  |
| CAMID (FiLM + attention) | loss20_jit2s | 0.9461 ± 0.0504 | 0.00303 ± 0.00154 | 0.9960 ± 0.0048  |
| Concatenation fusion     | clean        | 0.9516 ± 0.0498 | 0.00253 ± 0.00178 | 0.9988 ± 0.0020  |
| Concatenation fusion     | loss10_jit1s | 0.9516 ± 0.0496 | 0.00203 ± 0.00233 | 0.9992 ± 0.0014  |
| Concatenation fusion     | loss20_jit2s | 0.9485 ± 0.0539 | 0.00253 ± 0.00178 | 0.9984 ± 0.0014  |
| Network-only             | clean        | 0.9247 ± 0.0449 | 0.00302 ± 0.00154 | 0.9956 ± 0.0034  |
| Network-only             | loss10_jit1s | 0.9306 ± 0.0340 | 0.00353 ± 0.00235 | 0.9968 ± 0.0013  |
| Network-only             | loss20_jit2s | 0.9079 ± 0.0572 | 0.00304 ± 0.00266 | 0.9956 ± 0.0024  |