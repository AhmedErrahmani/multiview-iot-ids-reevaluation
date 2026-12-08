| comparison                        | class      |   mean ΔF1 |     sd |   runs CAMID better |   runs CAMID worse |
|:----------------------------------|:-----------|-----------:|-------:|--------------------:|-------------------:|
| CAMID − Attention, no context     | normal     |    -0.0000 | 0.0007 |                   2 |                  2 |
| CAMID − Attention, no context     | backdoor   |     0.0002 | 0.0005 |                   1 |                  0 |
| CAMID − Attention, no context     | ddos       |    -0.0004 | 0.0008 |                   0 |                  1 |
| CAMID − Attention, no context     | injection  |    -0.0019 | 0.0075 |                   1 |                  2 |
| CAMID − Attention, no context     | mitm       |    -0.0222 | 0.0385 |                   0 |                  1 |
| CAMID − Attention, no context     | password   |     0.0004 | 0.0021 |                   1 |                  1 |
| CAMID − Attention, no context     | ransomware |     0.0043 | 0.0095 |                   1 |                  0 |
| CAMID − Attention, no context     | scanning   |    -0.0031 | 0.0069 |                   0 |                  1 |
| CAMID − Attention, no context     | xss        |    -0.0062 | 0.0114 |                   0 |                  2 |
| CAMID − Attention + context token | normal     |     0.0000 | 0.0009 |                   3 |                  1 |
| CAMID − Attention + context token | backdoor   |     0.0002 | 0.0005 |                   1 |                  0 |
| CAMID − Attention + context token | ddos       |    -0.0007 | 0.0016 |                   0 |                  1 |
| CAMID − Attention + context token | injection  |    -0.0063 | 0.0086 |                   0 |                  2 |
| CAMID − Attention + context token | mitm       |    -0.0794 | 0.1803 |                   1 |                  1 |
| CAMID − Attention + context token | password   |    -0.0004 | 0.0009 |                   0 |                  1 |
| CAMID − Attention + context token | ransomware |     0.0000 | 0.0000 |                   0 |                  0 |
| CAMID − Attention + context token | scanning   |     0.0003 | 0.0114 |                   1 |                  1 |
| CAMID − Attention + context token | xss        |    -0.0064 | 0.0172 |                   1 |                  1 |
| CAMID − Concatenation fusion      | normal     |     0.0003 | 0.0014 |                   3 |                  2 |
| CAMID − Concatenation fusion      | backdoor   |     0.0007 | 0.0015 |                   1 |                  0 |
| CAMID − Concatenation fusion      | ddos       |    -0.0003 | 0.0020 |                   1 |                  1 |
| CAMID − Concatenation fusion      | injection  |    -0.0111 | 0.0129 |                   0 |                  4 |
| CAMID − Concatenation fusion      | mitm       |     0.0370 | 0.0642 |                   1 |                  0 |
| CAMID − Concatenation fusion      | password   |    -0.0008 | 0.0029 |                   1 |                  1 |
| CAMID − Concatenation fusion      | ransomware |     0.0000 | 0.0000 |                   0 |                  0 |
| CAMID − Concatenation fusion      | scanning   |     0.0034 | 0.0076 |                   1 |                  0 |
| CAMID − Concatenation fusion      | xss        |    -0.0064 | 0.0173 |                   1 |                  1 |