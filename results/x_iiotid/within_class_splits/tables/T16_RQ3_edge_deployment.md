|                                                 |   Gateway tier (full CAMID) |   Constrained tier (no Transformer, d=64) |   Constrained tier, dynamic int8 |
|:------------------------------------------------|----------------------------:|------------------------------------------:|---------------------------------:|
| parameters                                      |                 489354.0000 |                                96522.0000 |                       40448.0000 |
| state_dict_mb                                   |                      1.9702 |                                    0.3955 |                           0.2362 |
| flops_per_window                                |                 559104.0000 |                               156672.0000 |                       46464.0000 |
| torchscript_mb                                  |                      2.0400 |                                    0.4593 |                           0.3213 |
| latency_ms_median                               |                      0.6417 |                                    0.2704 |                           0.4397 |
| latency_ms_p95                                  |                      0.7348 |                                    0.3182 |                           0.5219 |
| latency_ms_mean                                 |                      0.6483 |                                    0.2747 |                           0.4441 |
| throughput_per_s                                |                  43018.3714 |                               102127.2730 |                      101475.3294 |
| process_peak_rss_mb                             |                    756.8646 |                                  753.9336 |                         755.4661 |
| model_and_inference_mb                          |                     37.9844 |                                   34.9440 |                          36.5638 |
| macro_f1                                        |                      0.9015 |                                    0.9016 |                           0.9009 |
| fpr                                             |                      0.0261 |                                    0.0200 |                           0.0223 |
| within_RAM_budget                               |                      1.0000 |                                    1.0000 |                           1.0000 |
| parameters reduction vs gateway (%)             |                      0.0000 |                                   80.2756 |                          91.7344 |
| state_dict_mb reduction vs gateway (%)          |                      0.0000 |                                   79.9273 |                          88.0093 |
| flops_per_window reduction vs gateway (%)       |                      0.0000 |                                   71.9780 |                          91.6896 |
| latency_ms_median reduction vs gateway (%)      |                      0.0000 |                                   57.8590 |                          31.4845 |
| model_and_inference_mb reduction vs gateway (%) |                      0.0000 |                                    8.0043 |                           3.7399 |