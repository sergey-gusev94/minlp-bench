# Lower-floor q-projection packet: independent full review B, round 1

2026-10-27. **PASS for FP0–FP6, including the new CP composition,
supporting mathematics, universal schema, examples, cache boundaries,
helpers and cost claims in their stated scope.** This is one fresh full
independent vote. Prior AS, CP or OG votes do not review the new result.
I found no substantive mathematical correction or unresolved objection.

The result preserves the entire correlated q projection when an
admissible lower floor is added at a fixed upper cutoff. It can raise the
economic minimum and strictly shrink the joint non-q projection. It
does not imply that OBBT, further support certification or dual information
has no value, or that a solver policy takes the same actions.

## Packet and independent checks

I read root/topic AGENTS and the complete frozen nine-file packet at
`reviews/inputs/retained-coupled-floor-projection-r1/`, including the main
report, local audit, verification account, checker, all three data outputs,
dependency inventory and source hashes. The frozen main report SHA256 is
`3f98f211bbc789cb86aa6a0154e18f4c05618b4d56f8c3d6d5b47ea5a76d6b4c`.
All nine frozen/live identities and all 25 source pins matched at the
start and end. I also checked every entry in dependencies.json. The
manifest's metadata-cleanup note changes no mathematical input or code;
the review relies on the immutable identified CP/OG/scalar versions and
their stated premises, rather than mutable CURRENT records or stale
author-time status strings.

The frozen author checker passes read-only under `python3 -S -B`.
I separately wrote `checks/retained-coupled-floor-projection-b-r1/independent.py`.
It reuses only my earlier independent OSiL decoder/evaluator functions;
it does not run their earlier review or inherit an earlier PASS. Every
current raw coefficient, box, role, objective and generated row is decoded
and compared afresh. No author's schema or retargeting function supplies
the independent calculations.

The independent check freshly establishes:

- Exact identity of all 1,537 boxes, the full raw objective and every one
  of the 5,705 actual normalized LP rows, reconstructed from raw OSiL.
- All 17 pure-q simplexes, 787 zero-admitting flow rows, 174 unit q boxes,
  1,363 non-q boxes with zero lower endpoints, 1,153 direct products,
  4,612 McCormick rows, 115 columns and 174 RLT rows.
- All 122 nominal lower prices, all 1,537 residual slots, exact RHS and
  box-correction sums, and the root's exact full feasibility/value.
- All four compact example reconstructions, their original full-row
  feasibility, scaled full-row feasibility at T, unchanged q, all endpoint
  coverage lists, alpha, and the claimed maximum rational bit lengths.
- 10,377 additional zero-plane/natural-bound checks on signed-free
  nonnegative product boxes with several singleton/intermediate q boxes,
  plus complete simultaneous fixed-q and intermediate-box zero sections.
- 180 rational pointwise theorem checks in a separately specified convex
  family, exact scalar-interval checks of its joint projection/value
  statement, prescribed support-trajectory fixtures, all boundary groups,
  nominal/old-floor dual distinctions and a failed-feasibility example.
- The two actual CP face points' full nominal feasibility, selected graph
  equalities, objective values and exact protection-threshold comparison.
  Their retargeted versions preserve the q85 faces, selected graphs and
  rebuilt [0,1/20] selected planes. The scaled economic root passes those
  planes as well. This supplements the universal composition proof.

These are exact mathematical checks, with no optimizer. The finite
fixtures support the general arguments; the universal statements are
justified by the proofs and exhaustive row templates, not sampling.

## FP0 and FP1: theorem and all scalar boundaries

**PASS.** Let p=(q,z) be any point of the old upper slice. The new slice
is a subset, so one projection inclusion is immediate. If v(p)>=T,
p already supplies the reverse inclusion at q. Otherwise
`v(p)<T<=0` gives a strictly negative denominator and
`alpha=T/v(p)` in [0,1). The same-q section and p are both in the
uncut convex set. Their convex combination is `(q,alpha*z)`, has affine
objective exactly T, and satisfies T<=U. This proves the reverse inclusion
point by point while preserving every component of q simultaneously.

