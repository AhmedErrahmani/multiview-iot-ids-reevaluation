| model                             |   attack windows seen by network |   recall (seen) |   attack windows NOT seen by network |   recall (not seen) | recall (not seen) 95% CI   |
|:----------------------------------|---------------------------------:|----------------:|-------------------------------------:|--------------------:|:---------------------------|
| Network-only                      |                             6012 |          0.9940 |                                    0 |                 nan | n/a                        |
| Host-only                         |                             6012 |          0.9677 |                                    0 |                 nan | n/a                        |
| Context-only                      |                             6012 |          0.9539 |                                    0 |                 nan | n/a                        |
| Naive early fusion                |                             6012 |          0.9977 |                                    0 |                 nan | n/a                        |
| Naive late fusion (avg. softmax)  |                             6012 |          0.9988 |                                    0 |                 nan | n/a                        |
| Naive late fusion (majority vote) |                             6012 |          0.9958 |                                    0 |                 nan | n/a                        |
| Random forest (flattened)         |                             6012 |          0.9815 |                                    0 |                 nan | n/a                        |
| Gradient boosting (flattened)     |                             6012 |          0.9987 |                                    0 |                 nan | n/a                        |
| Concatenation fusion              |                             6012 |          0.9977 |                                    0 |                 nan | n/a                        |
| Attention, no context             |                             6012 |          0.9972 |                                    0 |                 nan | n/a                        |
| Attention + context token         |                             6012 |          0.9982 |                                    0 |                 nan | n/a                        |
| CAMID (FiLM + attention)          |                             6012 |          0.9960 |                                    0 |                 nan | n/a                        |