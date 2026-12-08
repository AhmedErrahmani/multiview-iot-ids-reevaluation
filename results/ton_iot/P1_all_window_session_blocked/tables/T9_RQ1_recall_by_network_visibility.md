| model                             |   attack windows seen by network |   recall (seen) |   attack windows NOT seen by network |   recall (not seen) | recall (not seen) 95% CI   |
|:----------------------------------|---------------------------------:|----------------:|-------------------------------------:|--------------------:|:---------------------------|
| Network-only                      |                             9715 |          0.9542 |                                  874 |              0.0446 | 0.032–0.060                |
| Host-only                         |                             9715 |          0.6867 |                                  874 |              0.5092 | 0.475–0.543                |
| Context-only                      |                             9715 |          0.2946 |                                  874 |              0.6018 | 0.569–0.634                |
| Naive early fusion                |                             9715 |          0.8798 |                                  874 |              0.7563 | 0.726–0.784                |
| Naive late fusion (avg. softmax)  |                             9715 |          0.8743 |                                  874 |              0.4577 | 0.424–0.491                |
| Naive late fusion (majority vote) |                             9715 |          0.8247 |                                  874 |              0.3833 | 0.351–0.416                |
| Random forest (flattened)         |                             9715 |          0.9605 |                                  874 |              0.7700 | 0.741–0.798                |
| Gradient boosting (flattened)     |                             9715 |          0.9609 |                                  874 |              0.8432 | 0.817–0.867                |
| Concatenation fusion              |                             9715 |          0.9091 |                                  874 |              0.6648 | 0.632–0.696                |
| Attention, no context             |                             9715 |          0.9495 |                                  874 |              0.3902 | 0.358–0.423                |
| Attention + context token         |                             9715 |          0.9452 |                                  874 |              0.6785 | 0.646–0.709                |
| CAMID (FiLM + attention)          |                             9715 |          0.8669 |                                  874 |              0.7071 | 0.676–0.737                |