# Tracking-resource FPTAS: independent full review B

2026-10-27 UTC. **ACCEPT the entire unchanged 554-line source. No required
repair remains.** This is one independent nonauthor full mathematical
review. Root and source/support authors are coauthors. Preparation,
source-only helpers and finite diagnostics supply no additional vote.

## Exact target and complete coverage

I read every line of
[tracking-resource-fptas.md](../directions/tracking-resource-fptas.md),
SHA256 `920a7c4bad9010fc859db7db7899297fa5cf66167849317138f72af3519a7772`,
in complete ranges 1–145, 146–285, 286–425 and 426–554. Coverage includes
TR1–TR16, theorem TR and every unnumbered domain, branch, proof, source,
example, bit, producer, output and replay claim. No source changed during
this review. I read no other new review before freezing my own report.

[Initial receipts](../checks/tracking_resource_fptas_b/full/initial-inputs.json)
captured the source, author handoff, manifest and parent handoff before
their first full read. The
[package capture](../checks/tracking_resource_fptas_b/full/initial-package-bindings.json)
matched all 32 manifest identities and all 22 explicit author artifacts
before the main mathematical read. Historical code remains archival and
was never executed. The frozen preparation supplies prior source context,
with zero votes; this review is a fresh entire-source examination.

| Coverage | Finding |
| --- | --- |
| TR1–TR4 | Original objective, exact feasibility, zero/positive scales and automatic rational spectral bounds are valid |
| TR5–TR7 | Full doubling schedule, strict filtering, label components and all-node gradient control are sufficient |
| TR8–TR9 | Original restricted QP, exact rational production and degenerate KKT/Farkas replay are paid |
| TR10–TR11 | Same-support equality phase and all nice-TD transitions preserve the actual row and complete original cost |
| TR12–TR13 | Every probe lower holds on the whole original domain; the good probe gives the stated relative lower/upper |
| TR14–TR16 | Common cost denominator, full state/case/probe work, certificate size and exact replay are sufficient |
| Section 10 and all evidence | Primary/repository predecessors and historical/new diagnostics retain their actual scope |

## Original model, feasibility and automatic condition: TR1–TR5

The graph premise concerns only positive-weight objective edges. The dense
physical unit row is separately represented by the resource counter. Native
off zero/on `[1,2]`, positive fees and nonnegative tracking/pair terms are
used explicitly. The proof retains every unary constant and off-state
tracking term; no shifted-benefit ratio is substituted for the original G.
Invalid input records are separated from original infeasibility.

For n=0 the empty point and row are checked directly. For n>=1 the stated
upper/equality feasibility tests are exact. For positive feasible equality,
`s=ceil(b/2)` satisfies `1<=s<=n` and `1<=b/s<=2`; its constructed point
therefore gives an actual rational original upper. The b=0 branch forces
all-off. Positive charges make every nonempty support cost at least cmin,
so the zero test and the two positive-LB cases are sound, including C0=0
with positive equality balance. Their rational heights are polynomial.

K is SPD by the original sum of squares. For a symmetric matrix the
induced one- and infinity norms agree, so the inverse-norm construction
gives `0<mu I<=K<=L I`. Row Cauchy–Schwarz gives at most a square-root-n
loss for K and again for its inverse, hence `kappa<=n kappa_2(K)`.
Exact rational inversion has polynomial operation and intermediate/output
heights by standard elimination/minor bounds. It is preprocessing, not a
dense objective replacement. An optional supplied bound retains its paid
numerical ratio; the automatic producer establishes the theorem's actual-
condition guarantee without an eigenvalue oracle.

The exact ceiling defining M and repeated rational doubling are finite-bit
operations. UB/LB may have large numerical magnitude, but only its binary
height controls the number of probes. One guess is in `[OPT,2OPT]`.
M pays numerical condition and inverse accuracy. The statement correctly
claims an FPTAS at fixed p and bounded actual condition, not an accuracy-
bit polynomial algorithm or an FPT dependence on p.

## Filtering, ambiguity and restricted QP: TR6–TR9

The unary tests are actual minimum nonnegative node costs under each
label. Strict rejection at q>U and strict heavy selection at w>U retain
threshold equality. An off/on heavy edge already costs more than U.
Component intersections thus exclude no original point of cost at most U.
Only labels are identified; original amplitudes, pair terms and graph
scopes remain. Conflict and unique-support cases have their stated scope.

