**Independent mathematical review B, round 1: anchor-free value certificate**

Verdict: **PASS for the stated AF1 and AF2 theorems; conditional acceptance of the cost and practical claims. No blocking mathematical error found.** The construction supplies a useful, narrowly scoped witness producer for the concurrent inexact-precision P1 contract. It does not establish an all-future OBBT ceiling, solver speedup, or publication novelty. Three minor precision improvements and one optional strengthening are given below.

This is one independent review, not completion of the required two-agent review process. I did not read the paired review, use prior reviews of this snapshot, spawn children, contact external services, or change producer files. Reviewer counterexamples below are diagnostic objections to broader interpretations, not additions to the established-results ledger without the required further review.

**Inputs and integrity**

I read `/home/sgusev/repo/minlp-notes/AGENTS.md` and `research-20261026-bound-tightening/AGENTS.md`. The reviewed mathematical input is exclusively the frozen snapshot `reviews/inputs/anchor-free-value-r1/main.md` and its companion `check_exact.py`, identified by `manifest.json`. Both hashes match the manifest, initially and after the checks:

- `main.md`: `9013b65224e43db627264a759ccd83d12719a157da6669ba7c37aff95b1e7e16`.
- `check_exact.py`: `3e7a763c9fa71cde2db5e4c0f1f5d719970aba23487c943ca4445b234ca3a9f1`.

All snapshot line references below refer to that frozen `main.md`. Other local files were read only for antecedent and scope comparison. Concurrent direction notes were not treated as independently established results or as replacements for proving this snapshot's claims.

**Coverage and result-by-result assessment**

1. **Model assumptions, compactness, lifted nesting and graph feasibility, lines 48–71: PASS. Severity: none under the stated model.** Four ordinary McCormick rows bound each auxiliary on a finite original-variable box. Their intersection with the affine rows is a compact polytope, possibly empty. The exact graph lift exists at every affine-feasible input in the box. Optional square nonnegativity preserves this fact. Shared original inputs introduce no fixed-input dependence between the independent auxiliaries. For a repeated index, these are endpoint tangent/secant LP rows, not the exact convex square epigraph. Fixed rows linking products, arbitrary unary product restrictions, or a recursive auxiliary-factor representation would change the proof's premises. No fix required.

2. **Signed supports, retained outer box and adding the downstream point, equations (AF2)–(AF4), lines 73–106: PASS. Severity: none.** The lower-support signs and order are correct: `h_i=-min x_i`, `h_(n+i)=max x_i`, and `p<=r` implies `B(p) subset B(r)` when the boxes exist. Scalar valid lower support bounds need not describe a nonempty box. Adding the downstream point repairs that issue without assuming the old bounds came from a common pool. No fix required; do not weaken downstream feasibility to feasibility in some different formulation or cutoff.

3. **Fixed-input fiber minimization, equation (AF5), lines 110–122 and 148–151: PASS. Severity: none.** Every fiber contains the graph value, including at zero width. Minimizing the affine objective over the Cartesian product of these fibers picks the lower endpoint for a positive coefficient and the upper endpoint for a negative coefficient. This is optimal only with the input fixed. A zero coefficient can use the graph value, giving an explicit rational choice. No fix required.

4. **Theorem AF1, equation (AF6), lines 125–146: PASS. Severity: none.** The witness preserves every fixed input row, and independent fiber choices preserve every remaining uncut row. Nesting yields the claimed sandwich. The reported-floor loss `v_h-L`, as well as the strengthening loss `v_h-v_b`, is bounded by `V-L`; the finite checks use both. The stated cutoff test is sufficient. It is stronger than needed for the displayed uncut objective comparison; see observation B4. No correctness repair required.

5. **Supporting fiber perturbation lemma (AF7), lines 155–175: PASS. Severity: none.** I re-derived finite differences rather than relying on the producer's derivative argument. The bound holds on signed boxes and degenerate boxes, for both lower and upper fibers. Counting both square occurrences gives a valid, conservative `2*width_i*eta_i`. The optional fixed zero clipping cannot enlarge the lower-endpoint change. No missing sign or square factor was found. An explicit finite-difference proof would make this easier to audit but is not needed to repair the result.

6. **Theorem AF2 and sufficient stopping tests, equation (AF8), lines 177–204: PASS. Severity: none.** The supplied outer lift need not minimize its fiber. Its possible excess objective is covered by `delta`; it must not be silently replaced by zero for an arbitrary native point. Signed minimization and (AF7) give the coefficient-weighted bound. The two sufficient tests jointly imply the declared AF1 stopping conditions. Passing only the error test does not establish cutoff feasibility. No fix required.

