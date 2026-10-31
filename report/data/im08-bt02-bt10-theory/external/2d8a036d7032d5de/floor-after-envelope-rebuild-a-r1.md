# Fresh full independent review A: floor after envelope rebuilding

2026-10-27. **PASS: fresh full independent review of FER0--FER4 and every
supporting helper, example, source and cost claim.** The sole literal
implementation-cost finding is discharged on the actual edited bytes in
the closeout below. No unresolved objection or further correction remains.
The initial finding and approval history are preserved. This is one
fresh independent full review, with no CP/OG/CTR/FP approval transfer.

I read root/topic AGENTS.md first and used only repository sources.
I did not consult reviewer B or sibling review/scratch and spawned no
agents. No optimizer, numerical library, external request, installation,
solver integration, campaign, project-wide check or CI check was used.
Only this review and checks/floor-after-envelope-rebuild-a-r1/ were written.

**Full frozen scope.** I read all 11 manifested files in
reviews/inputs/floor-after-envelope-rebuild-r1/, including proofs, audits,
both helpers, complete state/vertex JSON, log, packaging record and author
manifest. All 11 frozen/live records and 15 source pins matched initially
and after final exact checking. Main RESULTS.md is
`2b5c122331b2a09cc69617f6b44a9a53faef70f8804d0f78f5f5927c2089a87d`.
The exact row/model code, fixed state list and witnesses contain the whole
runtime model; there is no external retained-instance adapter or runtime
input JSON. Saved reports were checked as outputs, not trusted as proof.

**Independent method.** independent.py constructs all six full three-
coordinate row systems directly from the declared equations, boxes,
cutoff and four endpoint-distance products. It uses exact polygon
half-plane clipping in (q,y) after eliminating the true equality w=y/2,
independently of the producer's pair-intersection enumerator. It checks
all row identities and full attainers, every saved vertex and count,
pointwise failures, signed/degenerate companion cases, declared-upper
and final-row-order boundaries. A separate pair audit checks operational
counts and short-circuit evaluation. Only after the independent mathematics
does it compare full producer models and enumerations. All substantive
comparisons pass.

**FER0 — original continuum, incumbent and floor: PASS.** From w=q*y
and 2w=y, every original point satisfies y(2q-1)=0. The y=0 branch
has w=0 and f=0. On y>0, q=1/2 and the cap gives y<=3/5. The point
(1/2,3/5,3/10) satisfies every original equation/box/cap and attains
f=-3/5. Thus M=-3/5 is proved over the complete continuum, not inferred
from one tested point or vertex enumeration of a relaxation.

The incumbent (1/2,1/2,1/4) is original feasible at U=-1/2. Its upper
cutoff f<=U is exactly y>=1/2 and remains unchanged in all six LPs.
The floor f>=-5/8 is y<=5/8 and is original valid because every original
y<=3/5<5/8. The sign roles of the upper cutoff and lower objective
floor are correct. The incumbent and original minimizer also meet the
cutoff. This generic three-variable model is not a literal PQ instance.

**FER1 — nominal and bound-only states: PASS.** With q,y in[0,1],
all four nominal planes are w>=0, w>=q+y-1, w<=q, w<=y. Substitution
of w=y/2 gives q>=5y/6, q<=1-y/2 and y>=1/2, with the remaining
conditions redundant for the extrema. These imply q>=5/12 and q<=3/4.
The two complete points (5/12,1/2,1/4) and (3/4,1/2,1/4) attain those
ends with or without the floor. Convexity supplies every intermediate
q, so these are full projection intervals rather than only bound estimates.

Replacing only the declared y lower endpoint by 1/2 duplicates the existing
cutoff inequality. Keeping the old planes deletes no point of either
current cutoff LP and leaves the feasible sets exactly unchanged, with
or without the floor. This is an LP-sound redundant bound installation,
not a stronger cutoff or changed objective slice. It does remove the
zero section from the uncut model. Those zeros were already outside
the negative upper cutoff. The continuing q-projection invariance of
the bound-only states confirms that the zero-section premise is sufficient,
not necessary for every individual invariant state.

