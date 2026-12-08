|                                                 |   Gateway tier (full CAMID) |   Constrained tier (no Transformer, d=64) |   Constrained tier, dynamic int8 |
|:------------------------------------------------|----------------------------:|------------------------------------------:|---------------------------------:|
| parameters                                      |                 607111.0000 |                               155399.0000 |                       51776.0000 |
| state_dict_mb                                   |                      2.4412 |                                    0.6310 |                           0.3291 |
| flops_per_window                                |                3179264.0000 |                              1220992.0000 |                      414720.0000 |
| torchscript_mb                                  |                      2.5110 |                                    0.6948 |                           0.4141 |
| latency_ms_median                               |                      1.0667 |                                    0.4065 |                           0.6527 |
| latency_ms_p95                                  |                      1.1489 |                                    0.4900 |                           0.7666 |
| latency_ms_mean                                 |                      1.0684 |                                    0.4153 |                           0.6628 |
| throughput_per_s                                |                  19707.6890 |                                46829.9456 |                       39720.3491 |
| process_peak_rss_mb                             |                    770.8646 |                                  761.9714 |                         760.9740 |
| model_and_inference_mb                          |                     51.9518 |                                   43.0000 |                          42.0768 |
| macro_f1                                        |                      0.9563 |                                    0.9519 |                           0.9519 |
| fpr                                             |                      0.0025 |                                    0.0020 |                           0.0020 |
| within_RAM_budget                               |                      1.0000 |                                    1.0000 |                           1.0000 |
| parameters reduction vs gateway (%)             |                      0.0000 |                                   74.4035 |                          91.4717 |
| state_dict_mb reduction vs gateway (%)          |                      0.0000 |                                   74.1528 |                          86.5190 |
| flops_per_window reduction vs gateway (%)       |                      0.0000 |                                   61.5951 |                          86.9555 |
| latency_ms_median reduction vs gateway (%)      |                      0.0000 |                                   61.8921 |                          38.8087 |
| model_and_inference_mb reduction vs gateway (%) |                      0.0000 |                                   17.2310 |                          19.0080 |