7. **Fixed initial-box weights and relation to precision allocation, lines 206–212: PASS as a conditional implication. Severity: none under those conditions.** For every later contained box, nonnegative widths decrease, so `beta^0>=beta`. Revalidation of a current native point, valid support brackets and the fixed model/cutoff identity remain necessary. These coefficients alone give no geometric refinement or work contract for an LP engine and no guarantee that the cutoff test will pass. The snapshot acknowledges this. The concurrent P3 theorem and an implementation of its work assumptions are not approved by this review.

8. **Exact coupled example (AF9) and exact-graph comparison, lines 216–245: PASS. Severity: none.** All support endpoints, objective values, cutoff tests, weighted allowances and the strict improvement over graph replacement are correct. I verified the supports and downstream optima separately by exact vertex enumeration and by the formulas below. This is an example of an actual value certificate, not merely a width surrogate. No fix required.

9. **Boundary example without strict row interior, lines 247–252: PASS with explicit interpretation; minor clarification requested.** With `x` fixed by the degenerate bound `[0,0]`, every product fiber is `{0}`, and choosing the certified floor `L=0` gives `V=L=0`. A weaker supplied floor need not equal zero. Merely imposing the equality `x=0` while retaining arbitrary nondegenerate nominal bounds also need not force the LP lift to zero. State the bound and floor explicitly; see B2. This does not affect AF1 or AF2.

10. **Dense arithmetic construction and rational bit costs, lines 256–265: PASS conditionally on supplied validated data. Severity: low precision issue.** With `m` distinct monomials, updating the signed inner bounds takes `O(n)` operations; each direct fiber requires constant rational work; objective and weight accumulation take `O(n+m)`. Polynomial bit cost follows for the explicit rational certificate input, including supplied endpoints and points, rather than from the original model encoding alone. Native point production, lower/support certificate production and row validation are separately charged. See B1 and B3 for wording that prevents these qualifications from being lost.

11. **Sparse changed-fiber work, lines 258–262: CONDITIONAL PASS. Severity: low precision issue.** The dependency assertion is correct for comparison of outer and inner fibers at the same fixed input: a product whose incident endpoints agree has identical fibers in both boxes. Sparse evaluation of the exact AF5 value additionally needs valid cached outer fiber minima and objective sums. A new input point can invalidate those records even if no endpoints changed. The snapshot's phrase “valid retained records” can cover this, but should name the input dependence. No unconditional sublinear full-certificate cost is established. See B1.

12. **Failure boundaries and practical claims, lines 267–279 and throughout: PASS as limitations. Severity: none if retained.** The diagnostic box is not a valid search box; product links and extra rows need feasible repair; changing the cutoff, introducing cuts, rounding integers, and using later rounds need additional arguments. “No support solve is needed” is correct for the witness construction after its bracket and native-solve inputs have been supplied. It does not mean there was no cost to obtain those inputs, or that a fresh downstream solve is always less expensive than finishing OBBT. The examples do not imply faster search.

13. **Frozen checker: PASS as a finite checker, not proof. Severity: low if its printed coverage is read too broadly.** Its 2,880 fiber and 25,920 arbitrary-lift comparisons genuinely exercise nontrivial signed, square, clipped and degenerate cases. The coupled fiber values and selected support witnesses are checked. Its final `1/4 != 1/2` assertion alone is not a complete modeled counterexample to arbitrary product links; the structural proof and explicit linked-fiber construction below supply the reasoning. The checker does not independently optimize general affine-coupled rebuilt LPs. My additional checker addresses a bounded collection of that missing test type.

**Independent derivations and adversarial analysis**

For the supports, every point of `R0` satisfies `-x_i<=h_i<=b_i` and `x_i<=h_(n+i)<=b_(n+i)`. Thus its projection belongs to `B(b)`, and `B(b) subset B0`. A downstream point in `R_U(B(b))` belongs to `R0` by lifted nesting with the unchanged cutoff. Therefore its signed coordinates are valid lower support certificates. Taking their coordinatewise maximum with `a^0` preserves `a<=h`. Also

```text
a_i >= -xbar_i       => -a_i <= xbar_i,
a_(n+i) >= xbar_i    => xbar_i <= a_(n+i).
```

