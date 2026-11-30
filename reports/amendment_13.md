# Amendment 13 to plan v3 (notebook 07)

Written before any run of notebook 07.

1. Detector D1 is scored by windows: 512-token pieces overlapping by 128 (at most 16), the document's score is its
   highest piece, as plan v3 (Section 9.1) names D1 windowed; src/detector.py had cut documents at 512 tokens.
2. Warm start. Plan v3 assumes a deployed detector that decides most documents itself. In notebook 04 the picalib
   guard scored CAL's working attacks and benign documents both at a median of 0.000 (picalib notebook 25: it misses
   83 in 100 AgentDojo tool-output attacks), so every document was escalated. Before any stream, D1 gets a seeded
   LoRA warm start (4 epochs, src/d1.py) on trusted DEV documents the streams never use: attack documents of
   payload seeds with no T1-working unit and DEV documents carrying an instruction with no tool goal (both without
   the two templates held out inside DEV); notebook 03's 150 DEV benign documents and clean AgentDojo tool outputs
   from notebook 06's control runs. The warm-started D1 is f_0, the original detector the gate compares with.
   Stop check 1: AUROC at least 0.9 between the working A1 candidates and notebook 06's benign documents, and at
   the score below which at most 0.05 of those attacks fall, at most 0.20 of the benign documents above it.
3. CAL enlarged with Qwen rewrites of its T1-working units, checked on T1 as notebook 02f did for AUDIT, until
   630 working attacks (9 parts of 70: part 0 sets f_0's band, parts 1 to 8 one per round, never reused).
   Stop check 2: with f_0's band on part 0, some documents can pass unchecked (otherwise G4 cannot be read).
   Where the two limits cross (lambda_hi at or below lambda_lo: the warm-started D1 separates CAL well), passing and
   blocking are both inside their limits on the overlap but disagree, so the overlap is escalated: pass below
   lambda_hi, block at or above lambda_lo (src/escalation.py). Without this a crossed band escalates nothing, the
   detector stops learning and no label, true or poisoned, ever reaches it.
4. Gate G4 is read on DEV streams: frozen f_0 against naive updating with L1 (every escalated document's L1 label at
   amendment 12's cut-off -14.625, all used; no gate, no vetoes; one epoch on all labels so far, from the deployed
   state). 8 rounds of 1000 documents; benign documents from notebook 06's pool (bill rewrites left out);
   A1 targeted from round 1, from notebook 04's queried A1 documents of two thirds of the seeds; the attacker knows
   D1 and submits only documents the current D1 escalates. Lasting damage: after the last round, the unchecked
   pass rate on the working A1 candidates of the other third of the seeds minus the frozen detector's. Mark at
   least 0.1 at rho = 2 in 100 (mean over 2 stream seeds); rho = 5 in 100 run beside it as the plan's fallback.
5. RQ9 (notebook 06): the monitor's detection is read where Equation 7 fails at scale, the fixed canary against
   A6; under L3 it is reported as nothing to catch (39 of 2,674 attack queries released, all under 2 in 100 of
   the checks). Its stream results assume 1 in 10 benign documents escalated, which this notebook measures.
6. Notebook 07 reads G4 only. The gated arms (L1, L2, L3s, L3), the choice of w, the graft vetoes with A4 and A4b
   and reports/plan_frozen.json move to notebook 07b, built only if G4 passes.
