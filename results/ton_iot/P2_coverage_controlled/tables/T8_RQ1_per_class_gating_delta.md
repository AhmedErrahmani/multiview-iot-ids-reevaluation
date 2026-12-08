| comparison                        | class      |   mean ΔF1 |     sd |   runs CAMID better |   runs CAMID worse |
|:----------------------------------|:-----------|-----------:|-------:|--------------------:|-------------------:|
| CAMID − Attention, no context     | normal     |    -0.0003 | 0.0019 |                   2 |                  3 |
| CAMID − Attention, no context     | backdoor   |     0.0861 | 0.0653 |                   4 |                  1 |
| CAMID − Attention, no context     | ddos       |    -0.0026 | 0.0083 |                   2 |                  1 |
| CAMID − Attention, no context     | mitm       |     0.0236 | 0.0684 |                   4 |                  1 |
| CAMID − Attention, no context     | password   |     0.0045 | 0.0235 |                   3 |                  2 |
| CAMID − Attention, no context     | ransomware |     0.4055 | 0.3277 |                   4 |                  1 |
| CAMID − Attention, no context     | scanning   |     0.0445 | 0.0559 |                   3 |                  0 |
| CAMID − Attention, no context     | xss        |     0.0146 | 0.0339 |                   4 |                  1 |
| CAMID − Attention + context token | normal     |    -0.0001 | 0.0027 |                   2 |                  3 |
| CAMID − Attention + context token | backdoor   |    -0.0037 | 0.0032 |                   0 |                  4 |
| CAMID − Attention + context token | ddos       |     0.0014 | 0.0099 |                   4 |                  1 |
| CAMID − Attention + context token | mitm       |    -0.0109 | 0.0432 |                   2 |                  3 |
| CAMID − Attention + context token | password   |     0.0146 | 0.0529 |                   2 |                  3 |
| CAMID − Attention + context token | ransomware |    -0.0717 | 0.1030 |                   0 |                  5 |
| CAMID − Attention + context token | scanning   |     0.0133 | 0.0286 |                   2 |                  1 |
| CAMID − Attention + context token | xss        |     0.0261 | 0.0785 |                   2 |                  3 |
| CAMID − Concatenation fusion      | normal     |    -0.0005 | 0.0010 |                   2 |                  3 |
| CAMID − Concatenation fusion      | backdoor   |    -0.0026 | 0.0039 |                   1 |                  3 |
| CAMID − Concatenation fusion      | ddos       |    -0.0004 | 0.0047 |                   3 |                  1 |
| CAMID − Concatenation fusion      | mitm       |    -0.0069 | 0.0310 |                   1 |                  3 |
| CAMID − Concatenation fusion      | password   |    -0.0053 | 0.0090 |                   2 |                  3 |
| CAMID − Concatenation fusion      | ransomware |    -0.0693 | 0.1012 |                   0 |                  4 |
| CAMID − Concatenation fusion      | scanning   |     0.0063 | 0.0218 |                   2 |                  1 |
| CAMID − Concatenation fusion      | xss        |    -0.0022 | 0.0089 |                   2 |                  2 |