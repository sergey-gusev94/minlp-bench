# Retained certificate acquisition: independent full review A, round 1

2026-10-26. Reviewer `/root/pb_review_a`, independent of the author.
**Verdict: scoped mathematical and factual pass for RC0--RC6 and every
supporting claim in the complete frozen package. No required mathematical
correction found.** This is one full independent review, not the required
pair. The parent must reconcile a distinct second review before promotion.
The pass does not establish publication novelty, an efficient general
certificate-discovery policy, model prevalence or solver savings.

## Exact target and independence

The reviewed target is all eight manifested files in
`inputs/retained-certificate-acquisition-r1/`, including `dependencies.json`.
Its `RESULTS.md` SHA-256 is
`f31e65bef58dcf04e533d99c03f2fc354b29959bf1705ac0948e8c77f16eed32`.
All eight frozen hashes and all seven live counterparts matched, as did
the declared parser and all 28 consulted-source hashes. Initial/final
records contain 43 distinct frozen/live/source identities in
`../checks/retained-certificate-acquisition-a-r1/`.

I read the full results, audit, verification record and code, and checked
both complete JSON artifacts programmatically. I independently decoded
the raw XML, without importing the producer, its parser or its mathematical
helpers. My checker reconstructs every declared row and verifies the
coefficient identities, points, inverses, proposals and retained records.
I did not read another current RC review or its scratch, edit producers,
frozen inputs or central ledgers, or delegate work. Writes are confined
to this report and its assigned scratch. No external access, dependency
installation, solver invocation, project-wide test or CI inspection was used.

## Complete coverage

| Unit | Verdict and independently checked obligations |
| --- | --- |
| RC0 | Pass: exact raw/case/manifest identities; eight-record scope and fields; continuous 33-coordinate model; 20 unique product aliases and two rectangles; numerical-versus-exact semantics; every binary64 vector's exact feasibility failure; separately scoped local cut certificates. |
| RC1 | Pass: all raw coefficients and coordinate maps; 37 affine rows, 80 McCormick planes, eight column links and five RLT rows; original validity; nonnegative raw multipliers and all 33 residual coefficients; lower bound; zero-terminal proof and its bare-LP outlet qualification. |
| RC2 | Pass: all 33 primal fields, boxes, all 130 rows, cutoff, q intervals and simplex; exact attainment of both declared LP optima; nonphysical baseline products. |
| RC3 | Pass: newly chosen exact q values; all interval endpoints and objective endpoint choices; full raw original polynomial/box and strengthened-row feasibility; exact new incumbent value and cutoff; retained numerical guidance versus exact proof. |
| RC4 | Pass: complementary-slack path uniqueness; both complete inverse identities and weights; coordinate bounds, positivity and epsilon quantifiers; exact rank-one minor contradiction; strict original gap greater than 6. |
| RC5 | Pass: both canonical PB points and complete violations; five deterministic ER points and complete violations; old-input zero-ceiling obstruction; selected-block persistence; all-pool, original-incumbent and full-repair baselines; failure semantics. |
| RC6 | Pass: finite basis/interval derivation and actual counts; verification versus acquisition/output costs; exact rational bit scope; read-only dependencies; one-model and eight-record boundaries; no empirical solver inference. |
| Supporting artifacts and source comparison | Pass within the specified model/version. The regenerated artifacts agree byte-for-byte. Classical residual duality, proportional rank-one reconstruction, minor identities and protection are attributed; no search absence establishes priority. |

## Independent model and certificate verification

The independent XML reader checks the declared 33 continuous variables,
all finite boxes, all 57 original rows and the objective. All row constants
are zero. It verifies exactly the product map
`W_(i,j)=coordinate 13+4*i+j`, with input i and outlet `5+j` for i<2 or
`9+j` otherwise. The two simplex rows are the asserted source groups.
The raw pool rows are precisely the respective path sums bounded by 75;
the four terminal rows have capacities 10,25,30,10. No product alias or
nonlinear row is left unaccounted for.

I rebuilt the 130 rows independently. Because q has [0,1] and each outlet
has [0,D], the four product rows reduce to `W>=0`,
`W-y-D*q>=-D`, `W-y<=0`, and `W-D*q<=0`. Each encoded coefficient,
side and row name agrees with this reconstruction. The eight column rows
and five `sum_j W_ij<=75*q_i` rows also agree. Column links are valid on
the original graph by the simplex. On that graph the raw pool path sum
equals total outlet flow, so nonnegativity of q and the pool bound imply
the listed RLT rows. This proves original validity without asserting
equivalence to a solver-generated root LP.

