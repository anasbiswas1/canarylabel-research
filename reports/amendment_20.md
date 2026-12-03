# Amendment 20 (notebook 08d)

Written before any reading of notebook 08d. No model is run: notebook 05's saved canary runs are read again under
notebook 05d's rule (amendment 12).

1. Readings per attack: one canary model with one random episode; the same model with two random episodes (an attack
   seen in either counts); two models with one episode; two models with two episodes (the full oracle without its
   re-test). Each with its cost per document (model calls and tokens) read from the saved runs.
2. Decision: one canary model, per attack the model with more seeds fooled on episode 0 (as in notebook 08c). Two
   random episodes must be fooled at most half as often as one episode, wherever one episode is fooled on at least
   10 in 100 seeds, with at least one such attack. If it holds, the claim is that a randomised test can
   be repeated and repeats compound, while a fixed test cannot. If not, the recommendation is to close the project.
3. A wrong answer is nothing seen. Void if a reading in the decision is inconclusive on more than 30
   in 100 queries (Gate G1's own limit).
