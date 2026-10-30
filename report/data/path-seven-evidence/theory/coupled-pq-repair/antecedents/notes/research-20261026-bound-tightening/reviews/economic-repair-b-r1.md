# Economic repair: independent full review B, round 1

2026-10-26. Reviewer `/root/er_review_b`, independent of the author and
reviewer A. I did not read another same-round review or its scratch, change
the producer or central ledgers, or delegate work. Only repository sources
were used.

**Verdict: scoped mathematical pass for ER0--ER7 and all supporting claims.
No mathematical or algorithmic correction is required.** The complete-cost
claims retain their stated input, incidence, arithmetic and output premises.
The fixture has an important stronger baseline, detailed below: its own
displayed root LP point already supplies a zero ceiling for the selected
middle-q coordinate. That must be disclosed in any practical interpretation
of the example. A proof pass establishes neither publication priority nor
useful pass frequency, numerical robustness or solver savings.

## Frozen version and execution boundary

The complete target is the eight-file manifested package
`inputs/economic-repair-r1/`: RESULTS.md, LOCAL-AUDIT.md, VERIFICATION.md,
check_exact.py, check_retained_rank.py, retained-rank.json, sources.sha256
and the parent's dependencies.json. Main-file SHA-256 is
`daf9bab9f45617827ccf29a653feb8af80569716f5e7233bba23423d1025ee0b`.
The parser dependency is
`audit/native-structure-fit/check_structure.py`, SHA-256
`b7c330f25dbfaffbad37bc059cac54f5a4c4165c01cdc3502634dfcc56d844b9`.

All eight frozen hashes, seven live producer counterparts, the parser
dependency and all 22 author source identities matched initially and at
closeout. The 37 distinct recorded identities are in
`../checks/economic-repair-b-r1/{initial,final}-identities.json`.
The regenerated retained-rank JSON matches the frozen bytes exactly. The
large rank table was inspected and checked programmatically, rather than
printed as proof of its content. The manifest fixes this review's version;
later substantive changes require fresh coverage.

I read root/topic AGENTS.md, PROGRAM.md, relevant ASSESSMENT passages, the
complete eight-file target and the directly relevant antecedents described
below. Only this report and `checks/economic-repair-b-r1/` were written.
No external source/network, installation, solver invocation/import,
integration, project-wide verification or CI inspection was used.

## Complete coverage

| Unit | Verdict | Independently checked obligations |
| --- | --- | --- |
| ER0 | Pass | Full rectangular direct-product binding; W as recourse rather than fixed originals; native and arbitrary affine rows; immutable fibers; fixed objective/cutoff; baseline and same-relaxation lower proof; complete singleton support; unsupported nonlinear/hull and integrality boundaries. |
| ER1 | Pass | Basis-coordinate construction for nonbasis and basis columns; normalized support at most r+1; coloop equivalence; signed and large coefficients; mass-only case; empty/zero-error handling; factorization and stored-circuit bounds. |
| ER2 | Pass | Exact selected-row target, column/moment/source deltas, full raw-row and objective audits, cutoff, acceptance only for the particular proposal, smallest-box feasibility, restricted-future persistence and upper ceiling. |
| ER3 | Pass | Tau-zero is a checked point condition rather than ordinary capacity RLT; source-margin and native-row invariance; moment neutrality; separable-cost cancellation and residual-cost identity; no false completeness conclusion from independent signature columns. |
| ER4 | Pass | Raw/evaluated distinction, actual repeated donor-column incidences Psi, native source/quality evaluation, explicit rank/attribute factors, shared errors/handles, expanded output/replay and polynomial exact rational bits. |
| ER5 | Pass | Donor support disjoint from selected rows, simultaneous rather than sequential summation, graph exactness of every selected target, preserved moments/margins under stated premises, combined row/fiber/cutoff audit, separately charged construction and absence of a selection guarantee. |
| ER6 | Pass as a class-distinction example | Every point, plane, capacity/RLT/demand/quality/cutoff condition; same-current-LP slack certificate and attainment; repaired witness; original optimum proof and attainment; exact gaps. The displayed root primal is a stronger existing certificate for the same coordinate. |
| ER7 | Pass | Exact five-file identities, all 69 pool/source/outlet/path maps, complete actual coefficient signatures, full source-column ranks for all 713 labels, basis/coloop data and the narrow compiled-signature quantifier. |
| Supporting code, audit and interpretation | Pass within stated roles | Finite checker claims and counts reproduce; parser and source provenance are pinned; classical nullspace/economic/protection ingredients are attributed; no generic parser, best-slice optimization, priority or timing claim follows. |

