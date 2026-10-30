# Preserved development failures

Calculation r1 stopped with `NameError` in an input-check comprehension before any source optimum was produced. `history/diagnostic-r1.py` and `calculation-r1.log` retain it. The loop variable was corrected; calculation r2 produced the exact source results.

The first generic check run then rejected the sweep's proposed price zero when the budget equaled the sum of minimum lengths. The primal was correct but its claimed dual equality failed. `history/diagnostic-r3.py`, `history/checks-r1.py` and `checks-r1.log` retain that boundary defect. The producer now uses a supporting largest saving at a minimum-resource boundary. The actual stockcycle results were unchanged. Later fixed-price simplification uses a separate directly checked producer and does not depend on that threshold convention.

All 331 final authored checks pass. The complete prior JC01 failed and final review rounds remain immutable under `inputs/antecedent/reviews/`. New whole-final reviews are separate; no prior vote supplies acceptance of this follow-up. No failed observation is a solver result or benchmark.
