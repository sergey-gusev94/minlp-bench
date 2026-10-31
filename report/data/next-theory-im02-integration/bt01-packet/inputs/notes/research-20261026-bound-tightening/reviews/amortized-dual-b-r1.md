# Independent review B, round 1: amortized dual transport

Reviewed on 2026-10-26. This review covers every result and example in the
frozen input, independently of the author's live files and of any other
reviewer. No earlier review findings were used. No candidate file was edited.

**Reviewed version and coverage.** The input manifest contains one entry:
`reviews/inputs/amortized-dual-r1/RESULTS.md`, SHA-256
`85b6943bd719c0b5d2546c296819796207d0435b14110db666676aafe1f96698`.
The computed hash agrees. References to input line numbers below refer to
that snapshot. Both files in the snapshot directory were inspected:
`RESULTS.md` and `manifest.json`. There is **no frozen checker or
VERIFICATION.md**. Consequently, the checker coverage asserted in input
lines 602–614 is not independently reproducible from this snapshot. I did
not run or review the evolving checker under `directions/amortized-dual/`.
The narrow independent checks described below supply additional evidence,
not a substitute for the missing frozen artifact or for proofs.

The root `AGENTS.md`, research `AGENTS.md`, and `PROGRAM.md` were read.
Only repository sources were used. There was no network access, dependency
installation, solver invocation, subagent creation, project-wide check, or
CI inspection. This is one mathematical review; a second independent review
is still required before the results meet the program's review requirement.

**Overall verdict.** I found no severe error in the certificate validity,
M1 identity, M2 monotonicity proof, V1 pair-region characterization, or N1/N2
counterexamples under their stated structural premises. S1's update
identities and incidence-sensitive arithmetic bound are sound. Two localized
cost claims need correction: the stated storage bound omits multiplier
incidences, and the final endpoint-cost corollary omits box-row changes when
the product graph has no edges. The validity-region headlines also need
explicit qualifications about the external scope domain. M2 is already
essentially the parent facet-migration theorem and should be attributed as
such. None of this establishes a net practical saving or publication priority.

**Explicit result verdicts.**

- **B0: pass as existing material.** Nonnegative row aggregation plus box
  support proves the bound. Auxiliary residuals must vanish or have finite
  valid support bounds. The witness bracket needs current feasibility.
  The lower-endpoint sign for `c=-e_i` is correctly stated.
- **M1: pass under matched rows and exact base stationarity.** The
  endpoint-product and aggregate-cancellation identity is exact, including
  squares, signed endpoints, zero changes, and singleton boxes. The strict
  gain criterion is correct when the cutoff does not increase. Its local
  contribution is the explicit aggregate decomposition of an existing bound.
- **M2: pass mathematically; attribution correction needed.** The proof
  establishes monotonicity between arbitrary intermediate boxes, without
  reasserting stationarity there. It is a specialization of the parent note's
  monotonicity theorem, with a weaker square-secant decrease floor.
- **S1: pass for update correctness and (12)–(13), with the storage and
  endpoint-corollary corrections below.** The arithmetic model and incidence
  premises matter. There is no unconditional sparse-update advantage.
- **V1: pass for the fixed pair and the algebraic tests in (14).** The
  complete in-scope region is their intersection with the externally declared
  validity domain. It is not necessarily a finite quadratic semialgebraic
  region unless that domain is correspondingly restricted. Require rational
  `epsilon` for the literal rational-coefficient formulation.
- **N1: pass.** The leaf minor has rank `m`; this obstruction can also occur
  in an invertible basis matrix, not just in a rectangular row inventory.
- **N2: pass for all its boundaries.** Arbitrary row changes can worsen the
  certificate; rebuilt rows and added rows can invalidate witnesses; dense
  incidence can remove the proposed savings. The McCormick-only residual
  oracle observation is correct with its stated projection premise.

**Corrections and issue severity.**

1. **Moderate, localized cost error: storage in S1, input lines 379–382.** Let
   `S=sum_t nnz(lambda_t)` and let `m` be the current number of rows. The
   row indices `I_r` contain `S` incidences. This can exceed `Kd` arbitrarily.
   For example, take `K=d=1`, `m` rows `0*x<=0`, and a record with
   `lambda_r=1` on every row. All data satisfy S1, but its multiplier record
   and `I_r` require order `m` entries while `Kd=1`. Thus `Kd` describes
   the dense residual/support cache, not all storage used by the stated
   implementation. State dual storage as `O(S+Kd+m)` excluding model
   coefficient storage, or explicitly separate the `O(Kd)` cache from stored
   records and indices. The stated witness implementation additionally
   stores `O(W(m+d))` slacks and coordinates. A dense representation of the
   multiplier bank instead requires `O(Km)` entries. This does not invalidate
   (12), whose incidence terms already count accesses to these records.

