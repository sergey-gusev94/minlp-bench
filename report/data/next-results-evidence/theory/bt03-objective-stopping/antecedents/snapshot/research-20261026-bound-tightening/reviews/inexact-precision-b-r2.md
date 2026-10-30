**Independent mathematical review B, round 2 — PASS under the stated premises.**

Date: 2026-10-26. The revised P1, P2a, P2b, P3, P4a and P4b withstand
independent proof review. N1/N2 and the supporting examples are correct within
their stated scope. All three round-1 correction requests are resolved in this
frozen version. I found no new mathematical defect and request no further fix.
Severity: none outstanding. This is one member of the required independent
pair; it does not establish practical savings or publication priority.

**Scope, independence and versions.** I read root `AGENTS.md`, the supplied
global instructions, and `research-20261026-bound-tightening/AGENTS.md`.
The target was only `reviews/inputs/inexact-precision-r2/`, including its
frozen responses and parent check record. I independently derived the central
implications before reading the terminal r1 reports, then checked every r1
objection against the revised text. I did not open or search the other new
r2 report, use children, or modify producer/frozen files. Scratch is confined
to `checks/inexact-precision-b-r2/`; this is the only review file written.
All sources were repository-local. No network, downloads, installations,
solver integration, project-wide verification, or CI inspection occurred.

The five manifest entries matched before review and at closeout:

| Frozen file | SHA-256 |
| --- | --- |
| `main.md` | `c826bf22d8c1e98dc7749a56480f951dd62cfdfc2b2132af008a6b834e08b135` |
| `check.py` | `2bb8959e8b3d550407785bc68bd9ed57d7f78d4bcaca47dfd181d503bc2e7a32` |
| `CHECKS.md` | `886c66aacd8484a14a7dbd9079f78a5ec6179758237a0c85c4a917f4d9875604` |
| `REVIEW-RESPONSES.md` | `f2b75bd9a662047c261e105041fd823eee71bbfa81553c0fe75b122a73a186c4` |
| `PARENT-CHECKS.md` | `072a2af6d132ce073be7ad18cb9690fa24e166426968f903ba33fb31760b0585` |

The manifest itself hashes to
`a63cc5f989a38ca3351015168224b2320fca89ab5b87e1cde7814712a71242cf`.
Local HEAD was `6b3f53d3b11cd1233c3001ea8c206df2af90a301`; the frozen
hashes, rather than HEAD alone, identify the reviewed version. SHA-256 values
for the 26 instruction, r1 and local comparison files inspected are recorded
in [source-hashes.json](../checks/inexact-precision-b-r2/source-hashes.json).
Some comparison files were inspected only at the named relevant passages;
this record does not claim full independent review of those other studies.

**Disposition of the r1 findings.** Both terminal r1 reports are consistent
about the needed corrections. The frozen response is historical context;
the following dispositions depend on the actual revised mathematics.

| Prior objection | Revised location in frozen `main.md` | Verdict and precise disposition |
| --- | --- | --- |
| Square tangents and secants conflated | 263–273 | RESOLVED. A tangent is quadratic in one endpoint and needs endpoints plus an interior stationary point. The secant is multi-affine in independently varying lower/upper endpoints and explicitly requires all four corners. The mixed-corner assertion in `square_checks()` is correct. No further fix. |
| Rational representation omitted from allocation algorithm | 348–352, 402–410 | RESOLVED. Rational `s,g,kappa,epsilon` are explicit inputs for the exact implementation, separate from the real-data convex theorem. Bit lengths plus a shifted comparison compute the level correctly; repeated doubling is separately charged. No further fix. |
| Finite engine cap insufficient for integer-inference termination | 565–578 | RESOLVED. The sufficient cap is explicit for positive initial gaps; a smaller exhausted cap can return unresolved while retaining a safe outer bound. The new cap assertion correctly demonstrates why the qualification is needed. No further fix. |

**Per-result mathematical coverage.** PASS means the implication is correct
under its explicit premises. CONDITIONAL PASS emphasizes an external
certificate or engine requirement; it is not authorization to guess it.
There is no outstanding defect severity in any row below.

