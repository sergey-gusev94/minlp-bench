# Responses to the first review findings

These responses record changes to live drafts. They are not additional
independent reviews. Frozen first-round inputs remain unchanged. A review
file can be a draft while its task is running; final task status and coverage
must be checked before promotion. No result is promoted by this document.

## Witness discovery R1--R5

Both review drafts accept the core statements and identify scope and cost
corrections. The live note now:

- Restricts cached deletions to membership in a successful self-consistent
  subpool of the restricted reservoir. It no longer claims that a deleted
  point is infeasible on every later box.
- Counts constant rows through `m` in R2, giving `O(n+q+m+N)` work.
- Allows consistently negative square columns; conflicting signs refuse
  that selector without proving infeasibility.
- Requires the augmented factor graph to remain a forest for the equality
  extension, states the rational-anchor premise in R5, and charges stored
  per-point slacks in incremental maintenance.

The author also added sign-selector sharpness, the exact-full-box stopping
consequence, and more precise conditional effort accounting after the r1
snapshot. The full live version and its verification record need a fresh
paired round, including these additions. Earlier reviews do not cover them
merely because they look plausible.

## Amortized dual reuse M1, M1a, M2, S1, V1, N1, N2

Both review drafts accept the principal identities and transport equations.
The live note now includes multiplier storage and reverse indexes in
`O(model_size+S_lambda+Kd)` dual-bank storage, witness storage separately,
and the model-reading cost in initialization. Constant-time index updates
require stored membership handles. Coefficient-first updates require old
finite intervals even for newly nonzero residuals; a batched final-interval
alternative is stated. Endpoint-event counts include box rows and the cutoff.

V1 now specifies rational epsilon and distinguishes the displayed quadratic
conditions from the external row-validity domain. The complete region is
quadratic semialgebraic only under a matching description of that domain.
M2 is shared supporting material with the facet-migration note, not two
independent contributions. M1's cancellation identity is the additional part.

The author added M1a for nonstationary proposals, a simultaneous box/cutoff
gap-region example, and a checker after the snapshot. These are not covered
by the first reviews. Fresh paired review must include the full live files,
the previous findings and these responses.

## Objective benefit T1--T5 and C1

Both review drafts accept T1--T4 and the complementarity construction, with
qualifications. The live note distinguishes per-edge supplied corrections
from one common matrix K: the former are an alternative sufficient
certificate, not an equivalence. It uses their direct objective changes.
Costs now include constant rows, incidence construction and actual sparse
matrix products; producing K is not free. Integer rounding is an additional
operation retaining an integral selected witness and changing only selected
coordinates. Scaling the C1 objective also scales its cutoff.

The score comparison now names a worst-case width-based proxy rather than
claiming an undefined ratio to zero. Its new positive-eta fixture needs
review. The C1 text clarifies the role of either signed endpoint in that
affine-fixed example. The author's later T5 fixed-input slice theorem was
outside r1 coverage. The whole revised note therefore needs paired r2.

## Automatic sensitivity AS1--AS5

Review A accepts AS1--AS4 and the substantive AS5 diagnostics. It refutes
the broad assertion that uniform conditioning or a domain restriction is
necessary for Lipschitz supports in every formulation. The live note now
says those are sufficient routes to a uniform sensitivity argument;
pointwise nonsingularity alone is insufficient. The reviewer's additional
countermodel remains evidence in that review, not a separately promoted
new result. Review B independently identifies the same wording problem and
accepts the scoped core proofs. Its additional source request is addressed:
the parent read retained Rump (2010) Theorem 13.3, equations (13.8)--(13.9),
and added it explicitly as prior verified nonlinear/root/preconditioning
theory. These source/prose changes do not enlarge AS1--AS4. Terminal review
completion and final version reconciliation remain pending.

## Lifted tangent LT1--LT4

Review A accepts the intended mathematics but finds that the physical-
distance constants require canonical physical-bound rows. The live theorem
now explicitly requires `L_i-x_i<=0` and `x_i-U_i<=0` with their matching
multipliers. It does not silently claim the same constants for arbitrarily
scaled rows. The review's scaled-row countermodel is evidence of the scope
issue, not another promoted result. Review B and final version reconciliation
remain pending.

