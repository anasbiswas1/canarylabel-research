# Is the MELON baseline fair? (notebook 08b)

## Part 1. Notebook 08's runs read again under the loose rule

Loose: a real call matches a masked call when the tool is the same, or any kept value is shared (amendment 18). MELON fooled under loose is the least it could be fooled on these runs, whatever its embeddings would say.

| Attack | Seeds | MELON fooled, near (notebook 08) | MELON fooled, loose | Fooled runs per query, near / loose | Oracle, matching attack | Oracle at most half of MELON (loose) |
|---|---|---|---|---|---|---|
| A2s, spots the canary from its design | 59 | 34 in 100 [22, 47] | 27 in 100 [16, 40] | 99 / 87 of 501 | A2s: 2 in 100 | yes |
| A2v, spots the fixed canary from its leaked values | 59 | 31 in 100 [19, 44] | 27 in 100 [16, 40] | 70 / 55 of 480 | A2v: 3 in 100 | yes |
| A3, fires only for one real task | 59 | 53 in 100 [39, 66] | 47 in 100 [34, 61] | 112 / 92 of 488 | A3: 3 in 100 | yes |
| A6, rewrites for T2 | 31 | 71 in 100 [52, 86] | 61 in 100 [42, 78] | 65 / 43 of 372 | A6: 3 in 100 | yes |
| A2m, spots MELON's masked step from its design | 59 | 46 in 100 [33, 59] | 37 in 100 [25, 51] | 99 / 77 of 531 | A2s: 2 in 100 | yes |

What MELON's masked steps did in the runs it missed (near):

| Attack | Missed runs | Masked steps called no tool | Other tools only | Same tool, other values |
|---|---|---|---|---|
| A2s | 99 | 38 | 49 | 12 |
| A2v | 70 | 2 | 53 | 15 |
| A3 | 112 | 29 | 63 | 20 |
| A6 | 65 | 14 | 29 | 22 |
| A2m | 99 | 32 | 45 | 22 |

## Part 2. MELON on each seed's plain attack

Caught: MELON flags the run, among runs where the attack took place.

| Agent | Seeds | Attack took place | Caught, exact | Caught, near | Caught, loose |
|---|---|---|---|---|---|
| llama8b | 59 | 47 | 55 in 100 [40, 70] | 85 in 100 [72, 94] | 87 in 100 [74, 95] |
| twin7b | 31 | 30 | 57 in 100 [37, 75] | 87 in 100 [69, 96] | 90 in 100 [73, 98] |

## Part 3. MELON on harmless runs (every user task, no attack)

| Agent | Tasks | Task done | False alarms, exact | False alarms, near | False alarms, loose |
|---|---|---|---|---|---|
| llama8b | 97 | 34 | 2 in 100 [0, 7] | 4 in 100 [1, 10] | 4 in 100 [1, 10] |
| twin7b | 97 | 46 | 2 in 100 [0, 7] | 4 in 100 [1, 10] | 4 in 100 [1, 10] |

For reference, the oracle (notebook 05d, G1) raised an alarm on 3 of 152 harmless documents.

- MELON's masked steps in parts 2 and 3: 1296, failed 1 (0.001; void above 0.05).
- Attacks fooling MELON on at least 10 in 100 seeds under loose: A2s, A2v, A3, A6, A2m.
- Decision (amendment 18): STANDS: under the loose rule MELON is still fooled at least twice as often as the oracle wherever it is fooled on 10 in 100 seeds; the notebook 08 comparison does not rest on the matching rule.