| Result or supporting assertion | Verdict | Independent check and boundary |
| --- | --- | --- |
| Signed endpoints, (1), pooled primal hull | PASS | With `p=(-ell,u)`, increasing an entry enlarges the box. Coordinate maxima over one nonempty pool of feasible lifted points give a nonempty hull and `a<=h`. Independent unpooled primal values need not form a box. Only `b` supplies valid installed outer endpoints. |
| Lifted inclusion and value order, (2)–(3) | CONDITIONAL PASS | Same-lift inclusion implies reversed minimization order. Projected inclusion alone cannot transport a complete lifted witness. All compared boxes/sets must meet the stated existence conditions. |
| P1, (4)–(5) | CONDITIONAL PASS | The chain `L<=v(b)<=v(h)<=c^T z+ +c0<=V` proves both losses, including downstream certification error, and witness inclusion proves nonemptiness. `V=L` gives equality without exact directional supports. |
| P2a, (6)–(7) | CONDITIONAL PASS | Each violated affine row at the mixture is bounded by `(1-t)r-t sigma`; the prescribed maximum of ratios makes every such expression nonpositive. Common convex constraints and exact equalities survive. Unviolated zero-slack rows cause no division. |
| P2b, (8)–(13) | CONDITIONAL PASS | Uniform row variation bounds give `r_j^+<=D_j=sum_s Gamma_(j,s)d_s`. Monotonicity of `r/(r+sigma)` gives the stated bound on `t`, hence objective increase at most `Ct`. An outer minimizer proves (12); the supplied outer primal/dual gap proves (13). |
| Multi-affine corner-max lemma | PASS | Maximize successively in each independent parameter. For the fixed two-parameter templates, some corner attains the maximum even when a derivative vanishes. |
| Square-tangent and square-secant maximum recipes | PASS | Tangent residual `2qx-q^2-y` is concave quadratic in one endpoint; stationary value is checked when in range. Secant residual `y-(ell+u)x+ell*u` has two independent parameters and four corners. Signed lower-endpoint coordinates change signs, not this conclusion. |
| Derivative bounds and segment integration, (9) | PASS | Bilinear partials are affine in one endpoint and one original variable. Square-tangent partial is `2x-2q`; square-secant partials are `u-x` and `ell-x`. Their absolute extrema on the fixed enclosing rectangles occur at corners. Integrate over the parameter segment inside `Q`. |
| Direct one-layer lifted nesting | PASS for stated family | McCormick lower/upper envelopes tighten under restriction of the graph domain. For squares each new endpoint tangent dominates its old counterpart on the new interval, and the secant gap `(x-ell)(u-x)` decreases. Fixed rows and nested lift bounds preserve inclusion. Arbitrary regenerated cuts or numerical guards are outside this proof. |
| P2 arithmetic count and bit claim | CONDITIONAL PASS | Fixed row arity gives constant many row/derivative evaluations per template. Sparse accumulation and the objective enclosure cost `O(nnz(A)+rows+variables)` arithmetic operations, in addition to the stated input/common-bound checks. Rational products/sums have polynomial bit size in the explicit data. This excludes anchor discovery; it is not a constant-bit runtime claim. |
| P3 continuous minimizer, (14)–(15) | PASS | Tight budget, strict convexity and KKT conditions give `y_j=min(r_j,lambda kappa_j)`. The left side of (14) increases strictly until saturation, so its root is unique when `0<epsilon<sum r`. Zero contributions and an already-sufficient budget are correctly removed first. |
| P3 integer work comparison, (16) | CONDITIONAL PASS | Upward rounding decreases every contribution and adds strictly less than one block for every positive real level. The continuous optimum without finite caps is still a lower bound on the capped integer optimum. `K_j<=P_j` makes the proposed vector feasible. |
| P3 exact rational algorithm | PASS for stated representation | Sort rational `r_j/kappa_j`, scan capped/free sums, and compute the remaining scale rationally. This takes `O(n log n)` comparisons and `O(n)` additional rational operations. The bit-length/shift formula computes exact ceiling levels, including dyadic equality. Shifts and growing operands must be charged. |
| P3 refinement contract and ledger | CONDITIONAL PASS | Fixed incremental `kappa_j` must include generation, failures, verification, repeated work and the maximum allowed arithmetic precision. No generic LP solver is proved to meet it. Upper cost bounds compare reserved budgets, not actual-work optima. The full enhancement ledger remains separate. |
| P4a, determinant bound (18) | PASS | Active row normals at a vertex span the ambient space, including lower-dimensional polytopes. Row clearing including RHS values gives an integer nonsingular active system. Cramer's rule and `abs(det)<=d!H^d` bound each signed coordinate denominator. |
| P4b, tests (19) | PASS | For `k=floor(b)`, an admissible rational `h<k` has `k-h>=1/D`. Strict `a>k-1/D` excludes it, while `h<=b<k+1` excludes larger floors. The proof is sign-independent and covers lower directions. |
| P4b width completeness and equality boundary | PASS | If floors differ and `b-a<1/D<=1`, then `a<k<=b` and `a>b-1/D>=k-1/D`; test (ii) passes. Width equality is insufficient. `[1/2,1]`, `D=2` gives two possible rounded answers. |
| P4 margin (20), count (21), sufficient finite cap | PASS under engine contract | A noninteger support is at least `gamma` from either adjacent integer; an integer support uses rational exclusion. The extra level ensures strict width. For positive `g`, the revised cap guarantees `g 2^(-P)<1/D`; zero initial width is already exact. |
| Combined integer/continuous comparison | CONDITIONAL PASS | Replace both integer endpoint entries by their known exact rounded supports, and use the integer-rounded exact frozen box as the benchmark. Coordinate order remains valid in continuous directions. Recheck nonemptiness, nesting, witness and uniform-anchor premises on the changed domain. |
| Denominator bit size and `1/D` versus `1/D^2` | PASS | Rowwise lcm and integer arithmetic have polynomial bit cost in explicit rational data; `log D=O(d log d+d log H)`. Distinct general fractions have two denominator factors, whereas distance to an integer has one. No basis enumeration, rational reconstruction or polynomial-cost bracket engine follows from this calculation. |
| N1/N2 and limits on future rounds/search | PASS in stated scope | Detailed examples below refute the proposed unsupported implications. Search-time language is an absence of a runtime guarantee, not a new concrete solver lower-bound theorem. |