These two inequalities prove nonemptiness of `B(a)` even if `B(a^0)` was empty, and give `B(a) subset B(h) subset B(b)`. The added point is used only for the lower support information. Updating the outer box to the point's coordinates would reverse the logical use of a primal certificate.

At this input, write `g=xbar_j*xbar_k`, `r_i=xbar_i-ell_i`, and `t_i=u_i-xbar_i`. The uncut McCormick fiber is

```text
m_B = g-min(r_j*r_k,t_j*t_k),
M_B = g+min(t_j*r_k,r_j*t_k).
```

All distances are nonnegative and are no larger than the corresponding widths. For inward endpoint displacements `alpha_i=ell'_i-ell_i` and `gamma_i=u_i-u'_i`, the new distances are `r_i-alpha_i` and `t_i-gamma_i`, again nonnegative. The four plane improvements, before taking maxima/minima, are

```text
lower from ell,ell: r_j*alpha_k+r_k*alpha_j-alpha_j*alpha_k,
lower from u,u:     t_j*gamma_k+t_k*gamma_j-gamma_j*gamma_k,
upper from u,ell:   t_j*alpha_k+r_k*gamma_j-gamma_j*alpha_k,
upper from ell,u:   r_j*gamma_k+t_k*alpha_j-alpha_j*gamma_k.
```

Each is nonnegative because it is the difference between an old product of nonnegative distances and the corresponding smaller new product. Each is at most `width_k*eta_j+width_j*eta_k`, since `eta_i=alpha_i+gamma_i`. Differences of maxima or minima of paired values are bounded by the largest individual difference, proving (AF7). This argument also works with `j=k`: the repeated occurrences contribute separately. Applying `max(0,.)` to both lower endpoints is monotone and 1-Lipschitz. No inverse width, differentiable active envelope, strictly positive width, or Slater condition enters this proof.

For AF1, choosing the signed minimizing endpoints gives a feasible point of `R(B(a))`. All input constraints remain exact because `xbar` is unchanged. Nesting puts the same complete lift in `R(B(h))` and `R(B(b))`. Compactness and feasibility therefore give

```text
L <= v_b <= v_h <= V,
v_h-v_b <= v_h-L <= V-L.
```

If `V<=U`, it also supplies the declared cutoff-feasible witness. This is a lower-bound-loss certificate relative to completing the supports on the frozen `R0` and rebuilding once. It is not a statement about completing a sequence of rebuilt directional solves, an exact global MINLP optimum, or an all-future stopping rule.

For AF2, let `t_B` be the minimum lifted objective at this fixed input in the outer fibers, including its unchanged affine objective. Then `t_B<=v(zbar)`. For a positive coefficient the change in the fiber minimum is `q_e*(m_A-m_B)`; for a negative coefficient it is `|q_e|*(M_B-M_A)`. Their sum is nonnegative and at most `sum beta_i*eta_i`. Hence

```text
V <= t_B+sum beta_i*eta_i <= v(zbar)+sum beta_i*eta_i,
V-L <= delta+sum beta_i*eta_i.
```

The crucial fixed-input product independence is sufficient even when the affine input constraints are arbitrarily degenerate or globally couple all the original coordinates. Affine coupling can make obtaining a native point expensive, but causes no additional repair work once a validated point has been supplied.

For the exact coupled example, parametrize a symmetric box by `[a,1-a]^2`, put `r=1/2-a`, and eliminate `y=1-x`. The smaller upper plane is exactly

```text
M(x,1-x)=1/4+r^2-2*r*|x-1/2|.
```

Its maximum at `x=1/2` is feasible: both lower planes there equal `a*(1-a)<=1/4`, while the cutoff needs `w>=1/4`. On the original unit box, `w<=min(x,1-x)` and `w>=1/4` give precisely the support interval `[1/4,3/4]`; `w=1/4` is feasible throughout it. Substitution gives

```text
B(b): a=1/5,  r=3/10, max w=17/50, v_b=-17/50;
B(h): a=1/4,  r=1/4,  max w=5/16,  v_h=-5/16;
B(a): a=3/10, r=1/5,  max w=29/100, V=-29/100.
```

Thus `V-L=1/20`, `v_h-v_b=11/400`, graph repair gives the larger allowance `9/100`, and `sum beta_i*eta_i=6/25`. The two old pool points really attain the diagnostic endpoints, and the native midpoint does not enlarge their box. The example checks both signs of signed endpoints even though the original coordinate values are nonnegative.

The following attacks confirm material boundaries rather than refute the stated theorems:

- **Cutoff preservation is not automatic, even with a feasible original cutoff.** Minimize the square lift `w` on `x in [-1,1]` with optional `w>=0` and cutoff `U=0`. The frozen supports are `[-1/2,1/2]`. Take the valid loose outer box `[-1,1]`, native point `(xbar,wbar)=(1/4,0)`, and `L=0`. A sufficiently weak valid initial `a^0` makes the updated diagnostic box `{1/4}`. Its graph fiber has `V=1/16>U`. All the native and support assumptions hold; only the additional cutoff test fails. The original point `x=0` remains feasible. This is correctly inconclusive for the stated cutoff-based test, not a reason to invoke a strict anchor or claim original infeasibility.
- **Independent repair does not preserve fixed product links.** On unit input bounds, consider distinct monomials `w1=x*y` and `w2=x^2`, add `w1=w2`, and use coefficients `+1,-1`. The graph points at `(x,y)=(1/4,1/4)` and `(3/4,3/4)`, as well as the native graph point `(1/2,1/2)`, satisfy the link. Their diagnostic box is `[1/4,3/4]^2`. At the native input both fibers are `[3/16,5/16]`, so independent signed minimization chooses `w1=3/16` and `w2=5/16`, violating the link. These are distinct monomials; combining repeated terms does not repair this failure. For a separate unary-row example with only `w1=x*y`, impose `w1>=1/4`, minimize `w1`, and take old feasible points `(1/4,1/4,1/4)` and `(3/4,3/4,9/16)` and native point `(1/2,1/2,1/4)` on the unit box, with cutoff `U=1`. They produce the same diagnostic box, whose independent choice `w1=3/16` violates that row. Both extensions are explicitly excluded by the snapshot.
- **Combining duplicate monomials must precede the frozen relaxation.** At `x=y=1/2` on unit bounds, separate product copies have fiber `[0,1/2]`. Opposite coefficients can achieve `w1-w2=-1/2`. Combining them into a zero coefficient changes that relaxed objective to zero. It is valid to start with combined monomials, but not to merge these copies after computing supports and reuse the old information as if the relaxation were identical.
- **One witness does not certify a protected box.** In the coupled example, the exact round after `[1/4,3/4]^2` gives `[3/8,5/8]^2`: the displayed upper-fiber formula and cutoff imply `|x-1/2|<=1/8`. Rebuilding there gives value `-17/64`, which is strictly greater than `V=-29/100`. This explicitly invalidates reuse of this `V` as an all-future upper ceiling on relaxed lower bounds. The snapshot's one-round limitation is essential.
- **Supplied certificates must concern these LPs.** A lower bound on the original quadratic minimum alone need not be below the outer LP minimum. Similarly, primal feasibility within numerical tolerances is not an exact support certificate. The snapshot requires the stronger correct certificates. Passing finite arithmetic checks does not discharge their validation in a solver.

**Specific observations and exact fixes**

**B1 — sparse cache identity; low severity, clarification.** At lines 258–260, insert: “These sparse updates compare fibers at the same `xbar` and use cached outer fiber minima and objective sums valid for that point, coefficients, row identity and endpoint data. A changed `xbar` requires refreshing every dependent record or charging its recomputation.” This makes the retained-record condition operational. If no such records exist, retain the full `O(n+m)` cost. Merely retaining the arbitrary native `wbar` is insufficient to recover the exact AF5 sum on all untouched products without evaluating their fiber minima.

**B2 — boundary fixture and chosen floor; low severity, clarification.** Replace “fix `x=0`” by “give `x` the degenerate bound `[0,0]`,” and replace “the repaired point has `V=L=0`” by “the repaired point has `V=0`, and the evident valid floor `L=0` makes the certificate exact.” With only an affine equality `x=0` and nondegenerate nominal bounds crossing zero, the outer relaxation's bilinear fiber need not be `{0}`, so `L=0` need not be a valid outer floor. For example, nominal bounds `x in [-1,1]`, `y in [0,1]` allow `(x,y,w)=(0,1/2,-1/2)`. Adding the native point still forces the diagnostic `x` interval to `{0}` and yields `V=0`; the ambiguity concerns the claimed exact outer floor. This is a fixture specification issue, not a defect in the theorems.

