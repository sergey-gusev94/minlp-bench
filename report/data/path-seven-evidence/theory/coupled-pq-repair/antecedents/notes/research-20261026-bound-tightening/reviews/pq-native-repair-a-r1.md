# PQ native repair: independent full review A, round 1

2026-10-26. Reviewer `/root/fit_review_a_new`, independent of the PR author.
This is a full mathematical/issue review of the seven-file frozen PR
package. It is separate from my earlier SF mathematical review and my
source/value audit of PB/ER/CS. No review coverage transfers from either.
I did not read another same-round PR report or its scratch.

**Verdict: the continuous repair, complete affine checking, restricted
persistence and cost claims pass. One scope correction is required in
PR4's stronger original-primal conclusion: graph-exact products do not
establish separately required original integrality.** The correction is
stated and independently checked below. I found no other mathematical
repair requirement. The parent must reconcile the second full review and
the exact corrected version before promotion.

This verdict establishes neither novelty nor useful model prevalence,
acceptance frequency, numerical robustness or net solver savings.

## Target identity and independence

The target is `inputs/pq-native-repair-r1/manifest.json`. All seven entries
matched initially and finally, all seven corresponding live files matched
the frozen bytes, and all fourteen source-state identities matched. The
outer manifest correctly names the producer's original `manifest.json` as
`author-manifest.json`; all six hashes inside that original manifest were
also checked independently. No producer or frozen file was edited.

| Frozen file | SHA-256 |
| --- | --- |
| RESULTS.md | `3df1036e654b774919dbc947fc1c1248b6eb75dfba4cd54663a53e399c2c48d2` |
| LOCAL-AUDIT.md | `a2ca15a919311418a7f9c2cc66cc50baf18466d2a42d4977e42a3b81270515be` |
| VERIFICATION.md | `8fe21a0004b54d53e1984bf5af00247d9e7ef6d6c2fb60064a0feedc83a28fe9` |
| check_exact.py | `5bf40baf08a848ca8efd207a079c108c198ea392afea32d7900cf11fe1f8ac5c` |
| exact-checks.json | `45e73769c985f07e03246291de3f975a1f0100ccadccb2a78c8ed65cf6715fd9` |
| source-state.json | `e03884aea7e9f1428b07296687c2e26c853d47349ebcbd06c01222f6f98634e9` |
| author-manifest.json | `02209731c0e0d28783b238aa48e35ffa5ee16e093f6923f112739d6cb526f1d4` |

Identity records are in
`../checks/pq-native-repair-a-r1/{initial,final}-identities.json`.
I read RESULTS.md, LOCAL-AUDIT.md, VERIFICATION.md, the complete checker,
both author evidence JSON files and the original author manifest. Root/topic
AGENTS.md and PROGRAM.md were read. Relevant local antecedents and retained
primary passages were inspected directly. No other PR review was used.

Only this report and `checks/pq-native-repair-a-r1/` were written. No external
source/network, solver invocation/import, installation, child agent,
project-wide verification or CI status/log inspection was used.

## Coverage by result unit

| Unit | Verdict | Independent obligations checked |
| --- | --- | --- |
| PR0 | Pass | Original/lift projection, complete rectangles, nonnegative finite factor boxes, required simplex/column identities, all q occurrences, unchanged unrelated products, arbitrary affine/RLT/objective rows, lower-proof convention, acquisition and unsupported handling. |
| PR1 | Pass | Ratio, nonnegativity, narrowed-q containment, simplex, both margins, positive-throughput uniqueness, empty outlets, zero throughput, new rather than old fibers, natural product ranges on smaller containing boxes. |
| PR2 | Pass | Margin-based invariance, conditional pool-capacity RLT satisfaction, exact additive-cost criterion, arbitrary direct q/path economics retained in deltas, signed/equality quality rows. |
| PR3 | Pass | Necessary and sufficient validation of each prescribed point, immutable bounds and cutoff as rows, all q-only and coupling rows, duplicates/zeros/cancellation, timestamped row–pool accumulation and total-incidence accounting. |
| PR4 | Pass except required original-integrality clarification | Exact chosen-union affine system, failure of singleton composition, compact/full output, constant indexed coordinate lookup, unchanged unrelated products, continuous restricted persistence, strict cutoff versus feasibility, scope of later operations. |
| PR5 / PR-X1–X4 | Pass | Every displayed old/new number and row, new-fiber versus immutable-bound distinction, fixed-old-q obstruction, quality/cost rejection, common-terminal noncomposition, positive lower bounds and degenerate cases. |
| PR6 | Pass | Raw/source/evaluation charges, valid and malformed rectangle recognition, flags/deltas/copies/output, certificate acquisition, rational/index versus bit work, small throughput, common-denominator polynomial encoding. |
| Local comparison and checker/evidence | Pass within their stated limits | Source identities, exact replay output, checker scope, historical versus current evidence, no publication or performance conclusion. PB overlap must remain supporting shared mathematics. |

## Main mathematical checks

