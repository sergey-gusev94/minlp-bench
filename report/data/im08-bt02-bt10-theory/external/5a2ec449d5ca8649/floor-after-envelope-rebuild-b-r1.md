**Fresh full independent review B of FER0–FER4, round 1 — PASS.**

2026-10-27. All mathematics, helpers, examples and cost bounds pass full
review. The sole literal short-circuit cost wording finding is resolved by
the exact inspected live edit, documented below. No substantive mathematical
correction or unresolved objection remains.
This is a fresh review of this complete packet, not transfer of any earlier
approval. I have not read reviewer A’s report.

The frozen main report hash is
`2b5c122331b2a09cc69617f6b44a9a53faef70f8804d0f78f5f5927c2089a87d`.
I read all 11 manifested files, fully parsed every artifact, and checked all
11 frozen/live hashes and sizes, the ten-file inner author inventory and
all 15 source pins at intake and mathematical closeout. The generic model
has no external retained-model runtime input. Only this report and
`checks/floor-after-envelope-rebuild-b-r1/` were written. No numerical LP,
nonlinear solver, install, web/network access, child agent, broad check or
CI inspection was used.

| Unit | Complete review verdict |
|---|---|
| FER0 | PASS: analytic original optimum, incumbent, cutoff and floor validity, including the zero-flow branch. |
| FER1 | PASS: full nominal and bound-only row sets, exact feasible-set equality, q projections, objective minima and all attainers. |
| FER2 | PASS: all four rebuilt planes, complete projections/row certificates, same-floor support effect, objective/gap accounting and fixed-final-state scope. |
| FER3 | PASS: scaled point, every row residual, three new/uncut origin failures, companion proof for signed/degenerate intervals and its fixed-side/objective premises. |
| FER4 | PASS: complete enumeration, arithmetic/storage/bit/output bounds and source/interpretation limits; sole literal cost-count wording finding resolved in actual-edit closeout. |

My independent checker builds every three-coordinate row directly and
substitutes w=y/2. It uses exact half-plane polygon clipping, rather than
the producer’s pairwise line-intersection enumeration, to obtain every
vertex of all six polytopes. It independently verifies every short weighted
row identity, every supplied projection/objective attainer, all stored
vertices and line-pair/parallel counts. Only after these calculations does
it compare the constructed row lists with model.py. No producer parser,
enumerator or evaluator is used as a mathematical oracle. Its complete
result is `independent.json`.

For original feasibility, w=q*y and 2w=y give y(q−1/2)=0. If y=0, then
w=0 and f=0. If y>0, then q=1/2 and 5y<=6q=3, so y<=3/5. The point
(1/2,3/5,3/10) meets every original box and equation and attains −3/5.
Thus M=−3/5 is a global analytic optimum, not merely an evaluated attainer.
The supplied incumbent (1/2,1/2,1/4) is original feasible at U=−1/2.
The floor f>=−5/8 is valid because −5/8<−3/5; its sign is y<=5/8,
whereas the upper cutoff f<=−1/2 is y>=1/2. The cutoff remains present in
every one of the six LP states, including comparisons called “no floor.”

For the nominal envelopes, equality substitution gives q>=5y/6 from the
cap and q<=1−y/2 from UU, with y>=1/2. These imply q>=5/12 and q<=3/4.
The full points (5/12,1/2,1/4) and (3/4,1/2,1/4) attain these bounds and
already satisfy y<=5/8. Therefore imposing the floor leaves the entire
q projection [5/12,3/4] unchanged; convexity supplies all intermediate
values. This is a complete projection statement, not a failed trial point.

The bound-only operation changes y’s box lower endpoint to1/2 while
retaining the old envelope coefficients. Since the retained cutoff already
implies that exact bound, it changes no current cutoff-feasible point.
This is true both with and without the floor, and proves full feasible-set
equality. Its removal of y=0 from the **uncut** LP is a different statement.
The source correctly treats loss of the zero-section premise as a reason
to revalidate, not proof that q-projection invariance must fail.

The four rebuilt planes on q in[0,1], y in[1/2,1] are exactly
w>=q/2, w>=q+y−1, w<=q and w<=y+q/2−1/2. Together with w=y/2 they give
q<=y, q<=1−y/2, q>=y/2 and q>=1−y. Combining q>=1−y with q>=5y/6 yields
q>=5/11, attained at (5/11,6/11,3/11). Combining the two upper bounds
gives q<=2/3, attained at (2/3,2/3,1/3). With the same floor, q<=y<=5/8;
(5/8,5/8,5/16) attains5/8, and the lower attainer remains feasible because
6/11<5/8. The exact new projection is [5/11,5/8]. The floor’s additional
upper-q effect after rebuilding is2/3−5/8=1/24.

