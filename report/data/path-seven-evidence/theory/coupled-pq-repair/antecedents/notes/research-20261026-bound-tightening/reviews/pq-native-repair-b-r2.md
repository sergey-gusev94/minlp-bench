# Native PQ margin repair: independent full review B, round 2

2026-10-26. Reviewer `/root/cost_review_b_new`, independent nonauthor review.
**Verdict: scoped mathematical pass for the complete corrected PR0--PR6,
PR-X1--X4, and all supporting algorithms, proofs, examples and cost claims.**
No required correction remains. This is a fresh full review, not approval
of only the integrality edit or an automatic transfer of the r1 verdict.
The parent still must reconcile a distinct second full r2 review.

The pass establishes neither publication priority, useful model prevalence,
pass frequency, numerical robustness, nor net solver savings. The identical
ratio-plus-sparse-replay baseline and PB1Q overlap remain material.

## Frozen version and complete reading

The target is `inputs/pq-native-repair-r2/manifest.json`, covering ten files:
eight producer files, including the renamed `author-manifest.json` and
REVIEW-RESPONSES.md, plus both complete prior r1 reports. I read the entire
corrected RESULTS.md, LOCAL-AUDIT.md, VERIFICATION.md, checker, evidence,
source-state, both manifests, response, and both full prior reports. An
initial combined prior-report display was truncated; the affected B report
was reread in bounded ranges. No conclusion uses missing output.

Main-file SHA-256:
`ba1d9fb91ccd6a25c29809a884fc9db151784f69ce22bb2bb326cf71413d7a4c`.
Response SHA-256:
`076607e08129da03d5a0f9ef0571f4561ee4c0e32bf7b6d2df57e1644b307cbe`.
Renamed author-manifest SHA-256:
`7ff53911bf01636850bbe60d6660d6c4c3e3e0f16a725603c8eb90b8d4981adb`.
Prior reports have SHA-256
`93be8ed0b517bcf893da225d13d6497349c68754954d565ba0eb459bdd60fcca`
and `e3b622fed0902e9e485f234d42d0cfb72c33b905383c4c2e45976287255fd5d9`.

All ten outer entries, sizes and live counterparts match initially and
finally. All seven internal author-manifest bindings and fourteen recorded
source identities match. Complete hash records, including two extra PB
comparison files, are in `../checks/pq-native-repair-b-r2/`. Root/topic
AGENTS.md, PROGRAM.md and the topic assessment remain the scope boundary.
I read no sibling same-round r2 report or scratch and made no producer,
frozen-package or central-ledger edits.

## Full claim coverage

| Unit | Verdict | Freshly reviewed obligations |
| --- | --- | --- |
| PR0 | Pass | Declared original/lift roles, complete owner rectangles, q/column identities, all product occurrences, untouched extra products, all affine/RLT/unary/objective rows, actual current-point and same-relaxation lower proof, finite indexed input and unsupported models. |
| PR1 | Pass | Nonnegative paths, throughput ratio, actual narrowed-q boxes, simplex, both margins, positive-flow uniqueness, zero throughput, empty outlets, graph validity on new/smaller boxes and independent path restrictions. |
| PR2 | Pass | Exact margin invariance, conditional capacity RLT, additive path economics and recognition, changed direct q/arbitrary path costs, quality and equality deltas. |
| PR3 | Pass | Complete prescribed singleton acceptance, raw row/pool deltas, bounds/cutoff, arbitrary coupling and repetition, cancellation, timestamp cost, baseline and zero-flow conventions. |
| PR4 | Pass with corrected scope | Exact chosen-union system, noncomposition, compact/full output and lookup, all-future continuous restricted ceilings, lower proof/cutoff and changed-row limits, selected rounding and every original integrality condition for original primal recovery. |
| PR5 / PR-X1--X4 | Pass | Every displayed old/new entry, fiber-versus-immutable-bound distinction, fixed-old-q obstruction, quality/economic rejection, common-terminal union failure, tightened/degenerate/empty/tiny-flow boundaries and strongest comparators. |
| PR6 | Pass | Full raw input/evaluation/rectangle/ID work, malformed-size handling, all records/flags/deltas/output, acquisition and proof checking, rational versus bit complexity, immutable query encoding and numerical limits. |
| Prior findings/responses and source interpretation | Pass | Both activation objections are resolved; earlier mathematical scope and all practical/novelty objections remain; overlapping PB normalization/delta mathematics counts once. |