For q in `[a,b]` and y in `[c,d]`, the two planes used by PR1 give
`a*y <= w <= b*y` because `c>=0` and the checked q lies in its box.
Summing over outlets yields `a*F<=m_i<=b*F`. At positive F the ratio is
therefore in its actual narrowed q box. Column consistency gives
`sum_i m_i=F`, so the ratio vector is a simplex vector and its graph-exact
outer product has precisely the old row and column totals. Conversely a
graph-exact patch at the fixed outlets has row total `q'_i*F`, proving the
claimed uniqueness. No optimality premise is needed. At F=0 nonnegative
outlets vanish, both plane bounds force each w to zero, and retaining old
q covers empty J as well. Uniqueness is not claimed in that case.

Graph-exact targets satisfy every McCormick plane and natural product
range on every containing selected-q box. They need not belong to the old
fixed-input fiber. An independent fixed W restriction is different and
remains a row check. Every unrelated direct product has no selected q
factor, so its factor boxes, values and lift remain unchanged. This is why
allowing such extra relaxed products does not invalidate the continuous
common witness, and also why a full PQ patch alone need not exactify them.

PR2's capacity-RLT assertion is explicitly conditional on the checked mass
bound `F<=C`; replacing q by r changes the capacity row's right side, so
it is not merely an unchanged-margin row. The actual new inequality is
`r_i*F<=r_i*C`, with `r_i>=0`. General RLT rows are separately audited.
The path-cost invariance proof requires the stated additive coefficients
and absence of direct q costs. Fixed y costs are unchanged here. Arbitrary
q/path coefficients are covered by the exact objective-row delta instead.
The rectangle identity for additive coefficients is both necessary and
sufficient, including a single row or column; empty matrices contribute zero.

For a fixed raw row, only its owned q/W entries can change. Its exact
single-pool activity is `t_r+D_rl`; its exact union activity is
`t_r+sum_selected D_rl`. There is no independence assumption on rows.
Treating immutable bounds and cutoff as rows makes these tests complete
for the prescribed point. Row constants contribute only to the baseline.
A row with no owned entries remains satisfied. Repeated entries must be
accumulated before checking their combined pool delta, which the proposed
timestamp method does. Canceling terms do not justify omitting their input
or reading cost. These observations justify the binary delta system only
for the supplied patch family, not every feasible repair or optimal batch.

The lower-bound convention is consistent: L is the uncut relaxation
minimum, while every accepted point meets U. A feasible point below U means
adding that upper cutoff leaves the minimum unchanged. Fixing selected q
to the proposed r gives the smallest box in the comparison family. The
same point satisfies its exact incident products, unchanged other envelopes
and fixed rows. Nesting gives containing-box feasibility. Each permitted
continuous endpoint update retains that point, so induction gives PR4.2.
The proof supplies neither endpoint immobility nor useful dual information.
It does not require the actual trajectory to reach the smallest box.

## Required scope correction: original integrality

Frozen RESULTS.md, PR0 lines 57–58, allows affine-only activation coordinates
with their relevant integrality interpretation declared. The supplied point
is a point of the current **relaxation**, not necessarily original feasible.
PR4 lines 287–289 concludes that a full successful pool patch with no other
relaxed products is original feasible. This needs the following explicit
qualification:

> provided every separately required original integrality constraint is
> satisfied.

Equivalently, first conclude feasibility of the original continuous
nonlinear constraints, then separately require original integrality before
calling the point an original MINLP primal solution. This narrows only the
stronger primal conclusion; it does not alter PR1–PR3, the continuous
restricted ceiling, the algorithm or its costs.

An independent exact fixture demonstrates the distinction. Use one pool,
two proportions with unit boxes and simplex, one unit-box outlet, and

```text
q=(1/2,1/2), y=1/2, w=(1/4,1/4), a=1/2,
y<=a, 0<=a<=1, objective 0, cutoff 0, Lcert=0.
```

Let a be an original binary activation currently LP-relaxed, with that
interpretation declared. All affine rows and four planes hold; every path
is already graph-exact. PR1 leaves the pool unchanged and all patch checks
pass. There is no other relaxed product, but the proposed point violates
`a in {0,1}`. An original feasible point exists by taking a=1, so this is a
failure of the claimed point's integer feasibility, not an infeasibility
claim. The independent checker records this boundary separately. The parent
must obtain the second review's coverage of the qualification before
reconciling the corrected scope; this report does not edit the producer.

Selected-q rounding has its own explicit integrality premise in PR4 and is
otherwise correctly scoped. Its presence does not by itself state the
needed condition for unchanged affine-only activations in the stronger
original-primal sentence.

## Costs, encoding and outputs

With dense validated ownership, each raw coefficient affects at most one
pool patch. A timestamped P-slot accumulator therefore initializes/tests
only the actually touched row–pool incidences. Their total is no larger
than the number of raw occurrences. Setup, targets, all P flags and sparse
D records fit `O(H+P)` rational/index work and storage. No repeated full-row
or full-vector scan is hidden per pool. Required rectangle entries total
the listed paths for valid input. Checking the declared rectangle size
against the actual list before allocation handles malformed huge dimensions;
all IDs and duplicates still require their stated validation.