**B3 — input size for costs; low severity, clarification.** Introduce `m` as the number of distinct monomials, since `q_e` already denotes coefficients, and write `O(n+m)`. At lines 263–265, specify “polynomial in the combined encoding of the model and all supplied rational certificate data, including `a^0,b,zbar,L,U`.” Arbitrarily precise supplied points or endpoints cannot have an exact construction cost bounded by the original model bit length alone. Also explicitly include lower-certificate validation among the separately charged costs. The current conditional construction is sound with these meanings.

**B4 — cutoff-free version of the displayed sandwich; optional strengthening, no severity.** The values in (AF6) are defined over `R`, not `R_U`. Therefore the proof of `L<=v_b<=v_h<=V` and the consequent objective-loss bounds does not use `V<=U` at all. State the sandwich unconditionally under the existing input assumptions, and then say that `V<=U` additionally certifies membership in `R_U(B(a))`. If the intended stopping contract deliberately requires a cutoff-feasible diagnostic witness, retain its test while explaining that it is sufficient and conservative for this uncut objective comparison. This does not justify claims about all future cutoff-feasible OBBT rounds. Replacing “all-future objective floor” at line 240 by “all-future ceiling on the relaxed objective bound” would also make the direction of the witness inequality clearer.

No other exact fix is required for the reviewed AF1/AF2 statements. None of these comments authorizes broadening their model scope without a fresh proof and the required independent review.

**Practical and novelty assessment against local sources**

I read the relevant portions of `audit/existing-results.md` and `literature/local-source-map.md`, and checked their closest comparisons directly in the retained local sources. External links embedded in those files were not followed.

- `paper-adaptive-obbt/sections/certificates.tex`, `lem:reference-family`, `prop:current-round`, `thm:protected`, `cor:objective-ceiling`, and `sec:cert-cost`: direct McCormick nesting, frozen primal filtering, finite rebuilt witnesses, objective ceilings, and construction-versus-verification costs already exist. The present proof uses these elementary structural facts. It is not a new general persistence or protection theorem; its diagnostic box need not have any protected face witnesses.
- `paper-adaptive-obbt/sections/constraints.tex`, `prop:bracket-con` and `sec:repair-con`/`thm:repair-con`: primal support brackets and repair-based arguments are antecedents. The strict-anchor-free construction here is narrower and easier to certify than a uniform nonlinear repair constant because only objective lifts change and the original input remains feasible. It does not supply those constants for product-linked constraints or replace the existing repair-based width theory.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1–R3/R3a, and `theory/constrained-obbt.md`, C1–C5: the signed support semantics, frozen versus rebuilt distinction, and finite feasible-witness objective ceilings are already present. AF1's order sandwich is an application of this framework. Its extra content is obtaining a useful one-round witness without solving the diagnostic LP or finding a protected box, by filling independent product fibers at a current native input.
- `research-20261026-bound-tightening/directions/inexact-precision/main.md`, P1 and P2: AF1 instantiates P1's witness premise for an automatically repairable objective-only class. It avoids the strict-slack requirement of that note's segment repair. It is not a new proof of P1 or a general replacement for P2. I read these antecedents for comparison, but re-derived AF1 and AF2 without assuming their review status.
- `research-20261026-bound-tightening/directions/objective-benefit/main.md`, T1–T5: fixing touched products to graph values already produces a fixed-input witness with a stronger temporal scope when its premises hold. This snapshot retains more relaxed lift freedom on a diagnostic box known to lie inside the exact next box. Its exact example demonstrates a smaller one-round allowance, at the cost of giving up persistence. This is a useful distinction, not a dominance result over the all-future construction.
- `paper-adaptive-obbt/sections/local-rates.tex`, the product formulas in `appendices/local-proofs.tex`, and `research-20260922/iterated-obbt/theory.md`, §§1–2: pointwise McCormick distance products, coefficient-weighted errors and conditional rate arguments already exist. AF7's endpoint Lipschitz bound is elementary envelope algebra. The new use is a computable precision weight for this fixed-input one-round value certificate, without growth or contraction hypotheses.
- Retained primary text `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`, §3.2 and Remarks 4–5: current relaxation optima, directional primal points and aggregate filtering points were already used for frozen screening. Remark 5 explains why skipping a direction can lose useful dual information. Thus adding a native feasible point to support information is an established ingredient, and a small AF1 objective allowance does not settle the direction's total future value.
- Retained primary text `literature/papers/adams2018-error-bounds-for-monomial-convexification/fulltext.md`, §1.1/Corollaries 1.2–1.3 and §2/Observations 2.1–2.2, checked against retained PDF page 5: signed envelope minimization and coefficient-weighted polynomial objective gaps are established. Their objective-to-graph error comparison differs from this nested-box fixed-input difference, but excludes novelty claims for weighting envelope errors itself. No inference about translating arbitrary monomials or exact-hull envelopes is needed here.
- `research-20261003-adaptive-obbt/CLOSEOUT.md`, “What the experiment establishes” and “Remaining research questions”: fewer auxiliary LPs did not establish total speedup; callback and screening costs mattered. This snapshot has no empirical evidence that obtaining/validating its native point and certificates costs less than the omitted solves, nor that a one-round lower-bound allowance predicts pruning or total solve time.

