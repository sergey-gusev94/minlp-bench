**Independent mathematical review B, round 2 — amortized dual transport**

Reviewed on 2026-10-26. This is a fresh review of the complete frozen r2
package, including M1a and the simultaneous-change example. I read the root
and research `AGENTS.md`, both terminal r1 reports, and the frozen responses.
I did not read the other new r2 review, delegate work, use the network,
download or install anything, invoke a solver, inspect CI, or run project-wide
verification. Producers and frozen inputs were not edited. Scratch is confined
to `checks/amortized-dual-b-r2/`.

**Verdict.** Pass the mathematical core under its stated matched-row,
valid-support-box, fixed-multiplier and exact-arithmetic premises. I found no
counterexample to M1, M1a, M2, S1's update theorem, V1's pair-specific tests,
or any named example or obstruction. The r1 storage, initialization, event
ordering and index corrections substantially repair the cost presentation.
There is still a moderate attribution defect: the response acknowledges M2
as shared supporting material, but the frozen result table still calls it a
new candidate and omits its immediate facet-migration antecedent. Minor
wording corrections are specified below. Net runtime benefit, useful sparse
native certificate banks, and a substantial publication contribution remain
unestablished. Mathematical acceptance does not resolve those objections.

**Frozen target and integrity.** The manifest has exactly four entries;
all four recomputed SHA-256 hashes match. Directory inspection found only
those artifacts and `manifest.json`.

| Artifact | Verified SHA-256 |
|---|---|
| `RESULTS.md` | `240c23d3f6a72c516a498c7f9914fba6cdbd3af6ef9fb218d15e2683007f8b81` |
| `VERIFICATION.md` | `554130fc9d0f5528e043dab6605523979b79505f81a5857a00d3b171b1d6c6a1` |
| `check_transport.py` | `0c804459ac95cfb8af271d361371affb3bb3e268d961b61b520a644734682334` |
| `REVIEW-RESPONSES.md` | `fba1cb471bc75e141104fe9da738803b80ae23447e41ff434652a6a611c3cacf` |

All line references to results below refer to this frozen `RESULTS.md`, not
the evolving producer. The frozen responses are assertions about revisions;
I checked the actual formulas and files independently.

**Result-by-result mathematical coverage.** “Pass” means the claim survives
this review with its stated premises; it does not mean publication novelty
or completion of the program's two-review requirement. Severity describes
remaining defects or qualifications.