**FER2 — all rebuilt planes, projections and objectives: PASS.** Rebuilding
all four ordinary planes on q in[0,1], y in[1/2,1] gives
w>=q/2, w>=q+y-1, w<=q and w<=y+q/2-1/2. Only two coefficients change
in this example, but all four planes remain constructed and checked.
After w=y/2 these give q<=y, q<=1-y/2, q>=y/2 and q>=1-y, while the
cap still gives q>=5y/6.

Balancing the two relevant lower bounds yields q>=5/11, attained at
(5/11,6/11,3/11). Balancing the two upper bounds yields q<=2/3,
attained at (2/3,2/3,1/3). With the same y<=5/8 floor, q<=y implies
q<=5/8, attained at (5/8,5/8,5/16); the lower attainer remains admitted.
The exact q projection therefore changes from [5/11,2/3] to
[5/11,5/8], with upper-support effect 1/24. Each intermediate q is
attained by a convex combination of the complete endpoint witnesses.

All six independently checked states are:

| State | Full q projection | Exact minimum f |
| --- | --- | --- |
| Nominal | [5/12,3/4] | -3/4 |
| Nominal with floor | [5/12,3/4] | -5/8 |
| Bound-only, old planes | [5/12,3/4] | -3/4 |
| Bound-only with floor | [5/12,3/4] | -5/8 |
| Rebuilt, no floor | [5/11,2/3] | -3/4 |
| Rebuilt with floor | [5/11,5/8] | -5/8 |

Without the floor, combining cap and q<=1-y/2 gives y<=3/4;
(5/8,3/4,3/8) attains it in both envelope families and the bound-only
state. With the floor, (5/8,5/8,5/16) attains y=5/8. Thus the floor
already improves the nominal objective by 1/8. The new post-rebuild
effect is on q support, not a newly activated economic objective gain.
The rebuilt-floor original gap is exactly -3/5+5/8=1/40.

The envelope upper y endpoint remains 1 in both floor comparisons.
The floor is an extra row; incorporating 5/8 as the envelope upper would
be another state. I checked that such an altered UU plane rejects the
displayed floor support point by 5/64. I also checked that a looser
original-valid floor y<=3/4 stays q-inert after the positive-lower rebuild:
no assertion that every positive partner bound makes every floor effective
is warranted. Reordering the same final rebuilt/floor rows gives the
same polygon. No installation-order or different-final-fixed-set claim
is present.

**FER3 — complete transport failure and origin diagnostics: PASS.**
Scaling y,w of the rebuilt upper witness by alpha=15/16 gives exactly
(2/3,5/8,5/16). It passes all variable boxes, including the new y>=1/2,
the equality 2w=y, cap, upper cutoff, floor and all old nominal planes.
I independently evaluated every rebuilt row: only LL fails, by
q/2-w=1/3-5/16=1/48. This is a changed-plane failure while the new flow
box itself still passes.

At q=2/3 the zero origin (2/3,0,0), evaluated without the upper cutoff,
fails exactly the y lower box by 1/2, LL by 1/3 and UL by 1/6. If the
unchanged negative upper cutoff were included it would add a fourth,
pre-existing failure; the reported three are correctly the uncut/new
requirements. The old origin cannot justify convex transport in the
changed uncut family. The upper witness and scaled point are not original
graph-exact. These facts do not contradict the correctly scoped CTR/CP
selected-graph/fixed-partner premises.

**FER3 companion — distinct-product zero-section preservation: PASS.**
For a distinct direct w=q*y with q in[l,u], y in[0,d], d>=0, the four
ordinary planes at y=w=0 reduce to 0>=0, 0>=d(q-u),
0<=d(q-l), 0<=0. Their signs are valid for signed q boxes because
q-u<=0 and q-l>=0. No endpoint is divided by; l=u and d=0 are covered
without an exceptional quotient. New admissible q values satisfy their
q-only restrictions by definition; non-q upper tightenings still contain
zero. Fixed side rows hold at the zero point by the explicit premise,
and f=-y remains zero.