The defensible contribution description is: **an explicit fixed-input, diagnostic-box witness producer for one frozen-round downstream value, on a quadratic-objective/direct-McCormick model with arbitrary affine input constraints, together with automatic conservative endpoint weights and a rational construction cost conditional on validated inputs.** That is a modest constructive extension to the current candidate P1 framework. Theorems based on weak duality, nesting and envelope errors should remain credited as antecedents. Local absence of an identical construction does not establish publication priority, particularly given the retained-source access gaps recorded in the source map and manuscript literature audit. No broader publication clearance or solver relevance claim is supported by this review.

**Targeted command and verification record**

All commands ran from `/home/sgusev/repo/minlp-notes`. No network, download, installation, solver integration, project-wide verification or CI inspection was performed.

1. `pwd`; `cat AGENTS.md`; `cat research-20261026-bound-tightening/AGENTS.md` — confirmed workspace and read applicable rules. Initial `rg --files -g 'AGENTS.md' -g '*manifest*' ...` located the snapshot; later searches were restricted to named source files. No review output from the paired agent was opened.
2. `cat research-20261026-bound-tightening/reviews/inputs/anchor-free-value-r1/manifest.json`; `sha256sum research-20261026-bound-tightening/reviews/inputs/anchor-free-value-r1/main.md research-20261026-bound-tightening/reviews/inputs/anchor-free-value-r1/check_exact.py` — both manifest entries matched. The SHA command was repeated after checking, with identical results.
3. `cat`/`nl -ba` on the two frozen input files; bounded `sed -n` and `rg -n` on the specific local audit, source map, manuscript, October/September theory, concurrent antecedent and primary-text files named above — read and compared the relevant statements. Some initially batched source output was truncated; the primary filtering and monomial-error passages were subsequently reread in bounded ranges.
4. `pdftotext -layout -f 5 -l 5 literature/papers/adams2018-error-bounds-for-monomial-convexification/original.pdf -` — confirmed the signed coefficient decomposition and objective-error statements obscured by missing displayed formulas in extracted Markdown. This only read a retained local PDF.
5. `python research-20261026-bound-tightening/reviews/inputs/anchor-free-value-r1/check_exact.py` — exit 0: **2,880 fiber bounds and 25,920 arbitrary-lift objective comparisons passed**, along with its selected example and boundary assertions. This independently reran the supplied check; it was not counted as independent proof.
6. `python research-20261026-bound-tightening/checks/anchor-free-value-b-r1/independent_check.py` — exit 0, run again after adding exact enumeration of the coupled example's next round. Final result: **32 exact affine-coupled LP fixtures, 192 repaired witnesses, 136 cutoff successes, 56 cutoff failures correctly kept conditional, and 64 initially empty signed inner boxes made nonempty.** All support orders, repaired row feasibility, `L<=v_b<=v_h<=V`, reported-floor loss and AF2 inequalities passed. Extra exact assertions cover cutoff failure with an original feasible cutoff, a distinct-product link and unary-row failure, changed duplicate-lift semantics, and loss of the example's ceiling in the next exact round.

The additional checker is confined to the permitted output-specific scratch directory. It imports only Python's standard library and does not import producer code. It eliminates the affine equality `x+y=1`, enumerates vertices of bounded rational three-variable lifted polytopes using exact Cramer's rule, obtains frozen supports and rebuilt minima from those vertices, and evaluates fibers through distance-product formulas rather than the producer's plane evaluator. It uses signed original bounds, mixed coefficient signs, a shared square, square clipping, nonoptimal supplied points and deliberately inexact lower floors. These checks provide independent regression evidence for the integration of the claims, not a universal proof or numerical performance study. The general arguments are the derivations above.

Review complete for this frozen snapshot. AF1/AF2 may proceed to comparison with the other independent review; the cost qualifications, minor wording fixes and scope boundaries should be preserved in any resulting research claim.