H includes the complete raw model, point, planes, rows and actual expansion
or validation records. Point and lower-proof discovery/validation have their
actual extra costs. Consequently the linear claim is not an unconditional
linear-time acquisition or optimization theorem. Unspecified nonlinear
frontend recognition and unverified source mappings are not covered.

All modified coordinate values can be stored explicitly once, with their
owner. This supports the claimed constant index/rational coordinate lookup
for a supplied selected-pool mask. A full point costs N coordinate output
work; all P full N-vectors cost PN scalars. Neither statement implies
constant bit time or free full raw-row replay. The note does not promise
batched original-row dual or Farkas output.

For bits, a common denominator for explicit raw rationals has at most
linear raw encoding length. Margin sums and each nonzero throughput
numerator have polynomial encoding. Each patch uses a constant-depth
division/product expression; row–pool deltas sum coefficient-times-patch
values. Clearing all nonzero throughput numerators across at most P pools
gives the stated loose `O(H*(Lraw+log(2+H)))` bound for individual reduced
intermediate/row encodings. Total storage also charges the polynomial
number of such entries. Zero throughputs are not divided by; tiny positive
throughputs retain their actual bits. Unions use immutable deltas rather
than recursively compounding repairs. This is polynomial bit work, with
explicit input/output reading, not linear bit work or a conditioning claim.

## Exact checks actually run

From the repository root, all commands below exited zero:

```bash
python3 -B research-20261026-bound-tightening/reviews/inputs/pq-native-repair-r1/check_exact.py > research-20261026-bound-tightening/checks/pq-native-repair-a-r1/frozen-checks.json
cmp research-20261026-bound-tightening/reviews/inputs/pq-native-repair-r1/exact-checks.json research-20261026-bound-tightening/checks/pq-native-repair-a-r1/frozen-checks.json
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-a-r1/independent_check.py > research-20261026-bound-tightening/checks/pq-native-repair-a-r1/independent-check.log
```

The frozen checker exactly reproduced its nine boundary groups, 160
fixtures, 403 singletons, 1,232 subset replays, 605 passing/nested witnesses,
2,190 margin identities, 3,157 minors and 403 economic identities.

The independently written standard-library checker imports no producer
code. It enumerated 244 directly constructed baseline-fiber grid cases,
including 18 zero-throughput cases, and made 976 nested-plane replays with
nontrivial/fixed q boxes and positive/fixed/zero outlet bounds. Its dense-ID
timestamp implementation matched direct raw activity evaluations in 640
coupled-row cases across all four subsets of two pools. Seven explicit
boundaries cover q-only constraints, immutable W bounds, quality rows,
noncomposition, changed q/path costs, additive economics and empty outlets.
An unchanged unrelated relaxed product remained valid but nonphysical.
The separate fractional-activation boundary checks the required correction.
Results are in `independent-results.json` and `independent-check.log`.

Inline standard-library hash commands checked both manifests, every frozen
and live target, and all fourteen source-state identities before and after
review. Focused `cat`, `sed` and `rg` reads inspected the named proof/source
passages. These targeted local checks are finite evidence, not proofs of
general statements, broad experiments or CI results.

## Overlap and strongest baselines

I compared the actual PB RESULTS.md, whose inspected SHA-256 is
`727b67976b0c06692957e45409f00dadf07f3e3aba119863096b14eef739c7ff`.
Under PR0's column consistency, PR1 is exactly PB1Q's proportions-only
canonical patch, including narrowed-q containment. Their margin economics,
sparse affine replay and T5 persistence are shared supporting mathematics,
not two distinct normalization principles. PR explicitly permits empty
outlets and unchanged unrelated direct products, but those scope details
do not establish a second fundamental result. PB's main q+y producer also
handles missing pointwise column consistency; it is broader in that respect
and has a different selected-coordinate set. Its mathematical review does
not approve PR, and this PR review does not approve PB's enlarged contract.

The retained `instance.py:build_pq` supplies the literal stronger-PQ template
with column consistency and capacity RLT, but arbitrary `cpath` can defeat
economic cancellation. The bare named OSiL files' missing column rows cannot
be supplied by their filenames. The PR note appropriately claims a declared
template, not source-file prevalence or a free parser/binding.

Existing objective-benefit T3–T5 and MB1–MB3 provide supplied recourse,
common-witness persistence and the stronger q-only fixed-complement LP.
The earlier adaptive manuscript and October 3 R2–R4 already separate point
acquisition, frozen filtering and all-future protection. Iterated-OBBT §1
provides the nested-family qualification. Retained Alfaki–Haugland and Audet
passages already define source fractions, path flows and alternating LP
producers. Jalilian–Kocuk's rank-one row/column models antecede the margin
normalization. The identified mathematical increment is therefore the narrow
explicit producer/checking interface, with the identical ratio-plus-sparse-
replay baseline retained. Fewer full replays or avoided LP calls do not
establish a practical improvement over that baseline or warm-started LPs.

No result is promoted by this report alone. The required original-integrality
qualification and a second full independent review remain for parent
reconciliation.
