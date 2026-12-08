|                                                 |   Gateway tier (full CAMID) |   Constrained tier (no Transformer, d=64) |   Constrained tier, dynamic int8 |
|:------------------------------------------------|----------------------------:|------------------------------------------:|---------------------------------:|
| parameters                                      |                 606601.0000 |                               155145.0000 |                       51392.0000 |
| state_dict_mb                                   |                      2.4392 |                                    0.6300 |                           0.3277 |
| flops_per_window                                |                3170560.0000 |                              1216640.0000 |                      410112.0000 |
| torchscript_mb                                  |                      2.5090 |                                    0.6938 |                           0.4128 |
| latency_ms_median                               |                      1.0700 |                                    0.4333 |                           0.6832 |
| latency_ms_p95                                  |                      1.2294 |                                    0.5617 |                           0.7560 |
| latency_ms_mean                                 |                      1.0811 |                                    0.4471 |                           0.6873 |
| throughput_per_s                                |                  17501.3384 |                                43075.3360 |                       35203.1022 |
| process_peak_rss_mb                             |                    769.4232 |                                  761.2982 |                         760.3086 |
| model_and_inference_mb                          |                     51.0091 |                                   42.9232 |                          42.0326 |
| macro_f1                                        |                      0.9536 |                                    0.9522 |                           0.9519 |
| fpr                                             |                      0.0047 |                                    0.0038 |                           0.0038 |
| within_RAM_budget                               |                      1.0000 |                                    1.0000 |                           1.0000 |
| parameters reduction vs gateway (%)             |                      0.0000 |                                   74.4239 |                          91.5279 |
| state_dict_mb reduction vs gateway (%)          |                      0.0000 |                                   74.1731 |                          86.5654 |
| flops_per_window reduction vs gateway (%)       |                      0.0000 |                                   61.6270 |                          87.0650 |
| latency_ms_median reduction vs gateway (%)      |                      0.0000 |                                   59.5051 |                          36.1483 |
| model_and_inference_mb reduction vs gateway (%) |                      0.0000 |                                   15.8519 |                          17.5980 |