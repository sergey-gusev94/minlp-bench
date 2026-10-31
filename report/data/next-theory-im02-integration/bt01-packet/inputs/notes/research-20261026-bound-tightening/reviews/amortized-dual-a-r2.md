Independent mathematical review A, round 2 — amortized dual transport

Reviewed on 2026-10-26. The mathematical core passes under its stated
matched-row, nonnegative-multiplier, finite-support and validity-scope
premises, including the new M1a and simultaneous-change example. Two prose
corrections remain: M2 is still labeled new in the frozen result table,
despite the response acknowledging its local antecedent; V1 states a
sufficient domain condition as necessary. Neither issue refutes the gain
identities or update algorithm. Practical net savings and a substantial
publication contribution remain unestablished.

I read the root and research AGENTS.md files and both terminal round-1
reports. I independently rederived the results rather than accepting the
responses as proofs. I did not read the other new round-2 review, spawn
agents, access external services, use the network, install anything, inspect
CI, or run project-wide verification. Producer files and frozen inputs were
not edited. Scratch is confined to `checks/amortized-dual-a-r2/`.
This report supplies one independent review, not the required pair by itself.

**Frozen version.** The target is
`reviews/inputs/amortized-dual-r2/`. All four SHA-256 values match its
manifest; its only other file is `manifest.json`.

| Artifact | Verified SHA-256 |
|---|---|
| RESULTS.md | `240c23d3f6a72c516a498c7f9914fba6cdbd3af6ef9fb218d15e2683007f8b81` |
| VERIFICATION.md | `554130fc9d0f5528e043dab6605523979b79505f81a5857a00d3b171b1d6c6a1` |
| check_transport.py | `0c804459ac95cfb8af271d361371affb3bb3e268d961b61b520a644734682334` |
| REVIEW-RESPONSES.md | `fba1cb471bc75e141104fe9da738803b80ae23447e41ff434652a6a611c3cacf` |

All input line references below concern this frozen RESULTS.md. The response
file includes other directions; those directions are outside this review.

**Result-by-result verdicts.** “Pass” means the mathematical statement
passes this review with its stated premises, not that its novelty or
practical usefulness is established.

| Claim | Status | Severity and qualification |
|---|---|---|
| B0, including the primal bracket and signed endpoint | Pass; existing | No mathematical error. Bounds must contain the supplied relaxation, including every nonzero auxiliary residual coordinate; the witness must be currently feasible. |
| M1, equation (4), and its necessary and sufficient strict-gain test | Pass | No mathematical error. Exact base stationarity, matched corner labels and inward endpoint motion are essential; strictness as a sum of nonnegative gains requires a nonincreasing cutoff. |
| Single-row identity (5) | Pass | All four corner orientations, endpoint signs, zero moves, squares and duplicate represented rows are covered. Incidences remain separate until aggregation. |
| Cancellation identity (6) | Pass | Applies to arbitrary scalar incidences, including zero totals and zero width. |
| NEW M1a, equation (4a), auxiliary extension and strictness | Pass | No mathematical error. Add each initial original residual once, retain the initial-support domain loss, and use valid nested auxiliary support boxes. Approximate multiplier proposals must become exact finite rational values with verified nonnegative signs. |
| M2 and pointwise slack inequality (8) | Pass mathematically; fail distinct-new-result attribution | Moderate contribution-reporting issue below. Intermediate residuals need not vanish on original columns. Auxiliary residuals require the stated nested finite support boxes. |
| S1, equations (9)–(11), additions/deletions and witness feasibility | Pass | Current row scope is a premise. This arithmetic does not discover or prove nonlinear validity of local rows. |
| S1 arithmetic (12), witness work (13), initialization and storage | Pass conditionally on the stated input and index model | No remaining material cost error. Sparse deltas, interval availability, membership handles, requested outputs, and separately charged work matter. |
| Rational bit-size lemma and bit-cost qualification | Pass | Polynomial operand-size statement for bounded current input size; no constant-time arithmetic, uniform infinite-history bound or LP speed advantage follows. |
| V1, exact pair-specific region, degree-two algebraic tests and finite-bank union | Pass, with one minor wording correction | The quadratic-domain condition is sufficient, not necessary. Rational epsilon and scope qualifications otherwise repair the r1 issues. |
| NEW simultaneous-change example (16) | Pass | Exactly the fixed pair's region on the specified domain, not a maximal basis or all-certificate region. Both numerical gaps are correct. |
| N1 | Pass | One scalar endpoint can change a leaf-column block of rank m. This obstructs parameter-count-only rank bounds, not every possible exploitation of star structure. |
| N2 and all negative boundaries | Pass | Arbitrary row replacement can worsen the certificate; rebuilt/added rows can invalidate witnesses; dense incidence can erase sparse-update savings. |
| McCormick-only residual-oracle supporting claim | Pass | Projection onto the full original box proves the claim only for original-column residuals without extra coupling restrictions. |
| Endpoint-incidence corollary, lines 668–680 | Conditional pass | Counts box and cutoff rows correctly. Degree must count represented product occurrences, or lifted copies/row multiplicity per pair must be uniformly bounded as the constant-duplicate premise requires. Q, witnesses, input and outputs remain additional. |
| Useful-gap, net-runtime or major-publication conclusion | Not established | The text generally preserves this boundary. These results alone do not fulfill a claim of practically demonstrated amortized savings. |

