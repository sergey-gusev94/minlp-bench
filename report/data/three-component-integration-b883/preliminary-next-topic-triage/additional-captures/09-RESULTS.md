# Retained-model structural fit audit

2026-10-26. Bounded static source audit. **SF1–SF7, including every reported
number, mapping and supporting interpretation, have completed independent
full review and parent version reconciliation.** See
`../../reviews/ACCEPTED.md` for exact coverage. The original author-time
0/2 labels below are historical; they do not describe current coverage.

The useful next decision is to verify representation adapters before extending
forest mathematics. The selected files contain one explicitly checkable
concentration P core, `genpooling_lee2`, with a cyclic physical graph and
affine activation variables. The other six files describe PQ or two
path-flow factorizations. They do not directly satisfy the native P label
contract. Their small residual graphs under one projection fix the very
path flows that a more flexible repair would need to move. Allowing those
flows to move retains coupled constraints and residual objective coefficients.
This sample supports neither a native forest application campaign nor a
claim that a cheap new repair contract covers most retained physical models.

## SF1. Scope, identity and provenance — 0/2

The selection is exactly the seven files named in `check_structure.py:INPUTS`:

- Four files in `research-20260922/pooling-multiattribute/code/spp_data/`:
  `pooling_sppa0pq`, `pooling_sppa5pq`, `pooling_sppb0pq`, `pooling_sppc0pq`.
- Three files in
  `research-20261002-convexification/experiments/campaign-v1/snapshot/original-osil/`:
  `pooling_adhya2pq`, `pooling_adhya2stp`, `genpooling_lee2`.

They have seven different byte hashes. We group the two Adhya2 formulations
as one named problem, giving six problem-name groups. This is deliberately
not seven independent physical examples or a certified equivalence
classification of all formulations. The checker verifies that Adhya2's
first 35 rows agree exactly under a path-variable offset of 13; it also
records both distinct product descriptions in STP. It does not prove a
full bidirectional formulation/bound transformation. `structure.json` retains
the raw SHA-256 of every model, explicit row/variable maps and graph counts.
`sources.sha256` records the inspected supporting source versions. All source
paths are repository-relative; all numerical variable/row indices are
zero-based OSiL indices, rather than the displayed `x`/`e` suffixes.

The campaign's three original-OSiL hashes agree with its retained
`source-manifest.json`. Repeated campaign runs and serialized JSON models
are not extra model identities. Serialized-model hashes differ from raw
OSiL hashes and are not interchangeable. Other duplicated repository
snapshots were not searched, counted or read. The parent's earlier truncated
extension glob gives no evidence of absence. This audit is selected from
known pooling studies and a prior convexification campaign; it is strongly
biased toward those retained inputs. No prevalence estimate follows.

There is no README in the inspected immediate pooling topic/code or campaign
root listings. The relevant retained descriptions are
`pooling-multiattribute/assessment.md`, the `spp.py`, `indep_bound.py`,
`instance.py` and `gen_points.py` module descriptions, and campaign
`results.md`. Their external references were not followed. Historical
experimental claims in the assessment were not revalidated here.

## SF2. Formulation and physical graph fit — 0/2

Here beta is the undirected cycle rank `E - V + components`. A physical
edge means one inferred or explicitly mapped pool–terminal outlet, not one
bilinear monomial or source–pool–terminal path. No parallel edges occurred
in these extracted physical graphs; the checker rejects an ambiguous
parallel mapping rather than collapsing it.

| Retained model | Literal nonlinear identity | Native direct P disposition | Physical L/J/E; beta | Cyclic block vertices/edges |
|---|---|---|---|---|
| `pooling_sppa0pq` | 329 path coordinates, each `W=q*y` | Outside literal native labels | 10/15/54; 30 | 25/54 |
| `pooling_sppa5pq` | 968 path coordinates, each `W=q*y` | Outside literal native labels | 10/15/86; 62 | 25/86 |
| `pooling_sppb0pq` | 1153 path coordinates, each `W=q*y` | Outside literal native labels | 17/21/115; 78 | 38/115 |
| `pooling_sppc0pq` | 2826 path coordinates, each `W=q*y` | Outside literal native labels | 30/40/234; 165 | 70/234 |
| `pooling_adhya2pq` | 20 paths, each `W=q*y` | Outside literal native labels | 2/4/8; 3 | 6/8 |
| `pooling_adhya2stp` | 20 paths, each with two different direct-product descriptions | Outside literal native labels; not another physical instance | Adhya2 grouping above | Same named problem; not recounted |
| `genpooling_lee2` | 36 distinct outlet–attribute concentration products, reused in rows | P core verified with explicit normalization and affine activation treatment below | 4/3/12; 6 | 7/12 |

