Current parent status: the complete FB0--FB6 package has two terminal
independent full mathematical passes, reconciled in
[ACCEPTED.md](../../reviews/ACCEPTED.md). The author/source record below
is historical; original 0/2 markings describe snapshot-time coverage.
No mathematical statement or checker changed after r1; only status and
the now-completed FNR baseline reference changed. Priority and practical
performance remain unestablished.

# Repository-only antecedent audit for FB0--FB6

2026-10-26. Source comparison only; **all new FB claims and all comparisons
or interpretations in this direction remain 0 / 2**. This does not count as
one of the two full independent mathematical reviews. No publication
priority is established. No network, external services, downloads,
installation, solver execution, children, project-wide verification or CI
inspection was used.

## Mandatory predecessors and the actual increment

Read root `AGENTS.md`, research `AGENTS.md`, `PROGRAM.md`, and
`ASSESSMENT.md` before developing this direction. The assigned scope is
bulk convex-PL operations and provenance in the new `fast-forest-bulk/`
directory. Accepted FM, sibling directions and old code are read-only.

Read the live `directions/fast-forest-messages/RESULTS.md`, including
FM0--FM6 and every cost/bit section; its `VERIFICATION.md` and checker;
the frozen `reviews/inputs/fast-forest-messages-r1/` counterparts and
`REVIEW-NOTES.md`; both full terminal reviews
`reviews/fast-forest-messages-a-r1.md` and
`reviews/fast-forest-messages-b-r1.md`; and the compact-forest entry in
`reviews/ACCEPTED.md`, lines 326 onward. All paths in this paragraph are
relative to `research-20261026-bound-tightening/`.

The live/frozen result diff contains review-status text, the fragment-height
induction, the W=0 convention and per-call encoding-length clarification.
The live/frozen checker files compare byte-identical. The verification diff
adds the parent reconciliation paragraph, including the recursive traceback
API limitation. Some older closing text still says unreviewed; the exact
accepted coverage is the ACCEPTED entry, not those stale closing sentences.
The frozen verifications' old 0/2 status does not undo the subsequently
completed pair. Conversely **neither approval applies to FB**.

FM0--FM6 gives the identical bounded rational continuous affine forest
model, arbitrary signs and arities, equality as one factor, all degenerate
branches, exact minimum, attaining primal, complete output, and
`O(H log^2(2+H))` arithmetic plus total allocated persistent nodes.
FM1 supplies the simultaneous position/slope persistent AVL interface.
FM2 selects its scanned side by immutable weight and uses doubling.
FM3 searches two knot arrays with logarithmic lookups inside binary searches.
FM5 distinguishes canonical numbers, intermediate semantics, pending-tag
histories and affine traceback. The full reviews separately check these
obligations; B records the recursive-traceback limit on a 250-variable
singleton chain. FB changes the two merge implementations, the current-piece
amortization and traceback plan; it must receive fresh complete reviews,
including its all-allocation and bit proofs. The explicit-stack prototype
addresses the finite API limitation without claiming production integration.

Read `directions/forest-cutoff/RESULTS.md`, especially FC0 scalar algebra,
FC1's conditional-value and attaining reconstruction proofs, FC2 bit
argument, FC3's one-dense-cutoff reduction and FC4/FC5 limits. Its complete
explicit-list oracle costs `O(H^2 log(2+H))` arithmetic and O(H^2) stored
rationals. FC5's equality chain has quadratic total list size. These are
reviewed predecessors per the current ACCEPTED record. FB supplies no new
cutoff theorem, reservoir peeling principle or explicit-list lower bound.
The frozen FC checker used by this direction is read at runtime without
running its main suite; its tiny exhaustive vertex enumeration is a finite
reference, not an independently reviewed FB proof.

## Final adaptive-OBBT paper and required earlier studies

Inspected these repository passages directly:

- `paper-adaptive-obbt/sections/certificates.tex`: setting and lifted reuse,
  `thm:protected`, `prop:fixed-box`, and the complete
  `sec:cert-cost` discussion starting at line 538. The final paper already
  separates primal feasibility filtering, persistent protection and residual
  sensitivity. It counts checking versus finding certificates and expressly
  warns that discovery may cost the support solves being avoided.
- `paper-adaptive-obbt/sections/cutoff.tex`: `prop:face-threshold` and
  `prop:box-threshold`, lines 22--100. Existing thresholds, face-restricted
  minimization and cached-witness reuse precede this implementation study.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1--R3 and
  the discovery-cost passages around lines 80--100: lifted isotonicity,
  frozen screening, protected boxes and complete lifted witnesses are
  antecedents, with no solver-time implication.
- `research-20260922/iterated-obbt/theory.md`, §§1--2, especially the
  operator, Lemma 1 and Jacobi/sequential scope: iteration monotonicity,
  limit reasoning and rate distinctions are not FB contributions.

A cheaper forest repair primitive may reduce arithmetic for a separately
valid discovery algorithm on its promised subclass. It neither changes
those old OBBT theorems nor shows that a useful protected box is cheaply
found. Full source-map evaluation before cancellation remains an additional
cost; normalized H cannot conceal arbitrarily large wrapper input.

## Relevant retained primary material

`literature/papers/gardiner2010-convex-hull-algorithms-for-piecewise/fulltext.md`,
Gardiner--Lucet, *Convex Hull Algorithms for Piecewise Linear-Quadratic
Functions in Computational Convex Analysis*: inspected the Introduction,
§4/Proposition 4.3 and its counting proof (lines 283--291), and §6
(lines 345--359). Full-graph transforms, addition, scaling and conjugacy
are old. Proposition 4.3 is linear time/space for the convex envelope of
one explicit PLQ list. It does not by itself bound all persistent forest
messages. §6's nonconvex inf-convolution discussion is not an obstruction
to the convex sorted-capacity operation here.

