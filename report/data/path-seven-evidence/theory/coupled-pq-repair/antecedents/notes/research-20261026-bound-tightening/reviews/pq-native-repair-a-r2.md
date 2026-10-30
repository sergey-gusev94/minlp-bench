# PQ native repair: independent full review A, round 2

2026-10-26. Reviewer `/root/fit_review_a_new`. **Scoped mathematical pass
for the complete corrected PR0–PR6 package, every helper, PR-X1–PR-X4,
the original-integrality correction, and the stated arithmetic, storage,
encoding and output contracts. No further correction is required.** This
is one fresh full review, not a review confined to the changed sentence.
The parent must reconcile a second independent full r2 review before
promoting the corrected package.

I read both complete frozen r1 reports and REVIEW-RESPONSES.md as requested.
I read no other same-round r2 report or scratch. Earlier PR/PB/SF reviews
and source/value work do not provide this corrected version's coverage.
No publication priority, useful model prevalence, acceptance frequency,
floating-point robustness or solver savings is established by this pass.

## Reviewed version and identities

The complete ten-file target is `inputs/pq-native-repair-r2/`, with the
outer manifest, all eight producer files and both complete prior reviews.
The main RESULTS.md SHA-256 is
`ba1d9fb91ccd6a25c29809a884fc9db151784f69ce22bb2bb326cf71413d7a4c`.
I read all target files. The outer manifest matched every file's hash and
size initially and finally; all corresponding live files matched. The
producer's refreshed inner manifest, renamed `author-manifest.json` by the
outer capture, matched its seven entries. All fourteen source-state hashes
matched initially and finally. Complete evidence is in
`../checks/pq-native-repair-a-r2/{initial,final}-identities.json`.

Important revised-file identities are:

- REVIEW-RESPONSES.md:
  `076607e08129da03d5a0f9ef0571f4561ee4c0e32bf7b6d2df57e1644b307cbe`.
- author-manifest.json:
  `7ff53911bf01636850bbe60d6660d6c4c3e3e0f16a725603c8eb90b8d4981adb`.
- prior-review-a-r1.md:
  `93be8ed0b517bcf893da225d13d6497349c68754954d565ba0eb459bdd60fcca`.
- prior-review-b-r1.md:
  `e3b622fed0902e9e485f234d42d0cfb72c33b905383c4c2e45976287255fd5d9`.

The main-file diff confirms that the only mathematical-text change is
PR4's original-integrality qualification; the header changes review status.
Nevertheless I rechecked the full corrected proof/contract and ran full
meaningful boundaries afresh. The unchanged source audit and verification
record retain their author-time review strings and first-run manifest
history. REVIEW-RESPONSES correctly distinguishes that history from current
version coverage; no earlier pass is silently applied to r2.

Root/topic AGENTS.md and PROGRAM were read. All writes are confined to this
report and `checks/pq-native-repair-a-r2/`. No producer, frozen input or
central ledger was modified. No external source/network, solver call/import,
dependency installation, child agent, project-wide check or CI inspection
was used.

## Fresh coverage by unit

| Unit | Verdict | Obligations independently rechecked in the corrected package |
| --- | --- | --- |
| PR0 | Pass | Original versus path-lift roles, complete pool rectangles, all selected q occurrences, nonnegative finite factor boxes, simplex and column identities, unrelated fixed products, arbitrary affine/RLT/objective rows, exact baseline and same-relaxation lower proof, activation semantics and acquisition/binding exclusions. |
| PR1 | Pass | Positive-throughput ratios, narrowed-box containment, simplex and both margins, precise uniqueness class, zero throughput and empty outlets, new-input graph/natural bounds and separately immutable unary restrictions. |
| PR2 | Pass | Margin invariance, conditional pool-capacity RLT, additive cost recognition/cancellation, direct q/nonseparable costs retained in the actual test, signed and equality terminal-quality deltas. |
| PR3 | Pass | Necessary/sufficient tests for the prescribed point, all bounds and cutoff, q-only/cross-pool rows, repeated/zero/canceling entries, dense-owner timestamp accumulation, zero-change pools and raw-incidence cost. |
| PR4 | Pass, including correction | Exact chosen-union system, no singleton-union inference, compact/full output and indexed lookup, all-future continuous selected-q persistence, lower proof/cutoff scope, selected-q rounding, all-pool primal recovery only with every required original integrality condition. |
| PR5 / PR-X1–X4 | Pass | Every displayed old/new value, fixed-old-q obstruction, old-fiber false rejection, immutable/quality/cost rejection, common-terminal noncomposition, nontrivial boxes, positive outlet lower bounds, zero/empty/tiny throughput and strongest-comparator qualifications. |
| PR6 | Pass | Full raw/source/evaluation accounting, rectangle/ID validation including malformed sizes, all flags and sparse delta storage, actual proof acquisition, full output costs, polynomial encoding and rational/index versus bit/numerical costs. |
| Responses and prior supporting examples | Pass | Both earlier integrality counterexamples, scope narrowing, unchanged continuous claims/checker, historical manifests/status and overlap with PB1Q counted once. |

