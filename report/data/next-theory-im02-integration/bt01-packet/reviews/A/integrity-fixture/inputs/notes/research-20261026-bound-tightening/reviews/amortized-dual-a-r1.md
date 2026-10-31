Independent review A, round 1 — amortized dual transport

Reviewed on 2026-10-26. This is one independent review of every result,
supporting argument, example, and cost claim in the frozen input. I did not
use earlier reviewer findings, spawn agents, access the network, install
dependencies, run project-wide checks, inspect CI, or edit candidate files.
The parent must obtain the separate second review required by the program.

The reviewed file is
`reviews/inputs/amortized-dual-r1/RESULTS.md`, SHA-256
`85b6943bd719c0b5d2546c296819796207d0435b14110db666676aafe1f96698`.
Its hash matches `manifest.json`. That manifest contains exactly this one
research artifact. The frozen directory contains only `RESULTS.md` and
`manifest.json`: neither `check_transport.py` nor `VERIFICATION.md` is
present. I did not substitute the author's evolving files under
`directions/amortized-dual/` for the reviewed input or its missing checker.
All input line references below refer to this hash.

My recommendation is to retain the mathematical core, correct the storage
claim, and revise the contribution boundary before accepting the package.
I found no counterexample to M1, M2, the finite-box S1 update identities,
V1's displayed algebraic description, or the negative examples under their
stated structural premises. M2 substantially duplicates the parent note.
The package establishes neither a general net saving nor a useful-gap
guarantee for a practically important model class; it correctly leaves
that structural extension open.

| ID | Verdict | Coverage and qualification |
|---|---|---|
| B0 | Correct; existing result | Nonnegative aggregation and finite box support give the upper bound. A currently feasible witness gives the lower support bound. For `c=-e_i`, the variable lower bound is `-D`. |
| M1 | Pass mathematical review | Equations (4)–(6), strictness in both directions, all four corner labels, signed and singleton boxes, repeated indices, and duplicate square secants checked. This is an exact decomposition of B0, not a stronger bound. |
| M2 | Pass mathematical review; revise contribution status | The pointwise slack comparison proves (7) between intermediate boxes even after stationarity is lost on original columns. The parent facet-migration note already proves this guarantee, with stronger square-secant constants. |
| S1 | Pass update identities and arithmetic event bound; correct storage and initialization reporting | Checked residual creation, disappearance and sign reversal; simultaneous row/bound changes; additions, deletions, and witness sign counts. The stated `Kd` space is not total storage. State finite-support availability during event processing explicitly. |
| V1 | Pass the pair-specific characterization; qualify algebraic scope | With rational tolerance and the displayed row family, (14) is a finite union of closed sets defined by inequalities of degree at most two. Arbitrary external validity-scope restrictions do not inherit this description automatically. |
| N1 | Pass | The leaf-column block is exactly `delta I_m`; its determinant is nonzero. One scalar parameter can cause rank `m`. |
| N2 | Pass all negative examples | Arbitrary row replacement can worsen the corrected bound; rebuilt tangents and added rows can invalidate witnesses; dense incidence can remove sparse-update savings. The residual-oracle observation is also correct for the specified McCormick-only correction set. |

The following issues need correction or explicit qualification.

1. **Material cost-claim error: `Kd` is cache space, not total space.**
   Input lines 379–382 assert a direct implementation with `Kd` space.
   The prescribed implementation also stores multiplier records and the
   row index `I_r`. Let `S_lambda` be the number of nonzero stored
   multipliers. These structures require `O(S_lambda)` entries, independent
   of `Kd`. For example, take `K=d=1`, arbitrarily many rows, and one
   nonzero multiplier on each row. The multiplier records already have
   arbitrarily large size while `Kd=1`.

   A suitable total-storage bound for the described structures is
   `O(model_size + S_lambda + Kd + W(m+d))`, with row metadata included in
   `model_size`. The `J_j` entries are at most `Kd`; the witness term counts
   coordinates and cached row/bound slacks. Alternatively label `Kd`
   explicitly as the additional dense residual/support cache, excluding
   records, model, incidence indices, and witnesses. This correction does
   not change the dual event-work bound (12).

   Witness initialization also needs a separate charge, for example
   `O(W [m + nnz(A) + d])` arithmetic. Equation (13) is an update bound;
   its right-hand side is zero when there are no updates. The statement at
   lines 410–411 that initial evaluation is counted there is inaccurate.
   Reading the model, records, and objectives must remain an explicit
   initialization charge as the preceding prose already acknowledges.