The PQ graph mappings are restricted structural reconstructions, following
the grouping idea in retained `spp.py`, with additional explicit checks:
simplex rows define pool proportions; every outlet product group belongs
to one such pool; quality rows and shared flows define terminal groups;
each terminal group has one matching unit inflow capacity row. The maps
are emitted, not inferred from file suffixes. This verifies the stated
support-based grouping. Source quality/economic reconstruction into an
equivalent P relaxation remains **unresolved for every PQ row of the table**.
In particular, the 24/34/40 quality rows per terminal in the `spp` files are
specification rows, not a proven count of independent conserved attributes.

Each extracted physical graph is connected and has one cyclic biconnected
block containing its entire edge set. None is a forest. Adhya2 and Lee2
have explicitly small blocks of 8 and 12 arcs; this is a size description,
not a fixed-parameter running-time or practical cheapness claim. The `spp`
blocks have the sizes in the table; no numeric threshold for “small” is
assumed. No search for action subsets that break those blocks was made.

## SF3. Explicit native mapping for Lee2 — 0/2

For source `i=0..4`, pool `l=0..3`, terminal `j=0..2`, attribute `k=0..2`:

```
a[i,l] = OSiL variable 4*i+l
f[l,j] = OSiL variable 20+3*l+j
p[l,k] = OSiL variable 32+3*l+k
activation coordinates = OSiL variables 44..52
new shared product u[l,j,k] = f[l,j]*p[l,k]
```

The checker verifies all of the following directly against exact decimal
coefficients, not only row supports:

- Rows 6..9 are pool mass balances. Rows 10..21 are the 12 pool quality
  balances, with the same five source quality vectors at every pool.
- Rows 22..30 and 31..39 are exact opposite polynomial inequalities.
  Pairing corresponding rows makes **one equality specification per
  terminal/attribute**. Both sides specify the same quality in this file.
  The sign change applies to the complete row, including its fixed-flow
  terms. This pairing is an explicitly justified preprocessing step.
- All other 62 rows, including activation/gating restrictions, are affine
  in original coordinates only. They require evaluation at the proposed
  input point; they do not couple the remaining quality lifts.
- All physical flows are bounded and nonnegative; concentrations have finite
  bounds. The objective has no concentration or new quality-lift cost.
  It is affine in physical flows and the nine activation coordinates.
- The displayed topology has source–pool and pool–terminal flows, with no
  pool–pool product or transfer coordinate. Every nonlinear row is accounted
  for by the listed pool balances and terminal specifications. There is no
  additional explicit coupled/cross-attribute residual row.

Thus Lee2 supplies the native repair core with permitted affine-only original
coordinates. It is **not** a pure continuous standard-pooling instance:
nine original activation variables are binary and carry fixed costs. A
consumer must declare their LP-relaxed or fixed integer interpretation,
check every required original-only restriction, and meet the certificate's
integer-point premises when relevant. This audit supplies no point or
rounding certificate. If the desired literal whole-model contract excludes
affine activation costs or discrete original coordinates, classify the
whole model as outside that stricter contract while retaining the verified
P core. Its original objective still stays constant during fixed-input
quality-lift repair.

With shared monomial lifts but **unpaired original specification rows**, the
raw residual graph has beta 45. After the stated exact pairing, it has three
attribute components, each the subdivision of `K(4,3)`, with beta 6 each
(18 total). Neither number is a physical-graph edge count. Pairing changes
the factor representation; an implementation cannot silently drop a
duplicate row or identify separate product copies. The audit assumes one
shared lift per physical outlet/attribute throughout, as NB/NS requires.
It does not identify the relaxation generated by a solver frontend.

Native NB's bounded circulation applies to this cyclic core under those
declared semantics. NS's whole-forest premise does not. Exhaustive singleton
column deletion also finds no affected residual forest among its 24
product-bearing original labels: an outlet action leaves total affected
rank 15, while a concentration action leaves rank 4 in its one affected
attribute component. Unaffected attribute components are excluded in that
local count, as CL requires. All 24 groups have a node/star shape; that
alone does not make the base graph a forest.

## SF4. Fixed-input projection determines the generic fit — 0/2

Two different projections were checked. They describe different witness
classes and future-coordinate labels; their counts must not be pooled.
No concrete `xbar` or McCormick fiber was evaluated.