## Full proof reassessment

The ratio proof uses real numerical premises rather than the PQ name.
For `q in [a,b] subset [0,1]`, `y in [c,d]` and `c>=0`, the two stated
McCormick planes give

```text
wbar >= a*ybar+c*(qbar-a) >= a*ybar,
wbar <= b*ybar+c*(qbar-b) <= b*ybar.
```

Thus every old path is nonnegative, and summation yields `a*F<=m_i<=b*F`.
At F>0, `r_i=m_i/F` lies in its actual narrowed q box. The checked column
identities imply `sum_i m_i=F`, so r is a simplex vector. Its exact products
preserve each row margin and each column. Conversely fixed outlets and
preserved row margin force `q'_i*F=m_i`; uniqueness is precisely in that
class. At F=0 nonnegative outlets vanish and these plane bounds force all
paths zero. Keeping old q is valid, including an empty outlet list. No zero
division or zero-throughput uniqueness is asserted.

Every touched path is graph-exact at its **new** q. It therefore satisfies
the four planes and natural product range on any smaller containing q
box. An old-input fiber is not an immutable restriction after q changes.
Every separately supplied unary W restriction still applies and is checked.
Other direct products contain no selected q; their original values, boxes
and lifts do not change. Their possibly nonphysical values are legitimate
continuous relaxation recourse, but prevent stronger original feasibility
unless their product equations are also satisfied or they are absent.

Margin-only affine functions remain unchanged by summing preserved rows or
columns. The special capacity RLT row changes its right side when q changes;
its separate proof correctly uses the checked premise `F<=C` to derive
`r_i*F<=r_i*C` from `r_i>=0`. Generic RLT rows receive the complete delta
test instead of being declared invariant. Additive path costs cancel exactly
through the preserved margins, subject to no direct q cost. Fixed y costs
do not move. The row/column coefficient identity is sufficient and necessary
for additive path coefficients, with one-row/one-column and empty cases
handled. Arbitrary q/path costs and noninvariant terminal-quality values
must be checked and are included in PR3.

For each listed fixed row the patched activity is exactly `t_r+D_rl`;
for a union it is `t_r+sum_selected D_rl`. Disjoint ownership applies to
q/W coordinates, not to rows. Therefore no bound on row degree, number of
qualities or cross-pool coupling is needed for the prescribed-point test.
Fixed variable bounds and objective cutoff are included as rows. Constants
only affect the baseline, untouched rows remain checked, and all repeated
terms are accumulated before testing their pool contribution. These facts
prove exact feasibility for this family, not completeness for another
repair or a cheap optimal subset selection method. Zero-throughput patches
have zero differences and pass under the validated-baseline premise.

For a passing selected set, fix precisely its q coordinates to their
proposed values. This smallest comparison box keeps every touched product
exact and every other envelope unchanged. Fixed rows, immutable bounds and
the checked cutoff remain satisfied. Lifted nesting gives the same witness
in every containing selected-q box; a relaxation-sound endpoint update
retains its projection. Induction proves PR4.2 for arbitrarily many permitted
updates. The uncut L convention is consistent because a witness at value
at most U makes adding the cutoff leave the minimum unchanged. Lcert still
must bound the same current relaxation. A nonphysical relaxation witness
does not certify arbitrary original-valid deductions, new cuts, changed
complement/path bounds or regenerated RLT; those lie outside the contract.
Equality at U or at a pruning threshold is not a strict nonpruning claim.

