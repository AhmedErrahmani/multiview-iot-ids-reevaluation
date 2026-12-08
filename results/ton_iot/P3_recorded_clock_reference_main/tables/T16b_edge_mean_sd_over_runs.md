|                               |   Gateway tier (full CAMID) |   Constrained tier (no Transformer, d=64) |   Constrained tier, dynamic int8 |
|:------------------------------|----------------------------:|------------------------------------------:|---------------------------------:|
| parameters (mean)             |                 606601.0000 |                               155145.0000 |                       51392.0000 |
| parameters (std)              |                    384.0000 |                                  192.0000 |                         192.0000 |
| state_dict_mb (mean)          |                      2.4392 |                                    0.6300 |                           0.3277 |
| state_dict_mb (std)           |                      0.0015 |                                    0.0008 |                           0.0008 |
| flops_per_window (mean)       |                3170560.0000 |                              1216640.0000 |                      410112.0000 |
| flops_per_window (std)        |                   4608.0000 |                                 2304.0000 |                        2304.0000 |
| torchscript_mb (mean)         |                      2.5090 |                                    0.6938 |                           0.4128 |
| torchscript_mb (std)          |                      0.0060 |                                    0.0008 |                           0.0016 |
| latency_ms_median (mean)      |                      1.0700 |                                    0.4333 |                           0.6832 |
| latency_ms_median (std)       |                      0.0558 |                                    0.0187 |                           0.0595 |
| latency_ms_p95 (mean)         |                      1.2294 |                                    0.5617 |                           0.7560 |
| latency_ms_p95 (std)          |                      0.0220 |                                    0.0661 |                           0.0821 |
| latency_ms_mean (mean)        |                      1.0811 |                                    0.4471 |                           0.6873 |
| latency_ms_mean (std)         |                      0.0516 |                                    0.0238 |                           0.0621 |
| throughput_per_s (mean)       |                  17501.3384 |                                43075.3360 |                       35203.1022 |
| throughput_per_s (std)        |                   1295.5815 |                                 2305.1327 |                        3773.5107 |
| process_peak_rss_mb (mean)    |                    769.4232 |                                  761.2982 |                         760.3086 |
| process_peak_rss_mb (std)     |                      1.3607 |                                    0.0738 |                           0.5016 |
| model_and_inference_mb (mean) |                     51.0091 |                                   42.9232 |                          42.0326 |
| model_and_inference_mb (std)  |                      1.3430 |                                    0.0222 |                           0.4253 |
| macro_f1 (mean)               |                      0.9536 |                                    0.9522 |                           0.9519 |
| macro_f1 (std)                |                      0.0583 |                                    0.0611 |                           0.0617 |
| fpr (mean)                    |                      0.0047 |                                    0.0038 |                           0.0038 |
| fpr (std)                     |                      0.0017 |                                    0.0022 |                           0.0022 |
| within_RAM_budget (mean)      |                      1.0000 |                                    1.0000 |                           1.0000 |
| within_RAM_budget (std)       |                      0.0000 |                                    0.0000 |                           0.0000 |