The reference itself need not be under U. With U<0 it generally is not;
convexity is applied to the uncut set and the result is then tested at T.
No strict interior or relative-interior premise is used. An affine
objective suffices because the section's value is zero; homogeneity in
all coordinates or feasibility of `(0,0)` is not needed.

If the upper slice is empty, the band is empty by containment; if it is
nonempty, the construction proves the band nonempty. T=0 maps a
below-floor point to the section with alpha=0. A zero-objective point is
kept, so no zero division occurs. Positive U causes no difficulty, and
for U>=0 each represented q already has a cutoff-feasible section.
Compactness is needed for attainment/value minima later, not for this
pointwise projection argument. Both finite scalars are explicitly
restricted by T<=min(U,0). This restriction cannot be silently extended
to T>U or a positive floor.

## FP2: complete universal native schema

**PASS.** Independent raw decoding and reconstruction match the declared
full fingerprint
`85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec`.
There are 1,537 continuous finite-box fields, comprising 174 q and 1,363
non-q fields; the latter comprise 210 affine/physical flows and 1,153 W
lifts. The raw rows are 804 affine plus 1,153 product definitions. No
original raw row or restored q114 RLT has disappeared.

The only q-containing raw affine rows are the 17 disjoint pure-q unit
simplexes. The other 787 raw affine rows have no q and admit zero from
both finite sides. Every non-q lower box endpoint is zero; upper endpoints
are nonnegative and finite. Every q has raw box [0,1] and zero objective
coefficient. The raw XML objective constant is zero, as independently
checked by the decoder. The raw row constants are zero.

Every product definition is a unique distinct-factor direct equality
`W=q*y`. The q, outlet and lift roles are disjoint, every product is
accounted for, every column has its declared full source support, and
each RLT row has its actual capacity coefficient P>=0. Independently
rebuilding every row gives exactly the 804 normalized raw affine rows,
4,612 MC rows, 115 column equalities and all 174 RLT rows in the frozen
constructor. Thus the schema is a complete matrix identity, rather than
a feasibility test on a favorable subsystem.

For any closed q subboxes C inside [0,1], take a q satisfying C and all
the simplexes and set every non-q field to zero. All raw flow rows,
boxes and columns hold. An RLT becomes `-P*q<=0`, using q>=0.
For one rebuilt q interval [l,u] and nominal outlet [0,b], the only
nontrivial MC endpoint inequalities at y=W=0 are `b*(q-u)<=0` and
`b*(q-l)>=0`. They hold for q in [l,u], including singleton boxes and
b=0. This proves the uniform section for every C, even when every q box
changes at once. Empty simplex intersections simply make R(C) empty.

Natural product clipping contains zero: the lower natural endpoint is
zero and its upper endpoint is nonnegative. Moreover the rebuilt planes
imply `W>=l*y>=0` and `W<=u*y<=u*b`; hence intersecting those natural
bounds with nominal W boxes is redundant here. This does not justify
arbitrary other lift or partner-bound propagation. The new LP is a
closed bounded intersection of affine rows and boxes, so compactness
and convexity hold uniformly. Additional positive demand/flow lower
bounds, q costs, coupled cuts or different hulls require a new section
check; the pooling name alone supplies none of these premises.

## FP3: support maps and prescribed trajectories

**PASS.** Equality of joint q projections implies equality of their
images under every linear function supported on q, and therefore the
same coordinate supports. On a nonempty compact slice the extrema are
attained. On an empty slice both variants are empty; there is no finite
support value to cache. Taking all coordinate extrema yields the same
parallel map at a common box.

For a prescribed serial schedule, the first exact support and endpoint
agree; after installing that identical endpoint both models have the
same q box. FP2 supplies the section there, so the same argument applies
to the next support. Induction proves each finite prefix and matching
emptiness. The parallel-round proof is identical at round boundaries.
Admissible floors may change between these matched steps because the
theorem holds separately at each common box with the same upper U.

This is not an identity of economic objectives, bases, LVBs, numerical
statuses, rounding or policy decisions. A policy using changed economic
values or duals can choose a different schedule. Changing U between
the two compared problems, changing non-q bounds, adding other rows or
using original-valid nonlinear deductions does not satisfy this exact
operator comparison. q-only OBBT can still tighten under the common map.

