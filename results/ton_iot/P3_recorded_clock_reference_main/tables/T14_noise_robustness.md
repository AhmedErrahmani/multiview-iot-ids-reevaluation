| model                    | condition    | macro_f1        | fpr               | detection_rate   |
|:-------------------------|:-------------|:----------------|:------------------|:-----------------|
| Attention, no context    | clean        | 0.9536 ± 0.0575 | 0.00474 ± 0.00085 | 0.9992 ± 0.0009  |
| Attention, no context    | loss10_jit1s | 0.9541 ± 0.0571 | 0.00380 ± 0.00086 | 0.9992 ± 0.0009  |
| Attention, no context    | loss20_jit2s | 0.9533 ± 0.0574 | 0.00475 ± 0.00168 | 0.9986 ± 0.0013  |
| CAMID (FiLM + attention) | clean        | 0.9536 ± 0.0583 | 0.00475 ± 0.00168 | 0.9992 ± 0.0009  |
| CAMID (FiLM + attention) | loss10_jit1s | 0.9545 ± 0.0584 | 0.00475 ± 0.00168 | 0.9992 ± 0.0009  |
| CAMID (FiLM + attention) | loss20_jit2s | 0.9540 ± 0.0592 | 0.00522 ± 0.00087 | 0.9986 ± 0.0013  |
| Concatenation fusion     | clean        | 0.9541 ± 0.0581 | 0.00379 ± 0.00080 | 0.9992 ± 0.0009  |
| Concatenation fusion     | loss10_jit1s | 0.9600 ± 0.0621 | 0.00237 ± 0.00081 | 0.9992 ± 0.0009  |
| Concatenation fusion     | loss20_jit2s | 0.9538 ± 0.0581 | 0.00425 ± 0.00137 | 0.9989 ± 0.0013  |
| Network-only             | clean        | 0.9454 ± 0.0590 | 0.00237 ± 0.00298 | 0.9986 ± 0.0010  |
| Network-only             | loss10_jit1s | 0.9485 ± 0.0620 | 0.00237 ± 0.00298 | 0.9980 ± 0.0014  |
| Network-only             | loss20_jit2s | 0.9487 ± 0.0605 | 0.00284 ± 0.00286 | 0.9978 ± 0.0011  |