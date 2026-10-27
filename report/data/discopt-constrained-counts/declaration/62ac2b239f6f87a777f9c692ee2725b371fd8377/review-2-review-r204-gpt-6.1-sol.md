# Independent whole-feature review: Discopt constrained counts with interval quotas

Reviewer: GPT gpt-6.1-sol, `/root/sol_counts_review`.
Date: 2026-10-27.
Verdict: **approve exact final revision for the protocol decision run; no unresolved blocking findings or required code changes.**

Final SHA: `62ac2b239f6f87a777f9c692ee2725b371fd8377`.
Branch/worktree: `feat/constrained-counts`,
`/home/sgusev/worktrees/minlp-discopt-constrained-counts`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
The worktree is clean. No feature code was edited by this reviewer.

SHA-256 bindings:

- `python/discopt/solvers/constrained_counts.py`:
  `461080e2f1f0ad8018ad6f2bd36cd5ec3df57068b7c0608e3df8b0538617c5d4`.
- `python/discopt/solver.py`:
  `6a81a92ebab38719dba6acce48bf1edfed4f3b5379cff7c37f916c9e94ec37b1`.
- `python/tests/test_constrained_counts.py`:
  `6ac738739b9dbb2b58e68c7ef75c8881bb998a5e81431712fb041ba4b9376eac`.
- `docs/dev/constrained-counts.md`:
  `68b4716f8f3b48d4ac9c1908e548a8035b53cfce78b804774c5cae62f875f4da`.

This is a new whole-feature review, including the complete final 780-line
producer, public solve hook, committed 605-line test file, source/domain/result
contracts and derivation. It also covers the full parser and interval-DP delta
from previously reviewed `c43cedcc`, the intermediate `ed0c1027` revision, and
the final narrow scope, explicit-request and raw-witness corrections. The old receipt is not presented as approval
of unreviewed new code. PROTOCOL.md and the current evidence were inspected.
Approval establishes local mathematical/code readiness, not speed benefit,
publication authorization or permission to merge.

## Findings and resolution

I found a scope inconsistency in the inherited Discopt unary admission test:
pure item potentials `c[i,g]=p[i]+q[g]` could authorize admission without a
nontrivial quota, although `sum p[i]` is constant on assignments and `q[g]`
is the existing uniform group-cost class. The native implementation already
tested nonuniformity modulo these potentials. The final revision uses that
same exact quotient condition after Monge verification, adds a regression,
and documents the exclusion. This narrows admission; it does not change an
accepted mathematical optimum. I reviewed the complete corrective diff and
reran the final suite and independent interval oracles.

The other review identified three missing explicit-request exclusions. I also
reviewed the complete final delta that declines explicit `SolverTuning`,
nondefault batch size and nondefault tree strategy before the optional proof.
Six public/direct regression cases exercise that guard. Ordinary deterministic
mode continues to use the existing deadline policy and remains supported.

The coordinator then identified an additional raw-arithmetic gap: additive
scale cancellation could hide an enormous shared child, even though the
collected polynomial was small. The final repair records every audited raw
node in shared postorder and replays all nodes at the witness, including
children erased by zero, cancellation or power zero. Every rational value and
partial n-ary sum must fit 512 bits. Original row and objective root values
must equal the separately collected polynomial evaluations. The replay uses
no model or feasibility callbacks. I reviewed that complete delta and reran
the final suite, original assignment/count oracles, raw-DAG oracle and four
actual NL calls. Both new 1100-level shared-growth regressions decline.

No unresolved error was found in the consecutive-block theorem,
interval-state recurrence, final scalar-DAG reader, bounded fallback rules,
or final proof publication.

## Whole mathematical argument

Within a group, selected integer positions `t[1]<...<t[k]` obey
`t[b]-t[a]>=b-a`. Applying the nondecreasing distance profile to each pair
gives the lower bound `H[g,k]=sum_d (k-d)*h[g,d]`. Consecutive positions attain
every term. Negative profiles and nonconvex count costs do not change this
argument.

