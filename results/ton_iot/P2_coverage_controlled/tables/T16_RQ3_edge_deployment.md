|                                                 |   Gateway tier (full CAMID) |   Constrained tier (no Transformer, d=64) |   Constrained tier, dynamic int8 |
|:------------------------------------------------|----------------------------:|------------------------------------------:|---------------------------------:|
| parameters                                      |                 607368.0000 |                               155528.0000 |                       51840.0000 |
| state_dict_mb                                   |                      2.4423 |                                    0.6315 |                           0.3294 |
| flops_per_window                                |                3181056.0000 |                              1221888.0000 |                      415488.0000 |
| torchscript_mb                                  |                      2.5121 |                                    0.6953 |                           0.4145 |
| latency_ms_median                               |                      0.9130 |                                    0.3701 |                           0.5734 |
| latency_ms_p95                                  |                      1.1072 |                                    0.4265 |                           0.6284 |
| latency_ms_mean                                 |                      0.9499 |                                    0.3742 |                           0.5732 |
| throughput_per_s                                |                  23142.2505 |                                54335.3288 |                       43229.4698 |
| process_peak_rss_mb                             |                    770.3841 |                                  762.0299 |                         760.7865 |
| model_and_inference_mb                          |                     51.4414 |                                   43.0078 |                          41.8919 |
| macro_f1                                        |                      0.9266 |                                    0.9337 |                           0.9323 |
| fpr                                             |                      0.0112 |                                    0.0113 |                           0.0125 |
| within_RAM_budget                               |                      1.0000 |                                    1.0000 |                           1.0000 |
| parameters reduction vs gateway (%)             |                      0.0000 |                                   74.3931 |                          91.4648 |
| state_dict_mb reduction vs gateway (%)          |                      0.0000 |                                   74.1427 |                          86.5115 |
| flops_per_window reduction vs gateway (%)       |                      0.0000 |                                   61.5886 |                          86.9387 |
| latency_ms_median reduction vs gateway (%)      |                      0.0000 |                                   59.4629 |                          37.1955 |
| model_and_inference_mb reduction vs gateway (%) |                      0.0000 |                                   16.3946 |                          18.5638 |