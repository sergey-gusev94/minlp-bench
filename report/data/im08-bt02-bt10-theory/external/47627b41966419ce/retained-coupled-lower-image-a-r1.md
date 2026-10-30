# Retained coupled lower image: independent full review A, round 1

2026-10-27. **APPROVE LI0–LI5 and every supporting theorem, helper,
endpoint example, parameter boundary, native-state extension, cache and
cost claim within the stated scopes.** No mathematical corrections are
required and no objection remains unresolved. This is one fresh complete
independent review; no earlier AS/FP/CP vote is transferred to LI.

The frozen main SHA256 is
`23f64970115a90d768545a423a5e88f468f514ec36195295e897213f97c0d0d9`.
The target is `reviews/inputs/retained-coupled-lower-image-r1/` and this
review's artifacts are confined to
`checks/retained-coupled-lower-image-a-r1/` and this report. Root/topic
AGENTS.md were read. Only local sources and standard-library exact
arithmetic were used. There was no optimizer, numerical LP, nonlinear
solve, web access, install, CI inspection, project-wide check, child
agent or producer/frozen/sibling edit. The other review was not consulted.

| Unit | Full independent verdict |
| --- | --- |
| LI0 | APPROVE: compact convex uncut family, nonnegative z, uniform same-q section, explicitly fiberwise Up definition, finite admissible scalars and emptiness. |
| LI1 | APPROVE: constructive componentwise domination, both upward-closure inclusions, signed-q freedom and all zero/finite-cutoff/empty branches. |
| LI2 | APPROVE: all directions with arbitrary a and b>=0, attained support equality, strict-scaling condition, universally maximal cone, exact/approximate cache sandwiches and priced-dual limitations. |
| LI3 | APPROVE: complete native schema, arbitrary simultaneous non-q upper boxes with lower0, q subboxes, every rebuilt product plane, natural W clipping, zero-throughput/singleton cases and matched-state scope. |
| LI4 | APPROVE: 1,711/3,074 labelled endpoint objectives, 1,363 upper directions only not ruled out, no actual scalar-upper improvement/trajectory claim, and all construction/lookup/constructor/hash/sort/gcd/bit/output costs. |
| LI5 | APPROVE: all eight exact primal/raw-dual endpoint groups, the parameter group, inherited q-cost distinction and synthetic/native original-validity separation. |

**Independent evidence.** `native.py` reuses this reviewer's own XML
parser but rereads and checks all current coefficients afresh. It
independently expands the sparse raw matrix, bounds, objective and
quadratic definitions and reconstructs every declared LP row. It imports
the pinned constructors only to compare their full output against that
independent construction. `independent.py` supplies a separate native
state builder, complete point replay, endpoint/raw-dual verification,
upward-membership constructions and support-cone/cache boundary tests.
The actual LI rebuilt rows are also compared coefficientwise with this
independent builder on four states, including heterogeneous upper boxes.
The frozen default checker is complementary evidence, not the review vote.

Fresh reconstruction matches all 1,537 bounds and all 5,705 rows,
including 58,072 nonzero row coefficients. It accounts for all 1,957
raw rows: 804 affine and 1,153 unique distinct direct-product definitions;
all 4,612 MC rows, 115 complete columns and 174 fixed RLT rows are
present. Input and lift roles are disjoint and y operands are not W
outputs. The fingerprint is exactly
`85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec`.
There is no omitted selected target, recursive product or unsupported
extra nonlinear occurrence.

The independent checks pass five complete rebuilt zero-section replays,
including natural clipping, four complete changed-row comparisons
(18,448 MC rows), the old/half-scaled root replays, all 18 endpoint
primal/raw-dual certificates in the eight small groups, 2,008 Up-membership
constructions and 12,048 cone-domination checks. The universal statements
rest on the proofs below, not these finite regressions.

**LI0–LI1, order and upward closure.** Up orders only the non-q block,
holding the complete q vector fixed. It may extend beyond R's box;
neither R nor K is assumed downward closed. This avoids ambiguity with
other meanings of “lower image.” No ordering or sign restriction on q
is used abstractly.