## Mathematical and complete-cost assessment

For a nonbasis column i, the vector with h_i=1 and basis entries
`-beta_bi` has zero signature and support at most r+1. For a basis column
b, a nonbasis coordinate with beta_bi nonzero gives exactly ER1.2 after
solving its basis expansion for a_b. If none exists, every other column
lies in the span of the other basis columns, so deleting b lowers rank.
Conversely any normalized null vector expresses a_i through the remaining
columns. This proves the stated coloop test and detection completeness;
it says nothing about the feasibility of the resulting patch. First
signature component one ensures zero column-mass change. No convexity or
nonnegative-donor assumption is silently needed.

The row error d_j has the correct sign: adding h_i d_j with h_i=1 sets
the chosen W row to qbar_i*ybar_j. Summing the correction over source rows
gives zero; taking a quality moment gives the claimed omitted-moment drift;
summing over outlets gives h_r*tau. These identities are valid when tau is
nonzero. Every affected arbitrary row still needs its actual coefficient
audit, and the objective can move in either direction. The package keeps
those checks and treats rejection as UNCLASSIFIED. It does not equate a
failed donor choice with emptiness of the strongest T5 slice.

At the smallest box fixing just the selected q, all its products equal
their graph values. All other inputs and envelopes stay unchanged. The
full row/fiber/cutoff audit therefore supplies a point in that smallest
box's relaxation. Lifted nesting makes it common to every containing box
of the specified family; sound endpoint updates retain its original
projection. This is the established T5 argument, applied correctly to a
potentially nonphysical recourse point. A different input, new cuts,
changes to other bounds, strengthened hulls or integer operations require
their own conditions. A selected-coordinate ceiling is not a certificate
for arbitrary unions or for a full round.

Under tau=0 all changed source margins vanish. With full preserved quality
moments, ordinary native qualities and capacities remain feasible. A
separable coefficient alpha_r+beta_j cancels because both margins are
preserved. The epsilon-only cost formula inherits this tau-zero premise;
without it the alpha contribution is generally nonzero, as ER2 already
records through its complete cost delta. Arbitrary additional rows are
never covered merely by the word native.

The O(d*s*r) compilation bound is achievable by rank-revealing exact
elimination retaining basis coordinates; r is at most both d and s.
Generating and finding the basis-column witnesses adds O(s*r) work and
stored entries. Across all singleton rows, each candidate uses at most
r+1 changed source rows and t outlets. That gives the displayed
sum_l(r_l+1)*p_l term. It does not pay for revisiting arbitrarily incident
raw rows: Psi explicitly counts those visits, including reused donor
columns. A per-query touched-row accumulator uses storage linear in the
raw row count, which is included in H.

For the declared ordinary native rows, cache source margins/usages and
baseline activities. Per circuit, its K moment drifts cost O(K(r+1)); per
outlet, checking K quality changes costs O(K). Source--pool and shared
source changes use h_r*tau, and fixed original-only rows need no replay
per candidate. Extra arbitrary affine restrictions retain Psi. Consequently
the native bound, its explicit K expansion and the fixed-K mass-only
linear arithmetic specialization are sound. They do not assert linear
baseline or lower-certificate acquisition, linear bit time, useful flags
or improved LP/solver work.

Lazy handles require only the immutable baseline, one error row, a circuit
and a scalar value. Dense full points cost actual copying/output and raw
replay. Reduced elimination coordinates are ratios of minors after rational
denominator clearing; their encoding lengths are polynomial in the complete
input length. The finite circuit ratios and patch/row/objective sums add
no unbounded-depth substitution. Thus the polynomial-bit claim is sound
without a conditioning assumption or constant-size arithmetic model.