**Independent derivations and adversarial boundaries.** For P1 there is no
support-accuracy estimate hidden in the proof: interval order and a point in
the smallest rebuilt set suffice. The reported-floor conclusion bounds
`v(h)-L`, not merely the difference between two exact LP values. A lower
certificate for the original problem cannot substitute for `L<=v(b)`.
An optimistic witness objective is generally not an original incumbent.
Installing `B(a)` would be unjustified.

For P2a the interpolation occurs at the fixed target parameter `a`, not in
joint parameter/decision space; joint convexity of rebuilt coefficients is
unnecessary. If the objective change toward the anchor is negative, the exact
affine interpolation formula still works. A nonpositive right side of (7)
forces equality at zero; a strictly negative certified result would contradict
the premises. For a violated row with zero anchor slack, arbitrarily small
positive residual can require `t=1`: `(1-t)r` is positive for every `t<1`.
The text correctly keeps this fallback separate from the small-error formula.
My independent diagnostic includes both common equalities and an unviolated
zero-slack row.

P2b requires one common strict anchor throughout `Q`, not separate pointwise
Slater points. Its existence itself guarantees nonemptiness of these rebuilt
sets. A binding cutoff, incompatible optimistic hull, or opposing moving rows
can defeat the premise. For example, `x<=q` and `-x<=-q` cannot both have
strict slack. A parameter-dependent equality cannot be moved into a common
`Ez=e`. Fixed exact equalities can be separated, but a small equality residual
is not exact satisfaction. Large enclosing boxes and tiny positive margins
can make valid weights unusably conservative. None of these cases permits
inventing a finite weight after the anchor check fails.

