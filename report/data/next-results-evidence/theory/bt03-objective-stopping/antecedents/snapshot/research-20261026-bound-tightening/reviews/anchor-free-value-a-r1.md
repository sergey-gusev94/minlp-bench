# Independent review A: anchor-free value certificate, round 1

Verdict: **PASS for Theorems AF1 and AF2 under the stated objective-only,
direct-product model.** I found no blocking mathematical defect. The construction
does supply the feasible witness required by inexact-precision P1 without a
strict anchor. The boundary fixture needs its zero-width box assumption made
explicit; sparse costs remain conditional on valid records at the same input
point. These are minor clarification issues, not counterexamples to AF1 or AF2.
Practical savings and publication novelty remain unestablished.

I reviewed only the frozen `reviews/inputs/anchor-free-value-r1/main.md` and
`check_exact.py` as the proposed result. Line references below refer to that
frozen `main.md`, unless a different file is named. I read the root and research
`AGENTS.md` files, used repository-local sources only, spawned no children, and
did not read the paired review. I changed no producer file. Scratch checks are
in `checks/anchor-free-value-a-r1/check_review.py`.

**Snapshot integrity.** Both manifest entries match their SHA-256 hashes:

- `main.md`: `9013b65224e43db627264a759ccd83d12719a157da6669ba7c37aff95b1e7e16`.
- `check_exact.py`: `3e7a763c9fa71cde2db5e4c0f1f5d719970aba23487c943ca4445b234ca3a9f1`.

**Result-by-result coverage and independent derivation.**

1. **Model, compactness, and lifted nesting, lines 48–71: PASS; no defect.**
   Each auxiliary is bounded above and below by affine functions over a finite
   box. Thus the closed relaxation is compact. At a fixed input, write the two
   lower bounds as the graph product minus
   `(x_j-l_j)(x_k-l_k)` and `(u_j-x_j)(u_k-x_k)`, and the two upper bounds as the
   graph product plus `(u_j-x_j)(x_k-l_k)` and
   `(x_j-l_j)(u_k-x_k)`. All distances are nonnegative. Moving either endpoint
   inward decreases the corresponding distance products, so each fiber shrinks.
   This proves literal lifted nesting, including repeated indices and fixed
   square nonnegativity. Fixed affine rows in the original inputs preserve it.
   This argument does not cover additional product restrictions merely because
   they are valid for the original graph.

2. **Signed support brackets and adding the downstream point, equations
   (AF2)–(AF4), lines 73–106: PASS; no defect.** For signed box coordinates,
   `B(p)=product_i[-p_i,p_(n+i)]`; increasing `p` enlarges the box. Each frozen
   feasible point satisfies `s_d^T x<=h_d<=b_d`, so its input lies in `B(b)`.
   This statement concerns the box and does not assert feasibility after a
   rebuild. Separately, lifted nesting puts the supplied downstream point in
   `R0`, since `B(b)` is contained in `B0` and the cutoff is unchanged. Therefore
   `a=max(a0,s^T xbar)<=h<=b`. The inequalities `a_i>=-xbar_i` and
   `a_(n+i)>=xbar_i` give `-a_i<=xbar_i<=a_(n+i)`, proving nonemptiness even
   when `B(a0)` was empty. The inward movement is exactly
   `eta_i=(b_i-a_i)+(b_(n+i)-a_(n+i))`, with the paired signed indices understood.
   No common witness attaining all the initial support estimates is assumed.
   The warning against installing `B(a)` as a search domain is essential.

3. **Fiber witness, equation (AF5), and its fixed-input optimality,
   lines 110–123 and 148–151: PASS; no defect.** The graph value belongs to
   every fiber containing `xbar`; hence every such fiber is nonempty. At fixed
   `xbar`, the feasible auxiliary set is a Cartesian product of these intervals
   before the single objective cutoff is imposed. Choosing its lower endpoint
   for a positive coefficient and its upper endpoint for a negative coefficient
   therefore minimizes the affine objective at that input. Zero coefficients
   can use any fiber value. Arbitrary coupling among the original inputs causes
   no difficulty because those inputs are unchanged. Shared inputs do not
   couple independent auxiliary choices. Combining repeated monomials before
   fixing the relaxation is a substantive modeling premise.

