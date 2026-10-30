# Fresh full independent review A: CCFP0–CCFP5

2026-10-27. **PASS for CCFP0–CCFP5 and every supporting proof,
source-fit, helper, data, cache, fixture, boundary and cost claim in
the frozen revision-1 packet.** No substantive correction or unresolved
mathematical objection was found. This is one fresh full review; no
review vote transfers from accepted FP/LI/DS/CI/CTR dependencies.

Main result SHA-256:
`da33e998ddb4a78459704ae2c032fc412512ffcc35476fc81bf2d476d7d3877e`.
I read the complete 16-file packet at
`reviews/inputs/coupled-component-floor-projection-r1/`, including its
full result, audits, code, scan supports/costs, fixture, logs, provenance
and author inventory. I independently rederived the all-state proof,
reconstructed the committed symbolic support partition and every cost
identity from the pinned raw model, and independently checked the
inherited lower certificate and four-point fixture. Review B was not
consulted during the mathematics.

The root and study `AGENTS.md` were followed. Only this report and
`checks/coupled-component-floor-projection-a-r1/` were written. There
were no producer, frozen, sibling or ledger edits; child agents; external
sources; numerical LP/optimizer calls; new partition, cost, multiplier,
basis, box, floor or point search; endpoint acquisition; CI inspection;
or project-wide checks. All reconstruction below verifies the one
committed recipe and existing points. Paths are relative to
`research-20261026-bound-tightening/` unless noted otherwise.

## Integrity and independent method

**PASS: complete source and freeze identities.** Start/end checks matched
all 16 frozen files against their outer manifest and live producer copies.
All 108 source pins matched, totaling exactly 4,186,624 bytes. The
author manifest omits itself and the outer manifest includes it, avoiding
a circular hash without omitting a frozen artifact. Reviewer records are
`checks/coupled-component-floor-projection-a-r1/start-identities.json`
and `end-identities.json`. Author-time 0/2 labels are retained as
historical snapshot metadata.

I wrote `checks/coupled-component-floor-projection-a-r1/independent_check.py`
without importing the CCFP scanner/checker. It uses the pinned raw
row-role constructor as the input decoder, restores its target row,
and independently performs support-graph traversal, all row-role
classifications, complete cap collapses, cost expansions, model-template
checks, lower-certificate replay and exact point retargeting. It does
not optimize endpoints, look for alternative components, choose a better
cap or generate another floor/state. The full independent reconstruction
passed.

## CCFP0: complete native binding, symbolic partition and states

**PASS: full model inventory and objective.** The independently serialized
nominal matrix has fingerprint `85e10fe7...ddfec`. There are 1,537
continuous coordinates: 174 q, 210 primitive flows and 1,153 distinct
direct W=q*y products. The 1,957 raw rows contain 804 affine rows and
1,153 graph definitions. All 17 unit q simplexes and 115 complete
columns are present. The full nominal LP has all 804 raw affine rows,
4,612 ordinary planes, 115 columns and 174 capacity-RLT rows, including
`rlt:0:114`, totaling 5,705 distinct rows. I compared all nominal plane,
column and RLT coefficient/RHS templates, including every actual product
definition's raw coefficient and sign.

Direct raw XML inspection confirms minimization and zero objective
constant. There are 1,203 nonzero objective entries and no q cost.
Every nominal q box is `[0,1]`; every non-q nominal box has lower zero
and finite nonnegative upper bound. Complete product ownership is
checked from the actual raw definitions and column rows, not inferred
from a pooling filename or nonlinear semantics after relaxation.

**PASS: one symbolic partition without qbar cancellation.** In each
raw affine row whose finite sides are zero, replace W indices by their
primitive partner only for support recognition and join all owners.
No q values, price cancellations or coefficient-sign deletions are
used. Independent graph traversal gives exactly the same 714 row IDs,
21 components, all primitive membership lists and complete owner map
as scan.json. Assigning each W to its partner yields 21 disjoint
Z_C sets covering all 1,363 non-q fields. Every stored field list was
checked. This replays the committed recipe; it is not a search for
another partition.

**PASS: eligible-state contract.** q intervals may be arbitrary closed
subintervals of nominal `[0,1]`; each non-q interval is `[0,d_j]` with
d_j between zero and its nominal upper. Every fixed raw/column/RLT row
stays unchanged and every ordinary plane uses the current q interval
and current partner `[0,d_y]`. Independent W upper clipping fits this
contract. Finite boxes and affine constraints give compact convex R,
possibly empty. Fixed q coordinates, zero upper bounds and infeasible
boxed simplexes are allowed. Positive non-q lowers, extra cuts, changed
fixed rows or stale envelopes require separate validation.