## Independent mathematical assessment

For q in `[a,b] subset [0,1]`, y in `[c,d]` with `c>=0`, the relevant
planes yield `a*ybar<=Wbar<=b*ybar`: the extra terms are respectively
`c*(qbar-a)>=0` and `c*(qbar-b)<=0`. Summing over outlets and dividing
by positive F places each ratio inside its actual q bounds. Column
consistency identifies total path mass with F, so the ratios sum to one.
The outer product preserves row totals because `r_i F=m_i` and column
totals because `sum r_i=1`. Conversely every graph-exact matrix at those
fixed outlets and row totals must satisfy `q'_i F=m_i`. Thus uniqueness
is exactly the stated positive-throughput class, not all MB proposals.

If F is zero, nonnegative outlets vanish; the same inequalities force
every old path to zero. The unchanged old q remains an in-box simplex.
An empty outlet list follows this branch without division. Fixed q boxes
also behave correctly: the planes already enforce graph exactness for
that q, so the ratio cannot leave it. A new graph product satisfies all
four planes and natural product ranges on any containing selected-q box.
It may leave its old-input fiber, while every separately supplied unary
path restriction remains mandatory. Extra declared products without q
factors keep their original inputs, lifts and box data and are therefore
unaffected by the restricted rebuild.

Any affine margin function keeps its value. For capacity RLT the claim is
different and explicitly conditional: its new inequality is
`F*r_i<=C*r_i`, valid from `F<=C` and `r_i>=0`. Generic RLT is not dropped.
Additive path coefficients give exactly `sum alpha_i*m_i+sum beta_j*y_j`.
The one-base-row/column test characterizes that coefficient form, including
one-source/one-outlet matrices; empty matrices contribute zero. Direct q
costs and arbitrary path coefficients instead require their actual delta.
Terminal quality need not be preserved despite both margins being fixed.

For every fixed affine row, linearity gives exactly `t_r+D_rl` at one
patch and `t_r+sum_selected D_rl` at a union. Ownership makes supports
disjoint; it makes no independence assumption on rows. Bounds and cutoff
as rows, together with graph-valid changed products and checked unchanged
products, cover every declared constraint. Thus acceptance is exact for
the prescribed complete points only. A rejected point may have another
movable-block repair. Repeated entries must be accumulated before the
row/pool test; canceling deltas do not remove raw reading work.

The same superposition gives the binary subset system, not an inexpensive
selection optimizer. A separately checked union is necessary. Compact
output retains the baseline, owner, patch value and selected-pool mask;
this supports the stated constant rational/index coordinate lookup. It
does not serialize P complete vectors for free. One full vector costs
N scalar outputs and P full vectors cost PN.

For an accepted set, all touched products are exact at the new original
input. On the smallest comparison box fixing selected q to those values,
the same point is feasible; unchanged envelopes and every fixed row remain
valid. Lifted nesting extends it to every containing comparison box.
Each permitted relaxation-sound cutoff update retains its projection;
induction therefore proves PR4.2 for arbitrary finite prefixes. Lower
`Lcert` must concern this same initial uncut relaxation. A cutoff-feasible
point guarantees that imposing U does not change that relaxation's
minimum. A cutoff equality is feasibility, not strict nonpruning. New cuts,
changed/regenerated rows, other bound changes, branching, complement
changes and additional integer deductions require new evidence.

