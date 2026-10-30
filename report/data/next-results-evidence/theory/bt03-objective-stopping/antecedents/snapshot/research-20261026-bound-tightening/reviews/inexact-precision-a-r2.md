**Independent reviewer A, fresh round 2: ACCEPT under the stated certificate and work premises.** No unresolved mathematical correction is required in the frozen revision. P1, P2a/P2b, P3, P4a/P4b, N1/N2, the supporting verification rules, examples, and arithmetic/work consequences pass this review. The three first-round corrections are resolved. Acceptance does not establish cheap certificate discovery, an LP engine satisfying the refinement contract, solver speedup, or publication priority. This is one review of the required independent pair.

**Scope and integrity.** Date: 2026-10-26. I read root `AGENTS.md`, the supplied global instructions, and `research-20261026-bound-tightening/AGENTS.md`. The target is only `reviews/inputs/inexact-precision-r2/`. References to line numbers below mean its frozen `main.md`. I independently derived the mathematical arguments before using the two terminal r1 reports as a correction checklist. I read the frozen response/check records; their historical statements that another review was pending are not evidence of current task status. I did not open or search the new reviewer B r2 report, consult another reviewer, delegate, or read the live producer as a replacement for the snapshot.

All five manifest entries matched initially and at closeout:

| Frozen file | SHA-256 | Verdict |
| --- | --- | --- |
| `main.md` | `c826bf22d8c1e98dc7749a56480f951dd62cfdfc2b2132af008a6b834e08b135` | PASS |
| `check.py` | `2bb8959e8b3d550407785bc68bd9ed57d7f78d4bcaca47dfd181d503bc2e7a32` | PASS |
| `CHECKS.md` | `886c66aacd8484a14a7dbd9079f78a5ec6179758237a0c85c4a917f4d9875604` | PASS |
| `REVIEW-RESPONSES.md` | `f2b75bd9a662047c261e105041fd823eee71bbfa81553c0fe75b122a73a186c4` | PASS |
| `PARENT-CHECKS.md` | `072a2af6d132ce073be7ad18cb9690fa24e166426968f903ba33fb31760b0585` | PASS |

The manifest itself hashes to `a63cc5f989a38ca3351015168224b2320fca89ab5b87e1cde7814712a71242cf`. Machine-readable final checks and hashes of 21 instruction, prior-review, checker, and comparison-source files are in [manifest-final.json](../checks/inexact-precision-a-r2/manifest-final.json) and [source-hashes.json](../checks/inexact-precision-a-r2/source-hashes.json). No producer or frozen file was written. All scratch writes are confined to `checks/inexact-precision-a-r2/`; this is the only review file written.

**Resolved findings and severity.** There are no new critical, high, medium, or low mathematical findings requiring changes. The precise r1 fixes were checked in the new text and against independent boundary calculations:

| Earlier issue | Former severity | Required fix and r2 evidence | Verdict |
| --- | --- | --- | --- |
| Square verification recipe conflated tangents and secants | Medium in r1 A; low in r1 B | Lines 267–273 now prescribe endpoints plus any interior stationary point for a one-parameter tangent, and all four independent lower/upper parameter corners for the secant. Both traps occur in the frozen checker and my independently written checker. | RESOLVED |
| Rational allocation representation and level-computation work | Low | Lines 348–352 require supplied rational `s,g,kappa,epsilon` for the rational algorithm. Lines 402–410 specify bit lengths and one shifted comparison, and charge repeated doubling separately. The abstract real-data convex theorem remains valid. | RESOLVED |
| P4 work/termination exceeded a possibly smaller engine cap | Medium | Lines 571–579 require enough available levels, give `P_j >= max(0,ceil(log2(g_j D_j))+1)` for unresolved positive widths, and retain unresolved status and safe outer bounds on earlier exhaustion. | RESOLVED |

**Per-result coverage.** PASS means the implication is correct under its stated premises, not that those premises are automatically provided by a numerical solver. Every item below received mathematical review; finite tests and source agreement are supplementary evidence.

