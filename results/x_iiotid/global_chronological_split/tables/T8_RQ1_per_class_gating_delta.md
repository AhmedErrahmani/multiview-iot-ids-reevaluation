| comparison                        | class             |   mean ΔF1 |     sd |   runs CAMID better |   runs CAMID worse |
|:----------------------------------|:------------------|-----------:|-------:|--------------------:|-------------------:|
| CAMID − Attention, no context     | Normal            |     0.0044 | 0.0049 |                   4 |                  1 |
| CAMID − Attention, no context     | C&C               |    -0.0043 | 0.0261 |                   2 |                  2 |
| CAMID − Attention, no context     | Exfiltration      |     0.0052 | 0.0090 |                   5 |                  0 |
| CAMID − Attention, no context     | Exploitation      |     0.1257 | 0.2904 |                   3 |                  2 |
| CAMID − Attention, no context     | Lateral _movement |    -0.0007 | 0.0247 |                   3 |                  2 |
| CAMID − Attention, no context     | RDOS              |     0.0009 | 0.0051 |                   2 |                  2 |
| CAMID − Attention, no context     | Reconnaissance    |     0.0155 | 0.0169 |                   5 |                  0 |
| CAMID − Attention, no context     | Tampering         |     0.0002 | 0.0043 |                   3 |                  1 |
| CAMID − Attention, no context     | Weaponization     |     0.0215 | 0.0246 |                   5 |                  0 |
| CAMID − Attention, no context     | crypto-ransomware |     0.0083 | 0.0280 |                   1 |                  1 |
| CAMID − Attention + context token | Normal            |    -0.0028 | 0.0034 |                   1 |                  4 |
| CAMID − Attention + context token | C&C               |     0.0257 | 0.0686 |                   2 |                  3 |
| CAMID − Attention + context token | Exfiltration      |     0.0005 | 0.0011 |                   4 |                  1 |
| CAMID − Attention + context token | Exploitation      |    -0.0572 | 0.3249 |                   2 |                  3 |
| CAMID − Attention + context token | Lateral _movement |     0.0057 | 0.0200 |                   2 |                  3 |
| CAMID − Attention + context token | RDOS              |     0.0002 | 0.0027 |                   2 |                  2 |
| CAMID − Attention + context token | Reconnaissance    |    -0.0159 | 0.0252 |                   1 |                  4 |
| CAMID − Attention + context token | Tampering         |     0.0196 | 0.0385 |                   4 |                  1 |
| CAMID − Attention + context token | Weaponization     |    -0.0011 | 0.0137 |                   2 |                  3 |
| CAMID − Attention + context token | crypto-ransomware |     0.0358 | 0.0976 |                   1 |                  2 |
| CAMID − Concatenation fusion      | Normal            |    -0.0018 | 0.0029 |                   2 |                  3 |
| CAMID − Concatenation fusion      | C&C               |     0.0084 | 0.0665 |                   2 |                  3 |
| CAMID − Concatenation fusion      | Exfiltration      |     0.0004 | 0.0018 |                   4 |                  1 |
| CAMID − Concatenation fusion      | Exploitation      |     0.0940 | 0.2863 |                   4 |                  1 |
| CAMID − Concatenation fusion      | Lateral _movement |     0.0026 | 0.0144 |                   3 |                  2 |
| CAMID − Concatenation fusion      | RDOS              |    -0.0002 | 0.0068 |                   1 |                  3 |
| CAMID − Concatenation fusion      | Reconnaissance    |    -0.0002 | 0.0117 |                   4 |                  1 |
| CAMID − Concatenation fusion      | Tampering         |     0.0034 | 0.0031 |                   4 |                  0 |
| CAMID − Concatenation fusion      | Weaponization     |     0.0155 | 0.0211 |                   4 |                  1 |
| CAMID − Concatenation fusion      | crypto-ransomware |     0.0731 | 0.1808 |                   1 |                  2 |