`literature/papers/moallemi2010-convergence-of-min-sum-message/fulltext.md`,
Moallemi--Van Roy, *Convergence of the Min-Sum Algorithm for Convex
Optimization*: inspected the title date, introduction, scaled diagonal
dominance/Theorem 1, higher-arity discussion in §3, and §5 implementation
passages. The retained artifact says **28 May 2007**, despite its directory
identifier. It gives convergence under different smooth/coercive premises
and quadratic or sampled PL approximations. Continuous min-sum and its
representation problem precede FB; the inspected passages do not establish
this exact finite compact-domain persistent total cost.

`literature/papers/faltings1994-arc-consistency-for-continuous-variables/fulltext.md`,
§3/Theorem 3.2 and §4 (lines 361--389): upward/downward continuous binary-tree
consistency with `2(n-1)` refinement calls is old. Higher-arity interval
regions are explicitly distinguished. Here the one scalar affine resource
per high-arity factor is the additional restriction enabling convolution.
Counting calls alone does not bound representation or rational bit work.

`literature/papers/davis2016-an-efficient-hybrid-algorithm-for/fulltext.md`,
Davis--Hager--Hungerford, Abstract and §1 (through the break-point methods
around lines 99--105): bounded separable quadratic resource allocation,
conversion to an equality and efficient dual break-point search with heaps
are prior art. Its introduction reports older sorting/median methods; those
older cited papers were not independently inspected here. This is not a
matching total persistent PL forest bound, and it prevents presenting
resource allocation or median break-point selection as new principles.

`literature/papers/hunkenschroder2025-near-optimal-algorithms-for-sparse/fulltext.md`,
§6, Definition 6 and Lemma 6 construction/proof around lines 408--534:
balanced convolution trees, retained witnesses, dynamic ancestor-path updates
and attaining vector queries are prior art. The setting has integer bounded
resource states, coefficient/radius/dual-treedepth-dependent costs and sparse
integer output. No reduction equating those bounds with this continuous
arbitrary-rational forest contract is established here. FB's sum of fresh
calls is not that source's dynamic reuse theorem.

## Earlier local slope-merging code

Read `research-20260922/ridge-envelopes/code/bruteforce.py`, especially
`MinkowskiSeparator`, lines 55--92, without importing or executing it.
It builds explicit upper hulls, sorts their resource edges by slope,
forms horizontal/vertical cumulative sums and exposes both `value(s)`
and `point(s)`. `point` reconstructs an allocation, including a partial
edge. Its `numerical-verification.md`, lines 63--74, describes the fixed
resource Minkowski-sum slice and qualifies the numerical global search.
Thus sorted slope combination and attaining allocation have direct earlier
local implementations. It uses floating point, an explicit separator and
external solver dependencies; it is neither run here nor used to establish
an exact rational total forest bound.

## Tree-TV and matching-bound gap

Read the exact-message discussion in
`paper-decomposition-aware/sections/limits.tex`, lines 369--379, and the
completed source-only audit
`research-20261026-bound-tightening/audit/fast-forest-antecedents.md`,
especially §§2--5 and its search limitations. The manuscript/bibliography
cites Kolmogorov--Pock--Rolinek, *Total Variation on a Tree* (2016), and
Kuric--Ahmetspahic--Pock, *Total Generalized Variation on a Tree* (2024).
That audit did not locate their matching primary full texts, despite
broader local filename/PDF-front searches. Secondary reports are not a
substitute for their exact algorithmic hypotheses, traceback, allocation,
and number model. This author did not obtain or read either missing primary.

A bounded new filename search in `literature/papers` for tree-variation,
Kolmogorov/Pock/Rolinek and union/Tarjan names found unrelated Kolmogorov
artifacts, not a matching tree-TV source. A new full-text search for
balanced-search-tree union, optimal union/merging, join-based algorithms,
m-log-ratio patterns, slope-trick, meldable and persistent convex/slope/message
terms returned incidental passages (including network-flow and persistent
homology contexts), not an inspected matching theorem. These searches can
miss different terminology and do not establish absence or priority.
The sibling `forest-network-reduction` direction owns the sparse
series-parallel baseline question; no unreviewed result from it is assumed.

Credit **optimal sorted-set union and its divide-and-conquer split/join
technique as old**, together with lazy balanced sequences, persistence,
convex marginal sorting, tie allocation and entropy potentials. The proof
in RESULTS is self-contained for this composition, not a historical
attribution claim about an invented union algorithm. The unresolved source
question is whether specialized tree-TV, slope-trick or network algorithms
already imply the same or a stronger full contract, including arbitrary
signs/arities, all primal coordinates, total allocated persistent nodes and
polynomial exact bits. Local absence supplies no publication-priority
clearance and no reason to label an older algorithm value-only.

## Inspection record

Used local `rg --files`, bounded `rg -n`, `sed`, `cat`, `cmp`, `diff` and
standard-library `pathlib`/`hashlib` only for source discovery/inspection.
Some combined discovery/read outputs were truncated; relevant required
passages were reread in bounded ranges. No missing passage is inferred
from truncated output. `diff` exits 1 for the intentional live/frozen
prose differences; byte-identical checker `cmp` exits 0. No CI result is
inferred. Targeted executed checker commands and results are recorded in
VERIFICATION.md. `scratch/source-hashes.json` records inspected key files'
content hashes at handoff, including frozen checker dependencies; it is
reproducibility data, not a mathematical review or a claim to have frozen
all concurrent repository work.
