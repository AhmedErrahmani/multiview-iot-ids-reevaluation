| control                                                           | macro_f1        |
|:------------------------------------------------------------------|:----------------|
| time-only classifier (hour, day, minute)                          | 0.9376 ± 0.0321 |
| context-only gradient boosting                                    | 0.8687 ± 0.0383 |
| context-only neural model                                         | 0.9216 ± 0.0553 |
| CAMID, context shuffled across test windows                       | 0.9452 ± 0.0552 |
| CAMID, intact (reference)                                         | 0.9536 ± 0.0583 |
| CAMID (FiLM + attention), RANDOM window split                     | 0.9683 ± 0.0077 |
| CAMID (FiLM + attention), blocked split with purge (main setting) | 0.9536 ± 0.0583 |
| CAMID (FiLM + attention), STRICT whole-session split              | 0.9608 ± 0.0351 |
| Concatenation fusion, RANDOM window split                         | 0.9752 ± 0.0034 |
| Concatenation fusion, blocked split with purge (main setting)     | 0.9541 ± 0.0581 |
| Concatenation fusion, STRICT whole-session split                  | 0.9685 ± 0.0304 |
| Network-only, RANDOM window split                                 | 0.9640 ± 0.0047 |
| Network-only, blocked split with purge (main setting)             | 0.9454 ± 0.0590 |
| Network-only, STRICT whole-session split                          | 0.9615 ± 0.0309 |
| Gradient boosting, STRICT whole-session split                     | 0.9709 ± 0.0206 |
| Gradient boosting, blocked split with purge (main setting)        | 0.9758 ± 0.0373 |