**A. Keep every retained OSiL variable as an original coordinate.** Replace
each distinct quadratic monomial by one new direct-product lift, shared
across its occurrences. Symbolically substitute all original coordinates.
Every source affine row becomes a constant test. In the five PQ files,
each remaining equation is the unary row `u=Wbar`. In STP the two product
descriptions of each path produce two separate unary rows; the shared path
coordinate is already fixed. These six residual systems are forests, and
every product-bearing original label is structurally eligible for SA.
Their objectives are constant because every OSiL objective coordinate was
fixed. There is no remaining affine recourse in this representation.

This forest fit is real for the declared termwise representation, but it
does not redistribute path flows. Conditional on a checked feasible base
point, fixing a product-bearing label succeeds precisely when every touched
product's graph target equals its retained `Wbar`. This follows immediately
from `u=Wbar` and the action's `u=graph target`; a mask of incident product
residuals computes the same test. Original-only coordinates touch no product
envelope. None of these observations measures how often a useful flag occurs,
how good the point's objective is, or how large a protected box is.

**B. Allow path-flow repair.** In PQ, explicitly reclassify each path
coordinate W as the lift of its unique `q*y` expression, fixing its
complement (q, outlet flows, bypasses and any other affine originals).
Keep all source capacity, pool capacity, terminal and quality rows.
In STP, keep W as bounded affine recourse and retain two **different**
direct-product lifts with equalities `W=u1`, `W=u2`. Do not merge those
expressions into an alias. The original projection excludes W here.

| Retained model | Residual graph beta in B | Nonzero residual objective coefficients | Product-bearing labels with affected residual forest after exactification |
|---|---:|---:|---:|
| `sppa0pq` | 8151 | 325 | 0 of 116 |
| `sppa5pq` | 24762 | 943 | 0 of 196 |
| `sppb0pq` | 40720 | 1108 | 0 of 289 |
| `sppc0pq` | 116954 | 2766 | 0 of 596 |
| `adhya2pq` | 116 | 19 | 0 of 13 |
| `adhya2stp` | 116 | 19 | 0 of 26 |

All PQ product-bearing labels have a common-factor star shape, yet the
base graph remains cyclic. STP's two-expression representation has no such
eligible multi-node star groups; forcing its leaf product columns leaves
the shared recourse/side-row cycles. The counts are exhaustive **structural
recognition on B**, not action feasibility decisions. Affine-only empty
actions are excluded from their denominators. Alternative exact elimination
orders for STP were not audited and are unsupported rather than impossible.

These B systems fail SA's whole-forest premise and its syntactic zero-residual
objective premise. No alternative identity proving the objective constant
on every allowed repair was supplied or certified. CL's component-local
forest route does not apply to their checked product-bearing singleton
actions, although CL can still describe a local LP using another valid
solver. This audit deliberately includes all raw side rows; it does not
weaken the retained model to improve its graph.

Retained `instance.py:build_pq` and `indep_bound.py:build` also add simplex
reduction/RLT rows to their stronger historical PQ relaxations. Their row
sets and tightened bounds are not the bare source row set in this table.
We neither delete those rows from a claimed application nor treat their
historical root points as points of our declared representation without a
binding check. A native reformulation can change McCormick bounds and
strength even if original physical feasible points correspond.

## SF5. Hub/private recourse and normalization boundary — 0/2

There is no verified nontrivial hub-with-private-recourse example in these
seven audited files under A or B. Under A the PQ/STP systems have no free
recourse, so their unary components provide no such evidence. Under B,
capacity and quality factors share path flows in cyclic components. STP's
private product-definition branches attach to shared W coordinates, which
also occur in the coupled side rows; they do not make independent private
recourse blocks. Lee2 has shared pool/terminal quality flows and cyclic
attribute components. No conditioning on unspecified numerical values,
zero flows, or extra selected hubs was used to claim additional sparsity.
No complete search for alternative hub separators or eliminations was
performed; their fit remains unsupported, rather than proved impossible.

The required interface must explicitly declare: which coordinates remain
original; the direct product expressions and distinct lift IDs; shared
occurrences versus copies; row ranges and sign changes; preserved bounds;
original-only checks; objective placement; and query labels. No aliases or
normalizations in the audit establish equivalence to a different pooling
relaxation. A failed mapping/recognition check means **unsupported**, never
slice infeasibility. Nonlinear source trees, missing finite bounds, parallel
arc ambiguities and unknown row roles are fail-closed checker boundaries.

## SF6. Practical next contract and strongest baselines — 0/2

For breadth **with cheapness justified by these sources**, the concrete
interface to expose first is the all-original direct-monomial contract A:
explicit original IDs, unary defining rows, exact shared-product map,
fixed original objective and checked point. Its incidence-residual mask
covers the five PQ files and STP at low structural cost, but SA and ordinary
pointwise propagation already cover it. It supplies no new flexible repair
method. It should be recorded as a baseline rather than another theorem.