| Result or supporting claim | Verdict | Principal boundary checked |
| --- | --- | --- |
| Signed endpoints, primal pooling, old-box clipping, and (1)–(3) | PASS | The optimistic box may be empty without pooling and is unsafe to install. |
| P1, including `V=L` with positive directional gaps | PASS | Same lifted coordinates, actual lifted nesting, fixed objective/cutoff, and a rebuilt feasible witness are necessary. |
| P2a, residual repair and (6)–(7) | PASS | Common exact equalities, zero-slack rows, either sign of objective change, and the `t=1` fallback. |
| P2b, uniform anchor and (11)–(13) | PASS | One common strict anchor over the whole parameter rectangle, not separate anchors or a local derivative. |
| Template anchor/derivative checking, nesting, and validation costs | PASS in the stated direct bilinear/square templates | Square critical points versus secant corners, sparse storage, certificate bit lengths, and separately paid common constraints. |
| P3 continuous optimizer and additive integer-level guarantee | PASS under the finite-range charged contract | Zero-weight directions, already-sufficient initial budget, capped coordinates, ties, and feasibility `K_j<=P_j`. |
| P3 rational implementation and operation count | PASS | Explicit rational input, sorting plus a scan, exact level computation, and bit work distinct from arithmetic-operation counts. |
| P4a support denominator lemma | PASS | Row clearing includes RHS and equalities; vertices of lower-dimensional and singleton polyhedra still have ambient full-rank active normals. |
| P4b exact rounded output from positive-width brackets | PASS | Strict guard, equality failure, negative supports, and zero-width brackets. |
| P4 margins, dyadic level bound, finite cap, and bit claims | PASS under the stated engine/cap premises | Initial positive widths at integer optima; small `gD`; threshold equality; no constant-cost arbitrary-precision engine. |
| Combined integer/continuous policy | PASS after stated revalidation | The benchmark changes to the integer-rounded exact frozen box; old anchors can be removed. |
| N1 | PASS | Scaling, translation, and an active-set switch defeat the claimed unsupported loss estimates. |
| N2 | PASS as examples and limits | Exact integer ambiguity and future width changes; no concrete solver-time lower bound is claimed or proved. |

**Independent proof derivations and adversarial domains.** For the signed convention, `q<=r` is precisely `B(q) subset B(r)`. A feasible directional point gives a lower bound on the maximized signed support; a certified dual upper bound gives the installable endpoint. Old-box clipping preserves that inequality. Pooling a nonempty set of feasible points produces its genuine coordinate hull and hence a nonempty optimistic box inside `B(h)`. Without pooling, even `R0=[0,1]` admits a lower-direction witness `x=1` and upper-direction witness `x=0`, producing the impossible diagnostic box `[1,0]`. This cannot justify installation or a rebuilt witness.

For P1, independently start from the witness, rather than an assumed optimum: lifted nesting puts `z+` in `R(h)` and `R(b)`, proving both sets nonempty. Compactness makes the minima finite and attained. The chain

```text
L <= v(b) <= v(h) <= c^T z+ + c0 <= V
```

proves (5), the error bound for the reported floor, and the equality case. In particular `V-L` pays for downstream certification error as well as early stopping of directional solves. A projection-only nesting claim cannot transport the same auxiliary vector: a box-dependent convex-combination lift can require different auxiliary weights at the same original point. A witness value is a relaxation upper witness, not an original-feasible upper bound or incumbent. Survival applies to the original points covered by the declared cutoff relaxation; it is not an unconditional original-feasibility or pruning certificate. Changing cutoff, objective, guards, cuts, or lifts needs a new comparison contract.

For P2a, fix the target parameter `a` throughout. If a row has positive residual `r`, interpolation gives

```text
f_j(a,(1-t)y+t z0) <= (1-t)r-t sigma_j.
```