I checked all complete coefficient/RHS aggregation identities, including
nonnegative inequality weights and unrestricted equality weights. These
are C/6+5K/6 and H+E/2+K/2 for nominal q bounds; C/11+10B/11−5E/11 for
the rebuilt lower bound; 2L/3+2H/3+2E/3 for the rebuilt upper bound;
2L+E+F for the rebuilt-floor upper bound; and C/8+3H/4+3E/8 for y<=3/4.
The floor directly supplies y<=5/8. Thus the numerical-looking extrema
have exact dual row proofs and explicit full primal attainment.

All three no-floor states have objective minimum−3/4 at
(5/8,3/4,3/8). All three floor states have minimum−5/8 at
(5/8,5/8,5/16). The floor therefore already improves the **nominal**
objective by1/8; the new phenomenon is its q-support effect after rebuilding,
not its first objective benefit. The rebuilt-floor original gap is
−3/5−(−5/8)=1/40. These six states all keep y’s envelope upper endpoint1:
the floor is an extra row, not a silent upper-box change to5/8. For a fixed
final box/envelope/row set, row installation commutes. This is a comparison
between different envelope states, not an installation-order result.

The independent full vertex sets have sizes3,4,3,4,4,4 in the stated order.
The nominal/bound-only pairs are identical as sets. With12 reduced
inequalities, the no-floor enumerations consider66 line pairs; with13,
the floor cases consider78. Parallel-pair counts are22,29,22,29,11,16.
All exact saved vertices, supports and objective minima agree with polygon
clipping. No absence claim relies on sampled points or numerical LP status.

The transport calculation is exact. Scaling only y,w in
(2/3,2/3,1/3) by15/16 gives (2/3,5/8,5/16). It satisfies the new y lower
box, all other boxes, equality, cap, cutoff, floor and old nominal planes.
Its only rebuilt-row violation is q/2−w=1/48. This demonstrates envelope
failure despite passing the new positive lower bound. It does not claim
that every positive lower bound causes this behavior.

The origin diagnostic deliberately omits the unchanged upper cutoff to
isolate new/uncut requirements. At (2/3,0,0), these are the y-lower box
violation1/2, LL violation1/3 and UL violation1/6. In the full rebuilt
cutoff LP, the origin also violates the old cutoff by1/2, giving a fourth
failure. The source code’s three-row diagnostic concerns the uncut/new
requirements; it is not adopted as an “only three” claim for the full LP.
This distinction does not affect the scaled point, which passes the cutoff.

The companion statement is valid under its explicit premises. On a new
nonempty q interval[l,u] and partner box[0,d] with d>=0, substitution of
y=w=0 into the four ordinary distinct-product planes leaves
0>=0, d(q−u)<=0, d(q−l)>=0 and0<=0. These hold for any signed l,u,q
with l<=q<=u. Zero d and singleton q intervals require no division. Fixed
side rows still hold by the assumed same-q section property; new q-only
restrictions merely select admissible q; tightened upper boxes must still
contain0. Empty admissible q sets give a vacuous property, not a feasible
point oracle. A negative d excludes0 and is outside the hypothesis.
Squares/aliased factors do not satisfy the distinct-product premise.
The unchanged objective−y has value0 there; a changed q-dependent objective
would need a separate value check. This preserves a structural zero-section
property, not old full points, supports or projections across all rebuilds.
Nine exact signed/degenerate companion cases independently supplement this
universal algebra; they are not substituted for it.

The cost finding is literal and nonsubstantive. enumerate_vertices uses
Python all(...) when checking candidate inequalities, so a rejected
candidate can stop before k tests. Before retention every one of the k
reduced inequalities must have passed, followed by the full-row assertion.
I independently approve the parent’s exact replacement:

> each exact candidate is checked against at most k rows; all k must pass before retention.

The O(k^3) bound is unchanged: there are at most binomial(k,2) candidates,
constant-size exact determinants/quotients and at most O(k) checking per
candidate. Parallel determinants are tested before division; repeated
vertices coalesce. The stored sets and returned list have O(k^2) entries
plus O(k) rows. Sorting O(k^2) vertices takes O(k^2 log k) fixed-dimensional
rational comparisons, dominated by O(k^3) at this arithmetic level.
Fractions, hashing/comparisons, intermediate numerators/denominators,
gcds, stored rows and full coefficient/vertex/JSON output pay their actual
bit lengths. This is a narrow validator of the six bounded nonempty
polytopes, not a general LP frontend or a runtime result inferred from tests.