This proves only that structural zero-section property. It preserves
neither old nonzero points nor projections or useful upper-cutoff
feasibility. A negative upper cutoff is not among side rows satisfying
the zero-section premise. The concrete cap also cannot be silently
extended to negative q, where its zero-section premise would fail.
The distinct-product assumption excludes aliases/squares that would
identify the held q with the zeroed partner. I independently checked
36 exact signed/degenerate q/d cases, with q-only rows and tightened
non-q upper boxes. These tests supplement the symbolic four-plane
proof rather than replace its quantifier.

**FER4 — complete row certificates and exact enumeration: substantive PASS.**
I checked every coefficient and RHS of all six displayed row combinations,
with nonnegative inequality weights and unrestricted equality weights.
They certify nominal lower/upper q, rebuilt lower/upper q, rebuilt-floor
upper q and the common no-floor upper y. The floor row itself supplies
the upper-y certificate in each floor state. Every complete lower, upper
and objective attainer passes all rows/boxes in its stated state.

The equality substitution is exact and removes no other obligation.
Each reduced state is a nonempty bounded polygon. Every vertex has two
independent active boundary lines, so complete nonparallel-pair enumeration
finds all vertices; each candidate must pass the reduced inequalities
before retention. Exact determinant-zero testing handles parallel and
coincident lines before division; duplicate vertices coalesce.
Independent polygon clipping agrees with the full pair audit and every
saved vertex/count. The six vertex counts are 3,4,3,4,4,4. Bound-only
vertex sets equal their corresponding nominal sets exactly. Reduced
k values are 12 or 13, with 66 or 78 line pairs. All saved pair and
parallel counts agree.

The upper arithmetic bound is O(k^3): O(k^2) pairs, constant-size exact
intersection arithmetic and at most k feasibility row evaluations each.
Stored vertices/candidates plus rows use O(k^2) entries as a conservative
upper bound. A bounded polygon defined by k half-planes has O(k) distinct
vertices, so sorting its v triples costs O(v log v) comparisons. Even a
linear collision search through retained vertices per pair does not
exceed the cubic arithmetic bound. Actual comparison, set hashing and
Fraction bit work remain paid. Exact rational determinants,
divisions, gcds, row products/sums, comparisons and JSON output pay their
coefficient/intermediate/output lengths. This narrow fixed-dimensional
validator is not a new LP algorithm or numerical performance result.
The measured elapsed field ends at report assembly before serialization;
it is not a process total or evidence of solver savings.

**Initial sole finding: literal cost evaluation count, not a mathematical flaw.**
The frozen FER4 wording says “each exact candidate is checked on all k
rows.” The implementation uses Python all() and stops at the first
violated row for rejected candidates. It therefore performs up to k
evaluations, not exactly k for every nonparallel candidate. For example,
the nominal state performs 330 row tests against an upper budget of 528;
the rebuilt-floor state performs 427 against an upper budget of 806.
All retained candidates do pass all k rows, and O(k^3) is unchanged.

I approve exactly this replacement:

```text
each exact candidate is checked against at most k rows; all k must pass before retention.
```

This is solely non-substantive implementation-cost precision. No row,
point, proof, enum result, arithmetic bound or runtime code changes.
It does not require a new full mathematical review pair. At initial review
completion, final closeout still required verification of the actual
live-only replacement/diff/hash, with all 11 frozen files, other live
files and all 15 source pins preserved. Edited bytes had not then been
accepted; that requirement is now discharged below.

**Direct source comparison: PASS.** I read frozen EC2--EC3's implied
aggregate lower bound and full envelope rebuild baseline directly. It
already distinguishes bound-only redundancy from useful rebuilt value
gain, about 4.1281493444 in its retained model. FER adds no general
principle that implied bounds can strengthen a box-dependent relaxation.
I read FP0--FP1's uniform same-q uncut zero-section premise and constructive
projection proof: the nominal FER case meets it, while the partner lower
bound changes its fixed-other-box setting. The bound-only state correctly
shows that loss of that sufficient premise alone does not prove q-effect.

