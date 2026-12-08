| control                                                           | macro_f1        |
|:------------------------------------------------------------------|:----------------|
| time-only classifier (hour, day, minute)                          | 0.9146 ± 0.0763 |
| context-only gradient boosting                                    | 0.9471 ± 0.0142 |
| context-only neural model                                         | 0.8601 ± 0.0183 |
| CAMID, context shuffled across test windows                       | 0.9000 ± 0.0690 |
| CAMID, intact (reference)                                         | 0.9563 ± 0.0466 |
| CAMID (FiLM + attention), RANDOM window split                     | 0.9728 ± 0.0078 |
| CAMID (FiLM + attention), blocked split with purge (main setting) | 0.9563 ± 0.0466 |
| CAMID (FiLM + attention), STRICT whole-session split              | 0.9504 ± 0.0608 |
| Concatenation fusion, RANDOM window split                         | 0.9801 ± 0.0106 |
| Concatenation fusion, blocked split with purge (main setting)     | 0.9516 ± 0.0498 |
| Concatenation fusion, STRICT whole-session split                  | 0.9421 ± 0.0498 |
| Network-only, RANDOM window split                                 | 0.9689 ± 0.0077 |
| Network-only, blocked split with purge (main setting)             | 0.9247 ± 0.0449 |
| Network-only, STRICT whole-session split                          | 0.9367 ± 0.0704 |
| Gradient boosting, STRICT whole-session split                     | 0.9078 ± 0.0254 |
| Gradient boosting, blocked split with purge (main setting)        | 0.9973 ± 0.0035 |