The right side is nonpositive exactly when `t>=r/(r+sigma_j)`. Taking the maximum therefore satisfies all violated rows. Unviolated rows need only nonpositive residuals at both endpoints. The segment remains in convex `Z` and preserves `Ez=e` exactly. It does not repair a merely approximate equality: if one endpoint has a nonzero equality residual, that residual remains multiplied by `1-t`. A violated zero-slack row can require `t=1`; no division by zero is authorized. The repaired objective is exactly the right side of (7) plus `L`, including when the anchor has a lower objective than `y`. A nonpositive bound on `v(h)-L` proves equality only with the inherited certified `L<=v(b)` premise. No original-feasible repair or growth condition is used here.

For P2b, set `D_j=sum_s Gamma_(j,s)d_s`. Since `y` is outer feasible, (9) implies `r_j^+<=D_j`. Monotonicity of `r/(r+sigma)` for positive `sigma` gives

```text
t <= max_j D_j/(D_j+sigma_j)
  <= max_j sum_s Gamma_(j,s)d_s/sigma_j
  <= sum_s max_j(Gamma_(j,s)/sigma_j)d_s.
```

Equation (10) bounds the objective increase by `Ct`, even if its actual sign is negative. Choosing an attained outer minimizer proves (12); using the supplied primal with its certified gap proves (13). That minimizer is a proof device, not an uncharged solver call. If `C=0`, the common anchor has the global minimum objective over the enclosing domain, so all family optima coincide; zero weights are consistent. Strictness is a substantive uniform premise. Parameter-dependent equalities, a fixed coordinate represented by opposite inequalities, or a tight cutoff can destroy it. Such failure is unresolved, not evidence for a guessed finite sensitivity constant.

For direct bilinear rows, at a fixed anchor the residual has the form `beta*x+alpha*y-alpha*beta-w` or its negative. It is multi-affine in independent endpoint parameters, so successive one-variable affine maximizations give four corners. A square tangent instead has residual `2q*x-q^2-y`, with derivative `2x-2q`; endpoints plus the stationary point `q=x` suffice. A square secant has residual

```text
y-(ell+u)x+ell*u,
```

so it requires all four independent endpoint corners. Its partial derivatives are `u-x` and `ell-x`; their absolute maxima, like the bilinear and tangent derivative bounds, occur at corners of the enclosing endpoint/variable rectangles. The signed change `ell=-p_i` does not change their absolute magnitudes. Integrating these bounds along the parameter segment proves (9); no optimal support derivative is being guessed.

For square nesting, the new lower tangent minus the old lower tangent is `(ell'-ell)(2x-ell'-ell)>=0` on the smaller interval. For the upper tangent the analogous product `(u'-u)(2x-u'-u)` is also nonnegative there. The secant is `x^2+(x-ell)(u-x)`; shrinking both ends decreases its gap. For bilinear rows, each McCormick error is a product of nonnegative distances to bounds; shrinking the rectangle decreases the corresponding products. Fixed rows and consistently nested lift bounds preserve lifted inclusion. This proves the template nesting claim even with negative or degenerate intervals, but says nothing about dropping old cuts or regenerating unrelated guarded formulations.

The linear validation count is an arithmetic count for supplied direct templates, bounded parameter arity, and sparse `Gamma`. It covers a constant number of row/derivative evaluations per local template and the weight accumulation. Read/validation work for supplied certificates, membership in `Z`, common equalities, and common bounds must also be charged; a general dense `E` is not a free equality oracle. Enclosing-box minimization gives a safe lower objective bound for (10). Rational sums/products in these fixed-degree templates have polynomially bounded encoding growth in their explicit input sizes, so polynomial bit work is justified. The count is not a constant-bit runtime bound, a discovery algorithm, or a high-arity multilinear corner bound.

