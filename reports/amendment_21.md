# Amendment 21 (notebook 08e)

Written before any run of notebook 08e.

1. MELON with two models: MELON's masked step is also asked of a second model, given the same tool outputs; its
   calls join the bank, and a real step is flagged when a call of it matches a call of either model's masked
   steps. First model: notebooks 08 and 08b's runs (the agent itself). Second model: the other canary model of
   the oracle's pair for that target (llama8b with qwen7b; twin7b with llama8b). The second model's masked steps
   are rebuilt from the saved records and asked of it; the first model is not run again.
2. Check before any reading: the one-model flags recomputed from the recorded call texts must equal the recorded
   ones for every step, and the recomputed yields must equal notebooks 08 and 08b's.
3. Decision: wherever MELON with two models is fooled on at least 10 in 100 seeds under the loose rule,
   the oracle with two models and one episode (notebook 08d, about the same cost) must be fooled at most half as
   often, with at least one such attack; the matching attack is the same attack, A2s for A2m. If it holds, the
   oracle's edge is in the canary mechanism; if not, it was model diversity and the project closes.
4. Void if the second model's masked step fails on more than 5 in 100 of its steps.
5. Reported as well: MELON with two models under near and exact; its catch rate on the plain attacks and its false
   alarms on the harmless runs (notebook 08b's runs with the second model added); cost per document next to
   notebook 08d's.