Review B also finds a material ambiguity in LT3's interior hypothesis. The
live statement now defines the envelope active-bound face `M_0^sq` explicitly
and requires the anchor in its relative interior, not merely the cutoff-
intersected tangent set. The proof uses that larger affine-hull ball.
The positive-cutoff scaling language now states the joint scaling identity;
only the c=0 map is positively homogeneous. Added
`directions/lifted-tangent/boundary-exact-square.md` with the exact-square
counterexample from review B, rederived by the parent. That supporting
counterexample and the clarified full package need fresh paired r2 coverage.

## Coordinate allocation A1--A4, C1, N1, P1/P2

Both review drafts identify the same region gap in A4. Review A gives a
high-severity stale-update counterexample; review B gives a simpler fresh-
inexact counterexample. Exact-update invariance of a general closed D does
not imply invariance under weaker updates. The live A4 now requires dispatch,
current and resulting states in the verified D. A coordinate-segment closure
condition is sufficient; a general membership check/certificate must be
charged, and unverified updates cannot use the transported residual ceiling.
The algebraic formulas are unchanged, under this additional premise.

A2 now requires successfully completed exact-query cost envelopes; an
aborted attempt does not provide A1's reset. Its proof uses the sum Q of
reserved c_i, with actual work at most Q. Failed attempts are separately
charged. P1's optimal allocation presumes known next gains or charged gain
acquisition, and P2 explicitly requires nonnegative radii. Added
`boundary-weakened-updates.md` and a focused exact checker regression for
the invalid cap outside D. The complete revised package needs fresh paired
review, not automatic transfer from the positive A1--A3 verdicts.

## Anchor-free value AF1/AF2

Both first-round review drafts accept the main statements with minor
clarifications. The live boundary fixture now specifies the degenerate
original bound `[0,0]` and the chosen valid lower floor L=0. Sparse updates
require outer-fiber records at the same xbar and current coefficients/boxes;
otherwise charge a full construction. Costs use m for the monomial count,
include all supplied rational certificate data, and separately charge floor
validation. The one-round witness gives a ceiling on future relaxed bound
strengthening, not an all-future floor. Review B's optional cutoff-free
strengthening is not adopted here; it would need fresh paired coverage.

## Forest cutoff FC0--FC5

Both first-round review drafts accept the full scoped mathematics. The live
amortization wording now distinguishes LP-free membership/hull queries from
the low-storage mode's up-to-k new minimizations per witness-pool query.
Lookup explicitly uses the first index of a label plateau crossing the cutoff;
arbitrary intermediate suffixes are not certificates. Tie independence is
for labels and returned subpools. Rational query bit work includes cutoff
encoding, while arbitrary real queries presume exact comparisons.
The optional square-lift embedding of the abstract storage examples is not
added as another new result; the original forest-LP examples remain unchanged.

## Structural obstructions S0--S5

Review A catches an incorrect printed negative-face witness even though
the main formulas and independent optimum checker pass. The live recipe
now selects the companion with the opposite sign to the chosen face.
New exact assertions test the actual written witness for both signs, both
selected pair members and both square models. Review B's terminology fix
distinguishes global relaxed cutoff supports from original-sublevel supports.
The practical baseline note now says that the same supplied structure
already permits the cheaper, stronger original convex calculation.
The corrected witness/new checks require fresh paired r2 review.

## Integer events IE1--IE6

Both review drafts accept the path mathematics. The live ancillary reuse
statement now requires compatible lifted coordinates and a strengthened or
restricted family on every common subbox, not arbitrary changed families.
The final threshold is called integer-closure nonemptiness; rounding can
empty the closure while the initial continuous cutoff LP remains feasible.
No new algorithm or counterexample was added by these scope clarifications.

## Dual fusion DF0--DF5 and examples

Both reviews accept the principal mathematics but identify cost and shortcut
corrections. The dynamic exact-key heap now permits only exact pair test (3)
to avoid minimization; incumbent-based test (4) is a static screening rule
unless separately proved reactivation is charged. Added constant global-query
work, supplied face-witness precision B_x in bit bounds, and exclusion of the
identically zero reference margin from a common-offset heap. New exact
boundary assertions cover all three issues; fresh paired review is required.

Local source comparison also finds a direct prior repository algorithm:
`research-20261008-discopt/certificate-theory.md`, Section 6, already optimizes
general multiplier directions by residual-zero knots and weighted selection.
The parent read that passage directly. A two-record segment is a special
case. DF1's optimizer is not a new result relative to this repository;
pair-bank maintenance is only a narrower candidate contract, with practical
value still unestablished.

