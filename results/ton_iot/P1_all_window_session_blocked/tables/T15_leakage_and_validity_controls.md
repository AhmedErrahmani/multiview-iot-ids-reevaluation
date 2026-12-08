| control                                                     | macro_f1        |
|:------------------------------------------------------------|:----------------|
| time-only classifier (hour, day, minute)                    | 0.4672 ± 0.0503 |
| context-only gradient boosting                              | 0.3080 ± 0.0467 |
| context-only neural model                                   | 0.4195 ± 0.0196 |
| CAMID, context shuffled across test windows                 | 0.6836 ± 0.0609 |
| CAMID, intact (reference)                                   | 0.8017 ± 0.0950 |
| CAMID (FiLM + attention), RANDOM window split               | 0.9383 ± 0.0087 |
| CAMID (FiLM + attention), blocked session split (reference) | 0.8017 ± 0.0950 |
| Network-only, RANDOM window split                           | 0.8984 ± 0.0099 |
| Network-only, blocked session split (reference)             | 0.6921 ± 0.0247 |