## FP4: exact and approximate support caches

**PASS.** A valid nominal/no-floor dual certificate embeds in the enlarged
row system by assigning the new floor multiplier zero. All old
coefficient identities, signs and outer bounds are unchanged. The
primal transform gives a new feasible point with exactly its old q
directional value. If the two formerly agreed, they still agree; raw
bound attainers may use the trivial variable-bound outer certificate.
This proves cache transfer, not free acquisition of a primal/dual pair.

When replacing an old floor with another admissible floor, true support
values agree through FP1. A nominal certificate or the semantic theorem
can transfer that exact value. An arbitrary old-floor dual vector need
not transfer its representation or old bound. The stated example is
correct: unit prices on `q<=1`, `-y<=0`, `y<=0` sum to objective (1,0)
and old upper bound 1. Changing the last RHS to 1/2 yields 3/2; dropping
only its price leaves coefficients (1,-1). The nominal q-box certificate
with every floor price zero avoids both problems. Useful alternative
dual information and bases may still differ.

For an approximate optimality bracket, the outer bound must be valid and
the primal must pass actual feasibility. Scaling then retains its q
value and the same bracket precision; it does not turn approximate
optimality into exact optimality. Approximate row feasibility alone is
not sufficient. For example a zero-non-q point violating a pure-q
simplex retains that violation under every proposed non-q scale. This
also demonstrates why the theorem cannot be a blanket tolerance-repair
or solve-skipping rule. Cache validation and possible further refinement
or dual acquisition remain paid and potentially useful.

## FP5: values, actual examples and the new CP composition

**PASS for all claims, with CP/OG dependency premises explicit.**

For nonempty R(C), compactness gives a minimizer and the section implies
ell(C)<=0. If the upper slice is nonempty then ell(C)<=U. Any band point
has value at least max(ell(C),T). If ell(C)>=T, the old minimizer attains
that bound. Otherwise its segment to its same-q section attains T.
Consequently the band minimum is exactly max(ell(C),T). Empty R(C) or
empty upper slices have no finite minimum under this statement. The
ell(C)=0 branch needs no division.

The supplied lower certificate matches all 122 row prices and all 1,537
residual terms. Its exact Lcert, T=Lcert+4, root V and U=-40835 satisfy
`Lcert<V<T<U<0` and `V-Lcert<1e-7`. No exact root optimality is assumed.
OG's frozen established statement is `v(original)>Lcert+4` on this same
raw model and objective, so T is an original-valid floor. Its proof is
a dependency for that validity, not for the abstract projection theorem.
Nominal ell<=V<T gives a band minimum exactly T, reproducing the prior
CP nominal-cut value conclusion by a different same-q construction.

All four example points reconstruct from the pinned RCE root and the
specific frozen AS patches. Their old full-box/full-row values equal V.
The common scale alpha=T/V is strictly between zero and one and has
1,310/1,310 numerator/denominator bits. Scaling every non-q field and
leaving all q untouched gives exact objective T and full feasibility
under both objective rows. Maximum coordinate bit lengths match
1,356/1,350. Their union covers precisely 113 raw lower q endpoints
and upper q59, and retains those 114 exact directions after scaling.
The root alone covers 111 lower and zero upper endpoints. No new raw
direction or general all-support campaign is hidden in these examples.

The actual data also prove strict shrinkage of the **joint non-q
projection**. The old non-q root block belongs to the old upper slice's
projection. Since q costs and the objective constant vanish, every
representative with that same entire non-q block has objective V<T,
and is excluded from the new band. The scaled point proves the band is
nonempty. Set containment plus this excluded block proves strict
shrinkage, even while FP1 preserves the entire joint q projection.
This is a direct consequence of the frozen coefficients and point; it
does not assert shrinkage of any particular one-dimensional non-q bound.