The source comparison is accurate and was checked directly. EC already
distinguishes installing an LP-implied bound from rebuilding its envelopes
and reports a positive retained-model rebuild gain; that mechanism is not
new in FER. FP0–FP1 requires a same-q zero section in a fixed-other-box
uncut convex family. The nominal example has that geometry; a positive
partner lower box breaks the premise, yet bound-only q invariance here
still holds by direct proof. Thus the premise is sufficient, not necessary.
CP/CTR’s fixed-family/partner-box and actual-zero-origin restrictions do
not license this transport. P1/P2 and T1 require genuine rebuilt feasibility,
not an old point. The manuscript frozen-witness warning and its protection/
cost sections, October3 R1–R4, and iterated-OBBT §1 already separate box
changes from witness reuse. Caprara–Locatelli2010 §1 Remark1 explicitly
states domain dependence and explains improvement by shrinking an envelope’s
box; the2016 §4.1 relaxation uses convex envelopes on current bounds.
Neither source is used to claim order-dependent outcomes from identical
final rows. The effort No-comparison proposition and October3 experimental
closeout exclude a search-speed inference from these support changes.

This is a generic three-variable distinct-product example, not literal
PQ or a demonstrated effective partner bound in sppb0pq. The analytically
known original optimum would supply a stronger floor than the deliberately
nonsharp−5/8; no optimization advantage over that stronger baseline is
claimed. The precise contribution boundary is the same valid floor’s
changed q effect and the fully exposed1/48 transport regression. There is
no new generic principle, solver saving or publication-priority conclusion.

Targeted commands actually run from the repository root:

```text
python3 -S -B research-20261026-bound-tightening/checks/floor-after-envelope-rebuild-b-r1/independent.py
python3 -S -B research-20261026-bound-tightening/reviews/inputs/floor-after-envelope-rebuild-r1/check_exact.py --output research-20261026-bound-tightening/checks/floor-after-envelope-rebuild-b-r1/author-replay.json
python3 -S -B research-20261026-bound-tightening/reviews/inputs/floor-after-envelope-rebuild-r1/check_exact.py
```

All pass. Standard-library wrappers compare the full author output with
saved result.json except elapsed metadata and hash every frozen package
file around default replay. All12 files, including the outer manifest,
and the file set remain unchanged. Logs and `readonly.json` are in assigned
scratch. The observed checker elapsed span is not a process total or
benchmark. No project-wide verification or CI result is represented.

**Actual-edit closeout — sole finding discharged.** I inspected the entire
live/frozen diff and `directions/floor-after-envelope-rebuild/RECONCILIATION.json`.
The only change is the exact approved at-most-k sentence. The final live
main SHA256 is
`50bf0c53c34f415e2e755114ac3b87f6dcbde2e7cddd0dad9efab146c7ec62e3`;
the reconciliation SHA256 is
`ef5ade792f53b0817bf16126389145e5739ebb197fc7d4049316e986856d9754`.
I independently verified the recorded before/after hashes, complete unified
diff and exact full-text replacement. All11 frozen files, all other10
inventoried live files and all15 source pins remain unchanged; the frozen
main retains its original hash. No mathematical/code/data result changed,
and no fresh mathematical pair or model rerun is needed for this literal
correction. Final disposition is full PASS for every FER0–FER4 unit.

`closeout.json` records every final frozen/live identity, source pin and
the exact diff. The reviewer checker’s identity adapter permits only this
precise approved live replacement and otherwise requires exact frozen/live
identity; its mathematical routines are unchanged. The final adapter was
checked using identity-only execution. The mathematical report and default
read-only replay precede the literal edit, and the closeout supplies its
approved final live binding.

| Review-owned artifact in checks/floor-after-envelope-rebuild-b-r1/ | SHA256 |
|---|---|
| independent.py | `8ae064ce1fd4e1d3c6aa86267cea89b3aa36a8800717580ae2fabd9176adc60f` |
| independent.json | `a6760e23995a663e362b23f4234f0c62bf08ed53db08e4acdb8c5a3a8e7b0491` |
| closeout.json | `b11e66e1fafa380bd00bbcc4b837e033a6ffb2924dbcc5f83b0f3bd415647fc8` |

This is one completed full independent vote. The parent must reconcile it
with reviewer A’s separate full vote before promotion.