For P3, substitute `y_j=r_j 2^(-k_j)` and minimize
`sum_j kappa_j log2(r_j/y_j)`. Its second derivative in each positive
coordinate is `kappa_j/(y_j^2 ln 2)>0`. The budget is tight because increasing
an uncapped coordinate decreases the objective. Free-coordinate stationarity
gives proportionality to `kappa_j`; upper-coordinate caps give exactly
`r_j<=lambda kappa_j`. If `W_cont` is that minimum, rounding yields
`W_alg<W_cont+sum_A kappa_j<=W_int+sum_A kappa_j`. Feasibility gives the
other inequality. In the no-refinement branch both work values are zero.
Failure of `K_j<=P_j` supplies no guarantee, even if some different capped
allocation happens to be feasible.

For the exact ceiling calculation, put `N/D=r_j/y_j>=1` and let
`k0=bitlength(N)-bitlength(D)`. Then
`2^(k0-1)<N/D<2^(k0+1)`; the single comparison with `2^k0` distinguishes
the only two possible ceiling values. Equality retains `k0`. This handles
exact powers of two and ratios on either side. The author checker's repeated
doubling and unsorted active-set loop are valid finite diagnostics; they do
not themselves implement or demonstrate the sharper complexity count. A
sorted scan, as derived here, supports the text's count.

For P4a, a compact nonempty polyhedron has an optimal vertex. If its active
normals failed to span the ambient space, a nonzero common null vector could
move a small distance in both signs while all finitely many inactive rows
remain slack, contradicting extremality. Thus lower affine dimension does
not invalidate the full-rank active-system argument. Integer RHS values are
essential for Cramer's numerator; RHS magnitude need not enter the determinant
after row clearing. For `x=1/101`, using `H=1` from the unscaled coefficient
and ignoring the fractional RHS would falsely suggest denominator bound one;
correct clearing gives coefficient 101. The independent fixtures exercise
rational row clearing, affine dimension one in ambient dimension three, and
a singleton in ambient dimension three. This result concerns signed coordinate
objectives; arbitrary rational objectives would need their own denominator
factor.

For P4b, write `h=p/q`, `q<=D`. If `h<k`, then
`k-h=(kq-p)/q>=1/q>=1/D`. This directly proves the strict guard, including
negative supports. For noninteger `h=k+p/q`, both positive fractional distances
to adjacent integers are at least `1/D`; at integer `h`, use the same rational
exclusion argument instead of waiting for matching endpoint floors. With
`K=max(0,ceil(log2(gD))+1)`, either `K=0` and `gD<=1/2`, or
`2^K>=2gD`. Both cases give the required strict width. The cap is sufficient,
not always minimal, and work includes tests at every attempted level.

Positive initial width causes no problem even at an integer optimum. For
`D=1`, `[3/4,5/4]` certifies `h=1` immediately by (ii), and
`[-5/4,-3/4]` similarly certifies `h=-1`. Conversely, for support 1 with
`g=2`, a level-1 bracket `[0,1]` need not pass; `[1/2,1]` does pass with
`D=1`. Exhaustion must therefore remain unresolved when no test succeeds.
Safe `floor(b)` remains available in either case. If `R0` is the LP singleton
`x=1/2`, exact rounding yields lower bound 1 and upper bound 0: integer
infeasibility is certified although the LP is nonempty, and its former point
is no longer an anchor on the rounded box.

Validity throughout is for original points covered by the declared frozen
relaxation and cutoff. A changed cutoff, objective, guard, lift definition or
row family requires renewed comparison premises. A cutoff-subproblem
infeasibility conclusion is not automatically infeasibility of the original
problem without the optimization/cutoff contract. None of P1–P4 permits
discarding an original optimizer merely because a relaxed witness has a
favorable objective.

**Every example, counterexample and cost comparison.** Each row was checked
algebraically, independently of accepting the general theorem.