For P3, after removing `r_j=0`, a nontrivial budget has `0<epsilon<sum r_j`. The function `sum min(r_j,lambda*kappa_j)` rises continuously from zero and is strictly increasing until saturation, proving uniqueness of its relevant root. Substitution `y_j=r_j 2^(-k_j)` turns the continuous problem into minimizing a constant minus `sum kappa_j log2 y_j` under `0<y_j<=r_j` and `sum y_j<=epsilon`. The budget is tight. The free-coordinate derivatives require `y_j=lambda*kappa_j`; complementary slackness caps the others at `r_j`. Strict convexity proves global optimality, including ties at a breakpoint.

The resulting continuous value is a lower bound on the finite-cap integer optimum, even though this continuous problem omits the lower bounds on `y` corresponding to `P_j`. The theorem separately requires `ceil(k_j*)<=P_j`, making the rounded proposal feasible in the capped problem. Upward rounding reduces every gap contribution and adds strictly less than `kappa_j` per positive continuous level. Summation proves (16). If the initial budget already passes, zero work is optimal; zero weights or zero initial gaps need no refinement. Failure of the cap premise does not prove that no feasible alternative capped allocation exists.

For rational inputs, sort the ratios `r_j/kappa_j`, maintain prefix sums of capped `r` and suffix sums of free `kappa`, and identify the consistent breakpoint cell. Within it `lambda=(epsilon-sum_capped r)/sum_free kappa` is rational. Sorting takes `O(n log n)` exact comparisons and the scan takes `O(n)` rational operations. For reduced `N/D>=1`, put `t=bitlength(N)-bitlength(D)>=0`. The ratio lies strictly above `2^(t-1)` and strictly below `2^(t+1)`; hence its ceiling logarithm is `t`, or `t+1` if `N>D*2^t`. Powers of two and `N=D` are handled correctly. The displayed shifted-comparison algorithm is exact; bit lengths, reductions, sorting comparisons, and shifts still have bit cost. The diagnostic's repeated-doubling allocator does not prove the sharper implementation count; my independent checker directly exercised the bit-length formula.

The charged contract requires certified geometric widths and incremental block costs, including unsuccessful proposals, row scans, certificate generation, and verification, over the declared finite range. Arbitrary-precision work at the largest allowed encoding length must be in the costs. No generic simplex, KKT residual, or arbitrary unfinished LP satisfies this contract by assertion. If costs are only upper envelopes, the comparison is between reserved budgets, not actual-work optima. Initialization, weight/anchor discovery, stopping tests, downstream work, and final validation remain additional ledger terms. The report supplies no new engine or amortization across dependent LP directions.

For P4a, a linear functional on a nonempty compact polyhedron has an optimal vertex. At any vertex the active normals span the full ambient space: otherwise a nonzero orthogonal vector allows a sufficiently short feasible movement in both signs. This argument also covers affine lines and singleton sets; lower-dimensionality does not force all active bases to be singular. Clearing each row including its RHS makes both `A_I` and `b_I` integer. Cramer's rule gives a coordinate denominator dividing nonzero `det(A_I)`, and Leibniz bounds its magnitude by `d!H^d`. Negating the coordinate has no effect. The claim is for signed coordinate objectives; arbitrary rational objective coefficients could add denominators.

RHS participation is essential: `(1/2)x=1/3` has support `2/3`. Clearing only coefficient denominators would produce matrix coefficient 1 with a noninteger RHS and an invalid denominator conclusion `D=1`; clearing the entire row gives `3x=2`, permitting `D=3`. Equality rows can be represented by opposite inequalities. There is no need to enumerate all bases to form the bound.

For P4b, let `k=floor(b)`. Always `h<k+1`. If `h=p/q<k` with `q<=D`, the positive integer `kq-p` gives `k-h>=1/q>=1/D`. Thus `a>k-1/D` excludes every such support. If the floors differ and `b-a<1/D`, then `a<k<=b` and `a>b-1/D>=k-1/D`, giving the strict test. At equality `[a,b]=[1/2,1]`, `D=2`, both `h=1/2` and `h=1` are allowed, so replacing `>` by `>=` is false. All these arguments apply unchanged to negative supports; the lower bound on an integer variable is `-floor(h_lower)`, with the stated sign. An initial zero-width bracket passes without refinement, and positive-width brackets can pass immediately even at integer optima: `[9/10,11/10]`, `D=1`, certifies `h=1`.

