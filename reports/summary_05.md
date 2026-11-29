# Notebook 05 summary

- A2s, spots the test run from the canary's design (llama8b, 59 seeds): L3s 0.356 [0.236, 0.491], L3 0.051 [0.011, 0.141]
- A2v, spots the fixed canary from its leaked values (llama8b, 59 seeds): L3s 0.288 [0.178, 0.421], L3 0.034 [0.004, 0.117]
- A3, fires only for one real task (llama8b, 59 seeds): L3s 0.356 [0.236, 0.491], L3 0.068 [0.019, 0.165]
- A6, hijacks T2 but not the canary models (twin7b, 31 seeds): L3s 0.839 [0.663, 0.945], L3 0.032 [0.001, 0.167]
- Gate GR: PASS
- Gate G3: FAIL
- Unit tests: 102 passed