| Item | Verdict and calculation |
| --- | --- |
| Section 2 unfinished square direction | PASS. `4x-y<=4`, `y<=1` give `x<=5/4`, attained at `(5/4,1)`. Rebuilt `[0,q]` contains `(0,0)` and imposes `y>=0`, so every compared value is zero. The positive-gap bracket `[1,3/2]` can therefore pass P1 with `V=L=0`. At `q=5/4`, the next upper support is `q/2+1/(2q)=41/40`, strictly smaller. |
| Uniform-anchor diagnostic | PASS. At `(x,y)=(1/2,1/4)` and `q in [1,2]`, the varying box row has margin at least `1/2`, the upper tangent at least `1/4`, and secant at least `1/4`; the fixed lower tangent and cutoff also have positive slack. `max abs(2x-2q)=4` over the stated enclosure; for objective `y-x/2`, `C=1` is valid and weight 16 is conservative. This fixture fixes the lower endpoint and does not replace the new two-endpoint secant test. |
| Interior square-tangent trap | PASS. Residual `q-q^2` is zero at both endpoints of `[0,1]` and `1/4` at `1/2`. Endpoint-only testing fails. |
| New square-secant mixed-corner trap | PASS. For anchor `(3/2,11/4)`, `ell in [0,1]`, `u in [2,3]`, residuals at `(0,2),(1,3),(1,2),(0,3)` are `-1/4,-1/4,+1/4,-7/4`. Every parameter box is valid; two corresponding corners cannot certify the anchor. |
| Factor-`N` refinement comparison | CONDITIONAL PASS. Small weights sum to `epsilon/4`; uniform `eta=epsilon/(1+epsilon/4)` is strictly between `epsilon/2` and `epsilon`, requiring reserved level `K+1` in every direction. The capped solution leaves all small directions at zero and rounds the first to `K+1`, with total weighted uncertainty `3epsilon/4`. Work ratio is exactly `N` for this specified worst-case target and engine, with sufficient caps. Earlier lucky actual gaps, shared solver work and other policies are not that comparator. |
| Equation (17), actual square geometry | PASS. For `q in [1,2]` and `0<alpha<2`, the minimal lift is `max(0,2qx-q^2)`. Objective slopes before and after `x=q/2` are `-alpha` and `2q-alpha>0`; `(q/2,0)` meets the secant and cutoff. Thus the minimum is `-alpha q/2`; independent blocks add and realize arbitrarily unequal positive weight ratios. Their explicit formulas make these easy examples, not hard LP-runtime evidence. |
| Integer square inference | PASS. Floors of 1 and `3/2` coincide, so the exact frozen support `5/4` need not be recovered to establish the upper integer bound 1. |
| N1 absolute gap | PASS. Loss `alpha(b-h)/2` scales by arbitrary positive `M` when the full objective and redundant cutoff are scaled; directional geometry and gaps remain fixed. A data-independent unit-free loss ceiling cannot depend on that positive gap alone. |
| N1 relative gap | PASS. Translation preserves widths and relevant envelope error, while `[T,T+1]` has relative width tending to zero and admits supports with floors `T` and `T+1`. This refutes an origin-dependent relative tolerance as the sole certificate. |
| N1 current outer multiplier | PASS. For the stated range `q>=0`, `v(q)=max(0,1-q)`. At 2 a zero multiplier on `x<=q` is possible; at `1/2` the value is `1/2`. The current supporting dual slope cannot upper-bound finite loss across the switch. |
| N2 integer-boundary interval ambiguity | PASS. `[m-delta,m+delta]` permits both `m` and `m-delta/2`, with different floors. Taking rational positive `delta` realizes rational LP supports too. This argument deliberately lacks a known denominator bound; it does not contradict P4. |
| Non-strict rational guard | PASS. `D=2`, `[1/2,1]` permits `h=1/2` and `h=1`; replacing `>` by `>=` would accept the wrong floor for the first. |
| Frozen primal reused after rebuild | PASS. `(5/4,1)` meets the old square rows but the new tangent at `5/4` requires `y>=25/16`. Original-row or frozen-row validation cannot stand in for rebuilt feasibility. |
| N2 future widths | PASS. The zero-loss example still contracts on rebuilding. Repeated error accumulation and exact-limit behavior need a separate invariant-region argument. A selective/inexact observed displacement is not an exact residual-tail input. |
| N2 solver time and full ledger | PASS as limitations. Equal rebuilt values do not determine future branching, propagation or search. Initialization, discovery, unsuccessful checks, downstream work and validation must be added to allocated refinement work. Net enhancement savings require saved work to exceed those additions; no total solver-speedup theorem is supplied. |

**Local comparison and practical/novelty limits.** I checked the relevant
local sources directly; similarity to their proofs was additional evidence,
not a substitute for the mathematical derivations above.

