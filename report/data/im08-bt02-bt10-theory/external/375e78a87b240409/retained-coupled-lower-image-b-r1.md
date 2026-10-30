# Fiberwise upward-closure packet: independent full review B, round 1

2026-10-27. **PASS for LI0–LI5 and every supporting proof, example,
native-schema extension, cache statement, helper, count and cost in the
stated scope.** This is a fresh full review vote. No AS/FP/CP vote is
transferred to the new extension. No substantive correction or unresolved
mathematical objection remains.

The result concerns explicitly defined upward closures in the non-q
coordinates, equality of a cone of linear minima, and matched-state
endpoint/cache reuse. It establishes neither an actual retained-model
non-q upper-support gain nor equality of mixed-variable trajectories.

## Reviewed inputs and independent evidence

I read root/topic AGENTS and the complete frozen seven-file packet at
`reviews/inputs/retained-coupled-lower-image-r1/`, including the full report,
audit, verification account, checker, canonical output, dependency
inventory and source pins. The frozen main report hash is
`23f64970115a90d768545a423a5e88f468f514ec36195295e897213f97c0d0d9`.
All seven frozen/live identities and all 23 source pins matched at the
start and end. Every dependency entry matches its corresponding pin;
the checked sources total 2,358,122 bytes. No producer, frozen or sibling
file was changed.

The frozen read-only checker passes with `python3 -S -B`. I also wrote
`checks/retained-coupled-lower-image-b-r1/independent.py`. It reuses only
my previous independent raw OSiL decoder/evaluator definitions, without
running their old review or inheriting an earlier result. Current raw
coefficients and all generated rows are decoded/reconstructed afresh.
The independent check does not call the author's LI boundary or retarget
helpers to derive its results.

The separate check confirms:

- Exact identity of all 1,537 boxes, objective coefficients and all 5,705
  normalized rows from raw OSiL to the frozen full constructor.
- The complete zero-section schema: 174 q, 1,363 non-q, 17 pure-q
  simplexes, 787 zero-admitting affine flow rows, 1,153 direct products,
  all 4,612 MC planes, 115 columns and 174 RLT rows.
- Seven full changed-state zero-section replays, rebuilding all 4,612
  planes each time. These include the three author states and four
  additional heterogeneous simultaneous upper changes with zero outlet
  or W upper bounds and natural W clipping.
- Full feasibility of the old root and its independent half-scaled
  non-q vector; exact objectives, unchanged q, 180 strict non-q decreases,
  maximum rational bit lengths and both exact JSON byte counts.
- Eight independently constructed small models, explicit attaining
  primals and coefficientwise raw-row lower duals, reproducing every
  recorded endpoint value.
- 102 additional pointwise order/upward-witness/cache cases; exact
  analytic minima on a nonnegative simplex family with arbitrary signed
  q objective weights; universal negative-component counterexamples;
  zero, equal-cutoff and empty branches; and invalid-feasibility and
  arbitrary-old-floor-price boundaries.

All independent checks pass. These finite regressions support the
proofs below; they are not offered as proofs for all boxes or objectives.

## LI0 and LI1: sets, order and both inclusions

**PASS.** Up(X) is explicitly the Minkowski addition of the nonnegative
z orthant within each *fixed q fiber*. It may extend outside R's box;
no downward-closed/packing assumption on R or order on q is needed.
In particular, calling the object a “lower image” introduces no hidden
alternative convention.

For p=(q,z) in K below the floor, `v(p)<T<=0` makes the divisor strictly
negative and `alpha=T/v(p)` lies in [0,1). Convexity of the uncut R and
the same-q zero section put `(q,alpha*z)` in R with objective exactly
T<=U. Nonnegative z gives `0<=alpha*z<=z`. Above-floor points are kept.
For any nonnegative r, write
`z+r=alpha*z+[(1-alpha)*z+r]`; the bracket is nonnegative. This proves
Up(K) is contained in Up(B), while B subset K gives the reverse inclusion.

The proof uses the section in the uncut set, so its possible violation
of a negative U is harmless. A point of value zero is kept, avoiding
zero division. T=0, T=U<=0, positive U, singleton/zero z boxes and arbitrary
signed q are included. If K is empty B is empty; if K is nonempty the
construction makes B nonempty. Finite T,U and T<=min(U,0) are explicit.
Compactness is needed for the later attained minima, not for this
pointwise set inclusion.

## LI2: exact cone, maximality and cache contracts

**PASS.** For `d=a*q+b*z` with arbitrary a and b>=0, the constructed
point has `d(p')<=d(p)`. Take an old minimizer, supplied by compactness.
Containment gives `min_K d<=min_B d`, and the constructed point gives
the reverse inequality. If an exact minimizer is strictly scaled, the
change is `-(1-alpha)*b*z`; exact equality of minima therefore forces
`(1-alpha)*b*z=0`. This also handles zero entries of b and nonunique
minimizers. Empty K has no finite attained support to report.