Adjacent Monge inequalities sum to all separated rectangles. Removing label
inversions at fixed group counts cannot increase the unary cost; the sorted
labels form consecutive blocks. That same assignment simultaneously attains
all pair lower bounds. Intermediate swaps need not decrease pair costs.
Count-only constraints remain invariant under sorting, so a global original
optimizer exists among these blocks. Objective sign reversal handles
maximization before monotonicity and Monge acceptance.

The clique graph, full assignment partition, common item order, every Toeplitz
pair entry and profile monotonicity are verified exactly. A strict profile
identifies an endpoint and proposes the common order; it is not trusted without
full verification. Sorting group endpoint unary differences proposes a Monge
order. Equal sums under a valid order force equal item increments, making tied
ordering safe; every adjacent Monge inequality is then checked explicitly.

Every extra affine row is verified as `a[i,g]=p[i]+q[g]`, so its exact value on
assignments is its constant plus `sum p[i]+sum q[g]*k[g]`. A row with all but
one group weight equal reduces exactly to an integer count interval. Its
feasible values are explicitly checked over `0..N`, preserving signs and all
row senses. If all quotas reduce this way, the ordinary `(group,used_items)`
DP adds the correct pair block cost and unary prefix difference.

For a remaining two-level row, each possible level/base choice is tested,
including its complement. Contiguous selected groups `[a,b]` reduce the row
to `L<=sum(k[a:b+1])<=U`. Exact enumeration of that aggregate over `0..N`
gives the endpoints, including negative scales and equalities. Preferring a
prefix representation when both forms exist is a memory optimization, not a
change to feasibility.

Let `S[g]` be the used-item prefix before group g. At that boundary a future
interval needs `S[a]` only for nonzero starts satisfying `a<g<=b`. `S[0]` is
known, a new start `a=g` equals the current used total, and starts whose final
row has closed can be discarded. The new state records exactly `S[g]` and
these distinct still-open starts. Closing rows are checked using the new end
prefix minus the correct start prefix. A transition then retains only starts
needed at the next boundary.

Two prefixes with the same state have identical feasible continuations and
future costs: closed rows were checked, every still-needed start is saved, and
future block cost depends only on the current used total. Keeping the cheapest
prefix, with deterministic lexicographic tie resolution, is therefore exact.
At the final boundary all intervals are closed and total N is required. The
stored count history reconstructs an attaining original block assignment.
Signed/nonconvex costs require no additional convexity or LP/TU assertion.

If a row is not an eligible interval or more than two start totals would be
needed, eligibility fails before optimization and complete bounded enumeration
remains available. An interval run that exhausts state, transition, work or
time limits declines immediately; it cannot publish a partial optimum or fall
through with partial proof authority. General enumeration checks every coupled
row and retains its old complete-search limit. Its suffix-weight pruning uses
a containing range and cannot remove feasible completions. Empty sets also
decline rather than introducing an infeasibility publisher.

## Source reader, resources and publication

The new reader first audits the complete scalar DAG iteratively, including all
operands erased by zero multiplication, exponent zero or cancellation. It
validates exact node kinds/opcodes, full scalar shapes, model-listed variables,
finite constants, literal nonzero division and literal exponents 0/1/2.
Unknown unary opcodes decline. Binary squares are folded only after verifying
full original binary domains.

Topological processing materializes nonadditive operations and needed operands,
while leaving intermediate additive chains implicit. Reverse-topological heap
processing combines all incoming scales before expanding a child. Parents have
larger topological positions, so shared additive nodes cannot be processed
before a later parent contributes. Already cached operands are used as complete
polynomials. This avoids storing every growing NL partial sum and prevents
exponential expansion of shared additive diamonds. Every nonadditive operand
was separately audited and checked even if its final incoming scale becomes
zero. DAG signatures include implicit additive nodes as well as cached roots.

Fanout/pending-frame checks and edge charges occur before scheduling children;
audited nodes, polynomial size, cumulative cache records and rational sizes
have explicit caps. Parsed coefficients and stored count costs remain at most
512 bits. Arithmetic combines bounded operands before checking its stored
result. The ordinary whole-solve deadline and existing deterministic role-2
policy remain in force, alongside six million shared work units, five million
interval transitions, 100,000 states per frontier and at most two open starts.
The two-frontier state scheme and at-most-eight-count history bound storage.