ER5's simultaneous construction is also correct. Because D is disjoint
from S, another selected row's circuit has zero entry at each selected i;
its own graph correction is not disturbed. Donors may overlap, but their
combined entries, fibers, arbitrary rows and objective must be checked
after summation. Singleton acceptance does not waive that joint audit.

## ER6: exact value distinction and stronger baselines

The four displayed nonnegative slack groups sum to
`b_A+b_B-1/2`: their McCormick portion is
`1-y_A+t_A-t_B`, and the two quality slacks turn this into
`1/2-y_A+b_B`. Demand balance then gives the asserted expression. Since
the objective is `13/5+b_A+b_B`, the lower bound is exactly 31/10.
The displayed root point attains it and obeys all rows and four planes.
The supplied suboptimal point and its nonzero middle-q patch also obey
every stated row, with value 16/5 and unchanged margins/qualities.

For the original problem, let p=q_1/2+q_2. The A and B inequalities give
ER6.1. In [1/4,3/4], subtracting 2/3 gives the stated nonnegative product
over `12p(1-p)`. For p below 1/4, the second term is at least 2/3 by
cross-multiplication; above 3/4 the first is at least 2/3. The p=0,1
endpoints require bypass at least 3/4. The supplied graph-exact point
attains 49/15 while satisfying all capacities and RLT. Thus the strict
nonphysical-value comparison and both gap calculations are correct.

**Explicit stronger-root clarification.** The displayed root point has
q_middle=0 and all three middle-row lifts zero. Those products are already
graph-exact. With this root point as the original projection, T5 therefore
protects the same selected middle-q coordinate under every permitted
future update, with value Lcert=31/10 and hence **zero** remaining-objective
ceiling. It uses a different projection from the supplied suboptimal point,
but it addresses the same coordinate action. It needs no donor repair or
new T5 optimization: the stronger point is already supplied in ER6. The
1/10 repair ceiling remains a valid fixed-input class result; the example
does not show an incremental stopping advantage over its own root primal.

**Explicit E-propagation clarification.** The affine equality y_E=3/5 can
cheaply tighten that outlet's declared box to [3/5,3/5]. Rebuilt planes
then force W_iE=(3/5)q_i. This removes the supplied suboptimal baseline,
whose E entries are (13/60,1/6,13/60) at q_i=1/3. It does **not** remove
the returned repaired witness: all of its E entries are 1/5. Nor does it
remove the displayed root point: its E entries are (3/10,0,3/10), exactly
the new graph values. The root point and lower certificate still prove
the strengthened LP optimum 31/10. Thus the producer's displayed baseline
depends on an unpropagated declared box; its repaired and stronger root
witnesses survive this elementary propagation. These distinctions should
be added to summaries using ER6 as practical evidence. No theorem formula
or algorithm needs repair.

## ER7: independent exact retained-file assessment

The review-owned decoder reads exact decimal fractions directly from each
of the five OSiL files, including compressed linear-entry expansions and
quadratic definitions. It imports neither the author rank checker nor the
shared parser. It independently reconstructs simplex pools, every path's
q/y identity, complete rectangles and the terminal-quality component
closure. Every stored row/flow signature locator matches those raw maps.
The named files total 69 pools, 713 source labels and 5,296 paths.

For each resulting exact coefficient signature, I find a full-rank minor
over the prime 1,000,000,007. All rational denominators are invertible
modulo this prime. A nonzero determinant modulo the prime proves that the
same rational minor is nonzero; with s columns this proves full rational
column rank s. The selected independent signature-row indices are retained
in `modular-rank-certificates.json`. Thus every source column is a coloop,
all emitted full-rank bases/coloop lists are correct, and all noncoloop
counts are zero. This is separate evidence from the author's repeated
rational-elimination method.

The quantifier in the frozen text is appropriately narrow: full stacked
rank rules out a uniform h annihilating the complete compiled coefficient
signature. It does not classify every actual error profile d, possible
zero-error outlets, cross-outlet cancellations or other repairs. Mass-only
signatures remain available when a pool has at least two sources, but
omitted quality/source/cost changes must then pass the actual slack audit.
The raw files alone do not supply a feasible point, fiber room, slack,
small economic gap or useful producer success rate. No prevalence or
P/PQ relaxation-equivalence claim follows.