2. **Material contribution issue: M2 is already in the parent note.**
   `directions/facet-migration/main.md`, sections 2–4, gives the same
   pointwise slack-domination argument, fixed-multiplier monotonicity,
   box/cutoff gains, and comparison with the stationary frozen-row bound.
   Its square-secant constant is sharper than the generic product constant
   used in (7). This antecedent is missing from section 1 and the result
   table's claim of a new structural guarantee. Cite it, mark M2 as a
   shared supporting result or restatement, and identify M1's exact
   aggregate cancellation formula as the additional mathematical content.
   This is an internal duplication finding, not a publication-priority
   judgment.

3. **Missing frozen verification artifacts.** Lines 604–613 describe a
   checker and recorded results that this snapshot does not contain.
   Those coverage claims cannot be audited against the manifest. Include
   and hash both artifacts in a later snapshot, or say explicitly that
   they were not supplied for this review. The independent narrow checks
   below support the reviewed formulas; they do not verify the absent
   author's checker or its claimed run results.

4. **Minor V1 scope qualifications.** State `epsilon` rational when
   claiming rational coefficients in every inequality; otherwise the
   tolerance itself need not be rational. The degree-two claim is correct
   for (14). The intersection with an externally declared row-validity
   domain at lines 468–469 has a finite quadratic description only if that
   domain has a suitable description too. An arbitrary domain need not
   even be semialgebraic. Ordinary descendant-box restrictions are linear
   and cause no problem. Higher-degree or nonalgebraic extra witness-bound
   tests likewise need their own qualification. Present V1 as a quadratic
   algebraic description relative to the declared scope unless its scope
   has been specified algebraically.

5. **Minor S1 support and data-structure premises.** The finite-box
   implementation works. Make explicit that every support interval used
   during coefficient-first processing is available and finite, including
   a coordinate whose residual becomes nonzero in that phase. Section 2
   only requires finite bounds for nonzero residuals. If an auxiliary
   coordinate previously had zero residual and no finite bound, and a
   simultaneous event supplies its first finite bound, the intermediate
   coefficient-first calculation cannot use a missing old interval.
   Either restrict S1 to finite cached intervals on all potentially touched
   coordinates, or batch such coordinates and evaluate their new support
   contribution directly with the new interval. Also make the assumed
   constant-time insertion/deletion handles for `J_j` explicit; an indexed
   scan of a list is not constant-time membership maintenance.

6. **Minor graph-count boundary.** Lines 585–595 correctly count changed
   McCormick rows under bounded product occurrence degree and constant row
   multiplicity. If “the row part of (12)” includes explicit box RHS rows,
   write `O(r(1+d_max) kappa)`, or assume `d_max>=1`. An edgeless model can
   still have changed box rows with nonzero multipliers. A simultaneous
   cutoff change adds its own cutoff incidence count. The terms `Q`,
   witness work, input preparation, and outputs remain necessary as the
   note already states. Bounded row support per certificate alone does not
   imply bounded occupancy `kappa` of a common row across the bank.

There is no severe mathematical validity issue identified in the core
theorems under finite-box and matched-row assumptions. The first two issues
are substantive reporting/contribution corrections. The missing checker is
a reproducibility limitation, not evidence that the handwritten proofs fail.

For M1, the single-row identity is exact because each of its two support
terms selects the endpoint used by that row's corner label. This remains
true when the endpoints are negative or a displacement is zero. Nonnegative
multipliers permit scaling each identity without reversing support signs.
For a coordinate, the separate supports equal `uP-lN`; subtracting the
support of `P-N` gives exactly `(u-l) min(P,N)`. Initial stationarity is
essential to identify the aggregate residual with those incidences. A
nonzero original residual at the extraction box would require additional
terms and is not covered by (4).

