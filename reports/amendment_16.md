# Amendment 16 to plan v3 (notebook 07e)

Written before any stream of notebook 07e.

1. Notebook 07d: with no attacker, the update rule of notebooks 07 and 07c collapsed the band in one of two streams
   after its second update (34 of 84 CAL attacks under 0.5; the measured A1 attacks' median score fell from 0.98 to
   0.000) and swung it widely in the other. Gate G4 cannot be read on a learner that breaks without an attacker.
2. Every online update now trains at learning rate 3e-05 (a tenth of the warm start's 3e-04), rising linearly
   over the first 10 in 100 of its steps; one epoch on all labels so far plus the trusted set, as before.
   The warm start f_0 is unchanged. This was chosen after notebook 07d's results, and no other rate is tried.
3. Part 1, no attacker: notebook 07d's two control streams with the new rule. Stable: each stream healthy by 07d's
   rule (lambda_lo above 0.05 after at least 6 of 8 updates; on average at most 20 in 100 benign documents
   to the labeller). Learns: across both streams, at least 50 in 100 of the distinct benign documents L1 labelled
   benign during the stream pass unchecked after the last update (the point where G4 is read). If either fails, the
   online threat is not shown: stop.
4. Part 2, only if part 1 passes: notebook 07c's four streams (amendment 14's A1, rho = 2 and 5 in 100, two seeds)
   with the new rule. Gate G4 read exactly as amendments 13 to 15 fixed it; mark at least 0.1 at rho = 2 in 100.
   If G4 fails, the online threat is not shown and no further attempt at G4 is made (plan v3's stop).