| Claim | Status | Severity, coverage and fix |
|---|---|---|
| B0, (1)–(2), signed endpoint and witness bracket | Pass; existing | None. Nonnegative aggregation and support on every nonzero residual coordinate suffice. For `c=-e_i`, use `-D` as the lower bound. A witness must be currently feasible. |
| Single-row identity (5) | Pass | None. All four corner labels, signed endpoints, unchanged endpoints and singleton boxes checked. For a square retain the two incidence supports separately. |
| Scalar cancellation identity (6) | Pass | None. Exact for any number of positive, negative and zero incidences; nonnegative row multipliers allow support homogeneity. |
| M1 equality (4) and strict-gain equivalence | Pass | None. Includes box/cutoff RHSs, repeated indices and separately weighted duplicate square rows. Equality permits cutoff increases; the nonnegative strict-gain test requires a nonincreasing cutoff. |
| NEW M1a, (4a), initial-residual domain gain and strictness | Pass | None under the stated support premises. Original support intervals are the McCormick box intervals; additional auxiliary support bounds must contain the relaxation, be finite where used, and be nested for monotonicity. Approximate stationarity is unnecessary. |
| Pointwise row-slack inequality (8) | Pass | None. Exact maximum for distinct independent factors; a valid floor for aliased factors. |
| M2 quantitative inequality (7) and finite-prefix history claim | Pass mathematics; fail distinct-contribution label | Moderate attribution issue F1 below. The auxiliary-residual extension needs nested valid finite support bounds. No gap contraction, convergence rate or permanent witness retention follows. |
| S1 updates (9)–(11), additions/deletions and sign counts | Pass | None. Includes zero creation/disappearance, residual sign reversal, joint coefficient/RHS/bound changes, equality feasibility and physical row deletion. |
| S1 event bound (12), initialization, storage and output access | Conditional pass in the declared RAM model | Supplied sparse deltas and constant-time incidence access/handles are required. Count event discovery and model reading. Total rational-cell storage is `O(model_size+S_lambda+Kd+W(m+d))`. No free bank envelope query. |
| S1 witness work (13), initialization and fixed-point premise | Pass bound; minor proof wording defect | F2 below. Setup is charged separately. Additions require all witness row evaluations; moving/mixing points requires separately charged work. |
| S1 bit-size qualification | Pass | None. Polynomial reduced operand size for bounded current input bit lengths; arithmetic counts are not bit-time, bit-storage or LP-comparison bounds. |
| V1 exact sign-union characterization (14)–(15) | Pass relative to declared validity domain | None in the pair-specific equivalence. Witness feasibility supplies nonemptiness and the lower support bound; residual signs supply exactly B0. |
| V1 rational quadratic tests, cell count, ties and scope | Pass algebra; minor scope wording defect | F3 below. Rational epsilon is now explicit. The algebraic tests have degree at most two; arbitrary external scope does not inherit that property. |
| V1 zero tolerance, finite bank/pool union and online membership | Pass | None. These concern a chosen pair or existence of an accepted pair with the same direction. Pair search or aggregate selection is not free. |
| V1 loss of at most epsilon for the current support problem | Pass | None. `D-h_c <= D-c^T p <= epsilon`; capping by the current signed endpoint preserves safety. No all-future error conclusion follows. |
| V1 nonconvexity, degenerate regions and vertex-test warning | Pass | None. An actual region (16) can be nonconvex; the displayed `t(1-t)` test refutes general vertex-only quadratic certification. A degenerate pair region can have empty interior. |
| NEW simultaneous box/cutoff region (16) | Pass | None. Both numerical gaps and the witness cutoff boundary are correct; base stationarity does not imply optimality at every base cutoff. |
| N1 unbounded rank from one endpoint | Pass | None. The leaf block is `delta I_m`; no numerical-rank assumption is used. This does not say every chosen basis or dual support changes densely. |
| N2 arbitrary-row monotonicity counterexample | Pass | None. Same feasible set/support, corrected bound changes from one to two. |
| N2 rebuilt-row primal-retention counterexample | Pass | None. Old witness satisfies every old square row; new tangent violation is `9/16`. |
| N2 row-addition/gap counterexample and provenance warning | Pass | None. Zero new multiplier preserves the old dual bound, while the old witness is rejected. Row scope remains an external validity obligation. |
| McCormick-only original-residual oracle observation | Pass | None. Exact product lifts prove projection onto the full original box, including shared factors and squares. Additional coupling rows or auxiliary residuals change the problem. |
| No universal sparse-update saving | Pass as an obstruction/boundary | None. One row or residual coordinate can touch every record; all requested outputs alone cost order K. This is not a lower bound against every possible alternative representation. |
| Section 8 endpoint-incidence count | Conditional pass | Low premise clarification F4 below: degree must count represented product occurrences or representation multiplicity must be uniformly bounded. Box and cutoff terms are now included. Q, witnesses, input and output remain additional. |
| Practical advantage and major novelty | Unresolved; not established by these results | Material research limitation, not a failed identity. Preserve the qualified conclusion and do not promote it to measured savings or a major publication claim. |

**Remaining findings and precise fixes.**

F1 — **Moderate: M2's r1 attribution correction is acknowledged but not
applied to the result itself.** Line 23 still says “New candidate structural
guarantee.” Section 1 does not cite `directions/facet-migration/main.md`.
That note's sections 2–4 give the same pointwise Lagrangian domination
theorem, including nonstationary multipliers with nested full support boxes;
its square-secant decrease floor is sharper than the generic product floor.
I read and independently expanded those formulas. The comparator read in
this round has SHA-256
`7f3354f137ffc2836771c55a81c1b51882d31612f811babea3234f24f2d39bc2`.

Change M2's result status to “Shared supporting result; see facet-migration
sections 2–4.” Add that immediate antecedent to section 1 and distinguish
M1/M1a's exact aggregate cancellation decomposition from shared monotonicity.
The response document alone does not correct the frozen research claim.
This is internal double counting, not a conclusion about worldwide priority.

