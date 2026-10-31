# Independent review: discopt integer quadratic

Reviewer: GPT gpt-6.1-sol, independent of implementation and developmental review. No solver code or committed tests authored or edited by this reviewer.

Verdict: approved for the protocol decision run at `be321d7d363e479be17501eb2e7cc208d78f958b`, against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. This is a correctness/code review, not a performance or merge decision.

## Scope and conclusions

Reviewed the full feature diff, source, tests, mathematical documentation, integration point and solve argument handling, and local handoff/off-check/activation evidence.

The signed quadratic matrix, exact positive-pivot LDL test, triangular center solve, completed-square identity and reverse-coordinate enumeration are sound. The integer square-root interval contains every strictly improving integer coordinate. Bounds are intersected before visits. Incumbent updates only strengthen pruning, and equality pruning is valid because an exactly feasible incumbent already exists. Nonconvex quadratic constraint rows are evaluated independently at candidates; seed failure is a refusal, never an infeasibility result.

Capture admits only supported scalar declared integer/binary coordinates and all supported original constraint rows. It excludes builder rows, logical/GDP/complementarity forms and unrecognized expression classes. Both operands are parsed before cancellation, preserving domain exclusions. Iterative cached traversal handles shared DAGs and deep expressions. Rational sizes, counted work and the whole-solve deadline bound optional work. Integer coordinate bounds ensure published floats represent coordinates exactly.

Publication re-captures the source, verifies the retained witness and exact objective, rounds primal and dual values outward in the correct objective sense, and refuses nonfinite/sentinel-scale or unacceptable-gap pairs. The proof is complete finite enumeration, so `exact_search` provenance is appropriate. No partial proof is published. The disabled path only reads its switch. Nondefault algorithm/backend/callback selectors and explicit tuning retain their ordinary route; unknown selectors therefore reach validation.

## Independent checks

- Reran `PYTHONPATH=$PWD/python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest python/tests/test_integer_quadratic.py -q`: all 19 tests passed.
- Independently authored and ran `review-sol/oracle.py` using seed 701983. It constructs 350 scalar models of dimensions 1–4, rational SPD objectives, nonuniform finite boxes, both objective senses and nonconvex bilinear constraint rows. Its brute-force oracle evaluates the separately retained rational formula, without using feature capture/evaluation. Results: 305 exact optimum/witness matches, 45 safe refusals, no wrong answers.
- The same script captured a 500-level shared expression DAG and verified its exact coefficient `2**500`; traversal completed without recursion or exponential expansion.

The supplied five-instance repeated deterministic off-check and three real target activations are consistent with the reviewed integration. No local timing claim is made. Benchmark-wide behavior remains for the decision run.

No blocking findings remain at the reviewed SHA.