4. **Theorem AF1, equation (AF6), lines 125–146: PASS; no defect.** The repaired
   point preserves every original-input affine row and satisfies every rebuilt
   product row on `B(a)`. If its objective `V` passes the cutoff, it is a witness
   for all three nested cutoff relaxations. For the uncut objective minima used
   in (AF6), nesting and this same witness give the stronger explicit chain
   `L<=v_b<=v_h<=V`, hence
   `0<=v_h-v_b<=v_h-L<=V-L`. This also proves the statement about reporting an
   inexact lower certificate `L`: its downstream certification gap is charged,
   rather than hidden by comparing only the two exact minima. Nonemptiness and
   attainment follow from the witness and compactness. No constraint
   qualification, inverse estimate, active basis, or original feasible
   incumbent is used in this proof. The supplied point and lower certificate
   must concern the specified relaxation and pass validation.

5. **Perturbation lemma (AF7), lines 155–175: PASS; no defect.** Independently,
   for the lower plane `l_j*x_k+l_k*x_j-l_j*l_k`, endpoint derivatives are
   `x_k-l_k` and `x_j-l_j`, each between zero and its partner's old width.
   For the upper-endpoint lower plane the derivatives are `x_k-u_k` and
   `x_j-u_j`, between minus the partner width and zero. The cross upper planes
   have the corresponding signs that decrease them under inward movement.
   Along the straight endpoint path, `xbar` stays in the box, so these bounds
   apply throughout. Integrating bounds each plane's improvement by at most
   `w_k*eta_j+w_j*eta_k`. Maximum lower planes and minimum upper planes preserve
   this bound: their changes lie between the smallest and largest paired-plane
   changes. For a square, both formal factor occurrences move together, so the
   chain rule adds both contributions and gives the claimed safe
   `2*w_i*eta_i`. This constant is not claimed sharp. Replacing a lower endpoint
   by its maximum with zero is nonexpansive and preserves monotonicity.
   Zero widths require no limiting argument or division.

6. **Theorem AF2, equation (AF8), and signed weights, lines 177–204:
   PASS; no defect.** Let `F_B` denote the independently minimized outer-fiber
   objective at `xbar`. Since the native lift need not minimize those fibers,
   only `F_B<=v(zbar)` is available; the proof uses the correct direction.
   Nesting gives `0<=V-F_B`, and (AF7) bounds this difference by the sum of
   absolute coefficient times the appropriate endpoint changes. Counting
   occurrences yields the stated `beta`, including twice the square
   contribution. Thus `V-L<=delta+sum beta_i*eta_i`. In particular the result
   does not assume the native lift is optimal, and it does not assume
   `V>=v(zbar)`. The two sufficient stopping inequalities correctly charge
   `delta` and separately ensure cutoff feasibility. Direct evaluation of `V`
   can be much stronger than this allowance.

7. **Fixed initial weights and precision-allocation interface, lines 206–212:
   CONDITIONAL PASS; no theorem defect.** Width monotonicity gives
   `beta0>=beta`. These are valid nonnegative coefficients for the paired
   directional gaps. They supply the loss side of a precision budget at a
   validated certificate stage. They do not supply P3's refinement engine,
   per-block work costs, a useful bound on the current `delta`, or guaranteed
   cutoff success. A new native point changes the witness and requires current
   validation. The text already reserves the missing work contract; keep that
   reservation in any contribution summary.

8. **Exact coupled example and (AF9), lines 216–245: PASS; no defect.** On
   `[0,1]^2` with `x+y=1`, the upper fiber is `min(x,1-x)`. The cutoff forces
   `x,y>=1/4`; taking `w=1/4` realizes the full interval of supports. For a
   symmetric box `[1/2-r,1/2+r]^2`, its upper fiber along the equality is
   `1/4+r^2-2*r*abs(x-1/2)`. Its maximum occurs at the midpoint. Substituting
   `r=3/10,1/5,1/4` gives `17/50,29/100,5/16`. Consequently the claimed
   `V-L=1/20` and `v_h-v_b=11/400` are exact. The two old pool witnesses have
   graph product `21/100` but feasible frozen lift `1/4`; original feasibility
   is unnecessary. Their coordinate hull is the declared inner box, and adding
   the midpoint leaves it unchanged. The exact graph repair gives ceiling
   `9/100`. Each beta equals `3/5` and each eta equals `1/5`, giving `6/25`.
   The example demonstrates a strict certificate improvement over graph repair
   and the coarse weights, not a runtime advantage.

9. **Boundary fixture, lines 247–252: CONDITIONAL PASS; low clarification.**
   With `B0={0} x [0,1]`, every product fiber is `{0}`, the feasible objective
   is zero, and `L=0` is an explicit exact lower certificate. Then `V=L=0`
   regardless of remaining y-direction uncertainty, and strict slack in all
   product inequalities is impossible. Merely retaining the affine equality
   `x=0` while leaving wider x bounds is insufficient for the asserted outer
   optimum. The exact fix and counterexample are recorded below.