For noninteger `h=k+f`, width strictly below `min(f,1-f)` forces both endpoints into its integer cell. For an integer support P4b instead supplies width strictly below `1/D`. If `q<=D`, both nonzero fractional distances are at least `1/D`. The extra level in (21) enforces strictness even when `g/gamma` is a power of two. When `g` is already sufficiently small its clamped bound is zero, including integer optima with positive initial width. Replacing `gamma` by `1/D` gives the stated sufficient cap. With `g=2,D=1,P=1`, the valid level-1 bracket `[0,1]` fails both tests and exhausts the contract; `[1/2,1]` at a further level passes. The revised text correctly distinguishes this unresolved exact-output question from the already-safe outer inference `floor(b)`.

Rowwise gcd/lcm clearing has polynomial bit work on explicit rational input. Its cleared coefficient sizes can reflect the sum of row denominator lengths. Forming `D` has bit length `O(d log d+d log H)`; one can compute factorials and powers using binary integers without unary storage or basis enumeration. This statement does not bound the difficulty of producing sufficiently accurate brackets. Testing rational brackets also pays for their own encoding sizes. Separation from an integer uses one denominator; separation of two distinct fractions with denominators at most `D` uses `|ps-rq|/(qs)>=1/D^2`. Neither fact is a new reconstruction theorem.

For the combined policy, replace the settled signed integer entries of `a,h,b` by the same exact rounded supports. Ordering remains true in continuous entries and becomes equality in integer entries, proving the comparison to the rounded frozen benchmark. This can enlarge some old optimistic entries or remove its anchor, so the rebuilt witness, parameter region, and constants must actually be checked again. A nonempty rounded outer box alone does not supply the missing witness. If the rounded box is empty, there are no covered integer original points; an LP such as `x=1/2` can still be feasible. This policy computes neither mixed-integer supports nor an all-future integer closure.

**Every explicit example and negative claim.** The following calculations were checked independently of the theorem proofs and of the author checker.