The cone is universally maximal under just these premises. For any
particular negative b_j, fix q and all other z components to zero,
take z_j in [0,1], v=-z_j, U=-1/2 and T=-3/4. The old feasible interval
is [1/2,1], the new interval [1/2,3/4], and their minima are b_j and
3*b_j/4 respectively. Since b_j<0 the latter is strictly larger.
Other coefficients and a cannot prevent this counterexample when their
coordinates are fixed. Thus no direction outside b>=0 enjoys the same
universal guarantee, although a particular extra-structured model may
still preserve such a direction.

A valid old lower certificate remains a bound on a subset. For a
nominal/no-floor dual, assign zero multiplier to the added row: its
coefficient identity, signs and bound are unchanged. The retargeted
attaining primal and the old exact bound sandwich the new optimum;
its apparent possible strict improvement cannot occur for an exact old
attainer, by the preceding optimality argument.

For a validated feasible approximate primal p and valid old lower bound
ell, the correct sandwich is
`ell<=min_B d<=d(p')<=d(p)`. The primal upper side may improve, so
certified precision is preserved or improved; numerical reoptimization
need not return the same bracket. Approximate *feasibility* is not
certified by this argument. A pure-q simplex violation persists under
every non-q scale, even if a numerical tolerance accepted it.

Across replacement of admissible floors, exact values transfer through
their common no-floor value. This is a semantic certificate; an
arbitrarily old-floor-priced vector need not retain stationarity or its
bound. The inherited simple max-q example correctly distinguishes the
nominal bound-only dual, the old-floor dual's weaker new bound 3/2,
and the failed stationarity after merely deleting its floor price.
Useful LVBs, bases and numerical policies are not preserved by assertion.
Semantic values need no materialized k-by-N batch; explicit primal
witnesses incur their full expansion/validation costs only if requested.
No initial optimum/certificate acquisition is free.

## LI3: complete native schema and arbitrary upper events

**PASS.** Independent reconstruction agrees with fingerprint
`85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec`,
all 1,537 fields, 804 affine raw rows, 1,153 direct distinct-factor
definitions, 4,612 ordinary MC planes, 115 columns and all 174 fixed
capacity RLT rows, for 5,705 actual LP rows. Every q box is [0,1]
nominally; every non-q lower endpoint and every q objective coefficient
is zero. Raw objective/row constants are zero. The 17 pure-q rows are
exactly the disjoint unit simplexes; the other 787 affine rows admit
zero from every finite side. Lift/input roles are disjoint and no outlet
is another product lift, so there is no recursive rebuilding ambiguity.
All these premises are checked from actual rows and XML, not from a
pooling filename or a selected graph subsystem.

For arbitrary simultaneous q subboxes and non-q boxes [0,d_j], take any
represented q and zero all z. The pure-q rows and q boxes remain true.
Every flow-only row and changed non-q box admits zero. Columns become
zero. RLT rows become `-P*q<=0` with fixed P>=0 and q>=0.
For each ordinary product W=q*y with current y box [0,d], the two
potentially nonzero endpoint conditions at W=y=0 are
`d*(q-u)<=0` and `d*(q-l)>=0`. They hold on [l,u], including d=0
and l=u. An independent W upper bound d_W can be zero or smaller than
the natural bound without excluding the zero section. Optional clipping
to `min(d_W,u*d)` still admits zero. No numerical margin is required.

Consequently the section proof holds separately on every LI3 state,
with every current partner upper endpoint used in every rebuilt plane.
The set remains compact and convex; an infeasible simplex intersection
is covered by the empty case. The seven full replay fixtures confirm
the implementation's changed planes and clipping, while these symbolic
inequalities establish the universal statement. Signed q is admitted by
the abstract theorem but is not smuggled into this nonnegative native
RLT proof. Signed z is outside the order premise and has a separate
failure example.

Positive non-q lower bounds, extra cuts/hulls, changed fixed rows or
different product constructions require a fresh section check. A
previously surviving state or point does not certify those changes.

## LI4: endpoint count, states and complete costs

**PASS.** The two q directions have b=0, and each z lower direction
has b=e_j>=0. Hence `2*174+1363=1711` of `2*1537=3074` ordinary
coordinate endpoint objectives are invariant at each matched state.
The remaining 1,363 non-q upper directions have negative b and are
outside this universal screen. This count is exact; it is neither a
count of new LPs saved against a modern cache/warm-start baseline nor
evidence that any retained-model upper support actually changes.

