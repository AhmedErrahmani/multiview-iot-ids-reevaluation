|                               |   Gateway tier (full CAMID) |   Constrained tier (no Transformer, d=64) |   Constrained tier, dynamic int8 |
|:------------------------------|----------------------------:|------------------------------------------:|---------------------------------:|
| parameters (mean)             |                 489354.0000 |                                96522.0000 |                       40448.0000 |
| parameters (std)              |                      0.0000 |                                    0.0000 |                           0.0000 |
| state_dict_mb (mean)          |                      1.9702 |                                    0.3955 |                           0.2362 |
| state_dict_mb (std)           |                      0.0000 |                                    0.0000 |                           0.0000 |
| flops_per_window (mean)       |                 559104.0000 |                               156672.0000 |                       46464.0000 |
| flops_per_window (std)        |                      0.0000 |                                    0.0000 |                           0.0000 |
| torchscript_mb (mean)         |                      2.0400 |                                    0.4593 |                           0.3213 |
| torchscript_mb (std)          |                      0.0058 |                                    0.0001 |                           0.0014 |
| latency_ms_median (mean)      |                      0.4166 |                                    0.2356 |                           0.2951 |
| latency_ms_median (std)       |                      0.0156 |                                    0.0414 |                           0.0138 |
| latency_ms_p95 (mean)         |                     95.7963 |                                   33.0715 |                           4.6376 |
| latency_ms_p95 (std)          |                     79.1817 |                                   25.8599 |                           1.1606 |
| latency_ms_mean (mean)        |                      8.9929 |                                    5.6948 |                           2.7727 |
| latency_ms_mean (std)         |                      6.8044 |                                    4.4552 |                           2.4250 |
| throughput_per_s (mean)       |                  16740.7635 |                                95427.2597 |                       54847.5391 |
| throughput_per_s (std)        |                   2220.3140 |                                67642.5590 |                       33874.9275 |
| process_peak_rss_mb (mean)    |                    756.0755 |                                  753.3242 |                         754.6120 |
| process_peak_rss_mb (std)     |                      0.0954 |                                    0.0768 |                           0.0900 |
| model_and_inference_mb (mean) |                     37.8060 |                                   34.9922 |                          36.3789 |
| model_and_inference_mb (std)  |                      0.1028 |                                    0.0461 |                           0.0862 |
| macro_f1 (mean)               |                      0.9015 |                                    0.9016 |                           0.9009 |
| macro_f1 (std)                |                      0.0271 |                                    0.0333 |                           0.0315 |
| fpr (mean)                    |                      0.0261 |                                    0.0200 |                           0.0223 |
| fpr (std)                     |                      0.0081 |                                    0.0030 |                           0.0045 |
| within_RAM_budget (mean)      |                      1.0000 |                                    1.0000 |                           1.0000 |
| within_RAM_budget (std)       |                      0.0000 |                                    0.0000 |                           0.0000 |