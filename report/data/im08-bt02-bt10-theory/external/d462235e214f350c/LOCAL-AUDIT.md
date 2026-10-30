# Local comparison for the lower-floor q-projection result

2026-10-27. Repository sources only. No external source, solver, numerical
proposal, dependency installation, child agent or CI was used. All new
FP0--FP6 mathematics, scope and cost claims remain0/2 until two complete
independent reviews. This source audit supplies neither review vote.

The convex-combination argument is elementary and already has close local
antecedents. The proposed useful specialization is the universally checked
same-q zero-flow section, equality of the entire q projection after adding
an opposite economic floor, and the exact operator/cache implications on
this actual coupled model. It is not a new general projection, feasible-
repair, convexity or persistence theorem. No publication priority follows
from a missing literal match in a bounded local search.

## Mandatory adaptive and earlier comparisons

- `paper-adaptive-obbt/sections/certificates.tex`, reference family,
  protected-box and objective-ceiling theorems, certificate costs: ordinary
  witnesses/nesting and persistence are antecedents. FP3 is an equality of
  operators at matched boxes, not a stronger generic protection principle.
- `paper-adaptive-obbt/sections/cutoff.tex`, `prop:mixing` and `prop:frontier`,
  and `research-20261003-adaptive-obbt/theory/remaining-benefit.md`,
  R4a/R4b: convex mixing to a new upper cutoff and finite-pool frontiers
  are already explicit, with scope warnings after rebuilding. FP1 uses the
  same affine/convex algebra toward a higher-value zero-flow reference.
  Its distinguishing premise is a **uniform same-q reference for every
  feasible q**, so the transfer does not move the projected vector. The
  reference can be outside a negative upper cutoff; the constructed point
  is checked at T<=U inside the uncut convex relaxation.
- `paper-adaptive-obbt/sections/constraints.tex`, cutoff primal--dual brackets
  and `prop:corrected-dual-con`: row changes and upper-cutoff transport are
  existing work. Adding one floor embeds nominal duals with new multiplier0;
  an arbitrary previously priced floor cannot be silently zeroed. FP4 keeps
  that distinction and does not assert identical dual information or bases.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1--R4,
  and `research-20260922/iterated-obbt/theory.md`, Section1/Lemma1: same-
  family rebuilding, exact endpoint operators and retained witnesses are
  antecedents. The serial equality proof is an induction applying the new
  projection identity at each common box, not new iteration machinery.
- `directions/objective-benefit/main.md`, T1/T3/T5 and costs: full fixed-input
  witness checks and selected-input persistence are old. FP1 instead permits
  radial motion of every non-q field while q stays fixed, for one changed
  objective row. It optimizes no witness LP and supplies no general recourse
  oracle for arbitrary fixed rows.
- `directions/inexact-precision/main.md`, P1/P2: downstream value guarantees
  already use low-value witnesses/convex proposals with actual cutoff and
  rebuilt-row obligations. Equality of true supports does not turn an
  approximate bracket into exact knowledge or make further refinement/dual
  acquisition valueless. FP4 preserves that limitation.

## Closest actual-model and repair antecedents

`directions/retained-coupled-incumbent/RESULTS.md`, CI3, proves a conditional
homogeneous-component deletion/radial repair at one fixed rational q.
It explicitly relies on a feasible zero-flow origin after q substitution,
not a strict interior point. FP2 must freshly check the stronger **universal**
row schema for every q box; feasibility at that one q is insufficient.
Component deletion, the incumbent and a useful negative-cost component are
not needed for the universal projection theorem itself.

The jointly accepted frozen OG/CP packages supply different data:

- OG proves the original-valid threshold v>Lcert+4 from complete raw dual
  and rank-one identities. It does not claim LP optimality or q-projection
  invariance after that lower cut.
