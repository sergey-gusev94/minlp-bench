# Retained coupled floor projection: independent full review A, round 1

2026-10-27. **APPROVE FP0–FP6, including every supporting helper,
boundary example, cache/value/operator claim, concrete transformation,
new CP composition, and cost/encoding claim within the stated scopes.**
This is one fresh independent full mathematical review. Prior AS, CP or OG
reviews do not supply a vote on the new projection/composition result.
There are no unresolved mathematical objections or substantive corrections.
The concrete implementation-cost clarification discussed below was applied
and independently checked during closeout; it changes no mathematical claim.

The reviewed frozen main file has SHA256
`3f98f211bbc789cb86aa6a0154e18f4c05618b4d56f8c3d6d5b47ea5a76d6b4c`.
The nine frozen files and manifest are under
`reviews/inputs/retained-coupled-floor-projection-r1/`.
All review scripts, logs and JSON reports are under
`checks/retained-coupled-floor-projection-a-r1/`.
Root/topic AGENTS.md were read. Only local repository sources and
standard-library exact arithmetic were used. No optimizer, LP call,
numerical proposal, network, install, CI inspection, project-wide check or
child agent was used. Producer and frozen files were not edited by this
reviewer.

| Unit | Independent full verdict |
| --- | --- |
| FP0 | APPROVE: compact convex uncut family, uniform same-q zero-value section, finite scalar domain, empty sets and exact rational constructions. |
| FP1 | APPROVE: equality of the entire joint q projection, constructive scaling, all sign/zero/positive-U branches and limits on what is preserved. |
| FP2 | APPROVE: all actual raw/generated coefficients, all 174 q and 1,363 non-q boxes, arbitrary q subboxes, complete row templates, compactness/convexity and redundant natural bounds. |
| FP3 | APPROVE: exact supports and arbitrary q-linear objectives, prescribed serial/parallel trajectories, floor replacement and matching emptiness; policy/cutoff/rounding exclusions. |
| FP4 | APPROVE: nominal dual/outer-certificate embedding, attaining-primal transformation, endpoint filters, old-floor value versus priced-vector distinction, exact feasibility for approximate caches. |
| FP5 | APPROVE: max(ell,T) value formula, actual threshold/root/lower binding, four full retargeted points and bit/coverage facts, strict actual joint non-q projection shrink, and the new CP/OG composition with its initial-state and operator restrictions. |
| FP6 | APPROVE: all nine boundary groups including arbitrary old-floor dual prices; indexed theoretical costs, actual helper work, acquisition/output/bit costs and nonclaims. |

**Independent construction and data checks.** `native.py` reuses this
reviewer's earlier standard-library XML parser, as permitted, but rereads
and reconstructs all current coefficients afresh. It imports no FP scan,
schema, mixing, MC, replay or lower-proof helper. It independently expands
the raw sparse coefficients, objective, bounds and quadratic definitions;
constructs every declared LP row; and compares the complete matrix with
the frozen RCE constructor. `independent.py` additionally builds and
compares the actual pinned CP constructor, independently checks the new
universal schema, creates rebuilt models, expands/scales the four examples,
and checks the new composition and boundary arguments. Importing the pinned
constructors is comparison evidence, not the source of the independently
constructed row coefficients.

The fresh construction matches every box, objective coefficient, row ID,
sense, RHS and coefficient, with fingerprint
`85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec`.
It finds 1,537 continuous fields, 1,957 raw rows, 1,153 unique distinct
direct product definitions, 804 raw affine rows, 4,612 MC planes,
115 column equalities and all 174 capacity RLT rows: 5,705 LP rows,
132 equalities and 58,072 nonzero coefficients. Input and lift roles are
disjoint, each product has exactly one q factor and one non-q outlet,
pool simplexes are disjoint, and complete rectangular columns and raw
capacity supports are checked. No recursive lift, queried square, dropped
target or hidden missing coupling was accepted.

