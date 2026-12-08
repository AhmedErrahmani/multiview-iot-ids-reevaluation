| control                                                     | macro_f1        |
|:------------------------------------------------------------|:----------------|
| time-only classifier (hour, day, minute)                    | 0.7582 ± 0.0872 |
| context-only gradient boosting                              | 0.8630 ± 0.0737 |
| context-only neural model                                   | 0.8015 ± 0.0416 |
| CAMID, context shuffled across test windows                 | 0.7971 ± 0.0313 |
| CAMID, intact (reference)                                   | 0.9266 ± 0.0325 |
| CAMID (FiLM + attention), RANDOM window split               | 0.9517 ± 0.0120 |
| CAMID (FiLM + attention), blocked session split (reference) | 0.9266 ± 0.0325 |
| Network-only, RANDOM window split                           | 0.8621 ± 0.0246 |
| Network-only, blocked session split (reference)             | 0.8462 ± 0.0376 |