For an ambiguous component, the two unary distance bounds imply a_i<=4U.
All crossing weights are at most U. Its indicator-vector Rayleigh quotient
therefore bounds the actual smallest eigenvalue by `(4+Delta)U`, which
combined with the paid spectral pair yields L<=A_U. Every other vertex
has an allowed unary witness. That witness supplies the target-distance
bound even at forced vertices with out-of-band or large rational targets.
On the full `[0,2]^n` box the unary and pair derivatives are bounded by
6A_U and 4A_U respectively. This is an all-node bound, not a bound only
on the ambiguous component. Fees stay fixed on a fixed support.

The unique support is tested against the original row and native box.
Its QP keeps the original principal diagonal, including costs of edges to
off vertices, original constants and every selected fee. K_TT is PD.
KTK supplies exact rational production with the ordinary polynomial bit
bound after rational clearing. Active-face enumeration is not used as the
general producer. The multiplier-feasibility LP and rational height bound
handle redundant active rows and nonunique multipliers without Slater or
LICQ. The stated stationarity signs and exact quadratic identity are correct.

For restricted infeasibility, summing lower bounds with the resource row,
or upper bounds with the negated equality, gives the displayed rational
Farkas contradiction. Empty support is separately checked. These are
restricted-domain certificates. Since all other supports cost more than U,
`min(U,v)` or U is a lower on the entire original domain; no restricted
infeasibility is mistaken for global original infeasibility.

## Exact same-support grid and nice-tree DP: TR10–TR11

Downward rounding retains endpoints one and two and preserves an upper
row exactly. In equality, the deficit is a nonnegative integer number of
mesh units plus the fixed rational phase rho. Integer remaining capacity
is sufficient for all whole units and, if rho>0, one further whole unit.
Adding rho there stays in its original on band. The full displacement is
at most twice the original rounddown deficit. The exceptional menu and
forced-on condition are correct, including its upper count `2M-1`.

Enumerating every exceptional vertex covers a nearby same-support point;
ordinary cases suffice when rho=0. Its physical equality is exactly the
integer count target plus the known single phase. Arbitrary denominators
of b affect arithmetic height rather than the count range. The claim is
one off-mesh coordinate in a nearby point, not one partially loaded
coordinate in an original optimizer. The segment stays in the full box
with unchanged support, so the derivative/displacement bound gives TR11.

The nice-decomposition conversion preserves p and pays its enlarged bag
count. Connected occurrence subtrees give one highest disappearance per
vertex, although introductions may be repeated below joins. The invariant
counts only forgotten vertices and charges exactly their unaries and all
edges with at least one forgotten endpoint. No edge from a forgotten
vertex can escape its subtree.

The introduce recurrence adds no cost/count and cannot miss an edge to an
already forgotten child vertex. Forgetting charges the unary, count and
edges to surviving bag vertices; edges to earlier forgotten vertices were
already charged. Heavy-label predicates are checked on the same edge at
its first forgetting. Join forgotten sets are disjoint, have no edge between
them, and share only the uncharged bag variables. Count convolution and
cost addition are therefore exact. Nonnegative counts justify truncation.
Empty leaves, empty root, empty menus and infinity tags have explicit roles.

At the root all original costs and the exact unit row have been accounted
for. Predecessors recover actual native values and labels. All shifted
cases, including losing and infeasible cases, are required for f_U and
its replay; a winning-case certificate alone would be insufficient.

## Whole-domain lower, relative ratio and full bits: TR12–TR16

Every probe separates high-cost original points, bounded below by U, from
points costing at most U. The latter retain their labels and either the
actual restricted-QP comparison or an accepted same-support grid point.
Thus every stated beta_U is a global original-domain lower. Empty grids
and conflicts cannot coexist with a cheap original point. Taking their
maximum with zero is sound independently of selecting a good probe.
Every saved upper is an actual original-feasible QP/grid/initial point.

At the good ambiguous probe, f_U is both at least OPT by original
feasibility and at most OPT+tau U by rounding. Hence its lower is
f_U-tau U, the aggregate gap is at most 2tau OPT, and beta is at least
`(1-2tau)OPT`. With tau=epsilon/4 and epsilon<=1, the stated ratio to beta
is at most epsilon. A good unique-support probe gives exact optimum.
The zero and infeasible outputs precede this positive-optimum argument.