For the CP composition I read the exact frozen CP core and OG statements
and checked their matched model/lower/root data. The frozen CP core
protects P=[0,1/20] under old-LP-sound q85-only updates with all other
bounds nominal, provided the upper cutoff exceeds its exact Uprotect.
Its two face points have q85 equal to the endpoints, all five selected
graphs exact, and complete full-model feasibility. Their maximum
objective, including the root V, equals the recorded Uprotect and is
strictly below Lcert+4. OG's pointwise strict original threshold puts
every genuine incumbent cutoff above this Uprotect. These dependency
statements are the precise premises used; no unreviewed cut-retargeting
claim or optional CP mask is needed.

Start nominally or at a current interval I containing P, with other
bounds nominal. Apply FP1 on this actual I and its current genuine U.
The new floor LP has the same q85 projection as the old upper slice.
Therefore any new-floor LP-sound q85 endpoint update retains that old
projection and, in particular, both CP endpoints. This proves P survives
by induction, even when admissible floors or genuine upper cutoffs
change between updates. It does not restore an endpoint already removed
before this starting condition, or prove identical policy-selected
schedules with changed data.

Every resulting uncut ell(I) is at least Lcert by nesting and at most
V by the retained CP economic root. It is below the genuine U. The
proved minimum formula therefore gives exactly max(ell(I),T), between
max(Lcert,T) and max(V,T). For fixed admissible T>=V this is exactly T
at every finite permitted prefix. For T<V, the available q85-only value
ceiling is at most `V-max(Lcert,T)<=V-Lcert<1e-7`. Changes to T itself
are not q85 economic gains. All other boxes remain nominal; CP's
optional inactive-factor/nonfactor mask is not inherited. These are
newly reviewed consequences, not transferred review votes.

## FP6: complete boundary and helper review

**PASS.** The nine groups, counting the scaling/zero group, have the
following independently derived meanings:

| Group | Exact conclusion and verdict |
| --- | --- |
| Same-q scaling, T=0 and f=0 | Negative f scales to T; T=0 gives alpha=0; f=0 is kept. PASS. |
| No section, y=1+q | With U=-1 every q in [0,1] is feasible; floor -3/2 restricts q to [0,1/2]. PASS. |
| q objective cost, v=-q-y | Old projection is [0,1]; floor -3/4 and U=-1/2 give [0,3/4]. Necessity follows from y>=0 and sufficiency from y=max(0,1/2-q). PASS. |
| Positive floor, q+y<=1 | Old projection [0,1] becomes [0,1/2] when y>=1/2. PASS. |
| Changed U, 0<=y<=q<=1 | Feasibility at U<0 requires q>=-U, yielding the stated distinct [1/4,1] and [3/4,1]. PASS. |
| Non-q/value change, v=-y | At U=0, floor -1/2 leaves q unconstrained, changes y from [0,1] to [0,1/2] and value from -1 to -1/2. PASS. |
| Nonconvex y in {0,1} | The old upper slice admits y=1, but neither available objective value lies in [-1/2,-1/4]. Convexity/segment closure is material. PASS. |
| Incompatible or empty cutoffs | T>U gives an empty band; e.g. an upper threshold below the entire value range gives an empty old slice. No finite supports may be claimed. PASS. |
| Arbitrary old-floor dual prices | The exact coefficient sums and 1 versus 3/2 bounds above prove the intended cache boundary. PASS. |

These are scope counterexamples, not assertions that every failure of a
sufficient premise necessarily changes a projection.