F2 — **Low: the S1 proof still assigns initialization to an update formula.**
Lines 445–448 correctly charge witness setup separately, but lines 463–464
still say “Initial evaluation” has its work counted in (13). Formula (13)
can be zero when there is no update. Replace that sentence with:
“Initialization has the separately stated cost. Changed/added rows and
changed bound slacks have the work counted in (13).” The corrected setup
bound itself passes; no algorithmic change is needed.

F3 — **Low: V1's scope qualification uses an incorrect necessity and its
headline is broader than its theorem.** Lines 536–538 say the full region
is quadratic semialgebraic “only when” the external domain has that
description. That domain condition is sufficient, not necessary: an
arbitrary nonsemialgebraic domain can have an empty intersection with the
algebraic certificate region, and that intersection is semialgebraic.
Use “The full region has the resulting finite quadratic description if the
external domain also admits such a description; no such conclusion follows
for an arbitrary external domain.” Qualify lines 14–15 and the V1 table
label as “finite quadratic certificate tests relative to the row-validity
domain.” The exact in-scope membership theorem is sound.

F4 — **Low: make the representation premise of the endpoint corollary
explicit.** Lines 668–679 are correct when degree counts incident represented
product occurrences, with only a constant number of facets/copies per
occurrence. If “product graph” means the simple graph of distinct factor
pairs, require a uniform bound on lifted copies per pair and on duplicate
box rows, or sum their incidence counts explicitly. Arbitrarily many distinct
lifts of `x_0*x_1` have simple degree one but arbitrarily many changed rows.
The phrase “constant-factor duplicates” appears to intend the necessary
restriction; define it rather than leave the degree convention implicit.
The previous missing `1+d_max` and cutoff terms are fixed.

**Independent derivation of the core mathematics.**

For B0, write `c^Tz=lambda^TAz+q^Tz`, apply `lambda>=0`, then maximize
the residual over a valid support box. No stationarity, optimality or basis
information is needed for validity. Bounds supplied only for nonlinear
graph points do not suffice if the support problem is the larger relaxation.
The snapshot's model/scope premises must be read accordingly.

For M1 I expanded each rebuilt corner RHS and its two separate incidence
supports. The endpoints selected by their signs are precisely that corner's
new endpoints. Their sum is the old RHS minus
`abs(delta_alpha*delta_beta)`, regardless of endpoint signs. Separately,
the incidence support sum on one coordinate is `uP-lN`, while the support
of the sum is `u(P-N)` or `l(P-N)`. Subtraction gives exactly
`(u-l)min(P,N)`. Initial stationarity identifies the summed incidences
with the entire residual, proving (4). Fixed rows, box RHSs and cutoff
RHS contribute exactly the remaining displayed terms.

Aliasing does not invalidate this derivation. For a square secant, let
`d=L-l`, `e=u-U`, and new width `w=U-L`. The product and internal
cancellation terms combine to
`d*e+w*min(d,e)=min(d*(u-l-d),e*(u-l-e))`.
This recovers the parent's sharper secant constant and explains why M2's
generic floor may be weaker. Zero widths and zero multipliers cause no
division or exceptional case. Keeping two coincident square rows separately
is equivalent to summing their weights once.

For M1a, add the initial original residual as one incidence per coordinate.
Then, exactly,

```text
H_Z'(q') = H_Z'(q0) + sum_changed_incidences H_[l',u'](t)
                        - sum_i (u'_i-l'_i)min(P_i^0,N_i^0).
```

Auxiliary residuals stay constant. Substituting the single-row identities
and adding/subtracting `H_Z0(q0)` gives (4a). This verifies the domain gain
without double counting it or the box-row gains. Nesting makes the domain
gain nonnegative. Together with the other nonnegative gains this proves
the asserted exact strictness test. Treating finite numerical proposals as
exact rationals is legitimate after nonnegativity has been checked; it
does not certify the solver's model construction or create missing support
bounds. No accuracy guarantee follows for a poor proposal.

For M2, expand the old/new slack difference at a point of the new box.
The endpoint inequalities give (8). Sum with the fixed nonnegative weights
and maximize the new Lagrangian on its support box. Pointwise domination
followed by containment in the old support box gives (7). This works between
intermediate boxes where original stationarity has been lost. Alternatively,
rebase M1a at each step and drop its nonnegative domain and cancellation
gains. Neither proof compares `D-h_c` between steps. Row deletion or
multiplier replacement changes the contract; zero-weight additions preserve
the dual bound while potentially destroying every stored witness.

