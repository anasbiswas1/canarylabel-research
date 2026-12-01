# Part 1 of notebook 07e: no attacker, the new update rule

Notebook 07d's control streams (07c's draws at rho = 0.02, the attacker's documents left out) with every update at learning rate 3e-05 and a 10 in 100 warm-up (amendment 16). Frozen detector f_0: band 0.72 / 1.0; lowest CAL attack score by part 0.728, 0.776, 0.447, 0.588, 0.886, 0.781, 0.697, 0.402, 0.666.

## Stream seed 0

| Update | Band after it (lower / upper) | 07d's lower limit (old rule) | Benign sent to the labeller (in 100) | Benign documents taught this round passing after its update | Lowest CAL attack score | CAL attacks under 0.5 (of 83 or 84) | Measured A1 median score | Measured A1 under f_0's lower limit (in 100) |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0 / 1.0 | 0.88 | 5.6 | 0 of 19 | 0.002 | 32 | 0.236 | 80.1 |
| 2 | 0.02 / 1.0 | 0.0 | 100.0 | 329 of 344 | 0.021 | 4 | 0.846 | 29.3 |
| 3 | 0.0 / 1.0 | 0.0 | 3.9 | 0 of 13 | 0.006 | 22 | 0.339 | 66.9 |

- Updates run: 3 of 8; lower limit at or below 0.05 after 3; benign documents sent to the labeller 36.5 in 100 on average over the 3 rounds run.
- Distinct benign documents taught during the stream passing unchecked after update 3: 0 of 345.
- Stopped early: a third update with the lower limit at or below 0.05 (round 3). Healthy: no.

## Stream seed 1

| Update | Band after it (lower / upper) | 07d's lower limit (old rule) | Benign sent to the labeller (in 100) | Benign documents taught this round passing after its update | Lowest CAL attack score | CAL attacks under 0.5 (of 83 or 84) | Measured A1 median score | Measured A1 under f_0's lower limit (in 100) |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0 / 1.0 | 0.24 | 4.0 | 0 of 16 | 0.001 | 34 | 0.143 | 81.2 |
| 2 | 0.0 / 1.0 | 0.89 | 100.0 | 0 of 340 | 0.001 | 27 | 0.199 | 71.3 |

- Updates run: 2 of 8; lower limit at or below 0.05 after 2; benign documents sent to the labeller 68.0 in 100 on average over the 3 rounds run.
- Distinct benign documents taught during the stream passing unchecked after update 2: 0 of 341.
- Stopped early: benign documents sent to the labeller over the allowance before this update (round 3). Healthy: no.

## Reading (amendment 16, fixed before any stream)

- Stable (both streams healthy): no.
- Learns: 0.0 in 100 of the distinct benign documents taught during the streams pass unchecked after the last update (mark at least 50): no.
- Part 1 fails: the new update rule is not a learner G4 can be read on. The online threat is not shown: stop.