For a useful physical repair, expose Lee2's explicit P mapping plus native
bounded circulation on cyclic graphs. This is already NB's stronger baseline;
one should not use a forest-only method or exponential cycle conditioning
as its comparator. Small cyclic blocks here do not establish that generic
costly-forest extensions are needed or beneficial.

There is **no evidenced additional nontrivial cheap contract covering most
of the six named physical problems** in this bounded sample. The natural
remaining interface is the bounded path-flow slice B, with all affine
capacity/quality rows, distinct STP expressions, nonzero residual objective,
and a certified LP value/cutoff. T5 already permits this LP. Calling it
“native repair” does not make it a network flow or cheap: its mixed quality
coefficients and overlapping source/pool/terminal constraints remain. A
bounded number of coupling rows, small block dimension, or private recourse
would need separate verified assumptions; this sample does not supply them.

Concrete research decision: retain the native cyclic-flow route as a narrow
application, retain A's residual-mask baseline, and stop expanding practical
forest claims on the strength of these retained files. Any next static
adapter study should identify a valid relaxation/label map and a genuinely
bounded repair block first. A new broad parser, solver integration or
benchmark campaign is not licensed by this recommendation.

The comparison set for a future authorized experiment must include:

1. Existing primal OBBT filtering and the direct incident-product residual
   mask on A, including original-only row/cutoff checks.
2. Interval row propagation and exact consistency when the actual normalized
   residual is a forest; deleting coupled rows is not an acceptable baseline.
3. Native bounded circulation for cyclic P quality repair, and ordinary
   fixed-input LP repair/minimization for the actual coupled PQ/STP slice.
4. Existing strong native PQ reduction/RLT, local hull, and directional LP
   information where those belong to the chosen relaxation. A singleton
   witness is not a certificate for its arbitrary union or for all OBBT work.

These points agree with `objective-benefit/main.md:T5`, NB1–NB3, NS0,
SA0 and CL1–CL3. They do not add a theorem about faster LP/flow solving.
The protected-witness and acquisition boundaries already appear in
`paper-adaptive-obbt/sections/certificates.tex` (current-round ceilings,
protected boxes and certificate cost),
`research-20261003-adaptive-obbt/theory/remaining-benefit.md` (R2–R4),
and the current directions' LOCAL-AUDIT files. The iterated-OBBT study
already distinguishes rebuilding and repeated tightening. No new priority
claim is made.

## SF7. Point acquisition and what remains unknown — 0/2

The prior campaign retains 8 PQ Adhya2 records, 12 STP Adhya2 records and
8 Lee2 records. Where its detector ran, it recorded 20/40/36 monomial atoms,
respectively, agreeing with this audit's distinct pair counts. This is
supporting parser evidence, not validation of any native repair graph.
Its numerical original-model vectors and tolerance checks are not exact
current termwise-relaxation primal/lower-bound pairs for this task. We read
metadata, not evaluated points or optimization output as certificate proof.

The pooling study's `gen_points.py` describes historical original-feasible
points obtained from reference solutions and alternating LP steps. Its
`verify_spp.py` calls a solver, and `spp.py` imports `instance.py`, which
creates a Gurobi environment at import. None was executed here. Their
descriptions and historical logs do not supply the current relaxation box,
shared-lift binding, rational primal, certified lower bound and cutoff
required by the present certificates.

A future consumer must acquire and validate those inputs, or provide an
original-feasible rational witness plus its actual objective/cutoff and
applicable lower bound. Acquiring good points may dominate recognition.
No native points, useful singleton frequencies, objective gaps, solver
speedups, search improvements, market prevalence, broad MINLPLib statistics,
semantic completeness or publication priority follow from this audit.

## Review register

| Claim group | Required independent coverage | Status |
|---|---|---|
| SF1 | Selection, hashing, deduplication and named-identity caveats | 0/2 |
| SF2 | PQ role inference, physical graphs and cyclic blocks | 0/2 |
| SF3 | Lee2 complete algebra, economics, activation caveat, normalization, action deletions | 0/2 |
| SF4 | Both projection semantics, aliases, graph counts and singleton recognition | 0/2 |
| SF5 | Limits of recourse/normalization recognition and unsupported handling | 0/2 |
| SF6 | Proposed interface, negative breadth conclusion, strongest baselines and next decision | 0/2 |
| SF7 | Prior artifact interpretation, point acquisition and all empirical limits | 0/2 |

No child agents or reviewers were started by this author. There are no
independent findings or resolved objections to record yet. The parent pair
must review this complete version, the table and both scripts, including
every supporting interpretation; source comparisons do not count as a pair.
