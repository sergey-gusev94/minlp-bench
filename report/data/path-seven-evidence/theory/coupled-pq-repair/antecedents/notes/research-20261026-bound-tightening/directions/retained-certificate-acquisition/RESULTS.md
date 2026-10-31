# Exact certificate acquisition on one retained PQ instance

2026-10-26. **RC0--RC6 and every supporting factual or mathematical claim
have two independent full passes for frozen r1 and parent version
reconciliation.** See `../../reviews/ACCEPTED.md` for exact coverage;
author-time 0/2 records below are historical. This is one bounded
model/certificate investigation, not a benchmark campaign, solver-speed
claim or publication-priority result. All row and variable indices below
are zero-based OSiL indices; displayed x/e suffixes differ.

The useful new evidence is a fully specified exact primal/lower-certificate
pair for the retained `pooling_adhya2pq.osil`, with a genuine residual
original/relaxation gap. On this point one canonical whole-pool repair
passes at the exact LP optimum; the other fails. The successful pool's
old proportions have product residuals, so its proposal is not merely
reusing an already exact baseline pool. Its cost preservation still has an
elementary explanation: only one source has positive path mass in that pool.

The certificates and points here were **newly constructed from the retained
raw model** using bounded rational basis and interval algebra. Historical
numerical SCIP bounds are not being reclassified as proofs. The retained
numerical incumbents guide one rational proposal, not its verification.

## RC0. Retained evidence and its missing fields

The model is
`research-20261002-convexification/experiments/campaign-v1/snapshot/original-osil/pooling_adhya2pq.osil`,
SHA-256 `f56e0798ae4f647edb84702cf6abfc1dd84cda514bcf81a693ae21d6c0acb9ed`.
Its hash agrees with the campaign's source manifest and case metadata.
Its 33 coordinates are continuous with finite boxes. Twenty named path
coordinates W have distinct direct definitions `W=q*y`; their two pool
tables are complete 2x4 and 3x4 rectangles. There are 37 other affine rows.

Exactly eight matching run JSON files, four full and four root records,
were inspected. Each has 33 numerical `original_values`, scalar numerical
primal/dual/root-dual fields and a tolerance-based original-model check.
Their top-level fields do not supply a global termwise-LP primal or global
row multiplier vector, nor an exact current-box/generated-LP binding.
Their explicit bound status says the SCIP bounds are numerical and only
added rows have exact support certificates. Local added-cut support
certificates are not a global relaxation dual vector.

The exact binary64 interpretations of all eight vectors fail at least one
original feasibility check. Five include negative bound violations; the
other three also fail exact original product/row identities. For example
the baseline full vector has negative fields at indices
2,7,15,19,21,22,23,24. The reported tolerance passes therefore cannot be
used as exact rational feasibility proofs. This does not contradict their
stated numerical tolerance or invalidate the historical experiments.

`acquisition.json` records every inspected run path/hash, field list,
negative-bound indices and exact-check count. These checks do not evaluate
CI, duplicate the campaign or certify historical SCIP internals. The
serialized campaign model uses binary64 coefficient encodings; its hash
differs from the raw decimal OSiL hash. The new proofs use exact decimal
rationals from the bound raw file, not an unverified equality between those
numeric and exact relaxations.

## RC1. Declared exact relaxation and direct raw-row lower certificate

Let q be raw coordinates 0..4, outlets y be 5..12, and path lifts W be
13..32. Pool P has sources 0,1 and pool Q sources 2,3,4. Terminals A,B,C,D
have capacities 10,25,30,10. Source i's four path fields are `13+4*i+j`,
and pool P/Q outlet j is `5+j`/`9+j` respectively.

Use the original finite coordinate boxes, all 37 raw affine rows, and all
80 McCormick planes replacing the 20 defining nonlinear equalities. This
raw termwise LP has 117 rows. For the primary declared strengthened LP add
eight explicit column equalities `sum_i W_ilj=y_lj` and five pool-capacity
RLT rows `sum_j W_ilj <= 75*q_il`. There are exactly 130 affine rows before
the cutoff, with coordinate boxes kept separately. `relaxation.json`
contains their complete exact sparse coefficients and names. Every added
row is valid for the raw original model: column equalities use its simplex,
and the RLT row is `q_il*sum_j y_lj <=75*q_il` under graph equalities and
the raw pool-throughput bound. No additional hull or solver cuts are included.

The four terminals' path vectors are ordered by sources 0..4. Denote raw
upper rows by `A_r*z<=b_r`. All objective coefficients outside W vanish.
The following nonnegative raw upper-row multipliers suffice:

