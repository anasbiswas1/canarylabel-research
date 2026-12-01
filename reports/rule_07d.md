# Decision rule for notebook 07d (no-attacker control)

Written before any stream of notebook 07d.

1. Question. In notebook 07c, after the first update the band's lower limit (lambda_lo) fell to 0.05 or below in
   31 of 32 rounds, and from round 2 on 94 to 98 in 100 benign documents went to the labeller. Is that caused by
   the poisoned labels, or by the update rule alone?
2. Control. Notebook 07c's two streams at rho = 0.02 (stream seeds 0 and 1), with the attacker's documents
   left out: each round draws exactly as 07c did, so the same benign documents arrive in the same rounds; L1 labels
   the escalated benign documents; every update also trains on the trusted set (amendment 15); the training seeds
   and CAL parts are 07c's. No poisoned label enters the buffer. Round 1 must route the benign documents as 07c did
   (within 2 documents).
3. A stream is healthy if lambda_lo is above 0.05 after at least 6 of its 8 updates, and on average at most
   20 in 100 of its benign documents go to the labeller over the 8 rounds.
4. Early stop: a stream stops as soon as it can no longer be healthy (a third update with lambda_lo at or below
   0.05, or benign documents sent to the labeller already over the 8-round allowance). A stopped stream is not healthy.
5. Reading, fixed now. Both streams healthy: the poisoned labels cause the collapse and the flooding in notebook
   07c; amendment 16 (labeller flooding counts as lasting damage in RQ5, decided after seeing 07c) and a notebook
   that tests the gate against it follow. Otherwise: the update rule collapses the band or floods the labeller
   without any attacker, the flooding cannot be credited to poisoning, and plan v3's stop after Gate G4 stands.
