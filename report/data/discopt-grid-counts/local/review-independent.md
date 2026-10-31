# Independent complete code and mathematics review

Reviewer: `/root/lp_unused_prework` (not an author of either grid-count implementation).
Date: 2026-10-27.
Reviewed commit: `c50a3fbf8c990a530615c1d61e452fda01ac8f63`.
Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Verdict: **PASS** for the implemented structural contract. No unresolved blocker.

## Whole mathematical argument

For selected group positions p_1<...<p_k in a common unit grid, p_j-p_i>=j-i. Summing gives at least (k^3-k)/6. Multiplying by nonnegative a_g and adding b_g*k*(k-1)/2 and the group-uniform signed linear term c_g*k yields the stated lower bound. Binary squares equal their binary variables. The objective constant is retained.

For any nonnegative integer counts summing to the row count, consecutive disjoint blocks in the common order satisfy every exactly-one assignment and simultaneously attain every group's lower bound. Thus this is an exact reduction, not a relaxation with an unproved lifting step.

The next marginal is c_g+a_g*k*(k+1)/2+b_g*k. Its difference is a_g*(k+1)+b_g>=0. Taking the cheapest available marginal therefore chooses a minimum-cost prefix-closed collection of the required size. Equivalently, the checked largest-selected/smallest-unselected boundary prevents any improving transfer. The proof covers negative c_g, zero slopes, n=2, zero counts and ties. Ties establish an optimum; they establish neither uniqueness nor permission to fix every optimum to the same point. This implementation returns one attaining point and does not mutate/fix the source model.

## Whole code contract

Inspected every change against baseline: source recognizer, parser/domain audit, count optimizer, reconstruction, direct-result authority, dispatch gate, and bound-source registration. Recognition requires all original scalar variables to have full binary/integer [0,1] domains and form a complete disjoint exactly-one row partition. It rejects every additional row or unsupported model semantic, unsupported/foreign expression, non-minimization objective, missing or nonpositive clique edge, nonuniform group linear costs, and incompatible common grid. Complete pair comparisons establish the candidate order rather than trusting a name or incomplete weight sample.

The separate operand audit visits domains before cancellation: zero multipliers and zero powers do not hide variable denominators or nonpolynomial functions. Accepted literal constant divisions are everywhere defined. Exact rational arithmetic preserves the supplied binary64 coefficients. Reconstruction checks all assignment rows and the complete recognized original polynomial against the derived count bound. A finite exactly representable binary64 optimum is required before publishing identical objective and bound. The new exact_search provenance is registered explicitly.

The public route leaves callbacks, explicit incompatible engines/decompositions/options, and presolve-off requests to the ordinary route. The off arm only reads its switch and performs no recognition/import. The result does not mutate mathematical model state; optional work is charged to the current solve deadline. Limits on dimensions, terms, arithmetic size, nesting, work and deadline refuse without proof publication.

## Corrections reviewed

The author changed additive parsing to topological scale accumulation and memoized completed factors, removing exponential repeated paths through a shared DAG. I inspected the complete correction and its cache use: cached polynomials are not mutated by consumers, parent weights are accumulated before children, and the original domain audit still precedes algebraic cancellation. I additionally requested a fanout check before scheduling wide SumOverExpression children; the final source enforces both remaining-work and pending-record caps before scheduling. The coefficient-size check remains on accumulated scales and polynomial additions. These findings are resolved at the reviewed commit.

## Independent validation

Commands, run with the matching baseline native extension and the final worktree's Python source:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-grid-counts/python \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 DISCOPT_MILP_CONCURRENT_CROSS=0 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_grid_counts.py python/tests/test_1244_bound_valid.py \
  -k 'grid_counts or bound_source'
```

Result: **31 passed, 63 deselected**. Only the known absent pytest-timeout configuration warning was emitted.

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-grid-counts/python \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  /home/sgusev/work/minlp-campaign/grid-counts/independent_second_check.py
```

Result: **50 independent exhaustive complete-model checks passed**. These use 2--6 items, 2--3 groups, independently shuffled variable declarations/assignment rows/common grid, dyadic pair coefficients, signed linear costs, binary squares, exact offsets, and negative-scaled assignment rows. Each result is compared with exhaustive assignments using Fraction arithmetic and its returned point is evaluated independently. This script was written by this reviewer rather than copied from the implementation or the earlier mathematical review.

`git diff --check baseline` passed. I inspected the author's six-instance activation and repeated deterministic off-check records. Those are local correctness evidence, not solver-time claims.

## Limits

This review does not establish performance improvement or a default decision. Fractional coefficients whose optimum is not exactly representable, zero-edge groups, broader constraints, continuous coupled hulls, and generalized count formulations remain outside the implemented contract. The protocol still requires the other independent review and the prescribed decision run before a performance decision.
