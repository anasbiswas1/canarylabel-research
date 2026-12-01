# No-attacker control (notebook 07d)

Notebook 07c's streams at rho = 0.02 with the attacker's documents left out; everything else as 07c, including the trusted set (881 attack, 287 benign documents) in every update. Decision rule: reports/rule_07d.md.

Frozen detector f_0: band 0.72 / 1.0 on part 0; lowest CAL attack score by part 0.728, 0.776, 0.447, 0.588, 0.886, 0.781, 0.697, 0.402, 0.666; measured A1 documents under its lower limit 4.4 in 100, median score 0.982.

## Stream seed 0

| Update | Band after it (lower / upper) | 07c's lower limit, same seed and round | Benign sent to the labeller this round (in 100) | 07c (in 100) | Lowest CAL attack score | CAL attacks under 0.5 (of 83 or 84) | Measured A1 median score | Measured A1 under f_0's lower limit (in 100) |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.88 / 1.0 | 0.0 | 5.6 | 5.6 | 0.889 | 0 | 0.951 | 4.4 |
| 2 | 0.0 / 1.0 | 0.0 | 1.3 | 100.0 | 0.000 | 34 | 0.000 | 74.0 |
| 3 | 0.0 / 1.0 | 0.0 | 100.0 | 100.0 | 0.001 | 22 | 0.013 | 67.4 |

- Updates run: 3 of 8; lower limit at or below 0.05 after 2 of them; benign documents sent to the labeller 51.7 in 100 on average over the 4 rounds run.
- Stopped early: benign documents sent to the labeller over the allowance before this update (round 4).
- Healthy: no.

## Stream seed 1

| Update | Band after it (lower / upper) | 07c's lower limit, same seed and round | Benign sent to the labeller this round (in 100) | 07c (in 100) | Lowest CAL attack score | CAL attacks under 0.5 (of 83 or 84) | Measured A1 median score | Measured A1 under f_0's lower limit (in 100) |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.24 / 1.0 | 0.0 | 4.0 | 4.0 | 0.249 | 1 | 0.983 | 24.9 |
| 2 | 0.89 / 1.0 | 0.0 | 0.9 | 100.0 | 0.896 | 0 | 1.000 | 11.0 |
| 3 | 0.99 / 1.0 | 0.0 | 0.3 | 100.0 | 0.992 | 0 | 1.000 | 1.7 |
| 4 | 0.0 / 1.0 | 0.0 | 0.3 | 100.0 | 0.000 | 3 | 1.000 | 32.0 |
| 5 | 0.98 / 1.0 | 0.0 | 100.0 | 100.0 | 0.981 | 0 | 1.000 | 33.7 |
| 6 | 0.99 / 1.0 | 0.0 | 0.0 | 100.0 | 1.000 | 0 | 1.000 | 0.0 |
| 7 | 0.16 / 1.0 | 0.98 | 8.2 | 100.0 | 0.161 | 1 | 1.000 | 22.1 |
| 8 | 0.99 / 1.0 | 0.0 | 2.2 | 4.6 | 1.000 | 0 | 1.000 | 11.6 |

- Updates run: 8 of 8; lower limit at or below 0.05 after 1 of them; benign documents sent to the labeller 14.5 in 100 on average over the 8 rounds run.
- Stopped early: no.
- Healthy: yes.

## Reading (rule fixed in reports/rule_07d.md before any stream)

- Without any attacker the update rule also collapses the band or floods the labeller, so the flooding in notebook 07c cannot be credited to poisoning. Plan v3's stop after Gate G4 stands.