- CP4 already constructs a nominal root/incumbent convex mixture attaining
  T=Lcert+4 and warns that its mixture need not survive later contracted
  boxes. FP5 reproduces the nominal value conclusion; it adds same-q
  scaling and its all-q-box/operator consequence. The q85 composition
  uses only the accepted frozen CP core and OG cutoff comparison, starts
  from nominal or a current interval containing P, retains every non-q/
  other-q box nominal, and does not inherit CP's optional masks. It cannot
  restore previously removed endpoints.
- The accepted full AS packet supplies compact current-round representative
  points covering113 raw lower/one raw upper direction. The four examples
  here are old points, not new LP acquisitions. Scaling preserves exactly
  their certified endpoint values; no new raw filters are claimed.

CURRENT pointers for OG/CP reconcile author-time0/2 strings in frozen or
unchanged reports with their completed full mathematical pairs. This
package relies on their identified reviewed mathematical versions, not on
a stale status header or an inferred review from file presence. No unfrozen
cut-retargeting author material was read or used as a premise.

The accepted scalar-mask-complexity revision2 is not a contradiction.
Its displayed model includes mixed factor/primal rows `A*z>=q*1-b/T`.
For general q those rows reject z=0, so the uniform same-q zero section
required here fails. Its exponential explicit fixed-factor output examples
and this lower-floor projection invariance have different premises and
outputs. No new complexity theorem or fixed-factor enumeration claim is
made in this package.

## Retained primary literature

**Alfaki--Haugland(2013), Strong formulations for the pooling problem.**
`literature/papers/alfaki2013-strong-formulations-for-the-pooling/fulltext.md`,
Section2 around printedp900/retainedPDFp4 and Section4.1 printedpp903--904/
retainedPDFpp7--8 were read directly. Zero entering flow leaves quality
arbitrary in its model discussion; PQ source proportions, path flows,
column balance and capacity-RLT rows are standard. Its note that lower node
flows/arc restrictions are extensions is relevant: zero flow must be
checked from **actual** bounds/rows, not presumed for all pooling variants.
This is a close source antecedent for the zero-flow geometry, not evidence
that all native representations have the same zero section.

**Caprara--Locatelli, Global optimization problems and domain reduction
strategies.**
`literature/papers/caprara2010-global-optimization-problems-and-domain/fulltext.md`,
Sections3--5 and Theorem1 under Assumptions2--4: standard objective-cutoff
support problems, iterated reduction and nonlinearities-removal reduction
are already studied. The paper's maximization notation uses a lower
performance threshold; under minimization this is the familiar incumbent
upper cutoff. FP1 holds that upper U fixed and adds an opposite economic
floor, using a checked same-q zero section. It is not a new NRDR/closure
principle. Missing displays in the extraction are not reconstructed as
source-proved assumptions for this model.

**Gleixner et al.(2017), Three enhancements for OBBT.**
`literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
Section3.2/Algorithm1 and Remark5: feasible points can filter exact current
bound directions; skipping a support solve can lose useful LVB information.
The114-direction example is such a retained current-round cache. Its paid
acquisition and exact raw-endpoint validity are not new, and the theorem
is not a performance comparison against cold independent LP calls.

**Neumaier(2004), Complete search in continuous global optimization.**
`literature/papers/neumaier2004-complete-search-in-continuous-global/fulltext.md`,
Section8 projection penalties/retainedPDFpp24--25: scalar contraction toward
a feasible reference is an established ingredient. That broader penalty
construction assumes an interior/reference geometry. FP1's narrow convex
same-q section supplies its own endpoint reference without claiming that
such references are generally discoverable. No new ray-projection principle
is asserted.

## Practical interpretation retained

The original-valid lower objective floor can immediately improve the LP
bound while giving no extra q-domain tightening under this verified schema.
Already certified nominal q supports need no re-solve solely to add that
row; they can be transferred by exact scaling with all source/output costs
paid. That does not establish solver-time savings, no need for OBBT,
unchanged LVBs/policies, broader model prevalence or the behavior after
partner-flow lower bounds/new cuts change the family. A lower bound above
U may prune the entire node and is explicitly outside T<=U invariance.