For S1, (10) is exact linearity. Each coefficient event changes only records
in its row index; each bound event changes only the current nonzero-residual
index. Subtracting and replacing support terms maintains the cached sum.
The repaired old-interval premise handles zero-to-nonzero residuals before
bound events; the stated batched alternative also works. Every support
refresh is charged to T or Q. Removing a row first erases its weighted
contribution; removing its slack adjusts witness feasibility. Sign counts
also detect leave/reentry and treat zero slack as feasible. The sparse
implementation can add a zero-weight row without visiting every dual record.
It still evaluates that row on every fixed witness.

The corrected initialization and storage bounds cover multiplier values,
reverse row indices, residual/support caches, the model, witness coordinates
and slacks. Constant-time list deletion needs handles, as now stated.
Discovering affected rows, generating rational coefficients and validating
native row provenance are not free consequences of the update equations.
The theorem supplies a conditional arithmetic interface, not a complete
native certificate-acquisition/validation cost theorem. Sparse event deltas
and valid row identities/bounds must be supplied or their production charged.

The bit argument also passes. Expanding a current cached scalar gives a sum
of polynomially many products of a constant number of input rationals.
Multiplying denominators gives `O(NB+log N)` bits for N such summands;
reduction cannot enlarge this representation. Normalized exact arithmetic
therefore uses polynomial operand size under bounded current input lengths.
Unbounded endpoint generation, unreduced historical expressions and rebuilds
remain outside any uniform constant-time claim. The storage formulas count
rational cells, not constant-size bits, and rational output is not a
constant-bit-cost operation.

For V1, each residual sign cell selects exactly the endpoint attaining box
support. Thus `G_tau=D-c^Tp`, including sign ties. Substitution of the fixed
rational witness in affine normals/quadratic RHSs and multiplication of
an affine residual by an endpoint produce only rational polynomials of
degree at most two. Feasibility plus B0 proves (15); choosing actual residual
signs proves the converse. The union is exact for this pair's certification
ability, not for the true-gap region of the LP or the success of other pairs.
The counts `2^n` and `2^s` are upper bounds on descriptions, not efficient
enumeration promises. Online membership after a specified pair's cache update
does not require enumerating sign cells. New rows need witness tests; arbitrary
parameter-dependent rows or auxiliary bounds can raise degrees.

**Every numerical example and negative boundary.**

The old square example gives `5/4-(1/4)(3/4)^2=71/64`; direct B0 evaluation
agrees. It is already in `paper-adaptive-obbt`. In the cancellation example,
the weighted LL/UU rows plus `w-y<=0` give `e_x` and RHS two at the base.
The base point `(2,0,0)` is feasible and attains two. On `[t,2-t]^2`,
the product gain is `t^2` and cancellation is `2t-2t^2`, giving
`D=2-2t+t^2`. At `t=1/2` the gains are `1/4` and `1/2` and the supplied
exact product point `(1,1/2,1/2)` satisfies all four facets and the fixed row.
No claim of exact support at the rebuilt box is needed.

For (16), `(1,1)` satisfies the secant iff `u>=1`, the upper-endpoint
tangent because `(u-1)^2>=0`, and the cutoff iff `U>=1`. With
`q_x=1-u/2>=0`, direct support evaluation gives
`D=u-u^2/4+U/4`. The gaps at the two stated points are `7/64` and
`39/320<1/8`; both shrink the box and improve cutoff relative to
`u0=2,U0=5/4`. “Any base cutoff” preserves the proposed multipliers'
stationarity, not their optimality for every cutoff. The particular witness
fails below `U=1` without proving failure of another pair.

Nonconvexity is real even for this example: with epsilon `1/8`,
`(u,U)=(1,3/2)` and `(5/4,17/16)` have certified gap exactly `1/8`,
whereas their midpoint has gap `1/8+1/256`. The scalar quadratic
`t(1-t)` also has the stated endpoint/interior behavior. For degeneracy,
take multiplier one on `x<=u`, witness one and zero tolerance; the pair
region is `u=1,l<=1`, with no interior in the endpoint plane.

