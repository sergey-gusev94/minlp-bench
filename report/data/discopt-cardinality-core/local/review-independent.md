# Independent mathematical and code review

Reviewer: `/root/singleton_repair/singleton_tests`.
Scope: the complete discopt cardinality-core implementation, integration hook,
source-admission and publication contracts, tests, and mathematical design.
The reviewer did not author these files. The earlier singleton-repair tests are
a different feature and are not part of this review.

Disposition: **accepted at the source hashes below; no unresolved blocking
finding**. This review establishes neither a measured speed improvement nor a
general finite-domain decomposition theorem.

Base commit: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Final reviewed feature commit:
`3971fe7e6cdda65d3edc451833fb1c47df9b0fba`.
The initial review used uncommitted files; the final commit was checked against
all reviewed SHA-256 identities below, with a clean worktree:

| File | SHA-256 |
| --- | --- |
| `python/discopt/solvers/cardinality_core.py` | `409aac5e6f27cef3bc3db1581dd5dc734ebc1a378562d39241dc0026b1e98ddd` |
| `python/discopt/solver.py` | `be6471629c51021f2f061ab5580079a7d45d5267e2f671ac9f1b50ab8d9b3533` |
| `python/discopt/modeling/core.py` | `b9c61b1ea53c1a0a140a26b261dd22f08ba8282b9f3926104b08c75e55b9e6b3` |
| `python/tests/test_cardinality_core.py` | `72be39e9821662677e1cf3b45c6633bc9c4ef76da497e32c6e575b6be0c8b3ac` |
| `docs/dev/cardinality-core.md` | `11a3ace5d8fa3e01fc0be582404e35ba86ad06012c0744f41e5c16dc552b441b` |

## Mathematical derivation checked independently

Let `F=c+sum(l_i*x_i)+sum(q_ij*x_i*x_j)`, where every `x_i` is binary and
`sum(x_i)=k`. For arbitrary doubled potentials `P_i`, put
`R_ij=2*q_ij-P_i-P_j`. Every selected vertex occurs in exactly `k-1`
selected pairs, so

`2*F=2*c+sum([2*l_i+(k-1)*P_i]*x_i)+sum(R_ij*x_i*x_j)`.

The identity does not require a coefficient sign or curvature assumption. For
any vertex cover `C` of the nonzero residual graph, its complement is
independent. After fixing the bits on `C`, all remaining terms are linear, with
coefficient `2*l_i+(k-1)*P_i+sum(R_ij*b_j, j in C)`. A feasible extension
selects exactly `k-sum(b)` remaining vertices, and selecting that many smallest
coefficients is an exact minimizer. The implementation includes every
core-core residual once, skips only impossible count branches, and examines
every binary core assignment. Its complete-source replay independently checks
the winning objective. The singleton boundary slices `k=0,n` are correct.

The cover search branches on both endpoints of an uncovered edge. Every cover
must contain one endpoint; its greedy matching is a valid cardinality lower
bound. Increasing the target size from that lower bound therefore finds a
minimum admitted cover, with no missing branch. Exhausting the global budget
causes refusal, not acceptance of a partial search.

The three-anchor proposal has zero residual on its anchor triangle. If a
weak-sum representation has a residual cover of size at most ten, any thirteen
vertices contain at least three outside that cover. Their proposal recovers
the original potentials outside the cover, leaving the same cover valid. For
3–13 vertices, the complement of any anchor triple is itself a cover of size
at most ten. Two-vertex models use the zero-gauge route. These are conditional
coverage statements, not completeness under the actual finite work budget.

The unit objective-carrier elimination has the correct signs for minimization,
maximization, both carrier signs, equality, epigraph and hypograph rows. An
unrestricted exact optimizer is accepted only when its reconstructed carrier
satisfies the original bounds exactly. This proves optimality for that
restricted source; a bound excluding the attainer causes refusal.

## Implementation and source authority

The closed parser visits operands before applying cancellation, zero products,
or zero powers. It rejects unsupported domains, foreign variables, parameters,
nonquadratic monomials and nonlinear carrier products. Array broadcasting,
complete sums, supported indexing and vector/matrix multiplication were checked
against the modeling-layer representation. Exact stored binary64 coefficients
are converted to fractions and dyadic integer normalization is checked before
optimization. Integer arithmetic avoids a tolerance-based residual graph.

Source admission requires complete binary boxes and a full-variable uniform
cardinality equality, with either the original quadratic objective or one
unit carrier row. Additional source storage and unsupported constraint forms
cause refusal. The exact row and bound replay is stronger than a numerical
incumbent check. A fresh capture after optimization checks variable identity,
order, names, types, shape, bounds, objective sense and coefficients, row
identity, sense and complete polynomial. No source mutation is performed.

Publication requires a complete exact optimum, exactly representable finite
coordinates and objective, complete exact original-row replay, and an
additional original numerical feasibility check. Objective sense and the
`exact_search` provenance are consistent. Partial, exhausted, nonrepresentable
or unsupported cases return to the ordinary solver without a certificate.

The environment switch defaults off. In that state the hook reads only its
switch. The active hook excludes callback and alternate-route contracts,
including warm starts and explicit typed tuning. Parsing, graph work, cover
search, scoring, sorting, signatures and final replay share one bounded
counter. The optional deadline is now captured before the lazy import and is
bounded by the solve deadline. Clock checks are cooperative, so one bounded
operation may cross a deadline before refusal; no late proof is published.

## Findings and resolution

1. **P2, resolved:** the first hook omitted `initial_point`, `warm_start` and
   the existing `_EXPLICIT_TUNING` context guard. Those are excluded in the
   reviewed revision, and three route-refusal regression cases pass.
2. **P2, resolved:** the first hook set its two-second optional deadline after
   importing the optional module, contrary to the design's import-inclusive
   statement. The reviewed revision captures the deadline before importing.

No mathematical or answer-correctness defect was found in the reviewed scope.

## Targeted verification performed

With the baseline native extension and this worktree's Python source:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-cardinality-core/python \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 RAYON_NUM_THREADS=1 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest python/tests/test_cardinality_core.py -q --no-header
git diff --check
```

Result: **26 passed**, and `git diff --check` passed. Pytest reported one
configuration warning because `pytest-timeout` is absent in this local venv;
the tests completed in less than one second.

A separate reviewer-authored in-memory oracle exercised 48 random signed
weak-sum-plus-three-core cases over 3–10 vertices, comparing every returned
optimum with exhaustive count-slice enumeration. All 48 passed. Eight further
complete source cases covered both optimization senses, both unit carrier
signs, equality versus improving-side rows, a nonzero objective offset, and a
carrier preceding the binary variables in source order. Every result matched
the independent exhaustive objective. These checks supplement the author's
260 exhaustive comparisons; they do not substitute for the derivation above.

The native SCIP residual-cover kernel and its adapter were also read for a
cross-solver comparison: the same doubled identity, cover search and complete
enumeration appear there with checked integer arithmetic. Native extraction
is narrower and has separate integer-magnitude limits. This observation is
not a complete build/runtime review or approval of the SCIP feature.