2. **Minor, localized cost error: endpoint corollary, input lines 585–594.** The
   count `O(r*d_max*kappa)` is valid for changed McCormick rows if graph
   degree counts the represented product occurrences. Calling it the entire
   row part of (12) overlooks box-row RHS changes. With no products,
   `d_max=0`, one endpoint can still change a positively weighted box row.
   For example, maximize `-x` on `[l,1]`, retain multiplier one on
   `-x<=-l`, and move `l` from zero to `1/2`. Then `T=1` and the certificate
   changes from zero to `-1/2`, whereas `r*d_max*kappa=0`.
   Use `O(r*(1+d_max)*kappa)` for box plus McCormick rows, with cutoff
   incidences added separately if the cutoff changes. Define graph degree
   using represented product occurrences, or assume a bounded number of
   lifted copies per factor pair. A simple graph does not count arbitrarily
   many copies of the same product. Bounds on each dual's support also do
   not imply a bound on the reverse incidence `kappa`.

3. **Minor but necessary scope qualification: V1, input lines 468–485 and
   the introductory headlines.** The raw union from (14) is semialgebraic
   with degree-at-most-two defining polynomials. After intersecting an
   arbitrary declared local-validity domain, the full region need not have
   that property. An arbitrary domain can have infinitely many isolated
   parameter values even when all rows are globally valid. In one parameter
   such a set is not semialgebraic. A polynomially described domain preserves
   semialgebraicity, but can introduce higher-degree boundary pieces; a
   quadratic or polyhedral domain preserves the degree bound in the displayed
   description. This does not affect exact membership relative to a known
   scope. Say explicitly that the quadratic description is for the
   algebraic certificate tests, relative to that scope. Also specify rational
   `epsilon`; otherwise the displayed inequality need not have rational
   coefficients. These are qualifications, not failures of the sign-cell
   argument.

4. **Attribution issue, not a mathematical error: M2.** The parent note
   `directions/facet-migration/main.md:66–107` already states and proves the
   fixed-multiplier nested-box theorem for full support boxes, including the
   zero auxiliary-residual specialization. Its proof is the same pointwise
   Lagrangian domination argument. List that note as an immediate antecedent.
   Treat M2 as a reused supporting result; M1 supplies the explicit aggregate
   cancellation identity beyond that note. This avoids counting the same
   theorem twice within this research program.

5. **Verification artifact limitation.** Freeze the claimed checker and its
   recorded output in a later review input if its coverage is to support a
   checked-artifact claim. Its absence is not a reason to delay this review,
   and is not evidence that the mathematical results are false. No conclusion
   here depends on the author's reported checker run.

**M1 proof audit and attacks.** For each matched row, I independently
expanded its new RHS plus its two separate incidence supports. LL and UU
choose the inward lower and upper endpoints, respectively; LU and UL use
the corresponding mixed endpoints. The result is exactly
`s*alpha0*beta0-abs(delta_alpha*delta_beta)`. This uses the direction of
endpoint motion, not the sign of any endpoint. For scalar incidences the
sum of separate supports is `u*P-l*N`; subtracting the support of `P-N`
gives `(u-l)*min(P,N)`. Base stationarity then makes their sum the entire
residual. Fixed row coefficients, box coefficients, and cutoff coefficients
contribute no further residual changes. Box and cutoff RHS changes have
the signs shown in (4).

For squares, combining coefficients before treating each incidence
separately would lose the cancellation term. The snapshot correctly retains
both incidences, including when the upper secant has opposite-sign
contributions on the same variable. If both coincident upper rows are
stored, their multipliers must be counted separately or summed once; they
must not be silently duplicated. At zero current width the cancellation
term vanishes but the endpoint-product term need not vanish. At zero
multiplier or zero endpoint motion, the corresponding gain is zero.
With an increasing cutoff the equality remains true, while the monotonicity
and positive-summand strictness interpretation need not hold. The input
makes that distinction correctly. Without exact base stationarity, an
unaccounted initial residual would invalidate (4); S1's more general B0
evaluation remains available instead.

