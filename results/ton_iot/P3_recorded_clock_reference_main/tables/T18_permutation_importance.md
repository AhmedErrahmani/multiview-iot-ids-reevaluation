| level    | feature                                                                    |   macro_f1_drop |
|:---------|:---------------------------------------------------------------------------|----------------:|
| modality | network                                                                    |          0.7223 |
| network  | net:log_nuniq_dst_port                                                     |          0.0409 |
| modality | host                                                                       |          0.0054 |
| modality | context                                                                    |          0.0041 |
| network  | net:log_nuniq_dst_ip                                                       |          0.0035 |
| network  | net:frac_proto=tcp                                                         |          0.0020 |
| network  | net:frac_service=ftp                                                       |          0.0020 |
| host     | linux/process:log_nuniq_cmd                                                |          0.0020 |
| context  | weather:log_n                                                              |          0.0012 |
| network  | net:std_src_pkts                                                           |          0.0012 |
| network  | net:frac_dns_qtype=255                                                     |          0.0011 |
| network  | net:std_duration                                                           |          0.0011 |
| network  | net:max_src_bytes                                                          |          0.0010 |
| host     | windows/w7:mean_memory system code total bytes                             |          0.0010 |
| network  | net:frac_dns_rejected                                                      |          0.0010 |
| context  | weather:humidity_last                                                      |          0.0010 |
| host     | windows/w10:mean_process_thread count                                      |          0.0010 |
| host     | windows/w10:mean_process_io_write_bytes_sec                                |          0.0010 |
| host     | windows/w10:mean_memory transition faults sec                              |          0.0010 |
| host     | windows/w10:mean_network_i(intel r _82574l_gnc) tcp active rsc connections |          0.0010 |
| host     | windows/w10:mean_processor_pct_ c1_time                                    |          0.0010 |
| host     | linux/memory:log_n                                                         |          0.0010 |
| network  | net:mean_dst_ip_bytes                                                      |          0.0010 |
| host     | windows/w7:mean_process(_total) io other operations sec                    |          0.0010 |
| host     | windows/w7:mean_process(_total) page file bytes                            |          0.0010 |
| network  | net:mean_dst_pkts                                                          |          0.0010 |
| context  | motion_light:light_status_mean                                             |          0.0010 |
| network  | net:mean_dst_bytes                                                         |          0.0010 |
| host     | linux/memory:max_majflt                                                    |          0.0010 |
| host     | linux/process:log_n                                                        |          0.0010 |
| network  | net:frac_conn_state=shr                                                    |          0.0010 |
| host     | windows/w10:mean_logicaldisk(_total) split io sec                          |          0.0010 |
| network  | net:frac_conn_state=rstr                                                   |          0.0010 |
| network  | net:frac_conn_state=s2                                                     |          0.0010 |
| host     | windows/w7:mean_processor(_total) pct_ interrupt time                      |          0.0010 |
| host     | windows/w10:mean_logicaldisk(_total) disk bytes sec                        |          0.0002 |
| context  | motion_light:light_status_dev_from_baseline                                |          0.0000 |
| context  | motion_light:motion_status_dev_from_baseline                               |          0.0000 |
| context  | modbus:fc4_read_coil_dev_from_baseline                                     |          0.0000 |
| context  | garage_door:sphone_signal_dev_from_baseline                                |          0.0000 |
| context  | gps_tracker:longitude_dev_from_baseline                                    |          0.0000 |
| context  | gps_tracker:latitude_dev_from_baseline                                     |          0.0000 |
| context  | fridge:temp_condition_dev_from_baseline                                    |          0.0000 |
| context  | weather:humidity_dev_from_baseline                                         |          0.0000 |
| context  | weather:temperature_std                                                    |          0.0000 |
| context  | weather:present                                                            |          0.0000 |
| context  | thermostat:thermostat_status_last                                          |          0.0000 |
| context  | thermostat:thermostat_status_std                                           |          0.0000 |