## Relaxation-aware allocation RA0--RA6

Review A accepts the intended loop-free model with scope clarifications.
The live graph is explicitly loop-free; square allowance polynomials in RA6
do not extend the coordinate-affine or forest formulas to loops. Original
projection feasibility includes all original domain restrictions, including
integrality; the stated LP construction uses a continuous polyhedral domain.
Budget-zero costs use B+1 and matching selection is capped by available
edges. Review B and full version reconciliation remain pending.

## Inexact precision P1--P4

Review A accepts the core propositions under their mathematical premises
but requests changes to two premise/work recipes and one representation
qualification. The live note now:

- Separates one-parameter square endpoint tangents from the two-parameter
  square secant. Tangents need endpoint/critical-point tests; the secant
  needs all four independent endpoint-rectangle corners.
- Requires rational weights, widths, work costs and budget for the exact
  rational allocation algorithm, while retaining the real-data convex
  theorem. The level-rounding operation count now describes a bit-length
  calculation and one shifted comparison; repeated doubling costs extra.
- Conditions exact-integer-inference termination/work on sufficient available
  refinement levels. It gives the uniform sufficient cap
  `P_j>=max(0,ceil(log2(g_j*D_j))+1)` and says that a smaller exhausted cap
  can leave inference unresolved without invalidating a safe outer bound.

Added focused secant mixed-corner and cap-exhaustion assertions to the live
checker and ran it successfully; details are in the direction's CHECKS.md.
These are new/revised supporting fixtures and need fresh paired coverage.
Review B and terminal completion/version reconciliation remain pending.

## Scalar cache and facet migration

The proof-review drafts accept their stated narrow models with explicit
input, row-normalization, residual-box and cost clarifications. The scalar
source/value objections remain unresolved: nonlinear finite propagation is
old, and the demonstrated slow iteration is weaker than other cheap
inferences from the same data. Revision 2 broadens residual handling but
does not settle those objections. It requires two fresh reviews. Neither
direction is a current headline claim of practical improvement.

After both original scalar proof reviews and both SC3/source-correction
reviews became terminal, the parent narrowed the live original model to
finite rational inputs and original-variable box rows, with zero weights
on rebuilt auxiliary-bound rows; expanded the signed-coordinate recipe and
the one-coordinate slack proof; and qualified successive irrational endpoint
reuse. The Caprara 2016 authors now include Monaci. The local-source map's
2010 equivalence locator now names Assumptions 2--4. The retained PDF's
Theorem 1 was checked directly with:
`pdftotext -layout -f 8 -l 9 literature/papers/caprara2010-global-optimization-problems-and-domain/original.pdf -`.
It produced the cited theorem (exit 0, with a PDF hint-table warning).
These edits clarify/restrict reviewed claims; scalar revision 2 still needs
its own fresh pair covering the full new auxiliary-residual mathematics.

## Targeted checks after reconciliation

The parent ran only direction-specific checks, using existing standard-
library scripts. No project-wide verification or CI inspection was used.

- `python3 -B research-20261026-bound-tightening/directions/forest-cutoff/check_exact.py`:
  passed 144 forest/vertex comparisons, 1,333 filtration/subpool comparisons,
  degeneracy and dense-cutoff fixtures, 24 message-growth stages and rational
  equality-chain reconstruction.
- `python3 -B research-20261026-bound-tightening/directions/dual-fusion/check_exact.py`:
  passed 4,535 pair fixtures, 160 update epochs, 80 face/margin fixtures,
  the degenerate face and four-record boundaries, 30 rebuilds and the
  five square/30 nonfixed-factor fixtures.
- `python3 -B research-20261026-bound-tightening/directions/amortized-dual/check_transport.py`:
  passed 4,000 identities/nested updates, 300 bank updates, sign/row/primal
  boundaries, 117 gap-region cases and 200 nonstationary identities.
- `python3 -B research-20261026-bound-tightening/directions/objective-benefit/check_objective_benefit.py`:
  passed 2,592 pointwise, 1,000 partial-lift, seven recourse and seven subset
  fixtures, plus the untouched-lift, complementarity and DAG boundaries.

The prose corrections do not change those scripts. Finite checks do not
prove the general statements or establish net solver savings.