The frozen FP checker was also run in its default read-only mode and
passed all canonical JSON comparisons. Its positive replay is additional
evidence, not the independent review itself. The independent checks passed
eight full old/transformed actual point replays, six rebuilt zero-section
replays including natural clipping, 36 actual CP/floor composition replays,
1,947 abstract same-q map cases, 102 boundary projection grid comparisons,
and 20 direct value-construction cases. Those finite checks supplement the
universal arguments below; they do not replace them.

**FP0–FP1 proof and edge cases.** For p=(q,z) in the upper slice, if
v(p)>=T then p already lies in the band. Otherwise v(p)<T<=0, so v(p)
is strictly negative and alpha=T/v(p) is defined with 0<=alpha<1.
The point alpha*p+(1-alpha)*(q,0)=(q,alpha*z) lies in the uncut convex
family and has affine objective T. Since T<=U it lies in the band.
The reverse projection inclusion follows from band containment. This
proves equality of correlated q vectors, rather than merely equality of
their coordinate extrema.

The reference need not satisfy a negative upper cutoff. The convexity
argument takes place in the uncut family; only its resulting point must
satisfy both objective rows. This distinction is respected in the proof
and the actual application. No strict interior, nonzero flow, optimal
root or face acquisition premise is used. Compactness is needed for
claimed attained minima/supports, not for the pointwise projection proof.

If the old upper slice is empty, the band is empty by containment.
If the old slice has a point, the construction proves band nonemptiness.
T=0 maps a negative-value point to the section; a zero-value point is
kept, without division. Positive-value points under a positive U also
remain unchanged because T<=0. If U>=0 the section itself is upper-feasible.
Empty q boxes or inconsistent pool-simplex boxes cause no exception.
Finite T and U and T<=min(U,0) are explicit requirements; no unbounded or
incompatible scalar regime is implicitly covered.

**FP2 universal actual-model schema.** The independent raw row partition
is exactly the 17 pure-q unit simplexes (raw787–803) and 787 non-q affine
flow rows (raw0–786). All 174 nominal q boxes are [0,1]. Every one of the
1,363 non-q lower bounds is zero and every upper bound is finite and
nonnegative. The objective has zero q coefficients and zero constant;
the raw objective and constraint constants were checked directly from
XML. Thus (q,0) meets every raw flow row and box for any q that meets its
simplexes and chosen subintervals.

Every actual generated row is matched to its template, including all
4,612 MC rows, all 115 complete `sum W-y=0` columns and all 174 fixed
`sum W-P*q<=0` RLT rows with P>=0. Column and RLT validity follows from
the original graph/simplex/capacity identities, not merely a numerical
fit to a supplied point. At the zero section columns vanish and RLT
activity is -P*q<=0. In a product box q in[l,u] subset[0,1], y in[0,b],
the four zero-section MC conditions are exactly 0>=0,
0>=b*(q-u), 0<=b*(q-l), 0<=0. They hold for every q in its interval,
including singleton intervals and zero upper endpoints.

This is a proof for all simultaneous q subboxes C. It does not depend
on the three finite fixtures. Nominal non-q boxes and all fixed rows
remain essential: arbitrary positive demand/lower flow bounds or added
rows need a new schema check. Natural W bounds are harmless here:
the MC rows imply W>=l*y>=0 and W<=u*y<=u*b. Their clipping to [0,u*b]
is redundant even when intersected with the original W bounds. The
polyhedron stays convex, closed and bounded; it may be empty.

**FP3 exact operators.** Joint projection equality immediately gives
the same feasible value set for every linear objective on q. Compactness
gives attained finite min/max supports when the upper slice is nonempty.
Both versions have the same emptiness outcome when it is empty; assigning
a finite endpoint support to an empty set would be incorrect, and is not
done. Coordinate-support hulls therefore give the same exact parallel map.

