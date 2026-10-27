# Independent mathematical and implementation review

Reviewed commit: `79313220d892c26cfb467429cd772c05d915a4e5` in the discopt branch `feat/integer-energy`.

Reviewer: `/root/integer_energy/math_review`, independent of the implementation author. This reviewer was not selected as the protocol's specifically required `gpt-6.1-sol` reviewer; that requirement needs its own review receipt.

Verdict: approved for protocol benchmarking. No remaining correctness finding in the reviewed scope. This is a mathematical and code review, not evidence of solver speed.

## Coverage

Reviewed the entire new `python/discopt/_relax/integer_energy.py`, the integration in `solve_model`, the appended `SolverTuning.integer_energy` field, and `python/tests/test_integer_energy.py`. The final route-guard and option-order changes were checked against previously reviewed commit `eb946f41eea776d7b6e2a80313fe2ee67c8b506e`.

The graph-square identity is valid for single monomial cross coefficients. For

`q = c + sum a_i*x_i^2 + sum b_i*x_i + sum_{i<j} d_ij*x_i*x_j`,

subtracting `abs(d_ij)/2 * (x_i + sign(d_ij)*x_j)^2` leaves diagonal coefficients `r_i = a_i - sum_j abs(d_ij)/2`. When all `r_i >= 0`, dropping the squares and exactly minimizing each residual over the original integer bounds gives a valid lower bound. Positive lower bounds contradict upper rows; the lower-row orientation is negated; either orientation may contradict an equality. The implementation requires a margin strictly above the exact binary64 value of `1e-6`. It does not produce an objective, incumbent, or objective bound from an infeasibility certificate.

Checked scalar source capture, exact binary64-to-rational coefficients, supported arithmetic, degree and bit/work limits, unsupported-domain refusal even under zero factors, exact floor/ceiling/clamping, one-sided and unbounded boxes, continuous-variable refusal, vector coordinate identity and negative indices, row senses, disabled-switch behavior, and result provenance. The final hook runs only for the default solver family with presolve enabled and without explicit competing solver/backend/callback selections. Appending the tuning field preserves existing positional constructors.

## Findings and resolution

1. Initial diagonal accumulation did not enforce the stated rational bit cap. Fixed in `24002b93`: each edge weight and diagonal update now passes `_checked`, as does the initial constant. Re-reviewed and covered by the later rational-denominator regression test.
2. Initial `SumOverExpression` capture duplicated its child tuple before checking the work allowance. Fixed in `24002b93`: the allowance is checked first. Re-reviewed.
3. Another review identified positional tuning compatibility. Final code appends the field and includes a regression test. Independently re-reviewed.
4. Final route guards conservatively preserve explicit selectors and callbacks. Independently re-reviewed; these guards do not alter the mathematical kernel.

## Independent checks

Direct original-DAG exact-rational checks established the following lower bounds without using the new implementation:

- `ball_mk3_10`: `7378697629483009 / 73786976294838206464`.
- `ball_mk3_20`: `3689348814739457 / 36893488147419103232`.
- `ball_mk3_30`: `3689348814740479 / 36893488147419103232`.
- `ball_mk4_05`, `ball_mk4_10`, `ball_mk4_15`: `1` each.

All three first bounds are approximately `1e-4`; all six exceed the implementation's margin guard. In 600 independently generated rational diagonally dominant cases with one to five integer variables and finite boxes, the graph-square lower bound never exceeded complete enumeration's minimum.

Final targeted command, run independently:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-integer-energy/python \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_integer_energy.py
```

Outcome: **33 passed**, one configuration warning (`timeout` plugin option unavailable), 1.81 seconds. The warning did not fail or skip a test. This local test time is not a solver performance claim.

## Limits

The proof concerns exact mathematical rows represented by the original expression graph. The fixed absolute margin does not promise equivalence to every nondefault numerical feasibility tolerance or to integer-bound snapping conventions. Dropping edge squares can be weak, and the parser deliberately refuses unsupported operators, large expressions, and excessive exact arithmetic. Off-check and server results require their own records.

`ball_mk4_15` has no reference primal value and has a finite reference dual value; that does not contradict exact infeasibility. A benchmark classification of `unverified` records the missing reference infeasibility proof and is not evidence against this row certificate.