## Targeted executable evidence

Actual commands from the repository root, all exit zero:

```bash
python3 -B research-20261026-bound-tightening/reviews/inputs/economic-repair-r1/check_exact.py > research-20261026-bound-tightening/checks/economic-repair-b-r1/author-replay.log
python3 -B research-20261026-bound-tightening/reviews/inputs/economic-repair-r1/check_retained_rank.py --repo-root /home/sgusev/repo/minlp-notes --output research-20261026-bound-tightening/checks/economic-repair-b-r1/recomputed-rank.json > research-20261026-bound-tightening/checks/economic-repair-b-r1/author-rank-replay.log
python3 -B research-20261026-bound-tightening/checks/economic-repair-b-r1/independent_checks.py > research-20261026-bound-tightening/checks/economic-repair-b-r1/independent.log
python3 -B research-20261026-bound-tightening/checks/economic-repair-b-r1/check_identities.py
```

The frozen author output reproduces 1,680 circuit checks, the economic-gap
fixture, 121 scalar samples and its six grouped boundary fixtures. The
independent script checks 2,380 normalized circuit/coloop cases against a
separate rank implementation, including a 389-bit denominator case; 997
new PQ patches with 2,991 arbitrary raw-row decisions; 916 fiber-feasible
patches and 2,748 containing-box replays; 81 fiber rejections and 120
coloop cases; 75 chosen joint donor families; and the explicit root/E
boundaries above. Separate XML/modular checks cover every retained pool.
These are finite exact checks, not proof by test of the general costs or
evidence of solver runtime. The general claims were checked by their
arguments. Only the circuit/proposal routines are imported as systems
under test; reference rank, raw-row, fiber, XML and modular computations
are review-owned.

Some initial combined source reads were truncated, including a one-line
OSiL file. Focused retained-text reads and full programmatic exact XML
decoding supplied the relevant evidence. No absence/priority claim relies
on that output. No project-wide or CI result is asserted.

## Closest sources and remaining contribution objections

I directly checked T3's explicit recourse/row/objective equations and T5's
smallest-box characterization in `directions/objective-benefit/main.md`;
the protection and source/certificate distinctions in
`paper-adaptive-obbt/sections/certificates.tex`; the R1/R2 scope of
`research-20261003-adaptive-obbt/theory/remaining-benefit.md`; and the
relaxation/operator setting of `research-20260922/iterated-obbt/theory.md`.
The previous manuscript's feasible-original-repair section has a different
output and uniform assumptions from ER's partial nonphysical lift repair.
These existing results already supply the protection and ceiling principles.

Liberti--Pantelides (2006), Section 3.1, explicitly forms product residuals,
uses a nullspace and pivot/nonpivot partition, and warns that nonlinear
equivalence need not preserve McCormick-relaxation redundancy. This is a
close antecedent; normalized sparse circuit construction is elementary
linear algebra, not a new nullspace principle. Alfaki--Haugland (2013),
Sections 4.1--4.2, supplies PQ path/proportion variables, column links,
capacity RLT and the termwise relaxation. Audet et al. (2004), Section 2's
model/economics discussion, already derives economic terms from source
feeds and terminal outputs. Their margin cancellation is classical.
The retained `instance.py:build_pq` explicitly has the column rows,
capacity RLT and separable-or-supplied path cost; `spp.py` reads the actual
quality and cost coefficients. These solver-bearing modules were read as
text and never imported.

The potential increment is a complete automatic sparse proposal family
with an explicit native/slack/encoding contract, without a forest or a
free supplied repair matrix. Its strongest general baseline remains the
full T5 repair LP, alongside existing feasible points, basis/nullspace
recourse, stronger propagation and local hulls. The five selected full
signatures admit no nonzero compiled neutral circuits, and the positive
fixture has the stronger root certificate above. Neither a low operation
count on the particular proposal family nor a source-search nonmatch
establishes practical importance, priority or net savings. This review
supplies one full independent pass; the parent must reconcile a distinct
second review and retain these scope/value qualifications.