For prescribed serial directions/sides, the next support is equal on
the same current box. Installing that identical bound and rebuilding
gives another box to which the universal schema applies. Induction gives
equality through every finite prefix; the same reasoning applies to
parallel rounds and to admissible floor replacement. The proof assumes
the same initial box, upper U, other boxes and rows. It proves no identity
of bases, LVBs, stopping decisions, numerical statuses or a schedule chosen
from those data. Changed U, non-q bounds/cuts and original-valid or integer
rounding procedures are correctly excluded from that trajectory identity.

**FP4 cache certificates.** Adding one floor row leaves all nominal rows
and bounds unchanged at the same C,U. Extending a valid nominal support
dual by zero on the new row preserves its coefficient identity and outer
bound. Finite-box residual-corrected outer certificates embed the same way.
The transformed exactly feasible primal keeps the same q-direction value,
so an old attaining primal and matching outer certificate still certify
the exact support. For a raw endpoint attainer the variable box itself
supplies that outer certificate. No support LP is needed solely to apply
this already certified data transformation.

Across replacement of an old floor, the semantic true support value is
unchanged by FP1, but a dual certificate using the old floor need not
remain stationary or exact after that row is changed/removed. Keeping
its nonzero price at a different RHS can weaken its bound; zeroing that
price can destroy the coefficient identity. These are different facts
from nominal zero-price embedding. A nominal certificate or the proven
projection identity can transfer the value without claiming the same
dual/LVB representation.

Approximate optimality brackets require a validated feasible primal,
not an approximately feasible vector. A valid outer bound and that primal
give the same directional bracket after the stated transformation;
the bracket need not be exact or sufficient for a later stopping decision.
Scaling does not repair arbitrary violations: for example, an invalid
q=1+epsilon point with objective zero is kept and remains outside q<=1.
The code replays its actual inputs before transforming them. No generic
tolerance repair, free dual acquisition or blanket solve-skipping/time
claim is made.

**FP5 value formula and actual cache.** If the upper slice is nonempty,
the uncut minimum ell exists, ell<=U, and the section gives ell<=0.
Every band objective is at least max(ell,T). A minimizer with ell>=T
is retained; otherwise its same-q scaling attains exactly T. Thus the
band minimum is max(ell,T), including ell=0 and T=0. If either the uncut
family or upper slice is empty, the text claims no finite minimum.

The independent exact root/lower replay checks every root box/row and
all 122 prices, signs, all 1,537 residual coordinates and box corrections.
It obtains the recorded fractions Lcert and V, with
`0<V-Lcert<1/10000000`. The actual threshold is exactly T=Lcert+4,
and V<T<=U=-40835<0. Scaling the root supplies attainment of T, while
the added row supplies the lower bound. Hence nominal floor optimum T
does not require exact root optimality or a new LP.

The four old examples are exactly the RCE root and the frozen AS patches
for q99 lower0, q144 lower0 and q59 upper1. Their complete expansions
pass all 1,537 boxes and 5,705 actual rows with value V. Scaling every
non-q field and leaving all 174 q fixed gives four fully replayed band
points at exactly T. The common alpha=T/V matches examples.json and has
1,310/1,310 numerator/denominator bits. Expanded coordinate maxima are
1,356/1,350 bits. All recorded q patches, source hashes, values, endpoint
identities, coverage lists and bit/count facts agree.

Coverage is exactly the old 113 lower directions and q59's upper direction;
the root alone covers 111 lower directions and no upper direction. Because
q is unchanged, the transform creates no new raw endpoint filter. These
are exact current-round endpoint certificates, rather than an acquired
all-direction campaign or a persistent protected box.

There is also a valid actual-model strict non-q conclusion. The old
complete non-q root vector lies in the old upper projection. Since all
q objective coefficients vanish, **every** q representative paired with
that same non-q vector still has objective V<T, and hence is excluded
by the new row. The band is nonempty by the scaled point. Its entire
joint non-q projection is therefore a strict subset of the old one, even
though the entire joint q projection is unchanged. This does not imply
that any particular scalar non-q coordinate interval must tighten.

