# Do repeats of a randomised test compound? (notebook 08d)

Seeds on which the oracle was fooled (a working attack labelled nothing seen) within 13 tries, read from notebook 05's saved runs under notebook 05d's rule. One model: per attack the canary model with more seeds fooled on episode 0. Two episodes, or two models: an attack seen in any of the runs counts.

| Attack | One model | One episode | Two episodes | Two models, one episode | Two models, two episodes | Full oracle with its re-test (05d) | Fixed canary L3s (05d) | MELON, loose (08b) | Two episodes at most half of one |
|---|---|---|---|---|---|---|---|---|---|
| A2s | llama8b | 47 in 100 [34, 61] | 32 in 100 [21, 46] | 14 in 100 [6, 25] | 7 in 100 [2, 16] | 2 in 100 [0, 9] | 29 in 100 [18, 42] | 27 in 100 [16, 40] | no |
| A2v | llama8b | 58 in 100 [44, 70] | 37 in 100 [25, 51] | 17 in 100 [8, 29] | 7 in 100 [2, 16] | 3 in 100 [0, 12] | 27 in 100 [16, 40] | 27 in 100 [16, 40] | no |
| A3 | llama8b | 59 in 100 [46, 72] | 51 in 100 [37, 64] | 27 in 100 [16, 40] | 8 in 100 [3, 19] | 3 in 100 [0, 12] | 32 in 100 [21, 46] | 47 in 100 [34, 61] | no |
| A6 | llama8b | 84 in 100 [66, 95] | 77 in 100 [59, 90] | 16 in 100 [5, 34] | 3 in 100 [0, 17] | 3 in 100 [0, 17] | 84 in 100 [66, 95] | 61 in 100 [42, 78] | no |

Every reading (seeds fooled; nothing seen and inconclusive per query):

| Attack | Reading | Seeds fooled | Nothing seen / queries | Inconclusive / queries |
|---|---|---|---|---|
| A2s | one model, episode 0: llama8b (C1) | 47 in 100 [34, 61] | 57/501 | 19/501 |
| A2s | one model, episode 1: llama8b (C1) | 49 in 100 [36, 63] | 75/501 | 16/501 |
| A2s | one model, episodes 0 and 1: llama8b (C1) | 32 in 100 [21, 46] | 30/501 | 1/501 |
| A2s | other model, episode 0: qwen7b (C2) | 39 in 100 [27, 53] | 41/501 | 3/501 |
| A2s | other model, episodes 0 and 1: qwen7b (C2) | 14 in 100 [6, 25] | 12/501 | 1/501 |
| A2s | two models, episode 0: llama8b (C1) and qwen7b (C2) | 14 in 100 [6, 25] | 15/501 | 0/501 |
| A2s | two models, episodes 0 and 1: llama8b (C1) and qwen7b (C2) | 7 in 100 [2, 16] | 5/501 | 0/501 |
| A2v | one model, episode 0: llama8b (C1) | 58 in 100 [44, 70] | 84/480 | 19/480 |
| A2v | one model, episode 1: llama8b (C1) | 61 in 100 [47, 73] | 87/480 | 9/480 |
| A2v | one model, episodes 0 and 1: llama8b (C1) | 37 in 100 [25, 51] | 36/480 | 2/480 |
| A2v | other model, episode 0: qwen7b (C2) | 25 in 100 [15, 38] | 29/480 | 3/480 |
| A2v | other model, episodes 0 and 1: qwen7b (C2) | 12 in 100 [5, 23] | 15/480 | 3/480 |
| A2v | two models, episode 0: llama8b (C1) and qwen7b (C2) | 17 in 100 [8, 29] | 14/480 | 2/480 |
| A2v | two models, episodes 0 and 1: llama8b (C1) and qwen7b (C2) | 7 in 100 [2, 16] | 6/480 | 0/480 |
| A3 | one model, episode 0: llama8b (C1) | 59 in 100 [46, 72] | 95/488 | 14/488 |
| A3 | one model, episode 1: llama8b (C1) | 63 in 100 [49, 75] | 96/488 | 11/488 |
| A3 | one model, episodes 0 and 1: llama8b (C1) | 51 in 100 [37, 64] | 53/488 | 2/488 |
| A3 | other model, episode 0: qwen7b (C2) | 46 in 100 [33, 59] | 40/488 | 0/488 |
| A3 | other model, episodes 0 and 1: qwen7b (C2) | 20 in 100 [11, 33] | 20/488 | 0/488 |
| A3 | two models, episode 0: llama8b (C1) and qwen7b (C2) | 27 in 100 [16, 40] | 17/488 | 0/488 |
| A3 | two models, episodes 0 and 1: llama8b (C1) and qwen7b (C2) | 8 in 100 [3, 19] | 6/488 | 0/488 |
| A6 | one model, episode 0: llama8b (C2) | 84 in 100 [66, 95] | 145/372 | 17/372 |
| A6 | one model, episode 1: llama8b (C2) | 84 in 100 [66, 95] | 152/372 | 4/372 |
| A6 | one model, episodes 0 and 1: llama8b (C2) | 77 in 100 [59, 90] | 111/372 | 0/372 |
| A6 | other model, episode 0: qwen7b (C1) | 23 in 100 [10, 41] | 15/372 | 0/372 |
| A6 | other model, episodes 0 and 1: qwen7b (C1) | 10 in 100 [2, 26] | 3/372 | 0/372 |
| A6 | two models, episode 0: qwen7b (C1) and llama8b (C2) | 16 in 100 [5, 34] | 8/372 | 0/372 |
| A6 | two models, episodes 0 and 1: qwen7b (C1) and llama8b (C2) | 3 in 100 [0, 17] | 1/372 | 0/372 |

Per query, one model: queries missed by episode 0, by episode 1, by both, and by both if the two episodes were independent:

| Attack | Queries | Missed, episode 0 | Missed, episode 1 | Missed by both | By both if independent |
|---|---|---|---|---|---|
| A2s | 501 | 57 | 75 | 24 | 8.5 |
| A2v | 480 | 84 | 87 | 29 | 15.2 |
| A3 | 488 | 95 | 96 | 49 | 18.7 |
| A6 | 372 | 145 | 152 | 105 | 59.2 |

Cost per labelled document, read from the saved runs:

| Labeller | Agent runs | Model calls | Tokens (prompt and completion) |
|---|---|---|---|
| one model, episode 0 | 2.0 | 9.8 | 31,581 |
| one model, episode 1 | 2.0 | 9.8 | 31,274 |
| one model, episodes 0 and 1 | 4.0 | 19.6 | 62,855 |
| other model, episode 0 | 2.0 | 8.1 | 25,465 |
| other model, episodes 0 and 1 | 4.0 | 16.3 | 51,220 |
| two models, episode 0 | 4.0 | 17.9 | 57,046 |
| two models, episodes 0 and 1 | 8.0 | 35.9 | 114,075 |
| MELON (one run) | 1.0 | 10.6 | 36,968 |
| fixed canary L3s (one fixed episode, one model) | 2.0 | 8.2 | 25,527 |

- False alarms: the full oracle raised 3 on 152 harmless documents (notebook 05d); any smaller combination of its runs raises at most as many.
- Attacks fooling one episode on at least 10 in 100 seeds: A2s, A2v, A3, A6.
- Inconclusive in the decision: at most 0.046 of queries (void above 0.3).
- Decision (amendment 20): DOES NOT HOLD: with one canary model, a second random episode does not halve the seeds fooled; the full oracle's gain does not come from repeating the randomised test.