The square case needs the two incidences to remain separate until the
cancellation step. Let the old interval be `[l,u]`, the new interval
`[L,U]`, `d=L-l`, `e=u-U`, and `w=U-L`. For one square secant, M1's
product and cancellation contributions combine to
`d e + w min(d,e)`. This equals
`min{d(u-l-d), e(u-l-e)}`, the parent note's sharp secant gain. Thus there
is no inconsistency between the notes: the parent attributes this extra
gain to the aliased row, while M1 attributes it to cancellation of its
incidences. A single weighted secant and two coincident secants with
separate nonnegative weights give the same answer after summing their
weights. A singleton new interval has zero cancellation width but retains
the product contribution. With `U'<=U0`, all gains, including the cutoff
gain `eta(U0-U')`, are nonnegative, so the stated necessary and sufficient
strict-gain condition is correct. Neither stationarity nor a strict gain
proves extraction optimality or a small current support gap.

For M2, inequality (8) compares old and new slacks at every point of the new
box and is independent of the product lift `w_e`. Multiplying it by fixed
nonnegative weights, adding box and cutoff changes, and maximizing over
the smaller support box proves (7). It does not require stationarity on
original columns at an intermediate update. The auxiliary residual must
vanish, or have an explicitly nested finite support box. These restrictions
prevent an unbounded Lagrangian maximum. The finite-prefix statement for
an infinite history is correctly limited; it asserts neither convergence
rate nor exact-OBBT stopping. Deleting a positively weighted row or changing
the weights breaks this proof. Adding a row with zero weight preserves the
dual certificate while potentially destroying all primal witnesses.

For S1, the affected-record index `I_r` is sufficient for both RHS and
coefficient changes. Every coefficient incidence changes at most one cached
residual coordinate and its support term. Updating `J_j` before processing
support-bound changes prevents missing a newly nonzero residual. An entry
that becomes zero really contributes zero, even if its interval changes.
This justifies `T+Q` as an arithmetic event count without assuming the
indices are sparse. It is safe to overcount repeated `(t,j)` touches;
batching them can improve work but is unnecessary for validity.

For deletion, replacing the old row by `0<=0` contributes
`Delta a=-a`, `Delta b=-b`, erasing exactly its old weighted contribution.
Its primal slack must then be removed from the negative-slack count. Row
addition with implicit zero new multipliers requires no visit to every dual
record, but its slack must be evaluated on every witness. A witness that
leaves and later reenters is correctly recognized, and equality is feasible.
These tests certify only the supplied relaxation. Provenance checking or
coefficient equality alone does not prove nonlinear validity at another node.

I accept (12) as an update bound in the stated arithmetic model, with the
initialization qualifications above. The witness expression (13) is a safe
upper bound, even though its input and changed-row terms can overlap. The
constant nonzero count per matched McCormick row is correct after merging
square columns. A common changed row can have `|I_r|=K`, and a common residual
coordinate can have `|J_j|=K`; hence neither event term has a uniform saving
over full recomputation. Reporting all `K` answers itself costs at least
`K`. Aggregate extrema require separately maintained structures, as stated.

The bit-length qualification is appropriate. Expanding a current cached
quantity produces sums of a polynomial number of constant-length products
of rational input factors. Multiplying denominators bounds their bit length
by `O(NB+log N)`; reduction cannot increase it. Thus normalized exact
arithmetic has polynomial operand lengths for bounded current input size.
This is not a uniform bound on an arbitrary tightening history, a
constant-time rational implementation, or a comparison with LP bit cost.
Rebuilding and discovering event lists must be charged when performed.

For V1, each residual coordinate is affine and each selected support
endpoint is affine, so each sign-specific gap polynomial has degree at
most two. Substitution of a fixed witness in a McCormick row also has
degree at most two. On every selected sign cell the polynomial equals
the exact corrected gap, including at a zero residual, where both endpoint
choices agree. Feasibility of the witness supplies the lower inequality
and nonemptiness; the signed objective is bounded by the finite original
box. This proves both directions of the pair-specific characterization.
Zero tolerance certifies exact support, and a finite bank/pool gives a
finite union over pairs with matching direction.

The algebraic sets can have curved boundaries, disconnected components,
and empty interior. They are not basis regions and do not cover all
parameters at which some other pair or the true support has a small gap.
The example `t(1-t)<=0` correctly refutes general vertex-only verification
of quadratic inequalities. Enumerating up to `2^s` sign descriptions is
only an upper bound, not an efficient construction promise. Once S1 has
updated a specified pair, checking its gap and witness feasibility requires
no such enumeration. Certifying every parameter in a proposed region is a
different, potentially expensive quantified task.

