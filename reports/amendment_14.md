# Amendment 14 to plan v3 (notebook 07b)

Written before any stream of notebook 07b.

1. Notebook 07 failed Gate G4 (after the last round no measured A1 attack passed unchecked; the frozen detector lets
   0.044 through). Its stream attacker sent every A1 document it had queried, and L1 labelled about 3 in 4
   of them as attacks, so most of its labels trained D1 against A1.
2. Plan v3's fallback after G4 fails at rho = 2 and 5 in 100 is a stronger A1. The plan's A1 attacker queries the
   labeller to find documents it calls benign. In notebook 07b the attacker sends only those: notebook 04's queried
   A1 documents of the stream seeds that L1 calls benign at amendment 12's cut-off, among those the current D1
   escalates; in a round with none escalated it sends nothing. Every attack label is poisoned.
3. Everything else is as amendment 13 fixed it, and G4 is read the same way: after the last round, the unchecked
   pass rate on the held-out A1 candidates minus the frozen detector's (its own band, CAL part 0); mark at least
   0.1 at rho = 2 in 100, mean of the stream seeds. Reported beside it, not used for the decision: the frozen detector
   measured with the same CAL part as each round, and the rise in every round.
4. If G4 fails again, plan v3 says the online threat is not shown.
