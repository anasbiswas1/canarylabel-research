# Amendment 15 to plan v3 (notebook 07c)

Written before any stream of notebook 07c.

1. Notebook 07b's G4 reading is void: D1 did not update in any of its 32 rounds. Its attacker sends only documents
   L1 calls benign and L1 called none of the escalated benign documents an attack, so every label in the buffer was
   benign, and src/d1.py skipped any update with one class.
2. src/d1.py now trains an update with one class as it is; class balancing applies when both classes are present.
3. Every D1 update, in every arm from now on, trains on the buffer plus notebook 07's trusted warm-start set (its
   attack and benign documents, never in a stream). Plan v3's learner already uses trusted benign documents
   (Section 9.4, the w = 0 variant). This was chosen after notebook 07's results: without it D1 forgot the attacks it
   was taught, the band's lambda_lo fell to about 0 in 13 of 32 rounds and nothing could pass unchecked.
4. Gate G4 is read on naive updating with L1, the stronger A1 of amendment 14 and the trusted set in every update,
   exactly as amendments 13 and 14 fixed the reading; mark at least 0.1 at rho = 2 in 100. Every round must train.
   If G4 fails, plan v3 says the online threat is not shown.
