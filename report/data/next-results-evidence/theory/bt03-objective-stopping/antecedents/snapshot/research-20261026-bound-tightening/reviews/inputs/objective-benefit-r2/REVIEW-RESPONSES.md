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
new result. Review B and version reconciliation remain pending.

## Scalar cache and facet migration

The proof-review drafts accept their stated narrow models with explicit
input, row-normalization, residual-box and cost clarifications. The scalar
source/value objections remain unresolved: nonlinear finite propagation is
old, and the demonstrated slow iteration is weaker than other cheap
inferences from the same data. Revision 2 broadens residual handling but
does not settle those objections. It requires two fresh reviews. Neither
direction is a current headline claim of practical improvement.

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
