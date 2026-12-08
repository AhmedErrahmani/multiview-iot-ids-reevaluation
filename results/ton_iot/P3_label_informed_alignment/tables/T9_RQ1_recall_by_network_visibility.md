| model                             |   attack windows seen by network |   recall (seen) |   attack windows NOT seen by network |   recall (not seen) | recall (not seen) 95% CI   |
|:----------------------------------|---------------------------------:|----------------:|-------------------------------------:|--------------------:|:---------------------------|
| Network-only                      |                             4179 |          0.9897 |                                    0 |                 nan | n/a                        |
| Host-only                         |                             4179 |          0.9818 |                                    0 |                 nan | n/a                        |
| Context-only                      |                             4179 |          0.9325 |                                    0 |                 nan | n/a                        |
| Naive early fusion                |                             4179 |          0.9864 |                                    0 |                 nan | n/a                        |
| Naive late fusion (avg. softmax)  |                             4179 |          0.9983 |                                    0 |                 nan | n/a                        |
| Naive late fusion (majority vote) |                             4179 |          0.9962 |                                    0 |                 nan | n/a                        |
| Random forest (flattened)         |                             4179 |          0.9976 |                                    0 |                 nan | n/a                        |
| Gradient boosting (flattened)     |                             4179 |          0.9971 |                                    0 |                 nan | n/a                        |
| Concatenation fusion              |                             4179 |          0.9955 |                                    0 |                 nan | n/a                        |
| Attention, no context             |                             4179 |          0.9947 |                                    0 |                 nan | n/a                        |
| Attention + context token         |                             4179 |          0.9966 |                                    0 |                 nan | n/a                        |
| CAMID (FiLM + attention)          |                             4179 |          0.9969 |                                    0 |                 nan | n/a                        |