10. **Full and sparse costs, lines 256–265: PASS for full construction;
    CONDITIONAL PASS for sparse updates; low clarification.** Taking the
    supplied point, support bounds, and lower certificate as validated inputs,
    the `2n` maxima, constant work per product, affine objective evaluation, and
    incidence-weight accumulation take `O(n+|E|)` rational operations. This
    does not charge an LP solve or validation as free. The sparse changed-fiber
    statement is valid when outer-fiber objective contributions at this same
    `xbar` are available and current; unchanged boxes then give unchanged
    fibers. It is not a claim of sublinear total construction from an arbitrary
    native lift or a different cached input. Exact rational products, maxima,
    and sums have polynomial bit complexity in their explicit encoded inputs;
    this does not bound the cost or size of generating those inputs over a
    sequence of solves. The text correctly excludes index construction,
    baseline maintenance, and changed-row validation from an unqualified
    incident-edge cost.

**Clarifications and exact fixes.**

- **A1 — Low, boundary fixture, lines 247–252.** State explicitly:
  “Take `B0={0} x [0,1]` and `L=0`; every diagnostic box is contained in `B0`.”
  If `x=0` means only an affine equality with `B0=[-1,1] x [0,1]`, minimizing
  `w` has outer lower bound `-1/2`, attained at `(x,y,w)=(0,1/2,-1/2)`.
  The native point `(0,1/2,0)` is feasible at cutoff zero and AF3 gives a
  repaired graph value zero, so `V=0` but `L=-1/2`. This does not refute AF1;
  it refutes reading the zero-loss fixture as independent of the supplied box.
  The weaker wording “a fixed input” should not substitute for the box premise.

- **A2 — Low, sparse cost, lines 258–260.** Add “at the same `xbar`, with the
  independently minimized outer-fiber baseline already available” to the
  retained-record premise. Otherwise even products whose boxes are unchanged
  need work when `xbar` changes, and an arbitrary `wbar` cannot be silently
  treated as their minimized baseline. The full `O(n+|E|)` claim needs no fix.

- **A3 — Low, checker coverage, `check_exact.py:74–75`.** The assertion
  `1/4 != 1/2` does not actually check the advertised failure of a fixed
  product-link row. Replace it with a feasible native instance and an explicit
  row failure after repair. For example, add the excluded row `w<=1/4` to
  `B0=[0,1]^2`, use objective `-w` and cutoff `-w<=-1/4`. Its frozen supports
  are `[1/4,1]^2`. The valid diagnostic bracket `[1/4,3/4]^2` contains the native
  point `(1/2,1/2,1/4)`, but independent upper-fiber repair gives `w'=5/16`,
  violating the fixed row. The review checker verifies this actual fiber and
  row violation. This is a limitation of a supporting check, not of the stated
  objective-only theorem.

**Attacked boundaries and scope.**

- Cutoff success is genuinely conditional, even for a cutoff from a feasible
  incumbent. In the coupled example take the valid outer box `[1/4,3/4]^2` and
  native point `(2/5,3/5,1/4)`. It passes cutoff `U=-1/4`. Valid primal inner
  information equal to this single point yields a singleton diagnostic box;
  its only lift is `6/25`, giving `V=-6/25>U`. Thus adding the native point does
  not make the cutoff automatic. The theorem correctly asks for its test.
- The coupled example also gives an actual failure of all-future reuse. The
  next exact round after `[1/4,3/4]^2` gives `[3/8,5/8]^2`; its objective
  minimum is `-17/64`, which is greater than the earlier ceiling `-29/100`.
  The earlier one-rebuild ceiling therefore cannot upper-bound all later
  rebuilt minima. Neither the old pool nor the diagnostic box is protected.
- Product-linked rows can fail as in A3, despite valid frozen supports, a
  feasible native point, and successful objective cutoff. Optional fixed square
  nonnegativity is safe because it is explicitly intersected into each fiber;
  arbitrary additional rows do not inherit that treatment.
- Separate copies of the same monomial can have different feasible lifts. At
  midpoint inputs on `[0,1]^2`, copies with coefficients `+1,-1` can use `0,1/2`
  and objective `-1/2`; combining the objective terms first gives zero.
  Merging copies later changes the relaxation. The explicit fixed-formulation
  warning is justified.
- New cuts, changed cutoffs, integrality rounding, auxiliary-factor DAGs, or
  sequentially rebuilt directions change the comparison problem unless
  separately validated. AF1 compares one exact frozen support round followed
  by one rebuild. It gives neither a policy for requesting OBBT nor a bound on
  branch-and-bound work. Failed or large certificates are inconclusive.

**Local antecedents and novelty assessment.**