**Corrections still required.**

1. **Moderate: M2 attribution was not reconciled into the frozen result.**
   Line 23 still calls M2 a “New candidate structural guarantee.” The
   source-comparison section never names `directions/facet-migration/main.md`.
   By contrast, REVIEW-RESPONSES.md lines 42–43 says it is shared supporting
   material. I checked the actual facet-migration note: sections 2–3 contain
   the pointwise facet-slack argument and the fixed-multiplier theorem on
   nested full support boxes; section 4 gives the stationary specialization.
   This already includes the nonstationary monotonicity consequence of M1a.
   Change the M2 table entry to a shared supporting result, cite that note
   explicitly in section 1 and near M2, and distinguish M1/M1a's exact
   aggregate identity from the reused monotonicity guarantee. A response
   acknowledging the correction does not change the frozen result's wording.

2. **Minor: reverse the domain implication in V1.** Lines 536–538 say the
   full region is quadratic semialgebraic “only when” the external domain
   has a finite quadratic description. That is not a necessary condition:
   an intersection can remove every nonsemialgebraic part of a domain.
   For a concrete V1 instance, maximize x on [l,u], take multiplier one
   on x<=u, witness p=1, and epsilon=0. The algebraic pair region is
   u=1, l<=1. Restrict the external domain to
   `{(0,1)} union {(0,1+1/n): n=1,2,...}`. That domain is not semialgebraic
   (its u-projection has infinitely many isolated components), but its
   intersection with the pair region is the singleton {(0,1)}, described
   by linear equalities. All rows in this example have their ordinary box
   validity. Replace “only when” by “if,” or say that such a domain
   description guarantees the property. Retain the warning that arbitrary
   external domains need not preserve it. The theorem's pair-membership
   equivalence and degree bounds for (14) remain sound.

No severe mathematical error was found. The remaining practical/novelty
objection is substantive and unresolved, rather than a requested change to
the proved formulas.

**Independent derivation of the gain results.** For one LL row, the new
support endpoints for its two residual incidences are the new lower factor
endpoints. Its RHS plus these separate supports expands to
`alpha0*beta0-delta_alpha*delta_beta`. For UU the new upper endpoints give
the same expression. For LU/UL, the row sign is negative and the endpoint
displacements have opposite signs, giving
`-alpha0*beta0+delta_alpha*delta_beta`. These are precisely (5), regardless
of whether the interval endpoints themselves are positive or negative.
With nonnegative weights, each is the old weighted RHS minus
`lambda*abs(delta_alpha*delta_beta)`.

For all incidences on one coordinate, separate support is `u*P-l*N`.
The aggregate support is `u*(P-N)` when P>=N and `l*(P-N)` otherwise.
Their difference is `(u-l)*min(P,N)`, proving (6) in both cases and on
ties. This identity also explains the square case: its two factor
incidences may select incompatible endpoints and must not be combined
before this step. Coincident square secants can either keep separate
weights or merge their weights once.

