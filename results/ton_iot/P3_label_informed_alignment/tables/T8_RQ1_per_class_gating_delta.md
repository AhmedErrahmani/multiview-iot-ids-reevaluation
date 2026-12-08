| comparison                        | class    |   mean ΔF1 |     sd |   runs CAMID better |   runs CAMID worse |
|:----------------------------------|:---------|-----------:|-------:|--------------------:|-------------------:|
| CAMID − Attention, no context     | normal   |    -0.0005 | 0.0011 |                   1 |                  3 |
| CAMID − Attention, no context     | backdoor |     0.0017 | 0.0039 |                   1 |                  0 |
| CAMID − Attention, no context     | ddos     |     0.0022 | 0.0073 |                   2 |                  2 |
| CAMID − Attention, no context     | mitm     |    -0.0183 | 0.1057 |                   2 |                  1 |
| CAMID − Attention, no context     | password |     0.0013 | 0.0019 |                   2 |                  0 |
| CAMID − Attention, no context     | scanning |    -0.0051 | 0.0115 |                   0 |                  1 |
| CAMID − Attention, no context     | xss      |     0.0053 | 0.0082 |                   2 |                  0 |
| CAMID − Attention + context token | normal   |    -0.0003 | 0.0014 |                   1 |                  2 |
| CAMID − Attention + context token | backdoor |     0.0003 | 0.0007 |                   1 |                  0 |
| CAMID − Attention + context token | ddos     |    -0.0012 | 0.0016 |                   0 |                  2 |
| CAMID − Attention + context token | mitm     |     0.0321 | 0.1960 |                   1 |                  1 |
| CAMID − Attention + context token | password |    -0.0002 | 0.0024 |                   1 |                  1 |
| CAMID − Attention + context token | scanning |     0.0000 | 0.0000 |                   0 |                  0 |
| CAMID − Attention + context token | xss      |     0.0016 | 0.0035 |                   1 |                  0 |
| CAMID − Concatenation fusion      | normal   |    -0.0010 | 0.0011 |                   0 |                  4 |
| CAMID − Concatenation fusion      | backdoor |     0.0000 | 0.0000 |                   0 |                  0 |
| CAMID − Concatenation fusion      | ddos     |    -0.0001 | 0.0019 |                   1 |                  1 |
| CAMID − Concatenation fusion      | mitm     |     0.0236 | 0.0797 |                   1 |                  1 |
| CAMID − Concatenation fusion      | password |     0.0059 | 0.0131 |                   1 |                  0 |
| CAMID − Concatenation fusion      | scanning |     0.0060 | 0.0135 |                   1 |                  0 |
| CAMID − Concatenation fusion      | xss      |     0.0076 | 0.0169 |                   1 |                  0 |