The generated columns and RLT rows have valid original-graph provenance:
complete source columns and the unit simplex give `sum_i W_i,y=y`;
the complete raw pool cap becomes a total outlet cap, and multiplication
by nonnegative q gives its corresponding capacity-RLT row. All actual
supports and cap signs were checked. No unsupported strengthening is
silently assumed valid.

## CCFP1: deletion for the whole current LP family

**PASS: every raw affine row and deletion role.** Independent classification
of all 804 rows reproduces exactly 17 q-only unit-simplex rows, 735
one-component zero-compatible rows and 52 shared deletion-monotone
resource rows. The one-component group consists of 714 homogeneous
rows and 21 terminal-cap rows. All 52 shared rows are actual upper
inequalities with unit nonnegative coefficients and no finite lower
side. No mixed q/non-q raw affine row or unclassified obstruction is
present. Every stored role ID was checked, not only the aggregate counts.

Keeping q and Z_C while zeroing other non-q coordinates preserves
q-only rows. A one-component row is wholly retained or evaluated at
zero, which lies between its admitted sides. Shared upper-cap activity
cannot increase when nonnegative coordinates are deleted. All non-q
boxes contain zero. Each column is wholly retained or becomes 0=0.
Every capacity-RLT row keeps q and can only reduce its nonnegative
W sum. These arguments cover arbitrary signs within the wholly retained
homogeneous/zero-compatible blocks; they do not assume the whole matrix
has nonnegative coefficients.

**PASS: every current envelope, including degenerate boxes.** A retained
product keeps both W and y, hence its old feasible row activity. For
a deleted product y=W=0, the four canonical current planes reduce to
0<=0, `d*q<=d*u`, `-d*q<=-d*l` and 0<=0. They hold for q in `[l,u]`
and d>=0, including d=0 and l=u. This is an all-state proof using
the current matrices. The exhaustive nominal-template checks bind the
literal source; they are not finite samples offered as a proof of
arbitrary boxes.

Consequently `D_C p in R` for every p in an eligible R. If R is empty,
the assertion is vacuous. D_C preserves relaxed W in C, so its output
for a generic LP point need not be original graph-feasible. The packet
correctly does not infer a cost bound on such a section from original
validity of an objective floor alone.

## CCFP2: all 21 uniform section-cost certificates

**PASS: column lower cost and committed cap recognition.** For a
partner y, nonnegative W and `sum W=y` give
`sum_i c_Wiy W_iy>=alpha_y*y`, with alpha the minimum literal path
cost over the complete column. Adding c_y*y gives beta_y. Direct
primitive flows have alpha zero. No graph substitution or nominal q
evaluation is used in this inequality.

I independently collapsed every admissible raw unit upper-cap candidate
by complete column subtraction, and compared the full candidate lists
for each component. Each accepted collapse has exactly coefficient one
on all primitive members of that component and zero on every other
field. The selected row is the lowest raw ID, not an optimized cap.
All 21 components have an accepted cap; the fallback is unused. The
defined fallback would still be valid: nonnegative beta contributes at
least zero and negative beta*y is bounded below using the nominal
primitive upper bound. It does not require a new solve.

**PASS: signs, inequalities and full identities.** Let mu be the minimum
of zero and all beta in C. Then beta_y−mu>=0, `-mu>=0`, and
`sum beta*y>=mu*sum y>=mu*K`. For the exact identity (3), expanding
the W bound terms, primitive bound terms, cap slack and columns cancels
every alpha contribution. The remaining normal is the objective on
Z_C and zero outside, and the constant is −B_C. Column prices may
have either sign because they multiply equalities. Every inequality
and bound price is nonnegative.

All 21 cap collapses and all 21 cost identities were checked independently
in all 1,537 variable slots, including the outside zeros. That is
32,277 cap coefficient checks and 32,277 cost coefficient checks; the
cost identities also check all 21 constants. All 1,363 non-q bound
terms are accounted for across the partition. Every beta, cap-subtraction
coefficient, primitive-upper baseline and independent-box baseline agrees
with the retained record. The complete checked cap/floor list is:

| Root | Cap row | K | B_C |
|---:|---:|---:|---:|
|174|69|206|−6386|
|175|71|137|−4384|
|176|52|172|−5160|
|177|53|290|−11310|
|178|59|20|−700|
|179|61|150|−4500|
|180|62|21|−735|
|181|63|240|−9120|
|183|68|78|−2886|
|185|65|242|−8470|
|189|67|16|−464|
|192|54|63|−2394|
|193|60|287|−9184|
|194|72|7|−217|
|201|66|22|−836|
|202|70|136|−5032|
|205|55|182|−5460|
|206|56|280|−8960|
|218|57|149|−4917|
|219|58|88|−2816|
|256|64|108|−3240|

The minimum is exactly −11310. Every B_C is at least the accepted
original incumbent J, as checked using exact rationals and complete
original/LP feasibility of that incumbent. These are uniform lower
certificates over eligible states, not sharp section minima. Sharing
global resource caps across components does not invalidate them.

## CCFP3: projections, endpoints, caches and global versus local floors

**PASS: both projection inclusions and interpolation.** B is a subset
of K, so its component projection is included. Conversely, for p in K
already satisfying v(p)>=T, keep it. Otherwise deletion and the section
cost bound give `s=D_C p in R` and `v(s)>=B_C>=T>v(p)`.
The denominator in (4) is therefore strictly positive and
`0<tau=(T-v(p))/(v(s)-v(p))<=1`. Convexity puts the mixture in uncut
R, its objective is exactly T<=U, and q and every coordinate in Z_C
are unchanged. Thus the reverse inclusion holds. The section itself
may have value above U; it is used in uncut R, which is sufficient.

The cases T=B_C, T=U and v(p)=T are included. The last uses the
keep branch, so no zero denominator occurs. Empty K forces both sets
empty; a point in nonempty K constructs one in B. Compactness is
needed for attained coordinate extrema when nonempty, not for the
pointwise projection argument. Infeasible boxed simplexes and all-zero
upper states therefore cause no hidden existence assumption.

**PASS: all 3,074 endpoints and cache transfer, without acquisition.**
When T<=min B_C, each correlated `(q,z_C)` projection is preserved.
Every field is either q or belongs to exactly one component. Hence
both scalar endpoints of every one of the 1,537 coordinates are
unchanged. This includes all 1,363 non-q upper directions beyond LI's
cone. No actual endpoint value was computed here or equated with a
declared box endpoint. Empty sets are an equality-of-feasibility case,
not a source of finite attained endpoint values.

An already validated old exact attainer can be retargeted using its
component while retaining its signed coordinate value. Set inclusion
preserves the old outer certificate, so equality of the support follows.
A validated approximate attainer retains its old certified bracket.
A no-floor dual extends with zero price on the new floor; arbitrary
prices on a replaced floor or changed matrix do not automatically
transfer. The point/certificate acquisition, row/cutoff validity checks
and encoding/reconstruction remain paid. This is semantic value transfer,
not acquisition of 3,074 optima, a full-basis identity or an arbitrary
LVB-price reuse rule.

**PASS: global-original validity corollary and local limitation.** The
nominal original feasible set is compact and contains CI, so its minimum
M exists and `M<=J<=B_C` for every C. A floor globally valid for that
nominal original problem satisfies T<=M, hence passes every component
gate. A genuine original incumbent cutoff gives M<=U. This reasoning
is nominal and uniform: it remains valid at a matched eligible local
state that excludes CI; it does not use CI as that state's witness.

A floor valid only at a later node may exceed J. It needs the direct
T<=min B_C gate or a separately justified local comparison. Original
validity alone is not a cost bound on the LP-only D_C section. These
distinctions are explicit and correct.

**PASS: joint sets and trajectory restrictions.** Component-wise projection
equality does not imply joint equality across all components; the
retarget can depend on C. Neither the full joint non-q projection nor
the economic minimum is covered by ordinary endpoint equality. Matched
R,U are essential. Positive non-q lower updates can remove zero and
break deletion; arbitrary mixed OBBT trajectories and extra cuts require
new eligibility/section checks. Unchanged scalar supports neither imply
useless dual information nor demonstrate net runtime savings.

## CCFP4: full nominal fixture and accepted floor dependency

**PASS: complete inherited lower certificate.** Independently replaying
all 122 nonzero prices verifies the correct minimization row signs
(nonpositive on <= inequalities, signed on equalities), the complete
1,537 residual vector, RHS sum and finite-box minimum correction.
The resulting Lcert agrees with RCE and the scan. No stationarity,
solver status or exact primal optimum is assumed. The existing root
passes every nominal box/LP row and gives
`0<V-Lcert<10^-7`; this is a rigorous bracket, not exact old optimality.