| Terminal | Capacity row and multiplier | Nonzero quality-row multipliers |
|---|---|---|
| A | none | 13:528/31, 14:1540/31, 16:67/31 |
| B | 8:469/23 | 18:87/23, 20:335/23 |
| C | none | 23:62/7, 26:80/7, 28:37/7 |
| D | 10:13/2 | 29:5/6, 34:1/6 |

The exact residual `r=c+sum lambda_r*A_r` is zero on q/y and has these
five path entries at each terminal:

| Terminal | Residual by source 0,1,2,3,4 |
|---|---|
| A | (0,1323/31,0,0,1498/31) |
| B | (49/46,0,0,0,599/230) |
| C | (0,93/7,220/7,0,0) |
| D | (7/3,0,0,37/6,0) |

All coordinates have lower bound zero. Hence the directly checked identity

```
v(z)-L = sum_v r_v*z_v + sum_r lambda_r*(b_r-A_r*z),
L = -25*(469/23)-10*(13/2) = -13220/23              (RC1.1)
```

has a nonnegative right side at every point satisfying those raw affine
rows and boxes. Thus L is a lower bound for both declared LPs, their fixed
objective-cutoff versions when nonempty, and the original model. No row
stationarity or multiplier value has been inferred from a printed numerical
dual bound. This is the classical residual-corrected Lagrangian box proof;
here its entire coefficient identity is checked exactly on raw data.

For A and C their individual certificate lower value is zero, while all
five path cost coefficients are strictly negative. The same identity says
`c_j*W_j>=0`; nonnegative W and negative costs make any nonzero W impossible.
Thus all A/C paths vanish at every raw affine feasible point, not merely
at the candidate. Original products then force its physical outlets to zero.
The bare LP need not force the unlinked outlet y fields to zero; our chosen
LP point sets them zero and the strengthened column rows enforce that.

## RC2. Exact attaining LP primal

Take these q and outlet coordinates:

```
qP=(1/4,3/4), qQ=(28/69,6/23,1/3),
yP=(0,300/23,0,5), yQ=(0,275/23,0,5).
```

All A/C path entries vanish. At the two other terminals set

```
W_B=(0,300/23,125/23,150/23,0),
W_D=(0,5,5/3,0,10/3).                               (RC2.1)
```

The complete 33-field vector in acquisition.json is checked against every
original box, all 130 declared LP rows and the cutoff specified in RC3.
Its value is exactly L. Together with RC1 this proves the optimum of both
declared LPs equals L. It is not an assertion about a SCIP root relaxation
that may contain other rows or different bounds.

The q choices are constructive, not guessed from an LP primal field. With
unit q boxes and a fixed y in [0,D_j], its four planes and column identities
reduce to the source interval requirements

```
q_i >= max_j W_ij/D_j,
q_i <= min_j (W_ij-y_lj+D_j)/D_j.                    (RC2.2)
```

The W<=y and W>=0 sides are checked directly. Pool P's lower q vector is
(0,12/23), upper (11/23,1); (1/4,3/4) is within it. Pool Q's lower is
(5/23,6/23,1/3), upper (2/3,1/2,12/23); adding its remaining mass to the
first lower entry gives the stated qQ. Both vectors sum to one. Added RLT
and every raw capacity/quality row are then replayed, not assumed from
these interval checks.

Pool P's old products are not exact: its first source has q=1/4 and
positive B/D outlets but zero W. Pool Q also has nonzero product residuals.
No original-feasible baseline or zero objective gap has been smuggled into
this LP point.

## RC3. Newly reconstructed exact original incumbent and cutoff

The retained near-optimal original vectors suggest nearby proportions.
Choose **new exact rational values**

```
qP=(13819/50000,36181/50000),
qQ=(0,31949/50000,18051/50000).
```

Set A/C outlets zero. At B set yP=3542350/184409 and
yQ=1067875/184409, summing to 25. At D set yP=72204/8929 and
yQ=17086/8929, summing to 10. Define every W as the exact product q*y.
All original boxes and affine rows pass exactly, as do the added column/RLT
rows. This is an original nonlinear feasible point, not just a numeric
tolerance check. Its cost supplies the genuine incumbent cutoff

```
U = -45264772172260759/82329398050000
  = approximately -549.8008396074.                    (RC3.1)
```