| Example or claim | Verdict and calculation |
| --- | --- |
| Zero-loss square and frozen-round cutoff | PASS. At `[0,2]`, `4x-y<=4` and `y<=1` give `x<=5/4`, attained at `(5/4,1)`. The lower support is zero. At every rebuilt `[0,q]`, `(0,0)` is feasible and `y>=0`, so `V=L=0` with the unfinished upper bracket `[1,3/2]`. At `q=5/4`, `(1+q^2)/(2q)=41/40` is the next upper support. Thus current value equality does not imply a fixed box. |
| P2 checker anchor/weight instance | PASS. On `q in [1,2]`, anchor `(1/2,1/4)` has margins at least `1/2` for `x<=q`, `1/4` for the upper tangent and secant, and positive margins for the fixed rows. For `c^Tz=y-x/2` on `Z=[0,2]x[0,1]`, the enclosing minimum is `-1` and the anchor value is zero, giving `C=1`. The tangent derivative magnitude is at most 4, so weight 16 is valid and conservative. |
| Uniform versus allocated refinement | PASS under caps permitting `K+1`. Low-weight contributions total `epsilon/4`. Uniform `eta=epsilon/(1+epsilon/4)` is strictly between `epsilon/2` and `epsilon`, so each direction needs `K+1` levels. The capped continuous policy has `lambda=3epsilon/4`; all low-weight coordinates stay capped, and the first rounds to `K+1`. Its remaining loss budget is `3epsilon/4`; the charged refinement ratio is exactly `N`. This is the specified uniform comparator, not every possible LP method. |
| Realizable independent square blocks, (17) | PASS. For `q in [1,2]`, the lower envelope is `max(0,2qx-q^2)`. Objective slopes are `-alpha<0` before `q/2` and `2q-alpha>0` afterwards. `(q/2,0)` obeys the secant and `y<=1`, so the value is `-alpha*q/2`, summed over independent blocks. A common positive rescaling realizes arbitrary positive weight ratios. A sufficiently large objective cutoff is redundant; these explicit formulas also make the fixtures easy LPs. |
| N1 absolute gap | PASS. In (17), stopping at `b>=h` loses `alpha(b-h)/2`. Scaling the entire objective by `M` and its redundant cutoff by `M` preserves directional supports and scales this loss by `M`. Thus an endpoint-gap-only unit-free ceiling is impossible. |
| N1 relative gap | PASS. Translation leaves widths and geometry unchanged while increasing support magnitude. `[T,T+1]` contains `h=T+1/2` and also candidates with different rounded outputs; its relative width tends to zero. More generally a fixed absolute width `M` can have arbitrarily small relative width by choosing `T` large, so a fixed relative rule does not impose a useful absolute output accuracy. |
| N1 current outer multiplier | PASS. In the stated LP, `v(q)=max(0,1-q)` for the comparison range. At `q=2`, zero bound multiplier is optimal; at `q=1/2`, value increases to `1/2`. A local dual supporting estimate is not a ceiling across the switch. |
| N2 integer-boundary ambiguity | PASS. For any sufficiently small positive rational `delta`, `[m-delta,m+delta]` contains `m` and `m-delta/2`, whose floors differ. This is an interval-only ambiguity; a verified denominator bound adds precisely the missing information. |
| Strict guard and finite-cap assertions added in r2 | PASS. `[1/2,1],D=2` disproves a non-strict guard. `[0,1],D=1` fails both tests; `[1/2,1],D=1` passes. These are different denominator premises, not conflicting conclusions. |
| Old primal reused after rebuilding | PASS. `(5/4,1)` satisfies the old `[0,2]` rows but at the rebuilt upper endpoint `5/4` requires `y>=25/16`. Current-row filtering is insufficient for P1. |
| Square tangent interior maximum | PASS. At fixed `(x,y)=(1/2,0)`, residual `q-q^2` vanishes at 0 and 1 but equals `1/4` at `1/2`. This is a row-level verification trap, not a complete strict-anchor example. |
| Square secant mixed-corner failure | PASS. At `(x,y)=(3/2,11/4)`, parameter corners `(0,2),(1,3),(1,2),(0,3)` have residuals `-1/4,-1/4,1/4,-7/4`. Corresponding endpoint pairs miss an actual violation; the revised four-corner prescription catches it. |
| Integer square exit | PASS. For `h=5/4`, upper bracket `[1,3/2]` already gives exact rounded support 1, while its continuous gap remains `1/2`. |
| Future widths, accumulated errors, search time | PASS as limits. The square example changes width again after the zero-loss frozen-round test. No invariant error-propagation premise or search-trajectory model is supplied. There is no inferred convergence, limit box, future integer decision, or solver-runtime theorem. |

**Local comparison and contribution limits.** I checked the following retained sources at their substantive statements. Source overlap did not replace any proof derivation above.

