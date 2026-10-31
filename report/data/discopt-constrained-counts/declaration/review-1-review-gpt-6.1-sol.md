# Independent review: exact constrained counts (discopt)

Reviewer: GPT gpt-6.1-sol, independent protocol reviewer.
Date: 2026-10-27.
Verdict: **approve for the protocol decision run; no blocking findings and no required code changes.**
This verdict establishes local mathematical and implementation readiness. It is
not a performance decision, a literature novelty claim, or approval to merge.

## Exact reviewed revision

- Branch/worktree: `feat/constrained-counts`,
  `/home/sgusev/worktrees/minlp-discopt-constrained-counts`.
- Final reviewed commit: `c43cedcc7aa0859406316bcfc92640d74ed300d7`.
- Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
- `git status --short` was empty at review completion.
- Source SHA-256:
  `python/discopt/solvers/constrained_counts.py` =
  `449e6c2bf63adced433c19e1b8b3c096ca3484573b076853b6bfcda983d01425`;
  `python/discopt/solver.py` =
  `f2f5de4a79042c8a30e7dd7f3cf1f57126af42803ecbc142801b2377ba7c0262`;
  `python/discopt/modeling/core.py` =
  `56f53af6b82db6eacb299190b293633239cc3938fa540a05f006ca0e84c46324`;
  `docs/dev/constrained-counts.md` =
  `4e73bc72ecf8d695b7c345564396cb215e3b5a2d2f56cb4d62a4dfa61c456acc`.

Reviewed the complete feature diff, complete presolver, committed tests,
derivation, surrounding solve dispatch, model source representation, and
`minlp-bench/PROTOCOL.md`. I made no feature-worktree edits.

The initial audit used `cfe2af402b41f770286de02fc831bab98f7dcecc`.
I reviewed the complete subsequent boundary-guard diff to the final commit and
reran both independent review scripts and the expanded committed test suite.
The other review's public-bound sentinel and deterministic-budget findings are
resolved in this final commit. I also requested that the sum-fanout guard cover
the publication signature check, and verified its implementation and regression.

## Mathematical review

The admitted problem is finite binary assignment over complete within-group
cliques. Every item selects exactly one group; every nonzero pair coefficient
is verified against a common ordered Toeplitz distance profile. This is a
specific exact optimizer, not a general joint relaxation or decomposition
theorem. Uniform unconstrained item costs without a nontrivial quota are
explicitly refused, preserving ownership by the existing grid topic.

For selected positions `t[1] < ... < t[k]`, integer ordering gives
`t[b]-t[a] >= b-a`. Applying a nondecreasing profile separately to every pair
gives `H[g,k] = sum_{d=1}^{k-1}(k-d)h[g,d]` as a lower bound. Its derivation
does not require nonnegative coefficients or convex count costs. A consecutive
block attains this bound, including for signed and non-strict profiles.

The adjacent Monge inequalities imply all separated two-by-two inequalities
by summation. Removing inversions in the group labels cannot increase the
unary assignment cost. For any fixed group counts, sorted labels attain its
minimum and give every group a consecutive block. They therefore attain all
pair lower bounds simultaneously. Intermediate swaps need not improve the
pair cost: simultaneous attainment of the separate lower bounds is the proof.
Every additional admitted row is constant plus a linear function of counts,
so sorting preserves feasibility. Maximization is handled by exact objective
sign reversal before all monotonicity and Monge tests.

The order recognizer is sound: a maximum edge of a strictly increasing
distance clique connects endpoints; sorting edges from an endpoint recovers
the item order up to reversal. The implementation verifies all pair entries,
all groups, and monotonicity exactly. Complete nonzero cliques and a disjoint
assignment-row partition prevent missing edges or choices from disappearing.
Other groups may have non-strict or flat profiles once one group identifies
the order. A zero edge or an entirely ambiguous profile deliberately declines.

Writing item increments as `Delta[i,g]=c[i+1,g]-c[i,g]`, a valid Monge group
order makes them nonincreasing in the group index. Endpoint differences are
their sums and have the same ordering. Equal endpoint sums in a valid order
force all corresponding increments to tie; arbitrary ordering within such a
tie is safe. The implementation also verifies every adjacent Monge inequality
after sorting, so this inference cannot itself admit a false order.

Each extra affine row is checked entry by entry for `a[i,g]=p[i]+q[g]`.
Replacing its item potentials by `sum_i p[i]` is exact on the assignment set.
If all group weights except one agree, substitution of `sum_g k[g]=N`
reduces the row to one affine integer count condition. Its accepted count set
is an interval, so intersecting its explicit minimum and maximum is exact.
The DP state `(next_group,used_items)` consequently contains all information
needed for the next block cost. Its pair recurrence computes `H` correctly,
and its unary prefix difference uses the correct preceding-item offset.

Genuinely coupled rows retain full bounded count enumeration. Suffix weight
bounds enclose all suffix allocations even when they ignore tighter count
bounds, so pruning is safe for signed weights and every row sense. The final
group is forced to use the remaining items, and every retained coupled row
is checked on complete candidates. Candidate, work, or deadline exhaustion
raises a refusal; no partial optimum is published. Empty feasible count sets
also decline rather than publishing a new infeasibility claim.