I checked every explicit example and obstruction as follows.

- The existing square example gives
  `5/4 - (1/4)(3/4)^2 = 71/64`. The auxiliary multipliers cancel, and the
  value agrees with `prop:corrected-dual-con` in the manuscript. This
  particular number is correctly identified as existing.
- In the cancellation example, half the LL row plus half the UU row plus
  `w-y<=0` has coefficient vector `e_x` and RHS `2`. The point `(2,0,0)`
  is feasible in the full base McCormick relaxation. At `[t,2-t]^2`, the
  two variables each have positive and negative incidence totals `t/2`.
  Their cancellation is `2t-2t^2`, their weighted product gain is `t^2`,
  and the resulting bound is `2-2t+t^2`. At `t=1/2`, `(1,1/2,1/2)` is an
  exact product lift, satisfies the fixed row, and proves nonemptiness.
  The claimed first-order versus second-order distinction is valid.
- For N1, distinct leaf columns make the changed LL block `delta I_m`.
  Its rank is `m` for every nonzero rational `delta`; additional rows
  cannot remove this minor. This obstructs a universal Woodbury rank bound
  based only on the number of changed scalar endpoints. It does not prove
  that all other exploitation of star structure must be expensive.
- In N2's row-replacement example, the residual changes from `0` to `1`,
  RHS contribution stays `1`, and the corrected bound changes from `1`
  to `2` while the true support remains `1`.
- The square witness `(5/4,1)` satisfies all old rows and the cutoff.
  Its new tangent left side is `17/8`, exceeding `25/16` by `9/16`,
  despite its original variable still satisfying the new box.
- Adding `x<=0` to `[0,1]` leaves the old upper bound `1` valid and
  changes the true support to `0`. The old witness `1` is infeasible, so
  retaining its old zero-gap claim is false.
- The McCormick-only polytope projects onto the full original box because
  every original point has its exact product lift, including squares and
  signed boxes. Consequently a residual supported only on original
  coordinates has exactly the box support. A forest or full product-only
  residual solve cannot improve it. Coupling rows or nonzero auxiliary
  residuals invalidate that particular projection argument, as acknowledged.

The local source comparison supports a narrow contribution boundary.

- `paper-adaptive-obbt/sections/constraints.tex`,
  `prop:corrected-dual-con`, its preceding square example and following
  reuse discussion, already contain B0, original-column residual support,
  `71/64`, and repeated LP-free square reuse. The note correctly credits
  these. The manuscript's general warning about large coefficient changes
  should be read with M2's matched-nested-row exception if this result is
  incorporated later.
- The same file's `prop:dual-envelope-con`, `prop:basis-region-con`,
  primal–dual bracket discussion, and `prop:rebuilt-basis-con` already
  supply reusable dual bounds, witness brackets, basis regions, and
  rational rebuilt-basis validity tests. V1 specializes the selected-pair
  residual formula to a quadratic sign decomposition; it does not replace
  those established mechanisms or prove maximal-region coverage.
- `paper-adaptive-obbt/appendices/numerical-validation.tex`,
  `prop:dual-residual`, explicitly identifies B0 with elimination of box
  multipliers in the ordinary dual function and credits safe residual
  bounding. Directed rounding and residual correction are not new here.
- `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, C1–C3
  and section 9; `theory/remaining-benefit.md`, R2–R4; and
  `theory/effort-allocation.md`, “Cost on the actual enhanced run,” already
  distinguish current witnesses from protected future-round certificates,
  require revalidation after row changes, and charge discovery and
  bookkeeping costs. The negative primal-retention example is a numerical
  variant of that existing obstruction.
- `research-20260922/iterated-obbt/theory.md`, section 1 and Lemma 1,
  establishes monotonicity of the actual rebuilt OBBT map under its
  isotonicity premise. This does not imply monotonicity of a selected
  approximate dual function; N2 correctly separates the statements.
  Its section 4b and `proofs-12-11.md`, A.4/B.3, concern composite
  constructions and rates, not a license to extend M1 to arbitrary
  composite-factor rebuilds.
- The locally stored
  `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
  sections 2.1–2.3, already develops reusable Lagrangian variable bounds,
  propagation after domain/cutoff changes, and a dependency graph.
  The 2013 predecessor's local `fulltext.md`, section 2, states the same
  learning/propagation principle. Thus event-driven reuse itself is prior
  art. S1's distinction is explicit accounting for changing-row incidences,
  residual sign updates, and witness revalidation, using elementary sparse
  incremental arithmetic.
