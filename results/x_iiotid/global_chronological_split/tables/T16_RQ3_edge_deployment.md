|                                                 |   Gateway tier (full CAMID) |   Constrained tier (no Transformer, d=64) |   Constrained tier, dynamic int8 |
|:------------------------------------------------|----------------------------:|------------------------------------------:|---------------------------------:|
| parameters                                      |                 489354.0000 |                                96522.0000 |                       40448.0000 |
| state_dict_mb                                   |                      1.9702 |                                    0.3955 |                           0.2362 |
| flops_per_window                                |                 559104.0000 |                               156672.0000 |                       46464.0000 |
| torchscript_mb                                  |                      2.0400 |                                    0.4593 |                           0.3213 |
| latency_ms_median                               |                      0.4166 |                                    0.2356 |                           0.2951 |
| latency_ms_p95                                  |                     95.7963 |                                   33.0715 |                           4.6376 |
| latency_ms_mean                                 |                      8.9929 |                                    5.6948 |                           2.7727 |
| throughput_per_s                                |                  16740.7635 |                                95427.2597 |                       54847.5391 |
| process_peak_rss_mb                             |                    756.0755 |                                  753.3242 |                         754.6120 |
| model_and_inference_mb                          |                     37.8060 |                                   34.9922 |                          36.3789 |
| macro_f1                                        |                      0.9015 |                                    0.9016 |                           0.9009 |
| fpr                                             |                      0.0261 |                                    0.0200 |                           0.0223 |
| within_RAM_budget                               |                      1.0000 |                                    1.0000 |                           1.0000 |
| parameters reduction vs gateway (%)             |                      0.0000 |                                   80.2756 |                          91.7344 |
| state_dict_mb reduction vs gateway (%)          |                      0.0000 |                                   79.9273 |                          88.0093 |
| flops_per_window reduction vs gateway (%)       |                      0.0000 |                                   71.9780 |                          91.6896 |
| latency_ms_median reduction vs gateway (%)      |                      0.0000 |                                   43.4447 |                          29.1576 |
| model_and_inference_mb reduction vs gateway (%) |                      0.0000 |                                    7.4427 |                           3.7748 |