These outlet fractions come from one-dimensional interval algebra at the
specified fixed q values. For each terminal take total flow equal to its
capacity D and write yQ=D-yP. Every one of its six quality rows becomes
one affine inequality in yP; intersect the resulting interval with [0,D].
The intervals are nonempty. Selecting the appropriate endpoint for the
one-dimensional affine objective gives the displayed values. The checker
records both endpoints, then independently replays all original rows and
graph equalities. It does not assume a rounded complete campaign vector
remains feasible, and claims no original optimality for this new incumbent.

## RC4. A certified nonzero original gap, including a quantitative bound

The lower certificate also proves a strict gap on this actual retained
model. At LP value L, every priced slack in (RC1.1) vanishes. For B this
fixes total flow25, rows18/20 to equality and sources0/4 to zero. For D it
fixes total10, rows29/34 to equality and sources0/3 to zero. The corresponding
five-by-five coefficient matrices are nonsingular, giving exactly (RC2.1).
In pool Q, B uses source3 positively and source4 not at all, while D uses
source4 positively and source3 not at all. Those two columns cannot be
rank one. Original q*y products therefore cannot attain L.

More strongly, every original feasible point has

```
v > L+6 = -13082/23 = approximately -568.7826086957.   (RC4.1)
```

Here is a complete quantitative proof. Let epsilon=v-L>=0. The contribution
of each terminal to (RC1.1) is nonnegative and at most epsilon. For B write
its five coordinates as x0..x4 and its optimal vector as x*. Form M_B with
rows: all ones, raw quality18, raw quality20, unit source0, unit source4.
Then

```
M_B*(x-x*)=(-t,-s18,-s20,x0,x4),
prices_B=(469/23,87/23,335/23,49/46,599/230),
```

where every t/s/source entry is nonnegative and the corresponding weighted
sum is that terminal's gap contribution. For any row k of M_B inverse,
`|xk-x*k| <= max_j |(M_B^-1)_kj|/price_j * epsilon`.
The source3 inverse row is

```
(6/23,-11/23,-45/23,-25/46,7/230),
max ratio = 25/49.
```

For D use total, quality29, quality34, unit source0, unit source3 rows.
Its prices are `(13/2,5/6,1/6,7/3,37/6)`. Its source4 inverse row is
`(1/3,-1/3,0,-1,-1/3)`, with maximum absolute coefficient/price3/7.
Both complete inverses and exact products with their matrices are replayed
in the checker. The residual prices separately give the small-coordinate
bounds below:

```
W_3QB >= 150/23-(25/49)*epsilon,
W_4QD >= 10/3-(3/7)*epsilon,
W_3QD <= (6/37)*epsilon,
W_4QB <= (230/599)*epsilon.                           (RC4.2)
```

If epsilon<=6, the first two lower bounds are positive and their product
is at least 20800/7889. The last two upper bounds have product at most
49680/22163. The former exceeds the latter by
69064880/174843907>0. But graph products in pool Q require exactly
`W_3QB*W_4QD=W_3QD*W_4QB`. This contradiction proves (RC4.1).
No numerical original optimum or positive difference between two reported
bounds is used as a gap proof. This conservative bound is weaker than the
historical numerical values; it is included only as exact residual-gap
evidence for the screening example.

## RC5. Actual PB proposals, ER comparisons and their meaning

Run the PB margin-preserving canonical producer on the RC2 point. Column
consistency already holds in this declared LP, so full q+y production also
has the q-only specialization.

| Candidate pool | Canonical q | Changed fields | Exact result |
|---|---|---|---|
| P | (0,1) | q0,q1 only; no W or outlet change | PASS, value L |
| Q | (49/117,5/13,23/117) | q and W; outlets unchanged | FAIL: row20 activity170/117>0 and row29 activity200/39>0 |

Each proposal is checked on all 130 rows, boxes and U. Pool P's patch
removes all its product residuals while leaving pool Q's nonphysical
matrix and the exact objective L. All original data and the lower proof
remain fixed. Consequently it is a common witness for all containing
McCormick rebuilds when only P's q/y bounds are changed. Induction through
relaxation-sound endpoint updates retains that witness. Nested relaxation
validity gives, at every finite future prefix in this declared class,

```
L(C_t)=L,
```

despite the original objective gap strictly exceeding 6. This is PB/T5
persistence applied to a newly acquired point, not a new protection theorem.
It excludes branching, new cuts, changed pool Q bounds, tightened W bounds,
regenerated stronger hulls and unsupported integer deductions. Fixed
column/RLT rows are retained exactly as declared. A rejected Q canonical
proposal is not a proof that OBBT on Q is profitable or that no other
partial repair exists.