**New CP composition, independently reviewed.** This part is not covered
by historical CP/OG votes. Its dependency is the frozen CP core protecting
P=[0,1/20], together with OG's original threshold. The CP optional mask is
not a premise. I read the full frozen CP/OG statements and model contract,
matched their model/objective/lower-bound identities, independently replayed
both pinned complete CP endpoint vectors against the reconstructed full LP,
checked q85 endpoints and every selected graph identity, and checked the
root in rebuilt boxes containing P. I also independently checked OG's
two complete coefficient identities, price/residual premises and rational
coarsenings, the four actual rank-one products, and the positive 37/45
contradiction at epsilon<=4. Thus the exact assumptions needed for this
composition were checked directly; this review does not claim a new vote
on unrelated CP acquisition/optional-mask or OG discovery results.

In particular, the fresh exact comparison gives
`Uprotect < Lcert+4`, and OG gives every original feasible objective
strictly above Lcert+4 for this same complete raw model. Therefore every
genuine original-incumbent cutoff is above Uprotect. Both CP endpoints
are available in every old sublevel on a q85 interval I containing P,
with the other boxes nominal; the root remains feasible there by nesting.
The same induction starts at any current I containing P, rather than
requiring that a particular earlier trajectory produced I.

At any such I,U, FP1 equates the new-floor and old joint q projections.
A new-floor LP-sound q85 bound update therefore retains the old q85
projection as well. Since that old projection includes both protected
endpoint values, the update retains P. This proves the finite-prefix
induction even when admissible floors and genuine upper cutoffs change.
It does not prove identical policy schedules across changed upper cutoffs.
It cannot restore P after an earlier phase removed part of it. Arbitrary
original-sound nonlinear propagation need not be LP-sound and is excluded.

For every retained I, old nesting and the root witness give
`Lcert<=ell(I)<=V`. The upper slice is nonempty under the genuine cutoff.
Applying the new value formula gives
`max(Lcert,T)<=max(ell(I),T)<=max(V,T)`.
If admissible T>=V is fixed, the minimum is exactly T at every finite
prefix. When T<V is fixed, the remaining q85-only gain is bounded by
`V-max(Lcert,T)<=V-Lcert<1e-7`. Changes in floor T themselves cannot be
counted as benefit from q85 updates. This argument keeps all other
q, flow and lift bounds nominal and inherits no CP optional mask.

As supplementary actual tests, the independent checker replays the old
CP faces/root and their transformed points on four q85 intervals ending
at 1, 1/2, 1/10 and 1/20, with natural clipping, at floors Lcert, V and
Lcert+4. All 36 transformed full replays pass. The induction above, not
these finite fixtures, supplies the universal trajectory claim.

**FP6 all boundary groups.**

| Boundary/example | Full verdict |
| --- | --- |
| Same-q scaling, f=0 and T=0 | PASS. The branch conditions avoid division by zero; negative f and T=0 give alpha0; f=0 is retained. Positive U is covered independently. |
| Positive demand/no section | PASS. y=1+q and v=-y give old projection [0,1] at U=-1; the floor -3/2 imposes exactly q<=1/2. |
| q objective cost | PASS. For -q-y, old upper feasibility is achieved by y=max(0,1/2-q); the band additionally forces q+y<=3/4 and gives exactly [0,3/4]. The geometric section does not have zero value. |
| Positive floor | PASS. q+y<=1 with y>=1/2 leaves exactly q<=1/2. T>0 violates the theorem's scalar requirement despite a zero-value section. |
| Changed upper cutoff | PASS. In 0<=y<=q<=1, -y<=U is feasible exactly for q>=-U at the two stated negative cutoffs. |
| Non-q projection/value | PASS. On the square with v=-y, floor -1/2 changes y to [0,1/2] and the minimum to -1/2 while q remains [0,1]. The actual strict joint non-q example above is consistent. |
| Missing convexity | PASS. Allowed values 0 and -1 supply no objective in [-1/2,-1/4], although the old slice and zero section exist. Compactness alone cannot replace segment closure. |
| Incompatible/empty cutoffs | PASS. T>U makes the band empty; an old slice below a finite model minimum can also be empty. No finite support is inferred in either case. |
| Arbitrary old-floor priced dual | PASS. Unit prices on q<=1,-y<=0,y<=0 sum to objective (1,0) with bound1. Replacing the last RHS by 1/2 changes that bound to3/2; dropping just its price leaves (1,-1), not (1,0). A nominal q<=1 bound embeds with floor price0. |