| Checker helper or output | Full verdict |
| --- | --- |
| `sha`, `module`, `encode`, CLI | Correct immutable CP binding, standard-library module loading and exact Fraction encoding. Default mode only compares canonical outputs; explicit output mode writes its three JSON outputs. PASS. |
| `row`, `mc` | Duplicate coefficient aggregation, zero removal and all four actual MC signs/RHSs are correct for rebuilt q intervals. PASS. |
| `validate_schema` | Exhausts every raw and actual generated row, verifies all q/non-q/objective premises and exactly matches complete templates. Universal C conclusion is symbolic, not a finite fixture inference. PASS. |
| `value`, `replay` | Complete objective, full boxes and rows, replacing every MC row when all q boxes change, with exact floor/upper checks. PASS. |
| `retarget` | Correct keep/negative-divisor branches, all non-q fields scaled and q fixed. It relies on supplied full feasibility and validated schema; it is not a standalone residual repair. PASS. |
| `nominal_lower` | Correct price sign, every full residual and finite-box correction. The pinned price list is unique; my independent reader separately checks uniqueness rather than silently deduplicating. PASS for this immutable input. |
| `actual_examples` | Exact four source reconstructions, two full replays per point, alpha, coverage, simultaneous q-box fixtures and zero cases. Source binding and every recorded bit length match. PASS. |
| `boundaries` | All nine records accurately summarize finite scalar checks and the analytical examples reviewed above. PASS. |
| `main`, schema/examples/boundaries JSON | All canonical fields reproduce exactly; claimed counts and scope strings agree. PASS. |
| Dependencies/source inventory/verification account | Nine artifacts and 25 pinned sources match. Metadata cleanup has no mathematical effect. Historical author runs are distinguished from this review. No solver or CI result is inferred. PASS. |

## Costs, bits, sources and final disposition

**PASS in the explicitly stated indexed-schema contract.** A complete
indexed list permits one coefficient-incidence pass to validate raw row
roles and construct product/source/column indexes, then one comparison
per emitted template coefficient. Including actual variables, bound,
objective and provenance entries gives the advertised O(H+N) rational/
index work and storage for that validation contract. This is not an
asymptotic bound on arbitrary parsing, model construction or the complete
retained Python run. The packet explicitly keeps actual parsing,
sorting/naming, source bytes/fingerprints and acquisition costs paid.

In particular, the present helper builds each RLT by scanning a pool's
paths for each q. Its actual extra work includes
`sum_pool |q_pool|*|paths_pool|` membership visits; sorting lists/names and
JSON serialization have their actual comparison/byte costs. The claimed
schema-validation contract is achievable by building source-star indexes
once, but must not be cited as proving this helper's total work linear.
No producer correction is required: its wording says “can be checked”
given indexed roles and explicitly disclaims a linear frontend/constructor
bound or a runtime advantage.

I also approve the following optional literal implementation-accounting
clarification proposed during review:

> The concrete validator constructs each RLT template by rescanning its
> pool path list for each q, so that stage pays sum_p |Q_p| |paths_p|
> candidate-path visits; parsing, sorting, hashing and JSON encoding also
> pay their actual costs. The O(H+N) statement is the indexed
> schema-checking contract, not a whole-helper runtime bound.

This states the actual loop reviewed above and changes no mathematical
contract, code or data. It is not a substantive mathematical revision.
If applied live, its exact diff and immutable-input identities should be
checked separately; the frozen review evidence remains unchanged.

Given a validated full point, the objective dot product and alpha take
O(Hobj) arithmetic; materializing the whole point takes O(N). A full
replay pays O(H) actual coefficient/bound work. k complete output vectors
cost O(kN) fields plus actual objective/replay work. Compact alpha/source
handles do not make expansion, random field queries, source validation
or output free. The current checker pays for all four old and four
scaled complete replays and its additional fixtures/lower replay.
No nominal support dual or endpoint optimum is generated for free.

With actual input rational length L, finite objective sums have
polynomial encoding; their denominators' product has bit length bounded
by the sum of input denominator lengths. The one checked nonzero
division T/v and one multiplication per scaled field preserve polynomial
encoding. Full-row sums, Fraction gcd/reduction, comparisons and output
pay their operand lengths. Large actual alpha/coordinate bit counts
confirm why arithmetic visits are not bit-time or conditioning claims.
There is no near-linear bit bound or warm-LP advantage established.

The bounded source comparison is accurate. I checked the relevant
protected-witness/value/cost passages in the paper certificates, mixing
and frontier passages in cutoff.tex, primal–dual bracket and corrected
stored-dual passages in constraints.tex, R1–R4 of remaining-benefit,
and the iterated-OBBT monotone/sequential setting. Objective-benefit
T1/T3/T5 and inexact-precision P1/P2 already supply fixed-family witness
and segment-repair ideas; they do not make the new uniform section free.
CI3's zero-origin radial repair is at a fixed rational q, whereas FP2
checks the stronger all-q-box condition afresh. The AS examples are old
current-round points; OG original validity and CP protection are separate
identified dependencies. The scalar-r2 rows `A*z>=q*1-b/T` can reject
z=0, so its complexity example does not contradict this theorem.