**M2 and parent-note consistency.** Comparing Lagrangians pointwise on the
new box proves (7) even when an intermediate residual is nonzero. For one
matched row the slack change is bounded above by the negative endpoint
product. Summing, maximizing first on the smaller box, and then comparing
the old maxima proves the result. This is not an application of M1 with a
new fictitiously stationary base. Fixed nonnegative multipliers, inward
box changes, matched labels/scalings, and nonincreasing cutoff are the
essential quantifiers. No bound on the true certificate gap, OBBT
contraction, or usefulness over an infinite future follows. The statement
for every finite prefix is correct; it does not claim finite termination.

I also checked the parent note rather than treating it as authority. Its
four slack differences have the claimed signs. For a square secant, set
`d=L-l`, `e=u-U`, and old width `h=u-l`. Its exact minimum slack decrease is
`min(d*(h-d),e*(h-e))`. This is at least `d*e`, because both differences
from `d*e` are respectively `d*(U-L)` and `e*(U-L)`. Thus M2's floor is
valid and sometimes weaker. For example, `[0,2]` to `[1/2,3/2]` gives
generic floor `1/4` and sharp square-secant floor `3/4`. This is consistent
with M1: aggregating the two square incidences contributes the missing
width-dependent cancellation when the objective is initially stationary.

**S1 proof and cost audit.** Updating `s` and each `q_j` by the weighted
row differences is exact linear algebra. Updating each support term when
its residual changes, then processing support-bound changes against the
new `J_j`, handles sign switches and newly nonzero residuals. Processing
only the old residual index would be wrong; that is not the proposed
algorithm. Constant-time membership insertion/deletion requires indexed
lists with suitable handles, as stipulated; ordered dictionaries are not
automatically constant time. A change affecting all `K` records costs
order `K` in this representation. Multiple changes to one term can be
charged separately, so batching is an optional improvement, not a missing
premise of (12). RHS-only events must update both `s_t` and cached `D_t`.

For deletion, first erase the weighted row contribution, then remove its
incidences and primal slack. A newly added row has zero multipliers but must
be checked on every witness. Negative-slack counts correctly allow points
to leave and reenter, treat equality as feasible, and remove a deleted
violated row from the count. Coordinate bounds must also be checked when
their residual is zero: this is irrelevant to the dual support term but
essential to witness feasibility. Formula (13) does include that work.
Its `W` factor is a deliberate upper bound and can overcount shared input
reading; it is not an understated complexity claim. Initial witness
evaluation and storage must also be charged when reporting complete setup
costs, rather than interpreting (13) as initialization.

The arithmetic bounds presume supplied sparse row differences and counted
input processing. Discovering which rows an endpoint changes requires an
endpoint-to-row incidence index or scanning work; it is not free in (12).
McCormick rows have constant column count, but an endpoint can change many
of them. The bit-size qualification is sound: current `s`, `q`, support
terms, and slacks expand into polynomially many products with a constant
number of rational input factors. Reduced representations therefore have
polynomial bit size in current data and dimensions. This does not imply
constant-time rational operations, bounded endpoint bit lengths over an
unlimited history, or cheaper work than an LP solve. Any rebuild is
additional charged work. No missing bit-time speedup theorem is supplied.

**V1 proof, boundaries, and witness validity.** On each closed residual-sign
cell, the selected endpoint equals the box support endpoint, including
ties and singleton intervals. McCormick coefficients are affine and RHSs
quadratic in the endpoints; substituting a fixed rational witness leaves
degree at most two. The same is true of each `q_i*v_i`. Feasibility of the
witness makes the support nonempty, and B0 bounds it above, proving (15).
Conversely, feasible witness plus this fixed bound's gap test selects a
sign cell, proving the exact-set claim for this pair. This is not a region
where the true support is necessarily close to the witness whenever a
different certificate might work.

The `2^s` description count is a worst-case upper bound; coincident signs
can make many descriptions empty, and boundaries may overlap. Neither
convexity nor a neighborhood around the base is guaranteed. For example,
on `[l,u]`, use `c=1`, multiplier one on `x<=u`, witness `p=1`, and
`epsilon=0`. The pair region is `u=1, l<=1`, which has no interior in the
endpoint plane. Vertex tests are insufficient for arbitrary quadratics:
the stated `t*(1-t)` example is correct. None of these region descriptions
proves coverage of future parameters. Arbitrary added rows require fresh
witness tests, and parameter dependence beyond the stated row family can
raise the polynomial degrees.

**All examples and negative claims.**

- The manuscript square example gives `5/4-(1/4)*(3/4)^2=71/64`.
  Direct B0 evaluation also gives `41/64+(3/8)*(5/4)=71/64`.
  This is an existing example, correctly identified as such.