The positive all-pool original-primal statement is now correct: exactify
all PQ products, exclude any other relaxed products, and separately satisfy
all original integrality. Then the declared affine/box/product system is
the original model at that point. LP-relaxed activations alone establish
only the continuous relaxation witness. Selected-q rounding still requires
integral retained q; this is separate from unchanged-coordinate integrality.
At a matching certified value a fully original-feasible point also solves
the node objective, a stronger baseline than merely a zero ceiling.

### Complete costs and encoding

Dense validated IDs permit direct ownership and row-local timestamps.
Each distinct touched row/pool pair has a raw occurrence, bounding all
pair initialization/tests and D records by H. Computing margins, targets,
differences, baseline activities, all flags and patches is linear in
the full input. There is no repeated complete model scan per pool and
no hidden LP/flow engine. Full source expansion, naming and exact
point/lower-certificate acquisition retain their actual costs.

For valid rectangles the required entry slots total the supplied path
count. Comparing required dimensions against the actual list before
allocation avoids a malformed huge-dimension allocation. Empty outlets
still cost their q/simplex/pool/output records. Counting raw zeros,
repetitions and cancellation before simplification is essential. One
chosen union is a sparse multiply plus mask; full vector and actual
certificate encodings remain separate.

Let a raw common denominator have `O(Lraw)` bits. Each margin/throughput
is a sum of raw rationals and has polynomial numerator length. A ratio
divides margin and throughput numerators. A graph target or coordinate
difference has a fixed power of the raw denominator and one pool
throughput numerator; coefficient-weighted row terms add only a fixed
power. Clearing at most P throughput numerators gives the loose
`O(H*(Lraw+log(2+H)))` encoding bound, including rational intermediates
up to fixed constants. Unions select subsets of immutable deltas rather
than compound earlier queries. Reduced exact arithmetic therefore has
polynomial bit cost/storage with actual reading/output charged. This is
not linear bit time or a small-throughput conditioning guarantee.

### Examples and prior-round reconciliation

I recomputed PR-X1's old fibers and both margin vectors. The new first
entry is `27/100`, beyond the old `1/5`; the old graph row sum is `1/5`
instead of `3/10`. PR-X2's unary/quality cap is exactly `1/5`, and its
path-cost increment is `7/100`. PR-X3's shared activities are `2/5`,
`47/100`, and `54/100`, and its quality cap is `(9/5)*(5/18)=1/2`.
The zero/empty and positive-lower-bound cases are consistent with PR1.
The 150-bit positive-throughput test asserts exact arithmetic only.

Both full r1 reports found the same omitted integrality condition. Their
examples are independently valid: A's graph-exact half-unit outlet with
fractional activation and B's changed-q PR-X1 with `sum y=1<=2*b`,
`b=1/2`, both satisfy the continuous premises. Neither satisfies original
binary feasibility. The r2 proviso excludes both from the original-primal
conclusion while retaining their valid continuous ceilings. Taking the
activation integral yields original feasibility if no other products
remain relaxed. An unchanged unrelated product can be relaxation-valid
and nonphysical; r2 correctly excludes that case from full primal recovery.
The response accurately reports the correction and introduces no new
unreviewed algorithm. Historical author-time 0/2 evidence is explicitly
distinguished from current version coverage.

## Local-source and value assessment

I rechecked the actual T5 and MB1--MB3 statements/proofs and PB1Q/PB3
passages. PR's q-only proposal is exactly PB1Q under column consistency;
their margin economics and sparse row/pool algebra are shared supporting
mathematics and count once. PB's main q+y proposal has different premises
and selected coordinates. PR's empty-outlet and unchanged-extra-product
details do not establish another normalization principle. Neither one's
review status is a premise for this independent proof.