Stationarity identifies the sum of the new incidences with q in M1.
Fixed rows change neither their coefficients nor RHS; box rows and the
cutoff contribute exactly the displayed RHS changes. This proves (4).
For a nonincreasing cutoff, its decrease and every displayed gain are
nonnegative, so their sum is positive exactly when at least one is positive.
This includes zero weights, zero endpoint motion and singleton new boxes.
For an increasing cutoff the equality still holds, but that strictness
interpretation need not hold. Stationarity alone does not establish that
D0 was optimal, and a smaller D can still exceed the current signed endpoint.

For M1a, write the current original residual as
`q'_i=q0_i+sum_e t_ei`. Apply (6) to this entire list, with q0_i included
once. The sum of its separate initial-residual supports is H on the new
box; add the constant auxiliary-residual support on its new box. Thus

`D' = lambda^T b0 + eta*Delta U - box_gain - product_gain
       + H_Z'(q0) - cancellation`.

Subtract and add H_Z0(q0) to obtain (4a). This proves the identity without
stationarity and without a small-residual assumption. Nested boxes make
`H_Z0(q0)-H_Z'(q0)>=0`, even for negative endpoints or residual entries.
Auxiliary box-row RHS gains, if present, must be included as stated.
There is no missing additional cancellation term on auxiliary coordinates:
their residual coefficients do not change, so only their support domain
changes. Arbitrary multiplier replacement between events is not covered.

For M2, expansion of the old/new row slacks gives (8) on the new box. The
four inward endpoint inequalities make its right-hand side at most the
negative endpoint product. The square case may have a strictly smaller
maximum because the two factor coordinates coincide; that only strengthens
the inequality. Sum with nonnegative weights, include box/cutoff RHS
changes, maximize the new Lagrangian on the new box, and compare the old
Lagrangian's maximum there with its maximum on the old box. This proves
(7) between any two intermediate boxes. It never assumes renewed
stationarity. With auxiliary residuals, use the nested full support boxes
in the same argument. Only finite-prefix monotonicity is claimed; neither
termination nor a contraction of D-h follows.

As a consistency check against the facet-migration antecedent, for a square
secant set d=L-l, e=u-U and v=U-L. Its exact facet decrease is
`d*e+v*min(d,e)`, equal to
`min{d*(u-l-d),e*(u-l-e)}`. Thus the antecedent's sharper square constant
agrees with M1's product plus within-coordinate cancellation. M2's simpler
product floor is valid but may be weaker.

**S1 and costs.** Updating each weighted RHS sum and residual by row deltas
is exact linear algebra. Each changed coefficient affects only its row's
I_r records and one residual/support term per such record. Updating J_j
immediately handles creation, disappearance and sign reversal of residuals;
the subsequent interval phase visits the new J_j. Old finite intervals
are expressly required during that first phase, including zero-to-nonzero
entries. The stated batched-final-interval alternative avoids requiring a
missing old interval. RHS-only updates must change both s_t and cached D_t.

A new row has implicit zero multipliers and need not scan the dual bank.
It must be evaluated on every stored witness. For deletion, subtract the
old weighted row, erase its multiplier/index records, and remove its
slack's contribution to each witness's negative count. This also handles a
deleted violated row. Updating negative counts for changed rows and both
coordinate bounds recognizes witness rejection, reentry and equality
feasibility. Zero residual on a column never excuses witness-bound checks.
Moving or mixing a point requires new, charged slack work.

With sparse supplied deltas and constant-time access/membership handles,
the support recalculations are bounded by the coefficient part of T plus
Q. RHS visits add the first part of T; output visits add Z. Input reading
and the per-event constant are explicit. Multiple touches of one term can
be charged separately. Discovering affected rows, generating rebuilt
coefficients, obtaining valid auxiliary intervals, checking provenance,
and acquiring useful records are not made free by this theorem; the
arithmetic contract starts with its supplied valid model and events.
If such work is needed in an implementation, add its actual cost.

The revised initialization and storage bounds correctly include the model,
S_lambda multiplier incidences and reverse indexes, Kd residual caches,
and separately W(m+d) witness data. Witness initialization includes
`W*(nnz(A)+m+d)`. Equation (13) safely bounds changed/added row and bound
evaluation; overlap with input reading only overcounts work. A dense
multiplier-array implementation that appends one zero to every dual on a
row addition would cost K; S1 instead permits implicit sparse zeros. The
frozen checker uses the dense approach and therefore demonstrates cache
correctness, not an implementation attaining the theorem's full cost bound.