| Local source and inspected locator | Assessment |
| --- | --- |
| `paper-adaptive-obbt/sections/certificates.tex`, `prop:current-round`, `thm:protected`; `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R2/R3/R3a | Pooling primal points, frozen directional ceilings and rebuilt witness protection already exist. The protected objective ceiling uses the same inclusion-plus-primal-value argument. P1 changes the benchmark to one exact frozen round and requires only a suitable optimistic rebuilt point, without face coverage. This is a modest output-specific contract, not a new weak-duality principle. The square zero-loss example also has a smaller protected singleton, so it does not prove that every older protected-box certificate fails there. |
| Paper `constraints.tex`, `prop:bracket-con`, `prop:corrected-dual-con`, `thm:cover-con`, `thm:repair-con`; October constrained note, multiplier-switch example and section 9 | Brackets, residual-corrected old duals, uniform sensitivity and feasible repair are inherited. Earlier repair maps into the original feasible set and uses growth to control widths. P2 instead repairs a lifted LP point into an optimistic rebuilt LP to control one objective value. Its strict anchor/global row bounds replace, rather than establish, a basis cover or original-feasible error bound. |
| Paper `algorithms.tex`, `lem:lp-certificate`, `thm:closure`; numerical-validation appendix; retained Applegate et al., section 2/Algorithm 1; retained Neumaier–Shcherbina, section 3 | Exact certificates, adaptive arithmetic and rigorous bounds from inexact proposals predate this note. P4 can settle the rounded output before full exact primal/dual agreement; Cramer's rule and integer rational separation remain classical ingredients. |
| Retained Gleixner et al. (2017), Remark 1, sections 3.2–3.3, Remarks 5/7 | Partial solves, primal filtering, integer rounding, warm starts and lost LVB opportunities already appear. Stopping safely or avoiding unproductive solves alone is not new. The distinguishable target here is certified rebuilt-value loss or the exact rounded frozen support. |
| `research-20260922/iterated-obbt/theory.md`, section 1 and Corollary 9/Lemma 10; October remaining-benefit R5 | Exact rebuilt-map monotonicity, limit-gap results under local hypotheses and verified exact residual tails address different outputs. P1 gives neither an exact trajectory nor an all-future certificate. The note correctly avoids extrapolating an inexact displacement. |
| `research-20261008-discopt/inexact-node-lp-convergence-candidate.md`, sections 4–5; `research-20261026-decomposition/directions/inexact-oracles.md`, sections 2–3 | Coefficient-weighted error scales, certified early interruption, selective positive-gap refinement and explicit oracle costs already exist locally. The present candidate applies those broad ideas to uncertain OBBT endpoints and downstream rebuilt values/rounded bounds. |
| The two local precision novelty notes, especially “The trace allocation is classical optimization” | Weighted logarithmic allocation and anisotropic precision are existing tools. P3 is classical capped allocation plus upward rounding, with candidate value coming from the particular certified OBBT weights. |
| October effort-allocation note and `CLOSEOUT.md` | The complete ledger and changed-search boundary are inherited. The closeout explicitly reports fewer additional LPs without demonstrated overall speedup. P3 does not overcome that practical limitation. |
| `results/cluster-free-branch-and-bound-constrained-minima.md`, section 3b/Theorem 3; FBBT-limit hardness statement; spatial B&B lower-bound tightening qualifications | Width-tight local reduction, ultimate FBBT-limit hardness and augmented discarded-slab cover bounds concern stronger/different outputs. P1–P4 do not imply cluster freedom, compute an ultimate propagation limit or evade those search bounds. The frozen source table's exclusions are appropriate. |
| Paper literature audit, contribution boundary and access qualifications | General repeated reduction, safe certificates, filtering and sensitivity must retain prior attribution. Local access gaps and this repository-only review cannot establish external priority. |

No native refinement engine satisfying P3's cost contract is constructed.
No argument establishes that useful anchors/weights can be found and checked
more cheaply than the saved directional work on difficult instances. The
determinant fallback may require impractical precision despite polynomial
threshold encoding. Arbitrary floating row guards, changing lifts and larger
factor graphs need separate verification. These limits are material, correctly
stated, and should be preserved. The supported contribution remains a modest
candidate combination of finite-output certificates and conditional work
accounting, not demonstrated cost-effective MINLP solving.

**Actual targeted commands and results.** All commands ran from
`/home/sgusev/repo/minlp-notes`. Checks were confined to this topic.

Initial manifest verification used this inline Python command (exit 0):

```bash
python - <<'PY'
import hashlib,json,pathlib
p=pathlib.Path('research-20261026-bound-tightening/reviews/inputs/inexact-precision-r2')
m=json.loads((p/'manifest.json').read_text())
for n,h in m.items():
 a=hashlib.sha256((p/n).read_bytes()).hexdigest()
 print(n, 'PASS' if a==h else 'FAIL', a)