- In the cancellation example, the weighted LL/UU rows and `w-y<=0`
  sum to `x<=2` initially. `(2,0,0)` is feasible and attains it.
  On `[t,2-t]^2`, each coordinate has `P=N=t/2`, so total cancellation
  is `2*t-2*t^2` and total endpoint-product gain is `t^2`. Thus
  `D=2-2*t+t^2`, including `t=0,1`. At `t=1/2`, the gains are `1/2`
  and `1/4`, and `(1,1/2,1/2)` satisfies both lower rows, both upper
  rows, `w<=y`, and the new original box. It is also an exact product
  point. The nonemptiness claim is valid and does not require asserting
  that this particular witness attains `D`.
- N1's `delta*I_m` leaf minor proves the stated full-row rank obstruction.
  Complete the `m` product rows by bounds fixing the root and all leaves:
  the resulting `(2*m+1)` square matrix is invertible because the product
  rows pivot on their own lifted variables. Its update still has rank `m`.
  Thus using basis matrices does not automatically evade the example.
  This is an obstruction to parameter-count-only Woodbury claims, not a
  claim that every basis or every useful multiplier support changes densely.
- In N2's row replacement, old and new feasible sets are `[0,1]`, but
  `lambda*b` stays one and the residual changes from zero to one. Hence
  `D` changes from one to two. Set nesting alone does not prove M2.
- The square witness `(5/4,1)` satisfies the old lower tangents, secant,
  cutoff, and original box. The rebuilt upper-endpoint tangent evaluates
  to `17/8>25/16`, despite the point still lying in the smaller box.
  The witness-retention counterexample is correct. Here “upper tangent”
  means the tangent at the upper endpoint, not an upper estimator.
- Adding `x<=0` to `[0,1]` preserves the old dual upper bound one with
  zero multiplier on the added row, but invalidates witness one and makes
  support zero. A retained old zero-gap claim would be false. Dropping
  invalid scoped rows also requires dual recomputation; names alone
  cannot establish row validity.
- For the McCormick-only residual observation, every original-box point
  has a consistent exact product lift, even with shared factors and
  squares. Projection is therefore the entire box, so optimizing a
  residual supported only on original columns gives exactly box support.
  Extra coupling rows or nonzero auxiliary residuals can change the
  conclusion. This is a scope boundary, not a new general forest-oracle
  impossibility theorem.
- The dense-incidence and aggregate-output qualifications are necessary.
  One changed row can occur in every stored multiplier support, and one
  changed bound can have nonzero residual in every record. Maintaining
  an envelope requires extra data-structure work; requesting all `K`
  outputs itself costs order `K`. “No new LP” is not a runtime comparison.

**Local source and novelty comparison.** I checked the following local
antecedents against the claims, not just their citations in the snapshot.

- `paper-adaptive-obbt/sections/constraints.tex:99–255,303–398,452–590`:
  fixed-matrix envelopes, cutoff multipliers, basis regions, witness
  brackets, the exact square example, corrected rebuild duals, and
  parameter-dependent basis certificates are already present. In particular,
  Proposition `prop:corrected-dual-con` is B0. M1 evaluates that same bound;
  it does not give a uniformly stronger bound than it. M2 is about one
  fixed corrected certificate, unlike monotonicity of the exact support.
- `paper-adaptive-obbt/appendices/numerical-validation.tex:50–74`:
  the residual formula is already identified as the LP dual function with
  box multipliers eliminated. Sign-safe evaluation is not a new principle
  here. `appendices/parametric-proofs.tex` distinguishes a valid region
  from a cover; V1 supplies no future cover.
- `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, C1–C3
  and §9: dual reuse, basis/witness regions, rechecking changed rows, and
  node scope are existing. `theory/remaining-benefit.md`, R2–R5, already
  separates current-round witnesses, protected rebuilt hulls, cutoff reuse,
  and future residual tails. V1 does not replace those future guarantees.
- `research-20261003-adaptive-obbt/theory/effort-allocation.md` and
  `CLOSEOUT.md`, remaining questions: bookkeeping must include setup and
  verification, and fewer LPs need not improve total solving time. The
  present work supplies no supported family with a proven net saving.
- `research-20260922/iterated-obbt/theory.md`, §§1–4b, and the relevant
  monotonicity/composite discussion in `proofs-12-11.md`: nested true
  relaxation/OBBT-map results are distinct from fixed-multiplier M2.
  Their composite-clipping qualifications should not be silently removed.
- Local full text
  `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
  §§2.1–2.3, and the September `literature.md` discussion: dual-derived
  Lagrangian variable bounds, repeated propagation after variable/cutoff
  changes, and dependency-based propagation are established. Consequently,
  S1's bank/index architecture alone is not a new algorithmic principle.
  Its explicit accounting for changing row coefficients and witness slacks
  is a useful scoped contract.
