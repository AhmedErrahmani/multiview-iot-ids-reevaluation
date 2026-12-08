| model                             |   attack windows seen by network |   recall (seen) |   attack windows NOT seen by network |   recall (not seen) | recall (not seen) 95% CI   |
|:----------------------------------|---------------------------------:|----------------:|-------------------------------------:|--------------------:|:---------------------------|
| Network-only                      |                             4528 |          0.9402 |                                  334 |              0.3084 | 0.259–0.361                |
| Host-only                         |                             4528 |          0.9419 |                                  334 |              0.5958 | 0.541–0.649                |
| Context-only                      |                             4528 |          0.9119 |                                  334 |              0.5599 | 0.505–0.614                |
| Naive early fusion                |                             4528 |          0.9735 |                                  334 |              0.8204 | 0.775–0.860                |
| Naive late fusion (avg. softmax)  |                             4528 |          0.9821 |                                  334 |              0.5389 | 0.484–0.593                |
| Naive late fusion (majority vote) |                             4528 |          0.9667 |                                  334 |              0.4461 | 0.392–0.501                |
| Random forest (flattened)         |                             4528 |          0.9885 |                                  334 |              0.8353 | 0.791–0.873                |
| Gradient boosting (flattened)     |                             4528 |          0.9927 |                                  334 |              0.8503 | 0.807–0.887                |
| Concatenation fusion              |                             4528 |          0.9876 |                                  334 |              0.8443 | 0.801–0.881                |
| Attention, no context             |                             4528 |          0.9326 |                                  334 |              0.6198 | 0.565–0.672                |
| Attention + context token         |                             4528 |          0.9892 |                                  334 |              0.7335 | 0.683–0.780                |
| CAMID (FiLM + attention)          |                             4528 |          0.9845 |                                  334 |              0.8263 | 0.781–0.865                |