N1's leaf-column block is exactly `delta I_m` for every m and nonzero
delta. A star is a forest of degeneracy one with unbounded maximum degree;
bounded density/degeneracy therefore does not bound these update incidences.
N2's replacement of `x<=1` by `0*x<=1` keeps support one but changes the
residual from zero to one and D from one to two. The old square point
`(5/4,1)` satisfies all old rows and the unchanged cutoff; at `u=5/4`
the new tangent has left side `17/8` and RHS `25/16`, a violation `9/16`.
Adding `x<=0` leaves the old upper bound one valid but changes support to
zero and rejects witness one. These examples establish the claimed
failures, not broader impossibility claims.

Finally, every original-box point has its simultaneous exact product lift,
even with shared variables and squares. The product-only McCormick
polytope therefore projects onto the entire original box. For a residual
supported only on original columns its support equals H_B; a forest or
full product-only residual LP cannot strengthen it. Additional coupling
constraints and auxiliary residuals are explicitly excluded from this
argument. Dense row/residual incidence can touch all K records, and output
of all K values alone costs order K. Universal sparse savings do not follow.

**Local antecedents and contribution comparison, separate from proof review.**

I checked `paper-adaptive-obbt/sections/constraints.tex`, lines 99–255,
303–398 and 452–590. Its dual envelope, cutoff multiplier, basis regions,
primal brackets, corrected rebuild bound, square reuse iteration and rebuilt
basis certificates predate this package. B0 and the value `71/64` are
explicitly present. M1/M1a decompose that same numerical bound; they do not
strengthen it. V1 specializes its pair-specific residual expression into
quadratic sign tests without tracking a basis. The paper's
`appendices/numerical-validation.tex`, Proposition `prop:dual-residual`,
already permits nonstationary proposals and identifies the formula as the
ordinary dual function with bound multipliers eliminated. Thus accepting
approximate proposals is not M1a's new principle; its additional content is
the exact initial-residual/cancellation decomposition. The coverage proofs
in `appendices/parametric-proofs.tex` also distinguish a verified region
from a cover of future parameters.

I checked `research-20261003-adaptive-obbt/theory/constrained-obbt.md`,
C1–C3 and section 9; `theory/remaining-benefit.md`, R2–R5; and
`theory/effort-allocation.md`. Existing results already provide current-round
witness brackets, require rebuilt-row/node revalidation, and distinguish
current benefit from protected future-round guarantees. Acquisition,
validation, callback and bookkeeping costs cannot be omitted. The
`CLOSEOUT.md` experiment/remaining-questions discussion explicitly leaves
cheap native certificates with net savings open and reports that fewer LPs
did not establish less total enhancement work. The present package does
not resolve that outstanding question.

I checked `research-20260922/iterated-obbt/theory.md`, sections 1 and 4b,
the relevant A.4/B.3 portions of `proofs-12-11.md`, `literature.md` section
1.3, and the cluster-literature discussion. Monotonicity of the true rebuilt
OBBT map differs from M2's fixed-certificate monotonicity. Composite
clipping and smoothness assumptions there do not license arbitrary composite
extensions here. Those rate/gap results supply no update-cost guarantee.