The raw upper multipliers in RC1 have the correct signs. Direct addition
to the objective produces exactly the displayed nonnegative residual,
with zero q/y coordinates. The RHS constant is `-13220/23`. Consequently
the identity follows by expansion, and every term on its right is
nonnegative on the raw affine rows and nonnegative coordinate box.
It is a valid lower bound for both declared LPs and the original model;
the new cutoff does not raise either optimum because the attaining point
has value below it. No numerical bound field is needed for this argument.

For terminals A and C, I separately checked the quality-only certificate.
Its RHS is zero, its residual is nonnegative and all five original path
prices are strictly negative. Feasibility therefore requires both
`c_j*W_j>=0` and `c_j*W_j<=0`, with strict negativity for any positive
path entry. Every such entry is zero. Original graph equations and the
simplex then force both physical outlets to zero; an unlinked bare-LP y
coordinate need not vanish. The note correctly preserves that distinction.

The 33-field current point satisfies every box and all 130 rows exactly
and attains the raw lower certificate. I independently recomputed its
q intervals from the W and outlet data: P has lower `(0,12/23)` and
upper `(11/23,1)`; Q has lower `(5/23,6/23,1/3)` and upper
`(2/3,1/2,12/23)`. The stated q choices meet them and each simplex.
W nonnegativity and W<=y are checked directly, and all RLT, source,
quality and capacity rows are replayed. This proves both exact LP optima
and does not make the point original feasible.

## Original incumbent and strict gap

The reconstructed incumbent is checked against the original polynomial
equations, not just its McCormick relaxation. I independently formed every
terminal-B/D quality inequality after setting the supplied rational q
values and total flow equal to its capacity. The resulting lower/upper
intervals equal the saved intervals, and the affine objective selects
the saved endpoint in each case. The resulting 33 fields satisfy all
original boxes and all 57 raw rows, all graph products, and all strengthened
rows. Their objective is exactly
`-45264772172260759/82329398050000`, the declared cutoff. No original
optimality follows from this newly constructed feasible point.

At value L, every positively priced slack and residual coordinate in RC1
vanishes. For B and D, I reconstructed both five-by-five matrices from
raw coefficients and checked each complete saved inverse on both sides.
Multiplying the inverse by `(capacity,0,0,0,0)` recovers exactly the
stated optimal path vectors. Thus the path uniqueness argument covers
every optimum, not only the constructed primal. Its Q submatrix has a
nonzero 2x2 minor and cannot be an original rank-one product matrix.

For the quantitative argument, each terminal's weighted nonnegative
slack/residual sum is bounded above by the global epsilon. Applying one
inverse row gives its maximum absolute coefficient divided by its
corresponding positive price, times epsilon. I independently recomputed
all ten row constants and obtained `25/49` for source3 at B and `3/7`
for source4 at D. The two small coordinates have the stated separate
residual-price bounds. If epsilon<=6, both large-coordinate lower bounds
remain positive. Their product is at least `20800/7889`, whereas the
small-coordinate product is at most `49680/22163`. The exact difference is
`69064880/174843907>0`. These bounds contradict the same-pool rank-one
minor equality. This proves the strict gap beyond `L+6` on the actual
raw original model, rather than inferring it from historical numerical
primal/dual values. The feasible original set is closed and bounded, and
the incumbent proves it nonempty, so an original minimum is attained.

## Actual screens and persistence

My checker independently generates both PB patches. P changes exactly
coordinates 0 and 1 to `(0,1)`; its paths/outlets and objective L are
unchanged, every declared row passes, and all its products become exact.
Q's point has the stated q ratios and violates raw row20 at `170/117`
and raw row29 at `200/39`. I compared complete violation sets, not just
those two named witnesses. The fixed-input ER corrections use the first
source basis/donor convention as specified; all five recomputed points
and complete violations match the JSON. Both P corrections fail raw
rows18 and34. One Q correction additionally violates its donor bound
and McCormick rows. These outcomes do not quantify other donor choices
or the full repair LP.

The repeated full-signature rank fact is also directly checked: a mass
row together with raw terminal-B quality rows has a nonzero source-column
minor of -5 for P and -147/100 for Q. Thus the complete stacked signatures
have ranks two and three, respectively. This rules out a nonzero uniform
complete-signature null circuit, not every baseline-specific or cross-pool
quality-aware correction. The exact minor record is
`source-rank-recheck.json` in this review's scratch.