## Source, result, and integration review

The scalar DAG reader audits operands before cancellation, zero multiplication,
or zero powers can erase them. It admits only the supported exact polynomial
syntax, literal nonzero denominators, and literal exponents 0, 1, or 2.
Foreign variables, unsupported functions, parameters, shaped expressions,
cycles, and degree overflow decline. Constants originate as binary64 values;
their rational interpretation is exact. Binary squares are folded only after
all declared variable domains have been verified as full `{0,1}` domains.
Shared DAG values are memoized. Coefficient, polynomial, work, candidate,
dimension, and deadline guards provide explicit bounded refusal paths.

The source contract includes ordinary rows and separately stored model
semantics. Builder-backed rows/objectives, complementary relations, unattached
GDP objects, and recorded domain assumptions prevent admission. Ordinary
non-affine or special row classes also decline. The returned point is checked
against every exact original parsed row and the original objective, and the
proved objective must equal the objective attained by that point. An exact
objective not representable in binary64 declines. An objective within the
public missing-bound sentinel range also declines, even when finite and
exactly representable, preserving the shared gap reporting contract. Matching primal and dual
values with `bound_source='exact_search'` therefore have an explicit finite
proof; the new source is registered in the existing result contract.

Before publication, stored DAG signatures cover operand identities, literal
values, variable owners, names, domains, and shapes. Model column identities,
row owners/bodies/senses/right sides, objective owner/expression/sense, and
additional semantics are rechecked. Weakening a constraint while retaining
the old point does not permit reuse of its old global bound.

The early dispatch is behind the exact environment switch
`DISCOPT_CONSTRAINED_COUNTS=1`. Its off branch performs no feature import or
source inspection. Existing public selector validation executes before this
dispatch. Explicit alternative engines, disabled presolve, feasibility/tree/cut
callbacks, decomposition, incompatible NLP/backend selection, extra keyword
options, and engine option dictionaries prevent this early result. The public
solve clock bounds the proof deadline. Ordinary mode caps this proof phase at
one second; deterministic mode follows the existing role-2 policy and retains
the outer role-1 deadline together with all fixed work and storage limits.
The feature does not mutate the model or invoke callbacks.

## Independent checks performed

Runtime: `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python`.
For all Python commands set
`PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-constrained-counts/python`
and `DISCOPT_MILP_CONCURRENT_CROSS=0`.

1. Ran `reviewer_sol_oracle.py` in this evidence directory, newly written for
   this review. It generated 120 randomized original models and enumerated
   **173,549 original assignments**. It separately verified consecutive
   simultaneous attainment for **every count vector**, then compared the
   admitted solver result against the best feasible original assignment.
   **120/120 models matched, with 77 DP and 43 complete-enumeration activations.**
   Cases used random Monge matrices, negative signed/non-strict distance
   profiles with one strict identifier, arbitrary declaration and assignment
   row ordering, negative non-unit assignment-row scaling, signed group
   weights and item potentials, equality/lower/upper rows, and both objective
   senses. This oracle does not enumerate blocks as its optimization oracle.
2. Ran `reviewer_sol_refusals.py`, also newly written for this review.
   **27 independent source/refusal/publication challenges passed**: nonliteral
   denominators and powers; NaN/infinity; coefficient-bit refusals; cancelled
   cubic terms; zero-erased unsupported functions; shaped and cyclic sources;
   every additional-semantics exclusion; and mutation of literals, variable
   names, columns, rows, right sides, or objective sense after optimization.
3. Independently reran
   `python -m pytest -q python/tests/test_constrained_counts.py` from the
   final reviewed worktree: **36 passed in 1.92 seconds**, with the environment's
   known unregistered `timeout` pytest-option warning. This includes the
   public NL route, shared DAGs, deadline and incomplete-enumeration refusal,
   invalid public selectors, disabled-feature import isolation, the public
   objective sentinel, deterministic deadline policy, and fanout refusal
   before either reading or publication signature traversal.
4. Inspected the recorded three public NL activations under the intended
   candidate option. Objectives/bounds were **-44, -364, -38**, matching the
   recorded independently enumerated original-model oracles. Their recorded
   feasible-assignment counts total **336,994**. I did not claim these author-run
   activation solves as my own reruns.
5. Independently compared the existing six-instance off-check JSON files:
   `baseline-1.json`, `baseline-2.json`, `off-1.json`, and `off-2.json` are
   byte-identical. This confirms the stored repeated outcomes, including
   status, objective, bound, and nodes; it does not replace the author's
   recorded fresh-process off-check commands.

No project-wide test claim, timing conclusion, server decision run, or source
modification is implied by these checks. Finite checks support the proof and
source audit; they do not substitute for them. Applicability remains limited
by the documented clique/order recognition, size, exact representation, and
resource refusals. Interactions with other feature branches require the
protocol's integration checks.
