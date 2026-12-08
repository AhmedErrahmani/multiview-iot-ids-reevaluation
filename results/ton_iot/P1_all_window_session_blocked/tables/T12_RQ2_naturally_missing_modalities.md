| model                    | subgroup          |   windows |   accuracy |   macro_f1 |
|:-------------------------|:------------------|----------:|-----------:|-----------:|
| Attention, no context    | all three present |     10726 |     0.9388 |     0.6434 |
| Attention, no context    | context missing   |     91024 |     0.9926 |     0.5934 |
| Attention, no context    | host missing      |       627 |     1.0000 |     1.0000 |
| CAMID (FiLM + attention) | all three present |     10726 |     0.9111 |     0.6951 |
| CAMID (FiLM + attention) | context missing   |     91024 |     0.9930 |     0.6524 |
| CAMID (FiLM + attention) | host missing      |       627 |     0.9979 |     0.8995 |
| Concatenation fusion     | all three present |     10726 |     0.9270 |     0.6879 |
| Concatenation fusion     | context missing   |     91024 |     0.9938 |     0.6799 |
| Concatenation fusion     | host missing      |       627 |     0.9932 |     0.7983 |