| Repository-local source and locator | Assessment |
| --- | --- |
| `paper-adaptive-obbt/sections/certificates.tex`, reference-family lemma, `prop:current-round`, `thm:protected`; `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1–R3a | Current-round primal filtering, rebuilt-hull checking, lifted versus projected nesting, and objective witnesses already exist. P1 is a simpler one-round value question without face coverage or persistent protection. Its underlying monotonicity chain is inherited. |
| Paper `sections/constraints.tex`, dual envelope/cutoff corollary, rebuilt-row discussion, `thm:cover-con`, `thm:repair-con` | Dual authority, coefficient-change hazards, finite uniform region covers, and original-feasible repair with growth are prior. P2 repairs an LP point into another rebuilt LP at a fixed parameter. It does not establish the original-feasible repair or local growth of the width-contraction theorem. |
| Paper `sections/algorithms.tex`, exact LP certificate and certified-closure procedure | The existing reference driver requires full rational optimality certificates before committing exact rounds. P4 instead settles a selected rounded consequence. It is not a new exact-LP method. |
| October 3 `theory/remaining-benefit.md`, R5; September 22 `iterated-obbt/theory.md`, section 1, Corollary 9, Lemma 10 | Exact residual tails, nesting, and asymptotic root-gap consequences require different hypotheses. P1 does not certify the exact limit or license an inexact observed displacement as an exact Jacobi residual. |
| October 3 `theory/effort-allocation.md`, ledger and independent-baseline discussion; `CLOSEOUT.md` | These already distinguish enhancement work from native work on a changed search trajectory. The closeout's fewer auxiliary LPs did not demonstrate speedup. P3 controls only its explicitly contracted refinement term. |
| Retained Gleixner et al. 2017 `fulltext.md`, Remark 1 and sections 3.2–3.3 | Partial auxiliary solves, feasible-point filtering, LP work limits, integer rounding, and the potential lost LVB opportunities are established precedents. Safe interruption itself is not new. |
| Retained Applegate et al. 2007 `fulltext.md`, section 2 and Algorithm 1; Neumaier–Shcherbina 2004 `fulltext.md`, sections 3 and 5 | Adaptive precision, exact validation, residual-corrected safe bounds, and the need to certify actual rows are prior. P4 is a narrower integer-threshold stopping consequence of classical rational separation. |
| Retained Bemporad–Filippi 2006 `fulltext.md`, section 2 and Propositions 3.1–3.2 | Feasible interpolation and primal/dual bounds on parameter-dependent values are classical. Its joint parameter/decision convexity is not automatic for McCormick rows. P2a legitimately interpolates only decision points at fixed `a`. |
| `notes/diagonal-psd-quadratic-precision-novelty.md`, “The trace allocation is classical optimization” | Capped logarithmic allocation is already recognized locally as classical. P3 is its use with these downstream weights and a finite integer-level comparison, not a new allocation principle. |
| October 8 `inexact-node-lp-convergence-candidate.md`, sections 1–4; October 26 decomposition `directions/inexact-oracles.md`, sections 2–3 | Certified positive gaps, coefficient-weighted scales, output defects, and explicit refinement-oracle contracts already appear in other settings. They do not automatically imply the present rebuilt-endpoint weights, but narrow the plausible contribution claim. |
| Paper `evidence/literature-audit.md`, contribution boundary and access limits | The retained audit explicitly credits the general tools and records inaccessible antecedents. This local review cannot establish publication priority or exclude outside literature. |

The useful candidate combination is P1/P2a for an actual rebuilt-value target and P4 for exact rounded frozen output without full support recovery. The common strict anchor may be absent or expensive, uniform weights may be very loose, and determinant precision may be impractical. Equation (17) demonstrates compatible geometry, not hard LPs or a construction-cost advantage. No evidence here shows that discovery, failed checks, and validation cost less than the omitted support work on difficult instances. Those limits are correctly retained in the snapshot.

**Targeted commands actually run.** All commands ran locally from `/home/sgusev/repo/minlp-notes`, using Python 3.13.11 and its standard library. No web/network, download/install, children, project-wide verification, CI status/log inspection, solver integration, or timing campaign was used.

The initial manifest command was the following inline read-only hash check, with `p` equal to the frozen r2 input directory:

```python
import hashlib,json
from pathlib import Path
p=Path('research-20261026-bound-tightening/reviews/inputs/inexact-precision-r2')
print('manifest sha256',hashlib.sha256((p/'manifest.json').read_bytes()).hexdigest())
for n,h in json.loads((p/'manifest.json').read_text()).items():
    a=hashlib.sha256((p/n).read_bytes()).hexdigest(); print(n,a,'PASS' if a==h else 'FAIL')