The r1 multiplier-storage, witness-initialization, model-reading,
old-interval and membership-handle objections are resolved. The endpoint
count now includes `1+d_max` and cutoff incidence. Its graph premise must
retain bounded represented multiplicity: a simple graph degree alone
cannot count arbitrarily many separate lifts of one pair. Bounds on each
dual's support also do not imply bounded reverse occupancy kappa.
Neither T nor Q is uniformly sublinear in K; outputs of all K records
already cost K. An aggregate envelope needs the additional stated tree
updates and queries. Witness work can dominate even a sparse dual update.

For bit costs, expand a current cached scalar into current rational model
entries, multipliers, coordinates and bounds. Each summand uses a constant
number of factors, so it has O(B) bits up to a constant; summing N terms
by a product denominator gives O(NB+log N) bits. Reduced representation
cannot be larger. Current s, q, support terms, D and slacks therefore have
polynomial bit lengths in current input size. Normalize intermediate
rationals; their arithmetic is not unit cost. Endpoint generation can
increase B over a history, and any rebuild costs extra. This lemma proves
no bit-time advantage over an LP algorithm.

**V1 and all examples.** On each closed residual-sign cell, the chosen
endpoint is exactly the maximizer of q_i*x_i. Residuals are affine in
(l,u), row RHSs are quadratic, and fixed-witness row tests and q_i*v_i
have degree at most two. Rational data and rational epsilon give rational
coefficients. Feasibility of p gives nonemptiness and the lower support
bound; B0 gives the upper bound. Conversely a feasible p with this pair's
gap at most epsilon belongs to a residual-sign cell satisfying (14).
Zero signs allow either endpoint, and identically zero entries need no
split. This proves the exact pair-region characterization, the 2^s
description bound, and the finite union over same-direction pairs.

At epsilon=0 the pair is optimal, including at degenerate or singleton
boxes. There is no basis inverse or strict-complementarity premise.
Membership after S1 updates needs no cell enumeration, but finding a good
pair or verifying a whole parameter domain is additional work. Curved or
nonconvex regions and empty interiors are allowed. Vertex-only testing
fails because t*(1-t) is zero at both vertices of [0,1] and positive
inside. New rows with zero multipliers preserve D but add witness tests;
higher-degree parameter dependence loses the quadratic guarantee. No
future-coverage or propagated-error theorem follows from current membership.

Every numerical example and negative claim was checked:

- Existing square anchor: `5/4-(1/4)*(3/4)^2=71/64`, also
  `41/64+(3/8)*(5/4)`. This is already in paper-adaptive-obbt.
- Cancellation family: initially the half-weight LL/UU rows plus w-y<=0
  sum to x<=2 and (2,0,0) attains it. At [t,2-t]^2 each coordinate has
  P=N=t/2. Total product gain is t^2; cancellation is 2t-2t^2; D is
  `2-2t+t^2`, for 0<=t<=1 including both endpoints. At t=1/2 the two
  gains are 1/4 and 1/2. The exact graph point (1,1/2,1/2) satisfies
  all four McCormick rows and w<=y, proving nonemptiness. It need not
  attain D=5/4. Cancellation is first order as t tends to zero.
- New (16): with p=(1,1), all square rows hold for 1<=u<=2;
  the witness cutoff is exactly U>=1. q_x=1-u/2, q_w=0, so
  `D=u-u^2/4+U/4`. Its gaps at (5/4,1) and (5/4,21/20) are 7/64
  and 39/320, respectively, with 39/320<1/8. At base u0=2 the
  two 1/4 multipliers are stationary for every base cutoff; optimality
  there is unnecessary. Taking U0=5/4 makes both changes inward.
  For U<1 this witness fails, irrespective of other possible pairs.
- N1: the changed leaf block is delta*I_m, with nonzero determinant
  delta^m. If desired it can be completed to an invertible basis matrix
  by original-coordinate bound rows: the product rows pivot on distinct
  lifted variables. A one-parameter update therefore need not have
  bounded rank even in that basis setting.