- `paper-adaptive-obbt/evidence/literature-audit.md`, contribution boundary
  and Gleixner/Neumaier/Borrelli entries: existing safe bounds, dual reuse,
  and parametric LP tools must retain their attribution. This review used
  that audit for the recorded source-access boundary, not as a fresh full
  reading of every cited publication.
- `research-20261009-broad/literature-dual-bound-survey.md`, §3, already
  discusses learned LVB propagation and its earlier cost evidence.
  `research-20261022-structural-oracles/theory/residual.md`, “A quantified
  near-forest family,” already gives a forest-plus-residual guarantee.
  The snapshot appropriately avoids claiming either generic idea as new.
- `directions/facet-migration/main.md`, §§2–4, is the immediate parent
  antecedent discussed above. I independently checked its relevant slack
  formulas, square-secant minimum, and Lagrangian proof. Its aggregate
  cancellation discussion does not state M1's exact global identity.

Relative to these checked local sources, the best candidate addition is
M1's exact decomposition, together with the carefully restricted S1/V1
interfaces. These are elementary structural consequences and applications
of an existing bound. Local absence does not establish publication priority.
Useful sparse native multiplier banks, bounded reverse incidence, affordable
witness maintenance, and useful current gap regions remain hypotheses or
next research targets. They are not established by the example calculations.

**Targeted commands actually run and results.** Source reads used `rg`,
`cat`, `sed`, and `nl` restricted to the named repository material. The
verification commands were:

- `sha256sum research-20261026-bound-tightening/reviews/inputs/amortized-dual-r1/RESULTS.md`:
  matched the manifest hash given above, including a final recheck after
  the mathematical audit. The first inline Python command also checked
  every manifest entry with `hashlib`. A separate `rg --files` enumeration
  showed the two snapshot files; coverage was one of one hashed inputs,
  with no frozen checker.
- `python -` with a standard-library `fractions.Fraction` checker supplied
  through a shell here-document, seed `104729`: passed 19,600 four-corner
  identities, 19,600 exact slack maxima, 280 square/alias checks including
  the parent secant formula, and 300 random exact models with four nested
  updates each. Models included signed/degenerate boxes, squares, positive
  box/cutoff multipliers, fixed coupling rows, both signed objectives, and
  verified base stationarity. M1 equalities and M2 inequalities all passed.
  It also checked the two numerical examples, all four McCormick tests
  for the cancellation witness, and the rebuilt-witness/vertex-test values.
- A second `python -` here-document, seed `271828`: 240 exact mixed S1
  events matched full recomputation of every cached bound, residual index,
  witness slack, and negative-slack count. There were 891 support-term
  updates, 20 residual sign flips, 26 transitions to zero, and five
  transitions from zero. Cases included coefficient/RHS changes followed
  by bound changes, row additions/deletions, and singleton support boxes.
  The support work obeyed the event incidence counts. It also passed 9,408
  V1 sign-union membership comparisons, including 2,496 tests on residual
  sign ties and 480 feasible parameter triples, and exact N1 rank checks
  for `m=1,...,12` including invertible basis completions.
- A third `python -` here-document checked the `K=d=1` storage
  counterfamily, the `d_max=0` box-row counterexample, and the
  lower-dimensional V1 example. All assertions passed.
- A final `python -` here-document directly asserted N2's corrected-bound
  change from one to two and checked all old square-witness inequalities
  before verifying invalidation by the rebuilt tangent. All assertions passed.

The inline checker payloads were executed without creating checker files,
to honor the instruction to write only this review. They are not frozen
artifacts accompanying this report. These finite checks support the proof
audit and cost objections; they do not prove the general theorems. No
project-wide verification or CI result is claimed.

**Disposition.** Retain M1, M2, S1's update theorem, V1 relative to scope,
and N1/N2 as mathematically supported candidates from this review. Correct
the cost statements, qualify the complete validity-domain description, and
attribute M2 to the parent note before presenting a clean final result set.
A second independent reviewer must still review all results. Substantive
mathematical revisions require fresh review under the research instructions.
