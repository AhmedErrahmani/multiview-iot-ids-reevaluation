| level    | feature                                                |   macro_f1_drop |
|:---------|:-------------------------------------------------------|----------------:|
| modality | network                                                |          0.4512 |
| modality | host                                                   |          0.1604 |
| modality | context                                                |          0.0879 |
| network  | net:log_nuniq_dst_ip                                   |          0.0660 |
| network  | net:log_nuniq_dst_port                                 |          0.0519 |
| host     | linux/memory:log_n                                     |          0.0120 |
| network  | net:std_duration                                       |          0.0112 |
| context  | weather:log_n                                          |          0.0110 |
| network  | net:mean_src_bytes                                     |          0.0097 |
| network  | net:mean_dst_bytes                                     |          0.0096 |
| context  | weather:humidity_mean                                  |          0.0090 |
| context  | weather:temperature_last                               |          0.0088 |
| network  | net:std_dst_pkts                                       |          0.0086 |
| context  | gps_tracker:log_n                                      |          0.0078 |
| host     | linux/process:max_tslpi                                |          0.0077 |
| host     | linux/memory:max_rgrow                                 |          0.0073 |
| context  | thermostat:thermostat_status_mean                      |          0.0070 |
| host     | linux/memory:log_nuniq_cmd                             |          0.0069 |
| context  | weather:pressure_last                                  |          0.0069 |
| network  | net:max_src_ip_bytes                                   |          0.0068 |
| host     | linux/disk:mean_dsk                                    |          0.0066 |
| network  | net:mean_dst_pkts                                      |          0.0064 |
| network  | net:mean_src_pkts                                      |          0.0062 |
| host     | windows/w10:mean_process_pct_ user_time                |          0.0057 |
| context  | thermostat:present                                     |          0.0055 |
| host     | windows/w7:mean_memory cache bytes peak                |          0.0053 |
| context  | thermostat:current_temperature_last                    |          0.0049 |
| host     | windows/w7:mean_process(_total) pool nonpaged bytes    |          0.0048 |
| network  | net:frac_conn_state=s2                                 |          0.0047 |
| network  | net:frac_proto=udp                                     |          0.0045 |
| host     | linux/memory:mean_rsize                                |          0.0045 |
| network  | net:frac_ssl_version=tlsv10                            |          0.0044 |
| host     | windows/w7:mean_process(_total) private bytes          |          0.0044 |
| context  | thermostat:current_temperature_mean                    |          0.0043 |
| host     | linux/process:log_nuniq_pid                            |          0.0043 |
| host     | windows/w7:mean_process(_total) working set peak       |          0.0043 |
| host     | linux/process:max_nice                                 |          0.0041 |
| network  | net:max_duration                                       |          0.0040 |
| host     | windows/w7:mean_memory transition pages repurposed sec |          0.0040 |
| host     | linux/process:max_pri                                  |          0.0040 |
| network  | net:frac_service=dns                                   |          0.0039 |
| network  | net:std_src_ip_bytes                                   |          0.0037 |
| context  | modbus:log_n                                           |          0.0036 |
| context  | modbus:fc3_read_holding_register_dev_from_baseline     |          0.0032 |
| context  | fridge:present                                         |          0.0031 |
| context  | garage_door:sphone_signal_std                          |          0.0027 |
| context  | motion_light:motion_status_mean                        |          0.0026 |
| context  | modbus:fc4_read_coil_std                               |          0.0025 |