The theorem compares the two cut sets at the same boxes, rows and U.
Changing upper boxes can alter their common values, even though both
states retain the section. Upper updates may change subsequent states
and thus invalidate any proposed mixed-trajectory identity. Positive
lower events can leave the native class altogether. The theorem does
not say that lower supports, q-only OBBT or later rebuilding are useless.
The economic objective contains negative non-q coefficients, so value
improvement is consistent with unchanged minima in the screened cone.

Given decoded indexed roles, a full sparse template comparison and
index construction cost O(H+N+P) rational operations/storage plus the
stated identity lookups. Checking all new state endpoints costs O(N),
and each product contributes four constant-size rebuilt planes, so
materialization costs O(P). On the normalized explicit model the
objective has at most N nonzero entries; evaluating it and retargeting
one complete supplied point cost O(N) arithmetic. Full untrusted-point
checking pays all O(H+N) row/bound/objective work. Dense direction-sign
classification is O(N). None of these bounds includes acquiring the old
point/dual or hides output when expanded witnesses are requested.

The actual constructor's repeated support searches and pool-path scans
are explicitly charged. Reading every raw row support for each pool
costs at most O(G*(Hr+Rraw)); rebuilding source RLT terms by scanning
all P_g pool paths for each of Q_g sources costs sum_g Q_g*P_g visits.
The remaining row/box/incidence work is O(H+N), with product/column
sorting and exact fingerprint/serialization/parsing work paid separately.
The inherited FP schema validator also rescans its pool paths per q;
this repeats the same type of term a constant number of times and is
included in the conservative actual-helper accounting, not declared
free because its indexed schema contract is linear. Every hash reads
the actual pinned source bytes Bsrc. Dictionary/name handling and output
encoding are not inferred to be free scalar arithmetic.

With input rational lengths bounded by B, s coefficient-point products
and a common-denominator objective sum have O(sB) conservative bit
length. The checked division T/v, when needed, and each scaled field
have O((s+1)B) bits. A residual of t terms with coefficient/point lengths
bounded by L has O(tL)-bit intermediates; the multiplication, sum and
gcd work must be summed at those operand sizes over all rows. Plane
templates use bounded-degree products of input endpoints. Reading,
sorting, fraction reduction, already expanded point bytes and output
remain paid. Thus the bit/storage/output assertions are polynomial
accounting, not linear bit-time, unit-cost rational arithmetic, numerical
conditioning or a speed comparison. k requested dense points require
Omega(kN) fields and their bytes; semantic cache-value transfer alone
does not require printing them.

## LI5: every example and helper

**PASS.** I independently reconstructed each small model and checked its
attaining primal together with a raw-row nonnegative combination equal
to minus the minimizing direction. Each combination gives a valid lower
bound by multiplying <= rows and negating. Equality with the feasible
primal proves the stated endpoint without a solve or vertex search.

| Group | Independently checked conclusion |
| --- | --- |
| Upper support/cone sharpness | z in [1/2,1] becomes [1/2,3/4]; min z remains 1/2, while min (-7/3)z changes from -7/3 to -7/4. The general negative-component proof is not restricted to -7/3. |
| Signed z | On [-1,-1/4], adding z>=-1/2 raises min z from -1 to -1/2 despite the geometric zero section; nonnegative z is material. |
| Missing section/demand | x+y=1 and floor y<=1/2 raise min x from 0 to 1/2. The lower certificate is `(-x-y<=-1)+(y<=1/2)`. |
| Positive-non-q exact attainer | The independent boxes with v=-y admit exact min(q+x)=0 at (0,0,1); retargeting to (0,0,1/2) leaves the positive-coefficient non-q part zero and its objective unchanged. |
| Positive lower event | After y>=1 in q-x+y<=1, floor x<=1/2 gives q<=1/2 by summing those three rows; min -q changes -1 to -1/2. The old unmodified state had the section; the event destroys it. |
| Changed U | z<=q and new z>=1/2 give q>=1/2 by summing them; min q changes 0 to 1/2. Each matched state separately satisfies the theorem. |
| Changed rows | At the same objective band, adding z<=q changes min q 0 to 1/2, though each model admits its same-q zero section. |
| Changed upper bound | x<=q, y<=1-q and U=T=-1 force x=q,y=1-q; adding x<=1/2 gives max q=1/2. Summing q+y<=1, -x-y<=-1 and x<=1/2 gives its exact dual bound. Both states retain the section. |
| Parameter/empty group | T=0, value=0 kept, T=U<=0, empty K, positive floor and T>U are handled with the stated branch/domain distinctions. The last two can empty a previously feasible slice and are not invariance claims. |

The inherited FP q-cost counterexample correctly demonstrates why
section objective zero is essential; a geometric zero section alone
does not meet LI0. These small floors are geometric scope examples,
not original-valid cuts supplied by their original feasible sets.

