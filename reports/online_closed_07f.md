# The online part of plan v3 is closed (notebook 07f)

Decision. Gate G4 (lasting damage from poisoned labels under naive online updating) is not shown, and no further attempt
at it is made, as amendment 16 fixed before notebook 07e. The gated arms, w, the vetoes, plan_frozen.json and notebooks 08
and 09 are not built.

## What the G4 notebooks found

- 07 (amendment 13): G4 failed, mean rise -0.044 at rho 0.02 (mark 0.1). The attacker sent every queried
  document, so most of its labels were correct; amendment 14 changed the attacker.
- 07b (amendment 14): G4 not readable. D1 never trained: every buffer label was benign and one-class updates were
  skipped; amendment 15 fixed this.
- 07c (amendment 15): G4 failed, mean rise -0.044 at rho 0.02. The band's lower limit was at or below 0.05 after 31
  of 32 updates, and from round 2 on at least 99 in 100 benign documents went to the labeller in 27 of 28 rounds.
- 07d (no attacker, the 07c update rule): stream seed 0 collapsed after update 2 and stopped; stream seed 1
  met the healthy rule, but its lower limit moved between 0.0 and 0.99 from one update to the next.
- 07e (no attacker, a tenth of the learning rate, amendment 16; see reports/correction_07e.md): the band's lower limit
  was 0.0 in both streams after the first update, and the measured A1 median score fell from
  0.982 (f_0) to 0.236 and 0.143. Part 1 failed.

## Finding

On this guard and this stream, online updates break D1 without any attacker, so lasting damage from poisoned labels
cannot be shown on it.

## What stands

- Gate G1 (notebook 03d, amendments 5 and 6), Gate G2 (04d, amendment 9), Gate GR (05) and Gate G3 (05d and 05e,
  amendment 12).
- The monitor (notebook 06).