- N2 arbitrary replacement: q changes from zero to one while lambda*b
  stays one, so D changes from one to two on the unchanged box [0,1].
  Equal feasible sets do not imply fixed-certificate monotonicity.
- Primal retention: (5/4,1) satisfies the old box, lower tangent w>=0,
  upper-endpoint tangent, secant w<=2x, and cutoff w<=1. The new
  tangent's left side is 17/8 and RHS is 25/16, a violation of 9/16.
  Its original x remains in the new box.
- Added row: x<=0 eliminates witness x=1 and changes support one to
  zero; its zero dual weight preserves the old bound one. An old
  zero-gap claim cannot survive without witness revalidation. Matching
  row names or numbers cannot transfer descendant-local validity to siblings.
- Residual-oracle claim: every x in the original box admits the
  simultaneous exact product lift, including shared factors and squares.
  The McCormick-only projection is the full box, hence original-only
  residual support equals H_B. Coupling rows or auxiliary residuals can
  change that calculation and require separately counted work.
- Dense-incidence boundary: a common changed row can have K nonzero
  multipliers, and a common bound coordinate can have K nonzero residuals.
  Thus (12) itself permits order-K updates. The graph-density results
  do not remove this: stars have bounded degeneracy/density but unbounded
  maximum degree. Smaller widths, no LP calls and stronger certificates
  do not establish a search-time improvement.

**Separate local antecedent and novelty comparison.** These comparisons
were made from repository sources, not from the response's assurances.

- `paper-adaptive-obbt/sections/constraints.tex`, especially
  `prop:corrected-dual-con`, the square example and reuse iteration at
  lines 452–518, already supplies B0 and repeated use after coefficient
  rebuilds. M1/M1a evaluate that same bound, without improving its value.
  The fixed-matrix dual envelopes, cutoff multipliers, exact basis regions,
  primal–dual brackets and rebuilt-basis certificates at lines 99–255,
  303–398 and 523–590 are also antecedents. V1 avoids inverses by fixing
  a pair; it does not establish a maximal region or coverage.
- `paper-adaptive-obbt/appendices/numerical-validation.tex`,
  `prop:dual-residual`, identifies the formula with the ordinary dual
  function after eliminating box multipliers. It already allows
  nonstationary approximate proposals with sign-safe validation. M1a's
  additional part is the exact gain decomposition, not permission to use
  approximate multipliers. `appendices/parametric-proofs.tex` treats
  region coverage as a separate obligation.
- Primary local text
  `literature/papers/neumaier2004-safe-bounds-in-linear-and/fulltext.md`,
  section 3, supplies rigorous residual-based objective bounds from
  approximate multipliers and valid variable bounds, while distinguishing
  feasible-point validation. Some displayed formulas are absent in the
  extracted Markdown; the complete algebraic comparison here also uses
  the explicit proposition and proof in the local adaptive-OBBT appendix.
- Primary local texts
  `literature/papers/gleixner2013-learning-and-propagating-lagrangian-variable/fulltext.md`,
  section 2, and
  `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
  sections 2.1–2.3, already develop LVB learning, bound/cutoff propagation,
  and dependency-based scheduling. Their extracted equations also have
  gaps, but their proofs and propagation descriptions directly establish
  these antecedents. Event-driven certificate reuse is not new in itself.
  S1 specifically accounts for changing row coefficients, residual-index
  changes and primal-slack maintenance using ordinary sparse algebra.
- `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, C1–C3
  and section 9, already gives reuse, basis/witness contracts and local
  scope. `theory/remaining-benefit.md`, R2–R5, separates current screening,
  rebuilt protected boxes, cutoff reuse and future residual bounds. Its
  rebuilt-square witness counterexample is an immediate antecedent of
  the primal-retention boundary here.
- `research-20261003-adaptive-obbt/theory/effort-allocation.md`, actual-run
  costs, and `CLOSEOUT.md`, remaining questions, explicitly leave cheap
  native certificates with a measured net saving unresolved. This package
  does not settle that question. No benchmark or integration was required
  for this review; none is inferred from the arithmetic fixtures.