**PASS: G binding and original validity premise.** The fixture uses
exactly `G=Lcert+81/20` and U=−40835. I checked that the pinned accepted
CTR3 refinement has the same Lcert, gamma 81/20 and exact threshold G,
and read its strict original minor proof and source contract. Its
accepted bound is a dependency for original validity; the CCFP helper
does not reproduce that whole minor proof. Earlier OG gamma four
alone would not establish G. No new floor was searched or proposed.

**PASS: four points, one state and exact retarget.** Component 194,
containing primitive 303, has ten primitive and 67 total non-q fields.
Deleting other blocks from the supplied RCE root gives the recorded
section value approximately −130.2383201806014, which is above U but
is uncut LP-feasible. Exact interpolation gives the retained tau,
approximately 0.0000893323836798479, and a retarget of objective exactly
G, with unchanged q and all 67 retained fields.

Independent full box/5,705-row replays and all 1,153 graph checks give
graph-failure counts 262,0,17,262 for root, CI, section and retarget.
All four have zero LP/box violations. Root, CI and retarget satisfy U;
the section intentionally need not. Only CI is asserted original-feasible,
and its entire raw model was rechecked. These are two inherited points
and two derived points, not four new incumbents or endpoint minimizers.

Every stored point metric, exact value, tau, gain bound, retained field
list, replay count and reconstruction-handle hash/path was independently
checked. Retarget maxima are exactly 1,565/1,559 numerator/denominator
bits and its dense JSON encoding is 191,948 bytes. The compact handle
does not remove reconstruction work if a full point is requested.

**PASS: strict joint loss and economic gain.** The root's complete non-q
vector lies in the old joint projection. Any point with that same vector
has the same objective V because q costs and the constant vanish.
Since V<G, no such vector occurs in the band projection, proving strict
joint non-q loss despite individual endpoint equality.

For the old economic minimum L*, complete certificates give
`Lcert<=L*<=V`. Its upper-cut minimum is the same because the feasible
root already has V<=U. The new floor gives minimum at least G, and
the retarget attains G, so the new minimum is exactly G. Therefore
`81/20-(V-Lcert)<=G-L*<=81/20`, with strict lower value above
`4.05-10^-7`. This does not identify L*, acquire an original point or
prove solver benefit.

## CCFP5: complete complexity, repeated work and source interpretation

**PASS: conservative implementation work bounds.** The support code uses
path compression and links by raw label, without rank/size balancing.
A find can have height Y, so the stated
`O((Hr+Y)Y+N+P)` bound is conservative; a rank-based inverse-Ackermann
claim would not be justified for this implementation. The ownership gate
does repeat complete pool/set matching per partner column, charging
YQ+GpP beyond H+N+P. Those terms are present in the final packet.

Cap recognition inspects raw rows and whole column supports separately
per component, so `O(C*A*(P+N)+C*H+N)` safely accounts for the actual
adapter, candidate lists and baselines. It is not claimed linear or an
optimal bound. Dense full-space cost verification costs O(CN+H) work
and entries when materialized; sparse retained supports do not make
the dense checks free.

The inherited constructor separately searches raw supports per pool
and paths per q, with the stated conservative
`O(Gp*(Hr+A)+sum_g Q_g*P_g+H+N)` charge plus parsing, conversion,
sorting, fingerprints and hashing. Each checker invokes one structural
scan/model construction and then a second model construction for the
full proof/fixture. Its extra RLT-template loop again scans each pool's
paths for every q, adding another `sum_g Q_g*P_g` pass. All these
repetitions are disclosed rather than amortized away.

For trusted decoded eligible states, bound-contract checks O(N), plane
rebuild O(P), section/interpolation O(N) and full untrusted point replay
O(H+N+P) are appropriate rational/index counts. All 122 inherited prices,
1,537 residuals, finite-box corrections, four point replays and output
remain included. No acquisition is made free by a zero-new-LP statement.

**PASS: bit, hashing and output claims.** A direct sum of t b-bit
rationals admits a conservative O(tb) intermediate bound. Fixed-degree
template products have O(b) lengths; the broader cap/cost sums have
the claimed conservative O((H+N)b) bound. Objective/section sums on a
supplied b'-bit point, the retarget quotient and final coordinates have
polynomial length in the stated field/input/floor sizes. Each arithmetic,
comparison and gcd still pays its actual bit work. There is no unit-cost,
near-linear-bit or favorable denominator-growth claim.