At the **old** complete input vector, no full-pool-P exactification can
attain value L: the unique optimal W has source0P zero and source1P equal
to positive P outlets, inconsistent with old qP=(1/4,3/4). Thus this
proposal makes a strict zero-ceiling discovery improvement over retaining
that one old input for the same full-pool certificate. MB/T5 already
permits new inputs, and the elementary canonical P ratio finds it; this
is not a larger witness class or a new optimal repair algorithm.

For ER's mass-only default `a_i=(1)`, take the first source as basis;
nonbasis labels use it as donor and the basis label uses the first
nonbasis source. The five actual singleton-q proposals, keeping original
inputs fixed, **all fail** full raw row/bound checks. Two-source P repairs
both fail quality rows18 and34; Q's three defaults also fail quality rows,
and one violates a donor bound/fiber. Their exact per-label deltas, values
and every violation are in acquisition.json. This result concerns exactly
these deterministic proposals, not all donor choices or circuits.
Full stacked native quality-coefficient signatures have full source rank
on these two pools, as ER's separately produced static audit records, so
no nonzero complete-signature uniform null circuit is supplied there.
No new complete-signature rank result is needed for our exact mass-only
decisions, and they do not establish impossibility of all quality-aware
repairs or cross-pool cancellations.

The exact RC3 original incumbent is a stronger all-coordinate primal
witness, but its cost is U>L. It does not give the zero ceiling L for P.
If both canonical pools had passed at L, the outcome would instead have
been an original optimum already recovered; that stronger baseline is
not the outcome here. Generic physical optimization, old MB/T5 LP repair,
rank-one recovery, primal reservoirs and RRLT propagation remain relevant
comparators. The small example does not measure their costs or prove a
runtime advantage over them.

## RC6. Acquisition cost, completeness and limits

The producer is deliberately specialized to this one raw model. It reads
and hashes one OSiL file, its case/source metadata, eight matching JSON
records and the declared parser. It does not scan all campaign records or
rerun the campaign. New exact lower certificates were recovered by four
bounded terminal calculations: 330 normalized 5x5 bases per terminal,
plus 144 and 208 6x6 quality-certificate trials for the zero-throughput A/C
terminals. Each candidate is checked by direct rational elimination and
inequalities. The script is a small certificate derivation/checker, not
solver integration, and no external optimization library is imported.

Once the explicit certificates are supplied, verifying RC1 is a direct
raw-incidence scan and finite rational coefficient identity. Verifying
the LP primal and original incumbent is likewise linear in the explicitly
listed model matrix/product data in rational-operation units. Those cheap
verification costs are distinct from the preceding bounded discovery
work, point-guided interval choices and the imported retained numerical
incumbent's historical acquisition cost. No general model-family discovery
bound, numerical robustness, cheap new solver policy, flag frequency or
prevalence estimate follows from a single successful model.

All denominators, source/output sizes and intermediate rational operations
are explicit. The calculation uses fixed 5x5/6x6 matrices of the encoded
raw coefficients, explicit sums/products/divisions and finite row replay;
their encodings are polynomial in these explicit input encodings. This
does not assert linear bit time, negligible conditioning or scalable
performance beyond this bounded check. Acquiring a certified low-gap point
on a generic PQ instance remains unresolved.

The source code regenerates both JSON artifacts into explicit output paths
so independent reviewers can compare them from their own scratch. All
original sources and PB/ER producer packages are read-only. No external
research, solver execution, dependency installation, project-wide test or
CI inspection was used. The local source audit and commands/results are
recorded separately. Every unit, example, bound, factual count and practical
interpretation still requires a fresh pair of full independent reviews.

| Review unit | Required coverage | Status |
|---|---|---|
| RC0 | Eight-record scope, hashes, missing fields, exact-vector failures, numeric/exact distinction | 0/2 |
| RC1 | Raw/model map, all130 rows, RLT validity, raw dual identity, zero terminals | 0/2 |
| RC2 | Complete primal feasibility, q intervals, both exact LP optima | 0/2 |
| RC3 | Interval reconstruction, every original row/product, actual cutoff | 0/2 |
| RC4 | Optimal-path uniqueness, inverse/slack bounds, rank-one contradiction and strict gap of 6 | 0/2 |
| RC5 | PB/ER actual proposals, old-input class distinction, persistence and strong baselines | 0/2 |
| RC6 | Complete discovery/verification/bit/output scope and empirical limits | 0/2 |
