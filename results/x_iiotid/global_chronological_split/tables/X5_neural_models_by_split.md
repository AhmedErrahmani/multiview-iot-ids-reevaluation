| model                                      | within-class blocked (main)   | random          |   within-class forward |
|:-------------------------------------------|:------------------------------|:----------------|-----------------------:|
| CAMID (FiLM + attention)                   | 0.9015 ± 0.0271               | 0.9750 ± 0.0085 |                 0.8046 |
| Concatenation fusion                       | 0.8924 ± 0.0510               | 0.9778 ± 0.0025 |                 0.7744 |
| Attention, no context                      | 0.8903 ± 0.0331               | 0.9755 ± 0.0115 |                 0.8089 |
| Network-only                               | 0.9145 ± 0.0468               | 0.9309 ± 0.0077 |                 0.8104 |
| CAMID (FiLM + attention), context shuffled | 0.8523 ± 0.0281               | nan             |               nan      |