## Original-integrality correction and both prior examples

The r2 sentence now explicitly requires every separately required original
integrality constraint before claiming original feasibility. It also states
that an LP-relaxed activation does not satisfy that condition automatically.
This exactly resolves the r1 objection. It does not prohibit fractional
activations in the supplied continuous relaxation witness, and does not
alter PR4.2's continuous selected-q ceiling. Selected-q integer rounding
retains its separate integral-witness requirement.

I independently checked both earlier examples from their complete frozen
reports, without reading their prior scratch or any other r2 work:

- Review A's one-outlet point has `q=(1/2,1/2)`, `y=1/2`,
  `w=(1/4,1/4)` and binary-original activation `a=1/2` under LP relaxation,
  with gate `y<=a`, objective/cutoff zero. The full PQ patch is already
  graph-exact and feasible but the unchanged a is fractional.
- Review B's stronger example appends `y1+y2=1` and `y1+y2<=2*a` to
  PR-X1, uses `a=1/2`, objective min a and cutoff one. The ratio changes q
  to `(3/10,7/10)` and W to the stated rank-one matrix while preserving
  y and a. The two rows give the same-relaxation lower proof `a>=1/2`.
  All current continuous conditions pass. Taking a=1 gives an original
  binary-feasible point, and the binary original optimum is one.

Both show that graph recovery alone is insufficient. Under the corrected
statement the fractional point remains a valid continuous certificate and
fails only the explicitly separate original-integrality premise. The same
graph-exact point with a=1 meets that premise and is an original primal
point. The response's claim that this is a scope correction, with no proposal,
cost or continuous-ceiling change, is accurate.

## Arithmetic, storage, encoding and boundary audit

Every valid coordinate has one patch owner or is unchanged. Each raw
coefficient is processed once into the baseline and at most one pool delta.
Timestamped dense-owner accumulation initializes/tests only touched pairs;
each pair charges to an actual raw occurrence. This proves the claimed
`O(H+P)` rational/index work and stored records for the prescribed all-pool
flags. Cancellations save neither input reading nor duplicate processing.
All rectangle slots total the declared paths for valid input. Comparing
required size with actual path count before allocation prevents malformed
huge dimensions from hiding an enormous allocation. Dense ID, owner and
duplicate checks remain real input validation work.

H includes the full raw model, baseline, explicit planes, identity/occurrence
records and actual expansion/evaluation incidences. Additional frontend
recognition and point/lower-proof discovery/validation have their actual
costs. No residual LP or flow solve is hidden in a patch. Explicit stored
values and a pool-selection mask give constant index/rational coordinate
access. A full point needs N output coordinates; P full vectors cost PN
scalars. Full raw-row replay and output encodings are not free consequences
of the compact result. No batched dual or Farkas output is claimed.

For exact bits, clear raw rational denominators with a common denominator
of `O(Lraw)` bits. Each margin/throughput numerator has polynomial length;
the ratios divide such numerators, and target/difference expressions have
constant algebraic depth. A row delta uses coefficient-times-difference
sums. A common denominator involving the at-most-P nonzero throughput
numerators and a fixed power of the raw denominator gives the loose
`O(H*(Lraw+log(2+H)))` bound for individual reduced intermediate encodings.
There are only the counted number of entries; immutable-union queries do
not compound outputs back into the next query. This suffices for polynomial
bit work/storage, with actual input/output bits charged. Tiny positive F
does not provide numerical conditioning or linear bit time.

PR-X1's displayed margins are `(3/10,7/10)` and the first new path is
`27/100`, outside the old upper fiber `1/5`. Fixed old q cannot meet the
first row total `3/10`. PR-X2's immutable bound and terminal cap both
allow only `1/5`, and its direct path cost increases by `7/100`. PR-X3's
activities are `2/5`, `47/100`, `54/100`; its physical cap is
`(9/5)*(5/18)=1/2`. Each singleton passes while the union fails. PR-X4's
nontrivial boxes, positive lower y bounds and zero/empty/tiny cases respect
their numerical premises. None proves usefulness, hardness or solver speed.

