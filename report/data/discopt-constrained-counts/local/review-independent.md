Independent Discopt constrained-count review

Final approved commit: `c43cedcc7aa0859406316bcfc92640d74ed300d7` in `/home/sgusev/worktrees/minlp-discopt-constrained-counts`, based on frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Reviewer authored none of the implementation or tests and edited no feature code. Full code and mathematical review began atcfe2af40; the complete4-file successor delta was then reviewed. No unresolved mathematics, correctness, API or resource-admission blocker remains.

Three initial findings were corrected before approval:

- CC-IR-01: an exactly representable objective can still lie in the public infinity-sentinel range, causing SolveResult to discard its bound/certified flags. Final publication now requires `abs(objective)<_gap.BOUND_INF` in addition to exact binary64 representability and finiteness. Positive and negative/maximization regression cases safely decline.
- CC-IR-02: the direct one-second microbudget could change activation/search behavior under deterministic mode. It now uses the existing role-2 deadline policy and remains bounded by the original whole-solve deadline. Fixed work/storage limits stay active in both modes. Regression cases inspect the actual passed deadline.
- CC-IR-03: a literal sum's fanout was expanded into a signature/traversal stack before its work allowance was charged. Final code checks fanout before expansion and before publication-time signature traversal. Tests use an uniterable oversized child list to establish refusal occurs before traversal in both phases.

Reviewer read the complete source module, solver integration, bound-source change, documentation and committed tests. The fixed-count theorem is sound for signed nondecreasing distance profiles: selected sorted positions have actual distance at least rank distance, giving the termwise group bound `H_g(k)=sum_d(k-d)h_g(d)` without a nonnegativity or convexity assumption. Exact Monge inequalities allow uncrossing the unary assignment at fixed counts. The resulting group-sorted blocks minimize the unary sum and attain every pair lower bound simultaneously. Intermediate swaps need not improve pair cost. Count-only rows are invariant under that replacement, so the complete optimum over admissible counts is an original-model optimum.

The endpoint sorting rule proposes a Monge group order and exact adjacent inequalities verify it. For a valid ordering, all item increments are ordered consistently; tied endpoint differences imply tied increments, so ties introduce no hidden assumption. At least one strictly increasing pair profile proposes an endpoint/common item order; full pair reconstruction and every group's Toeplitz/monotonicity check establish authority. Complete nonzero pair cliques, equal dimensions, disjoint exactly-one row coverage and full scalar binary domains prevent missing choices or absent edges from being silently ignored.

Extra affine rows must have the exact item-potential/group-count decomposition. A single differing weight becomes a one-dimensional count interval because total counts equalN; exact integer testing of0..N retains both quota senses and equality. The group/used-items DP has the correct block-prefix and signed pair costs and requires no convexity. Coupled enumeration is complete within its bound, and suffix weight extrema safely bound every possible completion even though they ignore tighter individual count bounds. Every final count satisfies all remaining rows. Exhausted work/deadline/candidate caps and empty count domains return no result; no best partial assignment receives proof authority.

The exact source reader visits both operands before zero multiplication, cancellation or zero-power simplification. Literal-constant-only division, supported quadratic powers, exact binary-square folding and closed scalar node types preserve domain semantics. Memoized DAG values and bounded coefficient/storage/work/fanout rules prevent repeated shared-DAG expansion. Additional model semantics and foreign variables decline. Before publication, the code rechecks node signatures, column/row/objective ownership, objective sense, domains and additional semantics; weakening a row cannot reuse an old lower proof merely because its old point remains feasible. Every original exact row and objective is independently evaluated at the reconstructed point. Matching exact primal and dual values then give a finite proof in the original minimization or maximization sense. The outer ordinary result verification remains intact.

The hook follows selector and callback-contract validation. Explicit unsupported engines, callbacks, decomposition, backend/option controls and disabled presolve retain the ordinary path. Invalid explicit selector tests prove the new return does not bypass those errors. Default off reads its switch without importing or inspecting this feature's source. The new route changes no model variable, row or objective. The final exact-search provenance identifies finite proof ownership, not a claim that other numerical solver bounds became exact.

Independent checks actually run:

```
env PYTHONPATH=python DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_constrained_counts.py
```

Final result:36passed,0failed, one existing unknown-timeout pytest configuration warning, in1.72s. Tests cover independently exhaustive original assignments, signed/nonconvex count costs, coupled rows, item potentials, maximization, declaration permutations, flat companion profiles, NL activation, source mutation, zero-erased domains, shared DAGs, unfinished enumeration and all3corrected findings. `git diff --check` passed and the approved worktree was clean.

Reviewer additionally exercised a signed coupled maximization model through public `Model.solve`, rather than only the internal producer. The original all-assignment oracle gives443; the public result reports optimal, valid/certified bound443and objective443, with the intended constrained-count route. Reviewer independently parsed and joined all24authored baseline/off records (6instances,2arms,2repetitions), confirming identical status/objective/bound/nodes. Authored activation records show the exact option acts on3constructed NL targets with exact optima−44,−364and−38. These are local correctness/activation checks and support no timing claims.

The other mathematical review's160randomized cases/75,721original assignments and the author's larger all-assignment target oracle were read as corroboration, not relabeled as this reviewer's executions. Existing broad adversarial-test failures elsewhere were not attributed to this feature and do not acquire a clean-suite label here. No project-wide local test or CI inspection was performed by this reviewer.

Final key source identities:

| File | SHA-256 |
| --- | --- |
| `python/discopt/solvers/constrained_counts.py` | `449e6c2bf63adced433c19e1b8b3c096ca3484573b076853b6bfcda983d01425` |
| `python/discopt/solver.py` | `f2f5de4a79042c8a30e7dd7f3cf1f57126af42803ecbc142801b2377ba7c0262` |
| `python/tests/test_constrained_counts.py` | `e7708988572c24c5fac755d31004e52a0130e682985c3b66764129907683850b` |

Approval bindsc43cedcc for implementation/mathematics before server measurement. Actual solver-speed benefit, full-set overhead and final disposition require the protocol decision run. Source caps, complete-clique and recoverable-order requirements substantially limit applicability; no official-library benefit or novelty claim follows from this review.