Final `paper-adaptive-obbt/sections/certificates.tex`, Objective ceiling
and `sec:cert-cost`, already supplies persistent witness values and
discovery-versus-checking. October 3 remaining-benefit R1--R4 and the
iterated-OBBT setting/operator supply lifted nesting, current versus later
filtering, cutoff/integer scope and monotonicity. Their actual source
identities remain unchanged. T5 already optimizes a fixed-input witness;
MB's q-only LP optimizes a larger fixed-complement proposal class. PR
avoids that solve for this narrow explicit family, not for every repair.

The retained `instance.py:build_pq` template explicitly includes columns,
simplex, capacity RLT and the stated default additive path cost; `cpath`
can override it. `gen_points.py:lp_step` already supplies alternating LP
producers. The files were read, not imported into a solver environment.
Retained Alfaki--Haugland Section 4.1, pp. 903--904, defines source ratios,
paths and column/capacity strengthening. Audet Section 2.2 and alternating
methods establish the fixed-group polyhedral baseline. Dey--Kocuk--Santana
and Jalilian--Kocuk's rank-one pooling/margin discussions antecede the
matrix structure; formula-image gaps establish no absence of matching
algorithms. These unchanged local source comparisons remain substantive.

Missing raw column rows in named files do not prove PR0 applicability at
an arbitrary relaxation point. This package requires the actual declared
rows, owner binding and checked point. No raw-file feature count supplies
a useful point, gap or pass frequency. Ratios plus native sparse replay
are the strongest identical-information baseline. Quality/path cuts may
reject most proposals, and a large supplied gap remains a large allowance.
No novelty or practical-value objection is resolved by this proof pass.

## Targeted commands and results

From the repository root, all following targeted commands exited zero:

```sh
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-b-r2/check_identities.py initial
python3 -B research-20261026-bound-tightening/reviews/inputs/pq-native-repair-r2/check_exact.py > research-20261026-bound-tightening/checks/pq-native-repair-b-r2/author-replay.json
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-b-r1/check_review.py > research-20261026-bound-tightening/checks/pq-native-repair-b-r2/full-review-replay.json
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-b-r2/check_boundaries.py > research-20261026-bound-tightening/checks/pq-native-repair-b-r2/boundaries.json
cmp research-20261026-bound-tightening/reviews/inputs/pq-native-repair-r2/exact-checks.json research-20261026-bound-tightening/checks/pq-native-repair-b-r2/author-replay.json
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-b-r2/check_identities.py final
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-b-r2/check_identities.py closeout
cmp research-20261026-bound-tightening/checks/pq-native-repair-b-r2/initial-identities.json research-20261026-bound-tightening/checks/pq-native-repair-b-r2/closeout-identities.json
```

The identity helper was copied into this review's scratch with its frozen
target changed to r2. No original helper was edited. This review report
was published from its scratch draft using exclusive creation,
preserving any potentially concurrent report. The complete frozen
checker reproduces all recorded counts: 160 fixtures, 403 singletons,
1,232 subset replays, 605 nested passing witnesses, 2,190 margin identities,
3,157 rank minors, 403 economic equalities and nine boundary groups.
The independent full arithmetic replay supplies 969 tightened-box current
points, 504 changed q vectors, nine zero-throughput points and 2,560
five-pool raw-row decisions. This rereplay is supporting finite evidence,
not a substitute for the fresh full proof review above.

Fresh independently written r2 probes check both previous activation
examples over fractional/integral activation and additional unchanged
integer values (30 cases), an unchanged nonphysical extra product,
160 graph-plane checks through forty nested box prefixes, 40 actual
timestamped subset-row activities, 152 mask-based coordinate lookups,
and empty/zero/one-source branches. They import no producer code. Finite
tests do not establish asymptotic allocation/bit cost, parser/adapter
completeness, numerical safety, useful pass frequency or runtime savings.

Only this report and `checks/pq-native-repair-b-r2/` were written. No
network/external research, dependency installation, solver invocation,
subagent, project-wide verification or CI status/log inspection was used.