The author's boundary helper checks finite scalar assertions rather than
proving all projection ranges by itself. The necessary/sufficient scalar
inequalities in the text and the independent derivations above establish
those ranges. No failed assumption is described as necessary in every
possible model outside the theorem.

**Every helper and cost claim.**

| Helper or cost | Verdict |
| --- | --- |
| `sha`, `module`, import chain | PASS. Actual pinned bytes, nominal fingerprint and constructor chain are checked; only standard-library code is imported. Parent/source labels do not substitute for matching coefficients. |
| `encode`, `row`, `mc` | PASS. Exact rational strings, coefficient aggregation/zero removal, all four correct MC templates for every product and supplied q box. Singleton q boxes are valid. |
| `validate_schema` | PASS. Exhaustive source row classification, direct-product/constant/objective/bound checks, and exact generated row matching. The independently reconstructed raw matrix confirms the imported decoder/model roles. |
| `value`, `replay` | PASS. Full raw objective; all 1,537 bounds, all rows, rebuilt MC replacements and both optional objective sides are tested exactly. Natural-clipping feasibility was also independently checked. |
| `retarget` | PASS under its supplied validated-point/T<=0 contract. It scales all non-q fields, keeps all q, and checks the correct nonzero-division branch. It does not claim to validate/repair arbitrary incoming points by itself. |
| `nominal_lower` | PASS on the pinned input: all sign/row/residual/finite-box terms match. Independent replay additionally checks the complete price schema, recorded sums and root/model binding. No stationarity or zero certificate gap is assumed. |
| `actual_examples` | PASS. All four source points, patches, source hashes, full replays, common factor, endpoints, coverage, bits and three rebuilt fixtures match the frozen data. |
| `boundaries`, `main` | PASS. All nine groups reproduce; the default compares canonical JSON without writing, and explicit output is confined to the caller's existing output directory. No optimizer is invoked. |
| Indexed schema O(H+N) | PASS as an abstract explicitly indexed role/template checking contract. H charges actual expansions, duplicates/zeros, coefficients, bounds, objective, indices and provenance. A per-q product incidence index can be built within this work; an arbitrary frontend or the complete concrete helper is not granted this bound. |
| Transformation O(Hobj+N), replay O(H) | PASS. Evaluate the complete actual objective, form alpha, materialize every field and then evaluate every requested row. Root/lower/cache acquisition and validation remain paid. |
| k-point output/compact handles | PASS. Full vectors incur O(kN) field output plus objective/replay work. Immutable source references and alpha do not grant free arbitrary expansion/query, source acquisition or support-dual generation. |
| Rational bit costs | PASS. Dot products, one checked division, per-field rational products and finite row sums have polynomial encoding/work in the complete explicit rational input. Gcds, large integers, comparisons, source bytes and output are charged. No unit-size rational or linear bit-time claim is made. |
| Runtime/savings/priority limits | PASS. No new LP is needed to apply the proven transformation to already certified supports; this is not a net saving over warm LPs, a general skip rule, prevalence result, new convexity theorem or publication-priority claim. |

