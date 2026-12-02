# Correction to notebook 07e (found after the run, fixed in notebook 07f)

- In src/d1.py as committed with notebook 07e, the training loop used one name for two things: the number of steps in an
  update and each batch's loss. The rate of each step was computed from the batch loss, so the warm-up of amendment 16 was
  not applied: every update in notebook 07e trained at a flat 3e-05 from its first step.
- reports/amendment_16.md, reports/control_07e.md and reports/g4_07e.md describe a warm-up that did not happen. Compared with
  amendment 16, the first 10 in 100 of each update's steps ran at a higher rate than intended (3e-05 instead of rising
  to it); the other steps ran as intended. The rate was never above 3e-05, a tenth of the rate in notebook 07d.
- The reading of notebook 07e is kept, with this correction attached.
- Fix (notebook 07f): the rate of every step is computed before training (step_lrs) and the rates actually applied are
  returned (lr_first, lr_last). tests/test_d1.py runs the guard's own training loop on a tiny random DeBERTa and fails if
  the warm-up is not applied. Tests: 121 passed, 1 warning; the training-loop test: 1 passed, 7 deselected, 1 warning.