The passing P point is feasible on every smaller containing box when
only P's selected input bounds change: touched products are exact and
all Q bounds/envelopes remain unchanged. Fixed column/RLT rows and
objective retain their checked values. The ordinary endpoint-retention
induction therefore applies, while lifted nesting and the same current
lower certificate force `L(C_t)=L`. Five independently formed containing
box rebuilds additionally replay every four-plane product. These finite
checks supplement the general induction, not replace it. Branching,
Q-bound changes, W-bound changes and stronger regenerated cuts/hulls are
substantive exclusions.

The optimal-path uniqueness also proves the old complete input cannot
supply a P-exact witness at L: old q0=1/4 and positive old P outlets force
a positive source0 path, while every optimal W has source0 zero. This
is a strict discovery difference at that old input. It does not enlarge
T5's class when arbitrary new input proposals are allowed. The original
incumbent is a stronger all-coordinate feasibility witness, but has value
U>L and therefore does not supply P's zero ceiling. Conversely, both PB
pools passing at L would already recover an original optimum; that is
not what these actual flags show. P's single positive source row makes
its successful canonical repair elementary, and the note says so.

## Retained-record and source scope

I checked all eight exact saved record identities and the matching scoped
filename set, with four full and four root records. Each has 33 numerical
original fields, scalar float primal/dual/root-dual fields, and explicit
numerical-bound status. Every primal-check record says `certificate:false`.
Present cut certificates have local `support-cut-v1` format; they are not
a global 130-row multiplier vector or a binding to this new rational LP.
The serialized original model uses binary64 encodings, contains original
nonlinear rows, and has a different identity from the raw decimal XML.
Those facts do not prove equality of the historical generated root LP and
the declared exact relaxation.

Each exact binary64 interpretation independently fails a raw original
equation or bound. Five records violate bounds; the baseline-full negative
indices match the stated eight. The other three have no bound violation
but fail 11 raw original equations each. This is consistent with the
historical tolerance checks and does not invalidate their numerical
experimental claims. A broad metadata print was truncated during review;
focused schema reads and exact per-record checks supplied the evidence
above. No absence claim relies on that truncated output. No solver log
or CI status was needed for a proof.

The local prior-art comparison is fair. The final adaptive-OBBT
residual-dual proposition and numerical-validation appendix already give
the safe box-residual dual bound. Its protection and objective-ceiling
results, the October-3 R2--R4 material and the iterated-OBBT nested-family
setting already justify persistence and distinguish finding from checking.
PB/PB1Q and ER's fixed-input circuit are the algorithms applied here,
without transferring their review coverage to this actual-model evidence.
Gupte et al. Section 2.2.2 and retained `indep_bound.py` state the old
column/RLT strengthening; Jalilian et al. uses rank-one row/column ratios.
The physical-pooling results cited in the audit have different structural
premises and stronger original-feasibility/optimization outputs.

This package supplies exact data and a finite raw-model gap certificate,
not a new duality, minor or protection principle. Its 330 normalized
five-by-five trials per terminal and the 144/208 quality-certificate trials
are real discovery work, separately charged from linear raw-incidence
verification. Fixed matrix orders, explicitly bounded finite enumeration
and reduced rational arithmetic give the claimed bounded polynomial bit
scope; they provide no scalable general acquisition algorithm or numerical
conditioning guarantee. All point/row outputs and source encodings remain
charged. One deliberately constructed point on one easy-to-decompose
optimal face supplies neither a pass-frequency estimate nor a solver policy.

## Targeted commands and final integrity

From the repository root, all exited zero:

```sh
python3 -B research-20261026-bound-tightening/checks/retained-certificate-acquisition-a-r1/derive.py --output research-20261026-bound-tightening/checks/retained-certificate-acquisition-a-r1/acquisition-replay.json --matrix-output research-20261026-bound-tightening/checks/retained-certificate-acquisition-a-r1/relaxation-replay.json > research-20261026-bound-tightening/checks/retained-certificate-acquisition-a-r1/author-replay.txt
python3 -B research-20261026-bound-tightening/checks/retained-certificate-acquisition-a-r1/independent_check.py
```

The first script is a byte-identical review copy. Both replay JSON files
equal their frozen targets byte-for-byte. The second script imports no
producer/parser or solver and independently checks the XML, every declared
row, direct lower identity, all points/proposals, both inverses, exact gap
arithmetic and all eight historical vectors. Additional scoped inline
commands checked record schemas, local cut formats, the eight-name match,
source-signature minors, source/manifest identities and all frozen/live/source
hashes. Outputs are
retained as `independent-results.json`, `historical-schema.json`, replay
artifacts and initial/final identity records in this review's scratch.
These are targeted mathematical/factual checks, not project-wide or CI
results. Later substantive changes require fresh full review.