I inspected the relevant sections of `audit/existing-results.md` and
`literature/local-source-map.md`, and compared the following local sources:

- `paper-adaptive-obbt/sections/certificates.tex`, especially
  `lem:reference-family`, `prop:current-round`, protected-box construction,
  and objective ceilings; `sections/constraints.tex`, signed endpoint map,
  `prop:bracket-con`, rebuilt rows, and feasible repair; and the downstream-gap
  discussion in `sections/local-rates.tex`.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1–R3 and its
  objective-ceiling setting, and `theory/constrained-obbt.md`, support brackets,
  rebuilt-row restrictions, and repair assumptions.
- `research-20260922/iterated-obbt/theory.md`, objective-only quadratic
  estimators and its explicit distinction from general lifted constraints.
  Its older rate claims are not premises of this review.
- Frozen `reviews/inputs/inexact-precision-r1/main.md`, P1/P2 and the P3
  refinement contract; frozen `reviews/inputs/objective-benefit-r2/main.md`,
  T1/T2/T5. I use their contents as comparison material, not their review status
  as a substitute for proof.
- Retained primary full texts in `literature/papers/`: Gleixner et al. 2017,
  §3.2 and its filtering discussion; Gleixner–Weltge 2013, §2/Lemma 1; and
  Adams–Gupte–Xu 2018, §1.1/Corollaries 1.2–1.3 and §2/Observations 2.1–2.2.
  Some displayed formulas are lost in the Markdown extraction. I did not infer
  a missing formula from its absence or rely on it to prove AF1/AF2.

Primal points bounding signed supports, putting current LP points in filtering
pools, lifted McCormick nesting, signed envelope optimization, and summing
coefficient-weighted errors are already available ingredients. The objective
sandwich is P1 specialized to an explicitly constructed witness. AF7 is an
elementary endpoint perturbation estimate, not a new general sensitivity theory.
The all-future objective-benefit construction uses exact graph repairs to
survive arbitrary future changes of selected coordinates; AF1 instead exploits
the known diagnostic box to retain nonexact lifts and a better one-round
ceiling. The strict improvement is demonstrated by the coupled example.

The defensible candidate contribution is this combination: include the current
downstream input in signed primal information, refiber that input over the
resulting diagnostic box, and obtain an anchor-free one-rebuild value certificate
with explicit endpoint weights on arbitrary affine input constraints. This is
a useful narrow constructive extension. The examined local sources do not
establish publication priority or rule out equivalent constructions elsewhere.
No benchmarks show that obtaining useful native points, validating them, or
maintaining the certificate costs less than the avoided support solves.

**Targeted verification actually run.**

Manifest verification used this repository-root command; both assertions passed:

```bash
python - <<'PY'
import hashlib,json,pathlib
p=pathlib.Path('research-20261026-bound-tightening/reviews/inputs/anchor-free-value-r1')
for name,want in json.loads((p/'manifest.json').read_text()).items():
 got=hashlib.sha256((p/name).read_bytes()).hexdigest()
 print(name, got, 'PASS' if got==want else 'FAIL')
 assert got==want
PY
```

```bash
python research-20261026-bound-tightening/reviews/inputs/anchor-free-value-r1/check_exact.py
python research-20261026-bound-tightening/checks/anchor-free-value-a-r1/check_review.py
```

The frozen producer checker passed its 2,880 fiber cases and 25,920 arbitrary-lift
objective comparisons, plus its example assertions. These counts reproduce the
parent's reported checks; they are not new proofs.

The independently written review checker uses distance-product fibers rather
than copying the producer's affine-plane implementation. It passes 11,520 fiber
cases and 103,680 signed arbitrary-lift comparisons, including squares, optional
clipping, negative intervals, and zero widths. A separate exact rational vertex
enumerator eliminates `x+y=1` and evaluates complete small LPs with bilinear and
square terms sharing an input. It passes 192 full certificate cases, including
nonoptimal native points and 96 initially empty inner boxes repaired by AF3.
All 192 generated cases pass their cutoff; a separately constructed instance
checks the genuine-incumbent cutoff failure explicitly. Other assertions check
the excluded fixed-product row, coupled exact values, later-round failure of
reuse, and the distinction between a fixed affine input and a zero-width box.
The final checker run passes every assertion. Earlier focused runs were expanded
to add nonempty inner boxes, separate fiber cases, and the boundary distinction.

The finite checks support arithmetic and boundary claims; they do not prove the
uniform statements, scalability, LP certificate validation, or runtime benefit.
The proofs above provide the mathematical review. No project-wide verification,
CI inspection, network access, download, or installation was performed. This is
one independent review; the required second review remains separate.