The common denominator Q clears the expanded original local coefficients,
including unary constants. Each shifted coordinate denominator divides
`M denom(b)`, so TR14 clears every local grid value across every case.
Integer sums add numerator bits rather than multiply row denominators.
The probe lower correction, maximum aggregation and separate exact-QP
values retain polynomial height. Exact comparisons handle arbitrary ties.

There are at most M+2 values per ordinary vertex. The stated fixed-case
bound pays bag assignments, all forgetting scans and join convolutions;
the sum of forgetting edge work is bounded by the actual objective edges.
All cases/probes, full certificate tables and rational bit work are paid
in TR16, along with preprocessing and at most J exact QP/multiplier calls.
The verifier recomputes the complete schedules, filters, menus, Bellman
minima, original cost scaling, QP/Farkas data, aggregation and final ratio.
Its global soundness uses the reviewed analytic lemmas, not a trusted
claim that a selected run happened to succeed.

## Primary sources, historical examples and independent checks

The earlier frozen preparation directly checked actual Bienstock–Chen,
Bienstock–Munoz, Gomez–Han–Lozano and Liu polyhedral sources. I checked
the additional actual KTK pp.1–3,5, Faenza p.6 and Bai pp.6–7,28–29
passages, plus the relevant original TU-grid and manuscript DP contracts.
KTK supplies exact rational QP, not an unknown conditional oracle. Scaled
row/additive guarantees are credited accurately, including Bienstock–Chen's
exact positive-threshold exception and special auxiliary LDL repair.
Bai's smooth utility extension and classical partial-component geometry
are retained; a utility ratio is not transferred by subtracting a constant.
The old TU result really preserves rows/labels but pays alignment, full row
scopes, ranges and its stated growth premise. Broader baseline/source
limits are supported in the separately frozen
[baseline notes](../checks/tracking_resource_fptas_b/full/baseline-support/source-support.md).
I also directly read all ten of their exact primary extracts and the
Haberl metadata snapshot. They confirm integer counts in Qu's symmetric
aggregation, the continuous domain of Kiwiel's allocation, unrestricted
path run costs in Liu, local perspective hulls, and Bacci's single-unit
hull before inter-unit demand rows are added. Qu's literal Lu pointer is
a lower-bound method; no unavailable exact-solver theorem is imported.

I read the complete historical 291-line mechanism scout, 61-line automatic-
bounds addendum and 163-line prior scout, plus the current README and
saved results/provenance. Source-only
[evidence support](../checks/tracking_resource_fptas_b/full/evidence-support/evidence-support.md)
inspected all current
and archived diagnostic code without executing it. The archive's path,
rounding, scale, denominator and feasibility examples agree with the new
source. New author joined-table controls are finite invariant/grid checks;
full author probe controls are scalar. Neither is presented as a general
KTK producer or implementation of the whole FPTAS. Eight historical pairs
and all eleven original mechanism artifacts remain unchanged.

My distinct command was:

`python3 -B research-20261026-decomposition/checks/tracking_resource_fptas_b/full/check_independent.py`

It passed on its first run: six complete two-vertex actual-M relative runs,
71 whole-original lower checks, 61 exact conditional KKT certificates and
163 original-point identities, 10,801 original-grid candidates, 64 all-node
gradient corner checks, 48 same-support phase controls in dimensions 2–7,
and strict-threshold/zero/infeasible cases. Exact small active-face solving
and one-coordinate convex grid minimization supply these finite controls;
they import no author checker and are not claimed as a general KTK, DP
or FPTAS producer. Large scales and tiny rational balance phases are included.

Truncated combined source displays were recovered with complete bounded
reads of every consequential passage. No missing passage was counted as
read. Historical programs/helper validators were never run. No network,
project-wide verification, CI inspection, unrelated edit or later weighted
proposal was used. Metadata checks and the complete explicit final binding
record the unchanged source/package and all owned review artifacts.

**Final verdict: ACCEPT the entire unchanged source, every TR1–TR16 and
all unnumbered claims. Required repairs: none.** This supplies exactly one
independent full-review vote, with no vote borrowed from accepted earlier
results, preparation, source-only helpers or diagnostics.