- `research-20260922/iterated-obbt/theory.md`, section 1 and Lemma 1,
  addresses monotonicity of the rebuilt true map, not a selected dual
  certificate. Section 4b and `proofs-12-11.md`, A.4/B.3, retain composite
  clipping and local-asymptotic qualifications. They do not justify
  extending these matched original-factor identities to arbitrary
  composite rebuilds. The September `literature.md`, section 1.3,
  already credits LVB propagation as an approximation of iterated OBBT.
- `directions/facet-migration/main.md`, sections 2–4, is the immediate
  shared M2 antecedent described above. Its relevant slack identities
  and theorem were checked directly, rather than accepted from its status.
- `paper-adaptive-obbt/evidence/literature-audit.md` records the safe-bound,
  LVB and parametric-LP contribution boundaries and source-access limits.
  Its Borrelli entry is secondary comparison evidence here; I do not claim
  to have freshly reviewed an unavailable primary parametric-LP paper.
- `research-20261009-broad/literature-dual-bound-survey.md`, section 3,
  records earlier LVB cost evidence. The quantified near-forest family in
  `research-20261022-structural-oracles/theory/residual.md` already uses
  a structural oracle plus residual correction. The two cited
  `results/mccormick-*` density notes concern vertical McCormick/hull gap,
  a different quantity from directional certificate gap or event work.

The narrow candidate addition remains M1/M1a's explicit decomposition and
the carefully stated S1/V1 interfaces. These are structural consequences
and specializations of classical safe residual bounds and sparse
incremental algebra. No local comparison establishes publication priority.
In particular, no supported model family here simultaneously guarantees
useful small-gap regions, cheap native record acquisition, small reverse
incidences and affordable witness maintenance. The original practical
objection therefore remains open even after accepting the mathematics.

**Targeted commands actually run and results.** Source inspection used
`rg`, `cat`, `sed` and `nl` on the named local files. An initial root
`rg --files` listing was overly broad and its output truncated; subsequent
reads were restricted to this topic and its named antecedents. No new
round-2 review was read. Verification was limited to these commands:

- `python3 -B -` with an inline standard-library `json`/`hashlib`/`pathlib`
  manifest check: all four hashes matched and the directory contained
  exactly those four payloads plus the manifest.
- `python3 -B research-20261026-bound-tightening/reviews/inputs/amortized-dual-r2/check_transport.py`:
  exit 0. Reproduced all recorded outputs: 4,000 M1/M2 checks; 300 bank
  updates and 3,239 incidence visits; residual/row/primal boundaries;
  worked examples and ranks 1–12; 117 region cases; 200 nonstationary
  cases with auxiliary residuals. I also inspected the entire checker.
  Its deletion fixture uses zero-row tombstones rather than physical
  removal, and its visit count is not a runtime benchmark.
- `python3 -B research-20261026-bound-tightening/checks/amortized-dual-a-r2/review_checks.py`:
  final exit 0. This independent standard-library checker imports no
  producer code. With seed 260262 it passed 1,800 multiedge M1/M1a
  identities, strict-gain tests and M2 steps, including shared factors,
  a square, duplicate lifts, signed/degenerate boxes, auxiliary residuals,
  auxiliary box RHSs and both signed objectives. All 1,800 generated
  instances had strict total gain; the zero-gain boundary is covered by
  the algebraic proof above, not claimed as a random-fixture outcome.
  It also passed 240 S1 events with 40 row additions and 27 physical
  deletions: cached residuals, support values, indexes, witness slacks and
  negative counts agreed with full recomputation. There were 1,119 T+Q
  visits and 1,020 support refreshes, exactly matching their incidence
  counts. Finally it passed 210 V1 sign-cell cases against direct
  membership and exact two-variable LP vertex enumeration: 55 accepted
  brackets, including 12 zero-residual ties and eight singleton boxes.

The independent script was run once before adding S1 fixtures and once
afterward; the latter is the final coverage reported above. Finite checks
supplement the proof audit and do not prove the general statements. These
are local targeted results, not project-wide or CI results.
A final `python3 -B -` inline audit again matched all four frozen hashes
and confirmed that this report contains every requested result identifier
and the remaining scope/contribution objections; exit status 0.

Disposition: retain the mathematical results with their stated premises,
apply the two precise prose corrections, and preserve the unresolved
practical and publication-value objection. Promotion under the research
rules still requires the other independent round-2 review and reconciliation
of both reviews; this report does not assert that step has happened.