## Actual targeted revalidation

All following commands ran from the repository root and exited zero:

```bash
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-a-r2/check_identities.py initial
python3 -B research-20261026-bound-tightening/reviews/inputs/pq-native-repair-r2/check_exact.py > research-20261026-bound-tightening/checks/pq-native-repair-a-r2/frozen-checks.json
cmp research-20261026-bound-tightening/reviews/inputs/pq-native-repair-r2/exact-checks.json research-20261026-bound-tightening/checks/pq-native-repair-a-r2/frozen-checks.json
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-a-r2/independent_check.py > research-20261026-bound-tightening/checks/pq-native-repair-a-r2/independent-check.log
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-a-r2/check_identities.py final
```

The frozen checker reproduced its saved output exactly: nine boundary
groups, 160 fixtures, 403 singleton patches, 1,232 subset replays, 605
passing nested witnesses, 2,190 margin identities, 3,157 minors and 403
economic identities. Its code and scope were read again; its full-point
replay shares the proposal function, so this is useful finite evidence,
not an independent asymptotic implementation proof.

The review-owned checker imports no producer code. I copied my earlier
independent checker into the r2-owned directory, reexamined it and added
fresh cases for the corrected full-primal condition and tiny throughput.
It freshly passed 244 baseline-fiber grid cases with 18 zero-throughput
cases, 976 nested-plane replays, 640 timestamped-versus-direct coupled-row
evaluations, four joint sets and seven explicit q/bound/quality/cost/empty
boundaries. An unrelated relaxed product remained feasible and nonphysical.
The fractional activation boundary and two min-a gate cases distinguish
continuous validity from corrected original feasibility. Three additional
throughputs with 3-, 150- and 311-bit power-of-two denominators passed
exact fixed-q-box graph replay. Counts are in `independent-results.json`.
These reruns revalidate the full contract and meaningful boundaries; the
review does not rely solely on the prior round's verdict or the prose diff.

Focused complete-file `cat`/`sed` reads covered the corrected target, both
prior reports and responses. One combined tool output was truncated; the
complete prior B report and supporting notes were then read in bounded
chunks. The `diff -u` inspection bound the actual correction. No conclusion
was drawn from missing/truncated output. All checks were targeted and local;
no project-wide or CI result is asserted.

## Sources, overlap and remaining value limits

The fourteen source identities remain stable. The actual current-study
T3/T5 and MB statements, earlier adaptive certificate/protected-box results,
October 3 R2–R4 and iterated-OBBT setting/monotonicity support the same
scope distinctions. The literal stronger-PQ `instance.py:build_pq` supplies
simplex, column, capacity-RLT and quality/economic templates, but was read
as text rather than imported. Arbitrary cpath overrides require actual
objective checking. Neither source filenames nor historical numerical
campaign points supply the declared current exact input binding.

Retained Alfaki–Haugland and Audet passages already define source fractions,
path variables and fixed-group/alternating LP producers. Retained
Jalilian–Kocuk and Dey–Kocuk–Santana identify rank-one pooling models with
row/column constraints and stronger relaxations. Missing formula images or
a bounded local search do not establish absence or priority. The complete
MB q-only LP can change margins and find witnesses this prescribed producer
misses; identical ratio-plus-sparse-replay code is the strongest comparator
using precisely the same supplied information.

PR1 is PB1Q's same proportions-only canonical patch under checked column
consistency, including narrowed-q containment, margin economics, sparse
row deltas and T5 persistence. That overlap counts once as supporting
mathematics. PR's empty outlets/fixed extra-product scope does not create
a second normalization principle. PB's main q+y producer removes the
column-consistency point premise and selects different coordinates; this
review does not approve that separate enlarged contract or imply dominance
between all their witness classes.

The surviving useful PR claim is a declared, fully checked point producer
and sparse all-pool interface. No retained-model point, useful frequency,
small certified gap, numerical implementation advantage, publication
priority or solver improvement is established. These objections remain
after the corrected package passes mathematical review.
