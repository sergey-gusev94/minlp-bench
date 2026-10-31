# Independent R204 extension tests

Role: independent external test author, not one of the protocol's two required whole-code/mathematics reviewers. No feature source, committed tests, shared report, publication state or server state was edited.

Final tested commit: `9d8446be52b80ca3ae117cb11492070b3542ec88`. The final production module had SHA-256 `b8c11b591d3c66fb9f242978f7d2492f531c143e954ffee654908c1f4012d019` before and after a complete fresh rerun of this script. The feature worktree was clean at the start and rebind. The source was selected from `/home/sgusev/worktrees/minlp-discopt-constrained-counts/python` using the isolated `test-venv` interpreter. A future byte change requires a suitable rerun or delta check.

The earlier successful uncommitted-module run used SHA-256 `6fb67ac455122daf86b90e04f76b272f42b58bee6e201497b8bbfb1190baeb10`. Its log `independent-oracles-final-source.log` and preceding report `independent-test-report-pre-ed0c1027.md` remain preserved. The final rerun has exactly the same 12 independent cases, four ordinary exported NL inputs, exact results and method activation. The extra model-semantic guard in the final commit did not change these admitted plain-model outcomes. This is a fresh final-commit test receipt, not reliance on the earlier run alone.

The final `ed0c1027` to `9d8446be` delta tightens feature ownership: a common item potential plus group-uniform unary fees alone does not qualify as a new constrained-count model. The complete external script was rerun again at `9d8446be`, with unchanged exact results for all 12 source cases and all four ordinary NL activations. A separate original model with arbitrary item potentials and group-uniform unary fees, no nontrivial quota, was independently checked to decline without model change; its receipt is `independent-scope-9d8446be.json`. The preceding committed-run log, JSON and `independent-test-report-ed0c1027.md` remain preserved. This tests the changed admission boundary as well as retaining the existing interval targets.

## Independent references

`independent_oracles.py` builds complete original binary assignments with Monge item costs, signed or positive strictly increasing Toeplitz profiles, and overlapping interval-count rows. Every row has independently retained original coefficients, including item-row potentials and positive or negative row scales. Tiny cases cover all combinations of item counts 4–7 and group counts 4/5, declaration reversals, both objective senses, equalities and both inequality orientations. The reference visits **every original assignment**, evaluates every original affine row directly, and evaluates all original unary and pair terms. It does not call the production count solver to obtain its answer.

All eight tiny models passed: **119,260 original assignments**, of which 27,997 satisfy the original rows. The production result point is independently reconstructed from its output names and checked for exact binary assignments, every original row and the exact original objective. Every case used the new interval dynamic program.

The larger reference is complete raw composition traversal, with only independently specified per-group boxes and remaining-total bounds. It retains no interval-prefix state, saved start coordinates, Bellman cost table or production interval recognizer. At every leaf it checks all interval predicates and replays every original affine row on the original sorted assignment. Block costs are calculated by directly summing the original unary and pair terms, not by the production count-cost recurrence.

| Shape | Original sense / profiles | Complete count vectors | Feasible vectors | Exact optimum |
| --- | --- | ---: | ---: | ---: |
| 12 items, 4 groups | Minimize / positive | 455 | 55 | -8 |
| 24 items, 4 groups | Minimize / signed | 2,925 | 48 | -303,645 |
| 40 items, 8 groups | Minimize / positive; each count 3–7 | 38,165 | 7,549 | -1,907 |
| 30 items, 6 groups | Maximize / negated signed objective; each count 1–9 | 32,661 | 720 | 389,329 |

All four internal source proofs and original-point replays passed. The total is **74,206 complete composition vectors**, 8,372 feasible. These larger count references use the separately derived consecutive-block theorem; they are not described as exhaustive original-assignment references.

## Actual ordinary NL route

The final four `.nl` inputs are **ordinary, unmodified `Model.to_nl` exports** from these original models. They were read back by `dm.from_nl`. The exact intended option was `DISCOPT_CONSTRAINED_COUNTS=1`, with `DISCOPT_DETERMINISTIC=1`, `DISCOPT_MILP_CONCURRENT_CROSS=0`, one numerical thread, 600 seconds and one node. Before the public call, an independent direct admission call established that an ordinary fallback solve was unnecessary.

All four public calls returned `optimal`, exact matching primal/dual values from the table, zero nodes, `bound_source=exact_search`, valid and certified bounds, and the constrained-count route. Their statistics report `constrained_counts/interval_dynamic_program=1`. The JSON receipt records the exact exported-input hashes and original column/row totals.

The 40-by-8 model has 320 original columns and 64 rows. The old production module was extracted into `frozen_c43_constrained_counts.py` from commit `c43cedcc7aa0859406316bcfc92640d74ed300d7`; its SHA-256 is `449e6c2bf63adced433c19e1b8b3c096ca3484573b076853b6bfcda983d01425`. It returns no proof for this same direct model. Its source limits are 192 columns, 32 items and six groups, so that refusal is an actual source-admission distinction rather than a timing outcome.

## Earlier diagnostic refusals are preserved

Before the source-reader correction, direct `SumOverExpression` models passed but ordinary NL exports of larger instances safely hit the 400,000-record polynomial-cache cap. At 24-by-4, the diagnostic logged 400,211 records; at 40-by-8, a balanced representation still logged 400,026. One initial public 24-by-4 call therefore fell back to the candidate's ordinary HiGHS route with a one-node budget. This was not a frozen-baseline comparison or a performance measurement.

The author was notified. Experimental balanced-sum and affine-gradient representations were tried externally and are retained only under `representation-probes/`, `diagnostic_representations.py` and their separate logs. They are **not** the successful final activation inputs or the basis of the table above. After the coherent production source-reader correction, the primary script was restored to ordinary exports and rerun completely against unchanged source bytes. No parser cap was disabled for these tests.

## Reproduction and conclusion

Run from this directory:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-constrained-counts/python \
 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
 /home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python \
 -u independent_oracles.py
```

The final successful output is `independent-oracles-9d8446be.log`; machine-readable receipts are `independent-oracles-9d8446be.json` and the current `independent-oracles.json`. All 12 independent source cases and four ordinary NL activations passed again at the exact final commit. No production wrong-answer finding remains from this test assignment. No timing improvement, official-library activation, off-check, protocol-review approval, publication readiness or merge authorization follows from this receipt.