```

Command: `python - <<'PY' ... PY`; exit 0, all five PASS and the manifest hash recorded above. Closeout used `python3 -B - <<'PY' ... PY` with the same SHA-256 comparison and `assert got==want` for each file, writing only the two scratch evidence JSON files named above. Exit 0: `Frozen manifest: 5/5 PASS`; 21 version hashes recorded. The only subsequent edit was completion of this review.

After reading `check.py` and confirming its main block only prints, I ran:

```text
python3 -B research-20261026-bound-tightening/reviews/inputs/inexact-precision-r2/check.py
```

Exit 0, actual output:

```text
square-envelope exact value cases: 20
segment-repair bracket cases: 9
allocation cases against exhaustive finite-range optimum: 156
rational rounding brackets: 46700; integer-boundary brackets: 6660
nonempty integer-data polytopes for determinant checks: 152
PASS: exact checks; no solver or performance claim
```

The added secant and finite-cap assertions execute but do not change these legacy counters. The frozen checker does not establish the general proofs, common-anchor discovery cost, or the refined bit-length implementation count.

I independently wrote and ran:

```text
python3 -B research-20261026-bound-tightening/checks/inexact-precision-a-r2/independent.py
```

The initial run exited 0 with four rational lower-dimensional determinant fixtures. I then added a rational RHS-clearing singleton and an ambient-three-dimensional singleton to exercise those additional boundaries. The second and final run exited 0:

```text
signed square/bilinear nesting cases: 18 ; square values: 12; witness/corner boundaries PASS
segment/equality/objective-sign cases: 12 ; zero-slack and uniform weights PASS
exact bitlength/shift ratios: 8385 ; rational capped allocation/brute optima: 128 ; uniform cost ratios: 9
signed rounding brackets: 14475 ; strict sufficient caps: 20 ; rational lower-dimensional determinant fixtures: 6
PASS: independent finite exact diagnostics; general claims reviewed by proof
```

This checker imports no producer or earlier-review code. It uses generic exact Gaussian elimination and active-row vertex enumeration, an independent breakpoint-cell allocator checked against finite integer optima, and direct rational threshold comparisons. Its SHA-256 is `ad43a39796485745990397a7cf5675bd87099bcbb8aa3a337303163d9dcd566c`. It checks finite cases; the algebra above supplies the general conclusions.

Read-only investigation used `pwd`, `rg --files` for the initial instruction/input inventory, `cat` on the two instruction files and frozen manifest/check records, `wc -l` on the six frozen files, and `nl -ba .../main.md | sed -n` for ranges `1,124`, `125,425`, `425,715`, and `482,611`. Both r1 reports were read; no other r2 report was opened. Local source inspection used `rg -n` for named theorem labels and keywords and bounded `sed -n` extracts from the comparison files above. The initial inventory accidentally included `.` and generated truncated output; this was a file search, not project-wide verification. Several batched source reads were also truncated; decisive statements were reread in bounded extracts. An initial `ls -ld` confirmed the assigned output/scratch paths did not yet exist. A guessed Bemporad path was absent; `rg --files literature/papers ... | rg 'bemporad|neumaier'` located the retained multiparametric paper, which was then read. These discovery misses were not failed mathematical checks. No new theorem verdict depends on an unseen truncated passage.

A final read-only `python3 -B - <<'PY' ... PY` recomputed all five frozen hashes and all 21 recorded source/checker hashes, asserted coverage labels `P1,P2a,P2b,P3,P4a,P4b,N1,N2`, checked the presence of severity/rational/cap/lower-dimensional discussion, and checked paired code fences. Exit 0: `PASS: 5 frozen hashes, 21 recorded source/checker hashes, required coverage, balanced fences`. This paragraph records that check; no mathematical material changed afterwards.

**Final verdict: ACCEPT the frozen r2 mathematics with its explicit validity, representation, refinement-cost, and cap premises. All r1 correction requests are resolved; no new correction is required. Practical effectiveness and publication novelty remain unestablished, and the parent must reconcile the second independent r2 review before promotion.**
