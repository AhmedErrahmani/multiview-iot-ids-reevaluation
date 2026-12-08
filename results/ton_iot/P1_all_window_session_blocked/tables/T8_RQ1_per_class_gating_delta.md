| comparison                        | class      |   mean ΔF1 |     sd |   runs CAMID better |   runs CAMID worse |
|:----------------------------------|:-----------|-----------:|-------:|--------------------:|-------------------:|
| CAMID − Attention, no context     | normal     |    -0.0001 | 0.0062 |                   2 |                  3 |
| CAMID − Attention, no context     | backdoor   |     0.0487 | 0.1698 |                   3 |                  2 |
| CAMID − Attention, no context     | ddos       |    -0.0144 | 0.0411 |                   1 |                  4 |
| CAMID − Attention, no context     | dos        |    -0.0623 | 0.0708 |                   0 |                  4 |
| CAMID − Attention, no context     | injection  |     0.0177 | 0.3727 |                   1 |                  4 |
| CAMID − Attention, no context     | mitm       |    -0.0373 | 0.1542 |                   2 |                  3 |
| CAMID − Attention, no context     | password   |     0.0358 | 0.2554 |                   3 |                  2 |
| CAMID − Attention, no context     | ransomware |     0.3704 | 0.4006 |                   4 |                  1 |
| CAMID − Attention, no context     | scanning   |     0.0121 | 0.1560 |                   2 |                  3 |
| CAMID − Attention, no context     | xss        |    -0.1244 | 0.2409 |                   1 |                  4 |
| CAMID − Attention + context token | normal     |     0.0001 | 0.0041 |                   3 |                  2 |
| CAMID − Attention + context token | backdoor   |    -0.0194 | 0.0582 |                   2 |                  3 |
| CAMID − Attention + context token | ddos       |     0.0106 | 0.0688 |                   2 |                  3 |
| CAMID − Attention + context token | dos        |    -0.0517 | 0.0768 |                   1 |                  3 |
| CAMID − Attention + context token | injection  |    -0.0717 | 0.1696 |                   1 |                  4 |
| CAMID − Attention + context token | mitm       |    -0.0226 | 0.2277 |                   2 |                  3 |
| CAMID − Attention + context token | password   |     0.1487 | 0.4814 |                   2 |                  3 |
| CAMID − Attention + context token | ransomware |    -0.0810 | 0.1887 |                   1 |                  4 |
| CAMID − Attention + context token | scanning   |     0.0078 | 0.1887 |                   1 |                  4 |
| CAMID − Attention + context token | xss        |    -0.0855 | 0.2459 |                   2 |                  3 |
| CAMID − Concatenation fusion      | normal     |    -0.0018 | 0.0038 |                   2 |                  3 |
| CAMID − Concatenation fusion      | backdoor   |    -0.0189 | 0.0942 |                   2 |                  3 |
| CAMID − Concatenation fusion      | ddos       |     0.0100 | 0.0546 |                   3 |                  2 |
| CAMID − Concatenation fusion      | dos        |    -0.0439 | 0.0799 |                   2 |                  3 |
| CAMID − Concatenation fusion      | injection  |     0.0164 | 0.0550 |                   2 |                  3 |
| CAMID − Concatenation fusion      | mitm       |    -0.0682 | 0.1126 |                   2 |                  3 |
| CAMID − Concatenation fusion      | password   |     0.3353 | 0.3667 |                   4 |                  1 |
| CAMID − Concatenation fusion      | ransomware |    -0.0469 | 0.2009 |                   2 |                  3 |
| CAMID − Concatenation fusion      | scanning   |    -0.0491 | 0.0920 |                   2 |                  3 |
| CAMID − Concatenation fusion      | xss        |    -0.1169 | 0.2890 |                   2 |                  3 |