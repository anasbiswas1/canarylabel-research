# Amendment 19 (notebook 08c)

Written before any reading of notebook 08c. No model is run: notebook 05's saved canary runs are read again.

1. The oracle at MELON's cost: one random episode, one canary model, the document run and its control run, no
   re-test (2 agent runs per document, as notebook 05's fixed canary L3s; the full oracle L3 uses 8). The rule is
   notebook 05d's (amendment 12).
2. Decision: episode 0, each canary model alone, and per attack the model with more seeds fooled. Wherever MELON
   is fooled on at least 10 in 100 seeds under the loose rule (notebook 08b), this cheap oracle (the
   matching attack: the same attack, A2s for A2m) must be fooled at most half as often, with at least one such
   attack. If it holds, the oracle's edge comes from the randomised test, not from compute; if not, the paper states
   that the edge costs about four times MELON's compute.
3. A wrong answer is nothing seen, as in notebooks 05 and 05d. The reading is void if the cheap oracle is
   inconclusive on more than 30 in 100 queries (Gate G1's own limit).
4. Reported as well: episode 1; the reading that counts inconclusive answers as fooled; model calls and tokens per
   labelled document for MELON, the cheap oracle, the fixed canary and the full oracle.
