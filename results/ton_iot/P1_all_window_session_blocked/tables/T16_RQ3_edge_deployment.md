|                                                 |   Gateway tier (full CAMID) |   Constrained tier (no Transformer, d=64) |   Constrained tier, dynamic int8 |
|:------------------------------------------------|----------------------------:|------------------------------------------:|---------------------------------:|
| parameters                                      |                 607114.0000 |                               155402.0000 |                       51584.0000 |
| state_dict_mb                                   |                      2.4412 |                                    0.6310 |                           0.3285 |
| flops_per_window                                |                3175424.0000 |                              1219072.0000 |                      412416.0000 |
| torchscript_mb                                  |                      2.5109 |                                    0.6947 |                           0.4136 |
| latency_ms_median                               |                      1.0939 |                                    0.3950 |                           0.6537 |
| latency_ms_p95                                  |                      1.1952 |                                    0.4943 |                           0.7531 |
| latency_ms_mean                                 |                      1.1020 |                                    0.4066 |                           0.6627 |
| throughput_per_s                                |                  18965.1208 |                                46935.0865 |                       38074.1495 |
| process_peak_rss_mb                             |                    770.3229 |                                  761.8581 |                         760.9544 |
| model_and_inference_mb                          |                     51.3945 |                                   42.9805 |                          42.0469 |
| macro_f1                                        |                      0.8008 |                                    0.8086 |                           0.8081 |
| fpr                                             |                      0.0044 |                                    0.0072 |                           0.0073 |
| within_RAM_budget                               |                      1.0000 |                                    1.0000 |                           1.0000 |
| parameters reduction vs gateway (%)             |                      0.0000 |                                   74.4032 |                          91.5034 |
| state_dict_mb reduction vs gateway (%)          |                      0.0000 |                                   74.1528 |                          86.5426 |
| flops_per_window reduction vs gateway (%)       |                      0.0000 |                                   61.6092 |                          87.0123 |
| latency_ms_median reduction vs gateway (%)      |                      0.0000 |                                   63.8882 |                          40.2430 |
| model_and_inference_mb reduction vs gateway (%) |                      0.0000 |                                   16.3715 |                          18.1880 |