The native half-scaling regression has exact T=V/2 and U=V/4 with V<0,
so alpha=1/2. Both complete points pass every nominal box/row and the
new point passes both objective inequalities. It strictly decreases
180 non-q coordinates. Their maximum numerator/denominator lengths
are 1,247/1,248 bits in each point; their specified compact JSON arrays
are exactly 126,958/126,986 bytes. These data are all independently
recomputed. No support optimum or scalar upper improvement is acquired
by this supplied feasibility point. Its synthetic T is **not
original-valid**: it is above the known feasible incumbent's objective,
as the packet explicitly distinguishes. The separate actual original-
valid T=Lcert+4 comes from frozen FP/OG, not this regression or a new LP.

| Helper/data unit | Full verdict |
| --- | --- |
| `module`, `source_check`, CLI/main | Correct pinned imports/dependency reconciliation; default compares canonical data read-only, explicit --output captures a report. Seven file/23-source identities and byte totals pass. |
| `activity`, `replay` | Exact full-row activities, equality/inequality senses and every box are checked; supplied arrays have correct lengths. |
| `rebuild` | Every current q/outlet box is used for all 4,612 actual ordinary planes; optional W clipping admits zero and cannot alter a later product factor because outlets are not lifts. |
| `native` and inherited FP schema checker/CP constructor | Full matrix identity/premises, simultaneous upper fixtures, synthetic point, all counts/bit/byte flags pass. The finite fixtures are correctly separated from the universal symbolic proof. |
| `boxes`, `endpoint` | Actual fixed small arrays have matching dimensions, every primal row holds, all dual prices are nonnegative, the complete coefficient sum is minus d and its bound equals the primal. No numerical solver is hidden. |
| `boundaries` and nested retarget | All eight endpoint groups and parameter cases pass; strict exact-attainer scaling agrees with the cone theorem. |
| `checks.json`, dependencies, audit, verification | All values reproduce and scope flags correctly reject support-optimality/native-upper-gain/original-validity claims for the synthetic point. Historical author verification is not a review vote or CI evidence. |

## Source comparison and disposition

I read the relevant frozen FP0–FP4 theorem/schema/cache passages anew.
LI is an order consequence of its same-q map, with new upward-set and
support-cone statements plus the zero-preserving upper-state extension;
it is not a new radial repair principle. Generic mixing/frontiers in
paper cutoff.tex and remaining-benefit R2/R4, witness filtering/protection
and acquisition costs in certificates.tex, and corrected dual/cutoff
brackets in constraints.tex are acknowledged antecedents. The iterated-
OBBT Section 1 operator setting does not license a mixed trajectory here.

The new comparison passages were also checked directly: direct-closure
Sections 1/2/8 solve a distinct square-completion closure with paid setup;
scalar-cache-closure Sections 1/2/3/6 solve a specified cached surrogate;
CTR0/CTR1 already use the same-q zero origin and single-witness radial
frontier; EC2/EC3 obtain genuine row/cutoff/rebuilt-envelope gain on another
retained model; automatic-sensitivity's post-AS1 paragraph uses simultaneous
greatest-point attainment for nonnegative maxima; RA5 demonstrates actual
lower-support/rebuild complementarity. None contradicts matched-state
cone-minimum equality, and none supplies a hidden new optimum here.

The local primary passages support the bounded comparisons: Alfaki–
Haugland's zero-flow convention and PQ structure; Neumaier Section 8's
reference-ray/projection penalties; Araya's Introduction, Definition 3
and Proposition 1 on monotone interval endpoint evaluation; and Gleixner
Sections 2.1/3.2/3.3 on LVBs, filtering and warm starts. LI's set-order
consequence is distinct from a derivative-sign recognition or hull-
consistency algorithm. No absence claim reconstructs missing extracted
equations or establishes publication priority. No pending envelope-
rebuild package or mutable wrapper is a mathematical premise.

Commands actually run from `/home/sgusev/repo/minlp-notes`:

```
python3 -S -B research-20261026-bound-tightening/reviews/inputs/retained-coupled-lower-image-r1/check_exact.py --repo /home/sgusev/repo/minlp-notes > research-20261026-bound-tightening/checks/retained-coupled-lower-image-b-r1/author-replay.log
python3 -S -B research-20261026-bound-tightening/checks/retained-coupled-lower-image-b-r1/independent.py > research-20261026-bound-tightening/checks/retained-coupled-lower-image-b-r1/independent.log
```

Both passed. Inline start/end SHA256 inventory checks also passed; results
are saved in this review's scratch `independent.json` and inventory files.
No numerical LP, nonlinear solver, network, installation, CI inspection,
project-wide check or child agent was used. All new files are this
report and review-owned scratch.

LI0, LI1, LI2, LI3, LI4 and LI5 receive this reviewer's full PASS vote.
There is no required correction, new support optimum or performance
claim. Substantive mathematical changes require a fresh full pair.