Before returning, the original exact rows hold, the original objective equals
the proved completed minimum, and its value is exactly binary64-representable
and outside the public missing-bound sentinel range. Audited literal/domain/
operand signatures, variable identities, row owners/bodies/senses/sides,
objective ownership/sense and additional model semantics are rechecked. An
old point remaining feasible cannot authorize a bound on weakened source rows.
The complete raw DAG is also evaluated at the witness with bounded exact
rationals before cancellation, and each original root agrees with the
polynomial value. No model mutation or callback participates in proof
recognition/publication.
`exact_search` remains a registered result provenance with equal primal/dual
values and zero nodes; ordinary result validation still runs.

The public hook remains default off with no feature import/source work off.
The final hook refuses supplied initial points/warm starts, feasibility/tree/cut
callbacks, decomposition and named nondefault route/backend/search options,
unknown options and disabled presolve before optional proof work. Existing
public selector validation precedes it. The feature does not override a named
alternative engine or unsupported explicit request.

## Independent checks actually performed

Runtime: frozen-baseline environment Python with branch `PYTHONPATH`, one
OpenBLAS/OpenMP thread and concurrent MILP cross-check disabled.

1. Final committed suite: **71 tests passed**, with the known
   unregistered pytest-timeout option warning. This includes interval closing
   and start-memory tests, larger source/count cases, caps and fallback refusal,
   original assignment oracles, parser/cache behavior, unknown unary refusal,
   mutation and named-request guards. The earlier 62-test revision also passed
   independently before the final narrow ownership correction; the 63-test
   ownership revision passed in 2.33 seconds before the final request guards.
   The final raw-witness revision passed in 2.21 seconds.
2. Newly wrote `r204-extension/reviewer_sol_r204_oracles.py`: **24 tiny interval
   models checked 115,356 original assignments**, and **four 36/40-item,
   eight-group models checked 124,210 complete bounded count compositions**.
   All 28 matched exact objective/bound and activated interval DP, including
   a fresh rerun on the final raw-witness SHA. Each large
   model had over 20,000 feasible count vectors, exceeding ordinary complete
   enumeration's allowance. Cases include overlapping starts, prefixes,
   equality/lower/upper quotas, signed row scaling and item potentials,
   declaration permutations, positive/signed profiles and unary costs.
   The tiny oracle evaluates original label assignments, not blocks; the large
   oracle explicitly enumerates complete count vectors and sums original costs.
3. Newly wrote `r204-extension/reviewer_sol_dag.py`: **100 mixed/shared scalar
   DAGs and 7,200 independent exact point evaluations passed**. It exercises
   repeated captures with shared caches, additions/subtractions, negation,
   literal division, powers, multiplication and cancellation. Production maps
   are compared with an independent memoized rational expression evaluator.
   The final `reviewer_sol_raw_dag.py` additionally compares the new raw-DAG
   witness replay against those same 7,200 exact evaluations; all pass.
4. Independently reran the earlier 120-model oracle on the math-identical
   `ed0c1027` revision: **173,549 original assignments**, 77 ordinary-DP and
   43 complete-enumeration activations all matched. The prior source/refusal
   script passed **28 challenges**, including model/literal/domain mutation.
   These support the retained routes; the final correction only narrows the
   separately tested potential-only scope.
5. Newly ran four actual ordinary NL calls on final source under exact
   `DISCOPT_CONSTRAINED_COUNTS=1`: **-8, -303645, -1907, 389329**, matching
   the separate recorded complete-composition references. All report interval
   DP, `optimal`, equal exact primal/dual, `exact_search` and zero nodes. The
   original row identities remain unchanged. These calls use the canonical
   ordinary export inputs, including the 40-by-8 case formerly refused by
   the old size/cache limits; no diagnostic balanced representation is substituted.

No timing gain, official family activation, project-wide test, server run,
publication or merge follows from these checks. Recognition/size/resource
refusals remain deliberate applicability limits. Performance and interactions
require the protocol decision and integration evidence. The native counterpart
has a separate review and separate publication-safety findings; this approval
does not cover it.