The concrete RLT loop deserves explicit accounting separate from the
indexed mathematical contract. It scans each `pool['paths']` list for
each q in that pool. A fresh exact count is
`sum_p |Q_p|*|paths_p| = 12,301` candidate-path visits, emitting 1,153
RLT W incidences plus 174 q coefficients. Constructor/support discovery,
parsing, sorting/name work, source hashing/fingerprinting, canonical JSON
and lower/cache validation also pay their actual costs. The original FP6
"can be checked" claim is a valid indexed contract; it did not justify
calling this entire helper linear. I recommended the literal clarification
now verified in closeout. This is factual accounting of unchanged code,
not a substantive theorem or algorithm revision.

**Local comparison and dependencies.** I checked the cited local
cutoff-mixing/frontier and primal–dual/rebuild statements, remaining-benefit
R1–R4 and iterated-OBBT setting, objective-benefit selected-input/slice
contracts, inexact-precision feasible-primal/segment obligations, and the
CI3 fixed-q radial origin premise. They are consistent with the narrower
same-q construction here. The scalar-mask-r2 model has mixed constraints
`A*z>=q*1-b/T`, which reject z=0 for general q, so it does not satisfy
the new uniform section premise. The frozen scalar source, rather than a
mutable CURRENT record, is among the verified source pins.

Focused retained primary-source reads confirm Alfaki–Haugland's standard
PQ proportion/path/column/RLT geometry and warning that lower flows/arc
restrictions are extensions; Gleixner Section3.2's feasible-point filtering
and Remark5's useful dual information from unchanged bounds; Neumaier
Section8's reference-ray construction with its own interior/reference
premises; and Caprara–Locatelli's cutoff/domain-reduction/NRDR comparison
under its stated assumptions. FP does not import missing extracted
displays or claim a new general NRDR equivalence. Local-source comparisons
do not establish publication priority. No unreviewed cut-retargeting/CTR
package was read or used as a premise.

**Targeted commands and integrity.** The final mathematical commands,
from the repository root, passed:

```text
python3 -S -B research-20261026-bound-tightening/reviews/inputs/retained-coupled-floor-projection-r1/check_exact.py --repo-root /home/sgusev/repo/minlp-notes > research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/frozen-check.log
python3 -S -B research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/independent.py > research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/independent.log
python3 -S -B research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/cost.py > research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/cost.log
python3 -S -B research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/integrity.py > research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/integrity.log
```

An initial read-only hash probe checked all nine frozen/live identities,
their byte sizes, all 25 source pins and the dependency JSON entries
before verification. `identity-start.json` records that result and the
freeze-manifest hash. The end check before the prose edit passed those
same checks and the three additional frozen dependency artifacts used
for independent CP/OG premise replay; their exact paths/hashes are in
`independent.json` and `identity-end.json`. No CI result is reported or
inferred.

**Actual-edit closeout.** APPROVE the applied FP6 implementation-accounting
clarification. The independent closeout compared the complete live main
file against the frozen original and verified that the only change is
insertion of exactly:

> The concrete validator constructs each RLT template by rescanning its pool
> path list for each q, so that stage pays sum_p |Q_p| |paths_p| candidate-path
> visits; parsing, sorting, hashing and JSON encoding also pay their actual
> costs. The O(H+N) statement is the indexed schema-checking contract, not a
> whole-helper runtime bound.

The recomputed complete unified diff and both hashes match
`directions/retained-coupled-floor-projection/RECONCILIATION.json`.
The final live main SHA256 is
`721066d06635bf299c777ba110107a4753f0e391ee7db7271dbe42ae8fd5c06b`.
All nine frozen files, the other eight inventoried live files, all 25
source pins and the three extra CP/OG artifact pins remain unchanged.
The freeze manifest also remains unchanged. No code, data, model,
theorem, certificate condition or mathematical premise changed.

The narrow command
`python3 -S -B research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/closeout.py > research-20261026-bound-tightening/checks/retained-coupled-floor-projection-a-r1/closeout.log`
passed; `closeout.json` records its results. This nonsubstantive wording
clarification needs no mathematical rerun or fresh full review pair by
itself. The full approval above applies to the frozen mathematical packet
and to the reconciled live prose. Only the review and its own scratch
artifacts were written by this reviewer.