I also read the local primary passages: Alfaki–Haugland's zero-flow
quality discussion, lower-flow extensions and PQ columns/RLT/MC
description; Caprara–Locatelli Sections 3–5 and Assumptions 2–4 around
Theorem 1; Gleixner et al. Section 3.2/Algorithm 1/Remark 5; and
Neumaier Section 8's reference/interior-point projection penalties.
The extraction has missing displays, and no conclusion here reconstructs
them as unprovided source theorems. Convex mixing, radial contraction,
current-round filtering and generic protection are acknowledged
antecedents. The surviving specialization is this complete model's
uniform same-q section and its scoped opposite-floor consequences.
Neither the local search nor this review establishes publication priority,
model prevalence, solver-time savings or dual/policy identity.

Targeted commands actually run from the repository root:

```
python3 -S -B research-20261026-bound-tightening/reviews/inputs/retained-coupled-floor-projection-r1/check_exact.py --repo-root /home/sgusev/repo/minlp-notes > research-20261026-bound-tightening/checks/retained-coupled-floor-projection-b-r1/author-replay.log
python3 -S -B research-20261026-bound-tightening/checks/retained-coupled-floor-projection-b-r1/independent.py > research-20261026-bound-tightening/checks/retained-coupled-floor-projection-b-r1/independent.log
```

Both final commands passed; the independent command was repeated only
after adding the requested actual non-q-projection implication and CP
selected-plane checks. Inline SHA256 checks also passed. Results are
saved in `independent.json` and start/end inventory reports. No network,
optimizer, dependency installation, CI inspection, project-wide check or
child agent was used. No frozen or producer file was changed.

Three optional CP evidence files read for the independent composition
check (`endpoint-zero.json`, `endpoint-twentieth.json` and
`conditional-combination.json`) also match their immutable CP manifest.

FP0, FP1, FP2, FP3, FP4, FP5 and FP6 each receive this reviewer's full
PASS vote, including all supporting claims and the new CP composition.
A substantive mathematical revision requires a fresh pair; there is no
pending revision or unresolved objection from this review.

## Actual live-edit closeout

2026-10-27. **PASS.** I independently inspected the applied live FP6
clarification. Exact text replacement verifies that the previously
approved two sentences about rescanning each pool's path list, the
`sum_p |Q_p| |paths_p|` candidate-path visits and the separate parsing/
sorting/hashing/JSON costs are the entire change to live RESULTS.md.
The mathematical O(H+N) indexed-schema contract, all theorem statements,
code and data are unchanged.

The live RESULTS SHA256 is
`721066d06635bf299c777ba110107a4753f0e391ee7db7271dbe42ae8fd5c06b`.
The frozen before hash remains
`3f98f211bbc789cb86aa6a0154e18f4c05618b4d56f8c3d6d5b47ea5a76d6b4c`.
I recomputed the full unified diff and both hashes and matched them
exactly to `directions/retained-coupled-floor-projection/RECONCILIATION.json`,
whose SHA256 is
`522225a2dd660af2debe1ff6f9e67bcb138275f75758cde79c366c0e7a670200`.
All nine frozen artifacts, the other eight inventoried live artifacts,
all 25 source pins and every dependency-inventory entry remain unchanged.
Thus the original manifest identifies the immutable reviewed freeze,
and the separate reconciliation record identifies this literal live-only
implementation-accounting addition.

The targeted inline Python closeout used exact text replacement,
`difflib.unified_diff` and SHA256 checks; its result is saved in
`checks/retained-coupled-floor-projection-b-r1/literal-closeout.json`, PASS.
No model or mathematical rerun was needed or performed for this prose
addition. It is not a substantive mathematical revision. The full
FP0–FP6 PASS vote above remains in force with no pending condition.
No producer or frozen file was changed by this reviewer.