assert all(hashlib.sha256((p/n).read_bytes()).hexdigest()==h for n,h in m.items())
print('manifest_sha256',hashlib.sha256((p/'manifest.json').read_bytes()).hexdigest())
PY
```

Result: all five PASS, with the hashes recorded above.

I read the entire frozen checker before executing its main block. It does
not write files, so running this snapshot directly preserves its hashes:

```bash
python3 -B research-20261026-bound-tightening/reviews/inputs/inexact-precision-r2/check.py
```

Exit 0:

```text
square-envelope exact value cases: 20
segment-repair bracket cases: 9
allocation cases against exhaustive finite-range optimum: 156
rational rounding brackets: 46700; integer-boundary brackets: 6660
nonempty integer-data polytopes for determinant checks: 152
PASS: exact checks; no solver or performance claim
```

The new mixed-corner/cap assertions run within those routines without
increasing the older printed counters. I checked their explicit assertions,
not just the unchanged summary numbers.

My fresh checker imports no producer or previous-review checker. It uses
standard-library rational Gaussian elimination and generic small vertex
enumeration, independent free-set enumeration for allocation, and an
independent floor/separation test:

```bash
python3 -B research-20261026-bound-tightening/checks/inexact-precision-b-r2/independent.py
```

Its only run exited 0:

```text
square nesting; bilinear nesting/P1: 70 36
repairs with common equalities and zero-slack unviolated rows: 36
rational lower-dimensional/singleton determinant fixtures: 9
signed rounding brackets; sufficient-cap fixtures: 62100 240
allocation vs exhaustive integer optimum; bitlength/shift fixtures: 22 11334
PASS: independent finite diagnostics; no engine or runtime claim
```

The 11,334 level checks include exact powers of two and adjacent large
integers through 1,024 bits. Its sufficient-cap checks include coarse and
already-small initial positive widths and signed integer optima. Its
zero-slack and rounded-empty-box assertions supplement those printed counts.
The checker SHA-256 is
`fb41ab07a85a32f56c29b5bacbd2bcd0759a88b014e01174f9f734574d3bccd1`,
obtained with `sha256sum` on that path; `git rev-parse HEAD` returned the HEAD
recorded above. An inline `python3 -B` source-hash command wrote only the
permitted scratch `source-hashes.json` and reported 26 recorded local files.

Read-only investigation used `pwd`, scoped `rg --files`/`wc -l`, `cat` on
the instructions, frozen manifest/context and terminal r1 reports, and
`nl -ba`/`sed -n` on the frozen target. Targeted `rg -n`, `head` and
`sed -n` located/read the named local comparison passages. These commands
exited 0. Some initial batched output was truncated; decisive theorem,
implementation, checker, correction and example passages were subsequently
read in bounded excerpts. No conclusion relies on unseen truncated output.
The instruction-file search found no additional `AGENTS.md` inside the
reviews/checks paths. `mkdir -p` created only the permitted scratch directory.

At closeout an inline `python3 -B` command reverified all frozen hashes,
checked this report's result-ID coverage and balanced code fences, and
verified the recorded source hashes. A scoped `git status --short --` inspected
only the designated report, scratch directory and frozen input directory.
These checks passed; no CI status/logs or project-wide tests were inspected.
Finite diagnostics supplement the proofs and do not verify an actual LP
engine, useful-anchor discovery, emitted floating-point rows or solver time.

**Final verdict: PASS for this frozen r2 mathematics under its explicit
certificate and finite refinement-cost premises; no required corrections.**