For p=(q,z) in K, keep p if v(p)>=T. Otherwise v(p)<T<=0 proves a
strictly negative denominator and 0<=alpha=T/v(p)<1. The uncut convex
segment between p and (q,0) contains p'=(q,alpha*z), with objective
T<=U. Nonnegative z gives 0<=z'<=z componentwise. For any r>=0,
`(q,z+r)=(q,z'+[z-z'+r])`, so every element of Up(K) lies in Up(B).
The reverse inclusion follows from B subset K. This proves the stronger
whole-set identity at each fixed q, rather than just scalar endpoint facts.

The zero section can fail a negative upper cutoff; it is used only
inside the uncut convex R. The constructed point satisfies both cuts.
At v(p)=0 the keep branch applies; there is no division by zero.
T=0 sends below-floor points to the section. T=U<=0 gives a possibly
lower-dimensional band without requiring interior. Positive U is
permitted; a nonnegative-value feasible point is already above T.
For empty K, B and both upward sets are empty by containment. If K
is nonempty, the construction proves B nonempty. Infeasible q-simplex
boxes need no finite support or artificial witness. All claims use
finite T,U with T<=min(U,0); the incompatible/positive-floor regimes
are explicitly outside the guarantee.

**LI2, exact cone, maximality and caches.** For arbitrary a and b>=0,
same-q domination gives d(p')<=d(p). Compactness gives an old minimizer
when K is nonempty. Band containment and this transformed minimizer yield
`min_K d <= min_B d <= d(p') <= min_K d`, so equality holds throughout.
If alpha<1 on an exact old minimizer, its difference is
`d(p)-d(p')=(1-alpha)*b*z`; hence b*z must be zero. This does not force
every non-q field to vanish: positive fields with zero weights can shrink,
as the explicit positive-non-q-attainer example demonstrates.

The universal maximality proof is correct for every direction outside
b>=0. If b_j<0, fix q and all other z fields at0 and use
z_j in[0,1], v=-z_j, U=-1/2, T=-3/4. This is a compact convex model
with the required zero section and nonnegative z. Its old minimum is
b_j at z_j=1 and its new minimum is 3*b_j/4>b_j. This argument works
for any other coefficients in a,b, because their coordinates are fixed
at0. Thus no direction outside the cone has the same guarantee under
LI0 alone. It does not say that every such direction changes on the
retained native model.

A valid old lower certificate remains a lower bound on the smaller band;
an attaining old feasible primal transforms to an equally good band
point by the sandwich above. Nominal no-floor LP duals embed with new
row price0. Across floor replacement, equality of true support values
transfers bounds semantically, but a nonzero price on the old floor need
not preserve stationarity or its old objective bound after replacement.
The known unit-square example confirms both distinctions: prices1 on
q<=1,-z<=0,z<=0 yield objective coefficient(1,0) and upper bound1;
changing the last RHS to1/2 gives bound3/2, while simply removing that
price leaves coefficient(1,-1). Residual-corrected bounds may still be
possible; identical raw priced-vector exactness is what is not promised.

For an approximate-optimality cache, exact feasible validation of the old
primal is essential. With valid lower bound ell, the chain
`ell<=min_B d<=d(p')<=d(p)` preserves or improves its bracket.
The independent example with z0>=1/4, z1>=0 and d=z0+z1 has valid
lower bound1/4; old feasible (1,0) scales to(1/2,0), improving the
primal side from1 to1/2 without changing the true minimum1/4.
Conversely, a q=1+epsilon violation stays violated under a same-q
transformation, and zero objective points are kept. No approximate-row
repair or identical numerical solver bracket is inferred.

These are semantic support/cache transfers after state and certificate
validation. They need not materialize k dense new points. If actual
witness vectors are requested, their expansion, replay and bytes are
paid. The report correctly makes no free exact-optimum acquisition,
free dual generation or blanket solve-skipping claim.

**LI3, full native upper-bound extension.** The independent raw schema
finds precisely 17 pure-q unit simplexes and 787 q-free affine rows
admitting zero. All 174 q nominal boxes are[0,1]; every one of the
1,363 non-q lower endpoints is0 and upper endpoint finite/nonnegative.
The raw objective has zero q coefficients and zero constant. Every
generated column and RLT matches the actual template and raw role.

Now allow arbitrary q subintervals and every non-q box[0,d_j] with
0<=d_j<=nominal_upper_j, simultaneously. Zero satisfies every changed
non-q box and every raw flow row. At a feasible q it satisfies the
simplexes; columns vanish and each RLT is -P*q<=0 with P,q>=0.
For current y box[0,d_y], the exact four MC conditions at W=y=0 are
0>=0, 0>=d_y*(q-u), 0<=d_y*(q-l), 0<=0. They hold for all q in[l,u],
including d_y=0 and l=u. Independent W upper bounds do not affect
zero. Clipping to `min(d_W,u*d_y)` also retains zero and is redundant
with the corresponding MC/factor bounds plus the independent W bound.
The section has objective0, and finite boxes/linear rows keep the family
compact and convex.

This proves the section at every declared state, not just the nominal
state or some uniform scaling of upper endpoints. The independent tests
include heterogeneous upper ratios j%7/6, singleton q boxes mixed with
proper q subboxes, zero throughput, all non-q uppers0, and clipping on/off.
All 4,612 actual helper planes match the independent coefficients in
four tested states; every complete zero-section replay passes. A pool
with all its q uppers0 violates its unit simplex and is empty directly;
it does not create a finite endpoint claim.

At an all-zero non-q state and a negative U, the zero section itself is
not upper-feasible and the upper slice can be empty. The fixtures test
uncut R as intended; they do not claim every such upper slice is
nonempty. Positive lower events, changed side/cut rows or extra hulls
require a new check. A pooling filename or topology is insufficient.

**LI4, endpoint count and matched states.** The q lower and upper
objectives have b=0, and non-q lower objectives have b=e_j>=0. Hence
`2*174+1363=1711` of `2*1537=3074` labelled ordinary endpoint objectives
have the floor-only support identity. The other1,363 are non-q upper
directions, with negative unit z coefficient. They are only outside
this structural screen. The packet proves no actual scalar upper-bound
improvement, new native support optimum, useful-coordinate ranking or
number of LP calls that a modern baseline would rerun.

The economic objective has negative non-q coefficients, so its minimum
can rise under the floor without contradicting the unchanged lower
supports. A strict loss of joint feasible non-q vectors would still not
prove a change of any particular scalar non-q support.

All equalities compare band and no-floor models at the same R,U and
boxes. Upper-bound updates can change the state and its supports;
positive lower updates can invalidate the section. The unchanged
lower supports may already be useful old deductions, and rebuilding
after any accepted update can change later supports. No serial/mixed
trajectory or policy identity follows. The changed-row/upper/cutoff
examples below explicitly prevent that interpretation.

**LI5, all exact endpoint groups and parameters.** I independently
constructed the stated small inequalities, checked every supplied
primal against every row, and checked each nonnegative raw-row combination
coefficientwise. For minimization the combination equals -d and the
primal value equals minus its RHS, proving the exact lower bound and
attainment. All18 old/new endpoint certificates in the eight groups pass.

| Group | Verified endpoint and scope facts |
| --- | --- |
| Upper support/negative cone | Old z interval[1/2,1], band[1/2,3/4]. For b=-7/3 the minima are -7/3 and -7/4; the lower z minima are both1/2. The general any-negative-b argument is valid. |
| Signed non-q | Old interval[-1,-1/4], band[-1/2,-1/4], giving minima -1 and -1/2. Radial scaling moves this negative coordinate upward, explaining failure without z>=0. |
| Nonzero demand | x+y=1, y>=1/4, band y<=1/2. Old min x=0 at(0,1), new min x=1/2 at(1/2,1/2); the zero section is excluded by demand. |
| Positive non-q exact attainer | min(q+x)=0 before and after, attained with y=1 and y=1/2 respectively, while q=x=0. Strict scaling can retain an exact objective despite a positive unweighted z field. |
| Positive lower-bound event | Installing y>=1 in x>=q+y-1 gives x>=q. Old q max1 and band q max1/2 are attained; the zero section has been invalidated by this event. |
| Changed upper cutoff | z<=q gives min q=0 at U0=0 and min q=1/2 at U=-1/2. Each matched state can separately satisfy the theorem; support transport across changed U is not licensed. |
| Changed rows | Adding z<=q at the same U=-1/2,T=-3/4 changes min q from0 to1/2 although both uncut row families have a zero section. |
| Changed non-q upper | With x<=q,y<=1-q and U=T=-1, x+y=1 forces x=q,y=1-q. Old q max1 becomes1/2 after x's upper becomes1/2, attained at the given points. Both states retain their uncut zero sections. |

The ninth parameter group correctly handles zero objective, T=0 and
T=U<=0 without zero division, empty old sublevels, T>U pruning and
the lack of a positive-floor guarantee. The geometric q-cost example
from frozen FP6 also fails the uniform-zero-objective section and
changes q projection as stated; I checked its inequalities directly.
The examples are scoped LP geometries, not original-valid floor proofs.

The native root regression has V<0, synthetic T=V/2 and U=V/4, so
T<=min(U,0), and alpha=1/2. Its old and new full points pass all
1,537 bounds and 5,705 rows; every q is unchanged and every non-q
field weakly decreases, strictly in exactly180 fields. The old/scaled
compact string-array encodings are exactly126,958/126,986 bytes, and
both maximum coordinate numerator/denominator lengths are1,247/1,248
bits. Those numbers match checks.json independently.

This synthetic floor is not original-valid: it lies above the separately
replayed original incumbent's objective. It is only a geometric regression,
not a proposed native cut or support-optimal point. The actual original-valid
T=Lcert+4 is the expressly inherited frozen FP/OG result; LI does not
reacquire it or derive validity from the zero-section schema. No old
review vote on that dependency supplies a vote on the new LI statements.

**Helpers and complete costs.**

| Helper or cost claim | Full verdict |
| --- | --- |
| `module`, `source_check`, dependency records | PASS. All23 unique pin paths and every categorized dependency agree; modules use the pinned CP/RCE/RCR/decoder chain. Bytecode is disabled and the default checker writes no report. |
| `activity`, `replay` | PASS. Exact sums, all bounds, all equality/inequality residuals and full vector dimensions are checked on every actual fixture. |
| `rebuild` | PASS. Current q intervals and y upper endpoints enter all four actual planes; independent W clipping is correct. Disjoint product roles prevent clipping a W from silently changing a partner y. All tested actual rows match the independent builder. |
| `native` | PASS. Complete nominal audit is paid/reused, every changed state is fully replayed, all synthetic root fields/counts/encodings match and no optimum/original-validity/scalar-upper gain is asserted. |
| `endpoint`, `boxes`, `boundaries` | PASS on all explicitly dimension-matched supplied cases. Every one of18 primals and nonnegative row-dual identities attains the asserted endpoint. All eight groups and the parameter group match checks.json. No solver or vertex search is used. |
| `main`, source-byte count and JSON | PASS. Repository discovery/explicit --repo and explicit optional --output behave as documented; default mode compares the complete generated record. The23 pinned input bytes total2,358,122. |
| O(H+N+P) decoded-role schema scan | PASS under the stated validated decoded/indexed-role premise and explicitly paid row-identity lookups. This is not a free generic nonlinear frontend or a whole-constructor bound. Storage includes the model, indices and actually materialized planes. |
| State bounds O(N), changed planes O(P) | PASS. Read each bound; each direct product emits exactly four bounded-size coefficient templates and its optional W clipping. Raw/column/RLT rows remain fixed. |
| One retarget/dense direction O(N) | PASS in rational operations. The decoded affine objective has at most N coordinate coefficients; alpha and every requested field are formed once. Direction classification reads all b entries. Exact old cache certification/acquisition remains separate. |
| Full replay O(H+N) | PASS after construction. Every actual incidence and box is evaluated; no sparse support or externally supplied favorable row is treated as free. |
| Inherited constructor cost | PASS. Per-pool raw support scans are charged by O(G*(Hr+Rraw)); per-q path filtering by sum_g Q_g*P_g. Actual RLT filtering visits12,301 candidate paths to emit1,153 W and174 q incidences. Parsing, product/column sorting, row/name work, fingerprint/serialization and repeated model/source validation remain charged. |
| Hash/sort/encoding work | PASS. Pin hashes read the actual Bsrc bytes; constructor/template matching and sorting/fingerprinting/JSON have their actual work rather than being hidden in the linear schema statement. |
| Bit bounds and gcd work | PASS. A dot product of s rational terms with coefficient/point input lengths<=B admits an O(sB)-bit common-denominator bound; one checked T/v and scaled fields have O((s+1)B) bits. Actual nonempty-row t-term residuals have O(tL)-bit intermediates, including the encoded row data. Bounded-degree endpoint products suffice for templates. Multiplication, addition, division/gcd, comparison and serialization pay these growing lengths. |
| Semantic values versus k full outputs | PASS. Support/bracket equalities can transfer after immutable state/cache validation without emitting vectors. If k dense vectors are requested they require at least kN fields and actual encoded bytes, in addition to formation/replay work. No mandatory kN materialization is imposed on a semantic value-only transfer. |
| Practical limits | PASS. No free old optimum, blanket skip rule, cold-LP baseline, net solver savings, broad prevalence or publication priority follows from the1711 count. |

No additional implementation-cost clarification is needed: unlike a
whole-helper linear assertion, LI4 explicitly includes the inherited
per-pool support searches, per-q RLT scans, hashing, sorting, parsing,
fingerprints, serialization, growing rationals and optional output.

**Local comparison.** I checked the cited frozen FP uniform section,
projection/cache/value statements as the declared dependency and
rederived the new order/support consequences above. I also checked the
named local current-round filtering/protection and mixing/frontier
statements, corrected-dual/primal–dual brackets and iterated-OBBT setting.
The frozen direct-closure result concerns full square-only closure;
scalar-cache closure concerns a specified cached surrogate; neither is
misdescribed as this full coupled support identity.

The retained CTR0/CTR1 same-q zero-origin/radial graph-witness segment is
a direct antecedent, not a premise supplying new LI numerical optima.
EC2/EC3's actual aggregate/rebuild gain and RA5's useful complementary
lower updates concern changed states/envelopes, consistent with this
matched-state screen. Automatic-sensitivity's greatest-point/nonnegative
objective paragraph is an existing order/support connection with different
premises. None supplies hidden trajectory or original-validity assumptions
to LI.

Focused primary-source reads confirm Alfaki–Haugland's zero-throughput
quality freedom/PQ structure and lower-flow caveat, Neumaier's reference-ray
geometry with its own reference/interior premises, Araya Definition3/
Proposition1's derivative-sign endpoint treatment, and Gleixner's primal
filtering, LVB and warm-start baselines. LI's order is between feasible
sets, not a new derivative-sign propagation algorithm. The comparison
claims are appropriately bounded; local absence supplies no priority.
The pending floor-after-envelope-rebuild package was not read or used.

**Commands and integrity.** From the repository root, these targeted
final commands passed:

```text
python3 -S -B research-20261026-bound-tightening/reviews/inputs/retained-coupled-lower-image-r1/check_exact.py --repo /home/sgusev/repo/minlp-notes > research-20261026-bound-tightening/checks/retained-coupled-lower-image-a-r1/frozen-check.log
python3 -S -B research-20261026-bound-tightening/checks/retained-coupled-lower-image-a-r1/independent.py > research-20261026-bound-tightening/checks/retained-coupled-lower-image-a-r1/independent.log
python3 -S -B research-20261026-bound-tightening/checks/retained-coupled-lower-image-a-r1/integrity.py > research-20261026-bound-tightening/checks/retained-coupled-lower-image-a-r1/integrity.log
```

The initial targeted hash probe and final `integrity.py` both confirm
all seven frozen/live identities, byte sizes and all23 source pins;
the freeze manifest itself is unchanged. `identity-start.json` and
`identity-end.json` record these results. The final main hash still
matches the frozen SHA stated above. No producer/frozen/sibling files
were written by this review. No CI result is reported or inferred.
