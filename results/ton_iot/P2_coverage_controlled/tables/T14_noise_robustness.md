| model                    | condition    | macro_f1        | fpr               | detection_rate   |
|:-------------------------|:-------------|:----------------|:------------------|:-----------------|
| Attention, no context    | clean        | 0.8606 ± 0.0360 | 0.00999 ± 0.00751 | 0.9943 ± 0.0034  |
| Attention, no context    | loss10_jit1s | 0.8598 ± 0.0379 | 0.01039 ± 0.00684 | 0.9950 ± 0.0034  |
| Attention, no context    | loss20_jit2s | 0.8479 ± 0.0310 | 0.00997 ± 0.00658 | 0.9933 ± 0.0051  |
| CAMID (FiLM + attention) | clean        | 0.9266 ± 0.0325 | 0.01123 ± 0.00438 | 0.9969 ± 0.0010  |
| CAMID (FiLM + attention) | loss10_jit1s | 0.9264 ± 0.0291 | 0.01081 ± 0.00509 | 0.9953 ± 0.0028  |
| CAMID (FiLM + attention) | loss20_jit2s | 0.9235 ± 0.0368 | 0.00998 ± 0.00361 | 0.9943 ± 0.0021  |
| Concatenation fusion     | clean        | 0.9391 ± 0.0157 | 0.01125 ± 0.00234 | 0.9983 ± 0.0021  |
| Concatenation fusion     | loss10_jit1s | 0.9399 ± 0.0170 | 0.01042 ± 0.00134 | 0.9979 ± 0.0020  |
| Concatenation fusion     | loss20_jit2s | 0.9396 ± 0.0183 | 0.01001 ± 0.00121 | 0.9973 ± 0.0037  |
| Network-only             | clean        | 0.8462 ± 0.0376 | 0.00956 ± 0.00426 | 0.9942 ± 0.0010  |
| Network-only             | loss10_jit1s | 0.8451 ± 0.0397 | 0.00997 ± 0.00486 | 0.9939 ± 0.0016  |
| Network-only             | loss20_jit2s | 0.8299 ± 0.0522 | 0.00997 ± 0.00486 | 0.9929 ± 0.0034  |