Frozen CP/CTR, CI3, T1 and P1/P2 were checked directly for selected-graph,
fixed-row/partner-box, actual rebuilt feasibility and origin/convexity
premises. The example is a revalidation boundary, not a counterexample
to those scoped theorems. The manuscript's current-witness rebuilding
warning and certificate-cost/dual-validation discussion, October3 R1--R4
and iterated-OBBT Section 1 already separate current feasibility from
future rebuilding. Caprara--Locatelli's primary 2010 Remark 1 and envelope
discussion explicitly make relaxations depend on their box; the primary
2016 Section 4.1 constructs envelopes on current bounds. Neither source
is used to claim a final-row installation-order phenomenon here.

The adaptive effort No-comparison statement and October3 CLOSEOUT rule
out a runtime inference from these tiny support changes or zero solver
calls. The exact original optimum is known analytically, so a sharper
floor could be used; no optimization advantage over that stronger bound
is claimed. The incremental content is this fully exposed same-floor
q-support interaction and exact transport regression in a generic model,
not a literal retained PQ mapping, broad applicability, new general
principle or publication-priority clearance.

**Targeted commands and final checked state.** All commands ran from the
repository root:

```text
python3 -S -B research-20261026-bound-tightening/checks/floor-after-envelope-rebuild-a-r1/independent.py
python3 -S -B research-20261026-bound-tightening/checks/floor-after-envelope-rebuild-a-r1/final_checks.py
```

final_checks.py also ran these exact frozen commands and captured logs:

```text
python3 -S -B research-20261026-bound-tightening/reviews/inputs/floor-after-envelope-rebuild-r1/check_exact.py --output research-20261026-bound-tightening/checks/floor-after-envelope-rebuild-a-r1/frozen-verification.json
python3 -S -B research-20261026-bound-tightening/reviews/inputs/floor-after-envelope-rebuild-r1/check_exact.py
```

All exit 0. The fresh full report equals saved result.json except elapsed
metadata; default replay creates no frozen output. All 11 frozen/live
records and 15 source pins remain unchanged before/after. Every FER0,
FER1,FER2,FER3,FER4 mathematical/helper/example/source/cost unit has this
complete independent review. At that point the only outstanding closeout
was the approved literal cost-wording edit, subsequently resolved below.

**Actual-edit closeout — PASS, sole finding discharged.** The parent applied
only the exact approved replacement to live RESULTS.md. I independently
verified the actual file by replacing that single sentence fragment in
the frozen main and comparing the entire result byte-for-byte. The old
main hash remains
`2b5c122331b2a09cc69617f6b44a9a53faef70f8804d0f78f5f5927c2089a87d`;
the corrected live main hash is
`50bf0c53c34f415e2e755114ac3b87f6dcbde2e7cddd0dad9efab146c7ec62e3`.

I also reconstructed the complete unified diff and checked it against
directions/floor-after-envelope-rebuild/RECONCILIATION.json, SHA256
`ef5ade792f53b0817bf16126389145e5739ebb197fc7d4049316e986856d9754`,
including its before/after hashes and exact old/new text. All 11 frozen
files, the other 10 live records and all 15 source pins remain unchanged.
No model, proof, code, point, artifact, row, cost bound or source changed.

The targeted closeout command was:

```text
python3 -S -B research-20261026-bound-tightening/checks/floor-after-envelope-rebuild-a-r1/actual_closeout.py
```

It exits 0 and writes only reviewer-owned actual-edit-closeout.json.
No mathematical rerun was needed for this non-substantive clarification.
FER0--FER4 and all supporting units now have this review's terminal full
PASS on the frozen mathematical package plus the exact corrected live
wording. No unresolved issue remains.