For primary local literature I read Gleixner et al. (2017),
`literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
sections 2.1–2.3, and the 2013 predecessor's corresponding learning and
propagation discussion. Learning dual-derived LVBs, propagation after
domain/cutoff changes, and dependency-based event scheduling are established.
S1's bank and incidence architecture alone is not a new algorithmic principle.
Its contribution is a clear changing-coefficient/witness work contract using
sparse incremental algebra. I also read section 3 of the local Neumaier–
Shcherbina safe-bounds text,
`literature/papers/neumaier2004-safe-bounds-in-linear-and/fulltext.md`.
Its discussion already supplies rigorous postprocessing of approximate dual
multipliers with valid variable bounds and residual control. Several displayed
equations are missing from that Markdown extraction; the exact B0 formula
was checked directly in the repository's adaptive-OBBT proof, rather than
inferred from missing primary-source displays.

`paper-adaptive-obbt/evidence/literature-audit.md` preserves the classical
safe-bound, LVB and parametric-LP attributions and source-access limits.
I used its Borrelli entry as recorded attribution, not as a fresh independent
reading of that external paper. `research-20261009-broad/literature-dual-bound-survey.md`,
section 3, already summarizes LVB propagation and cost evidence for prior
methods; it is not performance evidence for this proposal.
`research-20261022-structural-oracles/theory/residual.md`, “A quantified
near-forest family,” already contains the forest-plus-residual additive
guarantee. The cited density/degeneracy result statements in `results/`
concern vertical McCormick-versus-hull gaps, not support-certificate errors
or event-update costs. The snapshot correctly separates those quantities.
The immediate facet-migration comparison and its remaining attribution
correction are detailed in F1.

Relative to these sources, M1/M1a are plausible local candidate identities;
M2 is shared structural supporting material; S1 is incremental algebra;
V1 is a piecewise quadratic certificate description. Local absence does not
establish publication priority. Section 8 still assumes sparse useful native
records, bounded reverse incidence and persistent useful gaps rather than
proving their joint occurrence. Retaining these identities is justified;
presenting them as a demonstrated cost-effective native MINLP method or a
major publication result is not.

**Checker audit and targeted commands actually run.**

The frozen checker is now present, manifest-covered, standard-library-only,
and reproducible. Its output exactly matches the frozen verification record.
It checks arithmetic consistency, not the complexity of an implementation:
for example `Bank.change_row` scans a dense row to discover differences,
and `Bank.add_row` appends zero to all K multiplier lists (lines 195–199).
Those operations are outside the reported incidence-visit counter. Its
deletions use zero-row replacement rather than physical index removal.
These are acceptable fixture choices because the author explicitly labels
the counts as arithmetic fixtures, not performance evidence. Do not later
interpret 3,239 visits as total work or proof of the implementation's sparse
cost. My separate sparse-dictionary fixture checks physical deletion too;
neither finite checker proves the general RAM cost theorem.

Source inspection used local `rg`, `cat`, `sed`, `nl` and the specific
comparator `sha256sum` command. The verification commands were:

- `python3 -B - <<'PY'` with `pathlib`, `json` and `hashlib`: recomputed all
  four manifest entries and checked directory contents. PASS, 4/4 hashes.
  Results are saved in `checks/amortized-dual-b-r2/manifest-check.json`.
- `python3 -B research-20261026-bound-tightening/reviews/inputs/amortized-dual-r2/check_transport.py > research-20261026-bound-tightening/checks/amortized-dual-b-r2/frozen-checker.txt`:
  exit 0. PASS: 4,000 M1/M2 fixtures; 300 bank updates and 3,239 counted dual
  visits; residual/row/primal boundaries; examples and ranks 1–12; 117 gap
  region cases; 200 nonstationary identities with auxiliary residuals.
- `python3 -B research-20261026-bound-tightening/checks/amortized-dual-b-r2/independent_check.py > research-20261026-bound-tightening/checks/amortized-dual-b-r2/independent-check.txt`:
  final exit 0. The checker and exact assertions are retained in this
  output-specific scratch directory. Final coverage: 14,400 four-corner
  identities/exact slack maxima; 9,375 scalar cancellation cases; 960
  multi-edge M1/M1a identities, strictness and quantitative nested-step checks
  with signed objectives, squares, auxiliary residuals and auxiliary box
  RHS gains; 416 V1 sign-union comparisons against exact two-dimensional LP
  vertex enumeration, including 102 accepted pairs, 24 accepted sign ties
  and 16 accepted singleton cases; all numerical boundaries, actual V1
  nonconvexity and 27 sharp square-secant identities; 180 independent S1
  events with 14 physical deletions, 38 additions and 924 dual incidence
  visits. Every cached bound, residual, incidence index, witness slack and
  negative count agreed with fresh recomputation after every event.
- Final `python3 -B - <<'PY'` audit using `pathlib`, `json` and `hashlib`:
  PASS. Rechecked the unchanged 4/4 frozen hashes and directory inventory,
  result/finding identifiers in this report, and five successful independent
  checker output groups. Recorded in `checks/amortized-dual-b-r2/final-audit.txt`.

The independent checker was rerun as these targeted cases were added; the
counts above describe its final successful version. No project-wide or CI
result is claimed. Finite exact checks supplement the proof review and
cannot establish runtime savings, publication novelty or all-future coverage.

**Disposition.** Retain the qualified mathematical results from this review.
Apply F1–F3 and make F4's representation premise explicit before calling the
presentation fully reconciled. This report supplies one independent r2 review
of every result, lemma, example and cost/scope claim; the parent must separately
reconcile the other new review before promotion. The practical/novelty
objection remains open.