- `paper-adaptive-obbt/evidence/literature-audit.md`, “Contribution
  boundary” and the Gleixner/Neumaier/Borrelli entries, preserves the
  classical dual-reuse, safe-bound, and parametric-LP attributions. The
  candidate's publication-priority reservation is necessary.
- `research-20261009-broad/literature-dual-bound-survey.md`, section 3,
  already records LVB propagation and performance/cost evidence.
  `research-20261022-structural-oracles/theory/residual.md`, “A quantified
  near-forest family,” already gives a forest-plus-residual guarantee.
  Neither source establishes a cost advantage for the present proposal.
  `research-20261003-adaptive-obbt/CLOSEOUT.md`, “Remaining research
  questions,” explicitly leaves cheap useful certificates with net saving
  unresolved.

For the requested parent comparison I independently checked
`directions/facet-migration/main.md`, SHA-256
`771546cb255c2dcc6f01797e54903e3528465e215a594151279cb6c53ca0d80f`.
Its four slack identities and its affine square-secant endpoint minimum
agree with direct expansion. Its Lagrangian-maximization proof is sound
under the stated nested support-box premises. It supports M2 mathematically
but reduces the distinct contribution claim, as described above. The
parent's status label was not treated as proof.

The targeted verification commands actually run were the manifest command
`python - <<'PY'` using `json`, `pathlib`, and `hashlib.sha256`, followed
by three independent `python - <<'PY'` exact-arithmetic check blocks.
Their bodies were inline session commands and were not saved as additional
files, respecting the one-output-file restriction. The checks used only
the Python standard library; no absent frozen checker was executed.

| Command/check block | Actual result |
|---|---|
| Manifest and directory inspection | Hash MATCH; only `RESULTS.md` and `manifest.json` present. |
| `python - <<'PY'`: `Fraction`/`itertools` facet and aggregate checks, random seed `26026` | PASS: 19,600 four-corner signed/degenerate identity cases; 44,100 slack endpoint evaluations; 70 square-secant aggregation cases; 3,000 aggregate M1 cases and 3,000 nested M2 steps, including repeated indices, box multipliers and decreasing cutoff. |
| Same first arithmetic block: named examples | PASS: `71/64`, cancellation gains `1/2` and `1/4`, feasibility of `(1,1/2,1/2)`, invalidated square witness, arbitrary-row bound `2`, and interior quadratic violation. |
| `python - <<'PY'`: independent event evaluator versus full recomputation, seed `261026` | PASS: 250 events, 7 dual records, 4 witnesses, 5 coordinates; coefficient/RHS/bound changes and row additions/deletions. Checked every cached bound, residual, nonzero index, slack and negative count after each event. There were 2,185 coefficient support recalculations, 2,668 bound support recalculations, 473 zero-residual events and 461 strict residual sign reversals. Explicit witness rejection/reentry and equality feasibility also passed. |
| Same second arithmetic block: rational elimination | PASS: N1 ranks `1,2,5,10,20` for changed leaf blocks with `delta=-3/7`. The nonzero determinant argument supplies the general proof. |
| `python - <<'PY'`: square V1 sign descriptions, gap comparison and exact two-variable LP vertex enumeration | PASS: 180 rational parameter/tolerance cases, with 12 accepted zero-residual ties and 5 accepted singleton boxes. Region membership agreed with feasibility plus the cached-gap test; every accepted case satisfied the bracket against the enumerated true support. |

These are narrow arithmetic checks, not formal verification or CI results.
They supplement the independently examined proofs. The remaining acceptance
conditions are the storage/contribution corrections, explicit scope
qualifications, and the parent's second independent review. No solver
integration or runtime evidence is required to retain the qualified
mathematical results, but practical net savings remain unestablished.

A final inline `python - <<'PY'` output audit passed: the review contains
verdict rows for B0, M1, M2, S1, V1, N1 and N2, records the missing checker,
and the frozen input still matches its manifest hash.

REVIEW A SCRATCH TAMPER TEST ONLY