Hashing the final 108 pins reads 4,186,624 bytes per full pass. Printing
k dense witnesses requires Omega(kN) fields and their bytes. The actual
fixture sizes and compact-handle distinction are correct. Recorded
elapsed seconds are observations, not a solver comparison.

**PASS: historical repetitions and helper behavior.** The author record
has one initial committed scan and three checker runs, hence four
executions of the same recipe and 12 full point replays of the same
four distinct points. One additional narrow model inspection gives
eight model constructions total: one initial, six inside checkers and
one inspection. The early 86-pin logs and final 108-pin log describe
the disclosed source-scope extension, including 22 CTR files. The
arithmetic fixture/model/point/recipe did not change. The default wrapper's
13 pre-existing files are unchanged before/after; its own evidence and
later manifest are separate additions. I verified the complete final
freeze independently. Default scanner/checker paths write no files;
explicit output is required to regenerate artifacts. No new numerical
or endpoint search is hidden in those helpers.

**PASS: classical antecedents and strongest scope.** FP already provides
same-q section/interpolation projection preservation, LI extends it to
an upward closure/support cone, and DS states original graph sections
and full-row feasibility predicates. CCFP retains one relaxed component
and supplies separate uniform section-cost inequalities; original floor
validity cannot replace them. CI already uses component deletion at
fixed q. The current symbolic/current-LP binding is new supporting
source-specific content, not a new generic deletion principle.

Repository-root pooling-triviality Lemma 1 explicitly splits flow by
destination, retains pool qualities and preserves homogeneous quality
equations and nonnegative upper capacities, with attribution to
Boland–Kalinowski–Rigterink. Vujanic et al. Remark 3.6 explicitly permits
zeroing local subsystems when zero is locally feasible and coupling
contributions are nonnegative. These are strong deletion antecedents,
accurately credited. Complete-column cost minima, cap aggregation and
convex interpolation are classical as well.

The adaptive paper's cutoff mixing, row-rebuild/certificate-cost and
protection sections, October 3 R1–R4 and September's exact box-hull
operator all preserve the same acquisition/current-state distinctions.
They do not supply arbitrary changed-matrix dual prices or unrestricted
trajectory equality here. Existing presolve/row aggregation, cached
endpoint certificates and matching warm endpoint LPs remain stronger
operational baselines than assuming cold solves would otherwise run.
No comparison of actual saved solves or total time is established.
The source audit appropriately leaves broader prevalence, practical
value, alternative cuts and publication priority unresolved. This
review does not transfer mathematical votes to antecedent packets.

## Verification record and complete coverage

Targeted commands actually run from repository root:

```
python3 -S -B research-20261026-bound-tightening/reviews/inputs/coupled-component-floor-projection-r1/check_exact.py
python3 -S -B research-20261026-bound-tightening/checks/coupled-component-floor-projection-a-r1/independent_check.py
```

The frozen default replay passed. The independent checker passed,
then passed again after adding an independent fingerprint/retarget-handle
identity comparison. These review checks add their own construction,
recipe and point-replay work; they are not included in the author's
historical eight-model/12-point counts. Read-only source/log/JSON and
SHA-256 checks supplied provenance evidence. An initial reviewer hash
reader was adjusted for the source inventory's dictionary format; no
candidate failure or source change was involved. There were no CI,
project-wide, optimizer or acquisition runs.

| Complete unit | Review A verdict |
|---|---|
| CCFP0 | PASS: full native source, objective, all products/columns/simplexes/current templates, symbolic partition and eligible/empty/degenerate states |
| CCFP1 | PASS: all 804 raw roles, every box/MC/column/RLT deletion case and LP-only section caveat |
| CCFP2 | PASS: all 21 cap candidate/collapse records, beta/baseline data, signed full-space identities, min B and global J comparison, unused fallback validity |
| CCFP3 | PASS: both projection inclusions, ties/denominators/section above U/emptiness, 3,074 endpoints and cache transfer without acquisition, global/local/trajectory limitations |
| CCFP4 | PASS: full lower certificate, accepted CTR3 threshold binding, four full points and exact retarget, strict joint loss, new economic minimum/gain and old-optimum limitation |
| CCFP5 | PASS: every helper/source/history/repeat/index/rational/bit/output claim, conservative implementation bounds and strongest-baseline/novelty limits |

No substantive correction is requested and no unresolved mathematical
objection remains. This is one affirmative fresh full review of the
complete CCFP packet. The second independent terminal review and parent
reconciliation remain separate requirements.
