**Verdict: PASS for the mathematics and the stated exact rational oracle. Historical novelty and practical solver value remain unestablished.** I found no mathematical counterexample or missing sufficiency condition in the frozen draft. In particular, the mixed support bounds enforce one law realizing both anchor moments and every leaf pair. They do not merely certify each anchor separately.

This is an adversarial review of the snapshot taken at `2026-10-26T18:45:12.562109+00:00`. The reviewed `directions/global-scout/note.md` has SHA-256 `40521f565cb0c34d54f8c7413e8be6a614d3712346c10a9d21cd333f584e43d4`. The frozen checker has SHA-256 `64d52df78e71b6acbe6e17b67b4b586f654cd93803b21ad91c09ae7bd878b09e`; its frozen JSON has SHA-256 `a542484befa61fda558404c79316df0256482a42d73146f6142d884b6fb27314`. Full copies and a manifest are in `snapshot/` and `snapshot-manifest.json`. All draft line references below refer to that snapshot, not to a potentially revised author file. Fifteen specific prior sources are also frozen and hashed in `prior-source-manifest.json`. A final comparison at `2026-10-26T18:55:50.185028+00:00` found all 19 frozen inputs intact and every corresponding current source unchanged; details are in `scope-check.json`. Later author changes are outside this review's scope.

I read root `AGENTS.md` and followed its targeted-verification restriction. I used repository files only, including recent untracked research as read-only material. All writes are in this assigned review directory. There was no internet, download, installation, other-project access, commit, solver-feature work, delegation, global verification, or CI inspection.

The claim-level decisions are:

- **PASS:** Theorem 1, including necessity, full simultaneous sufficiency, and convexity of the candidate-dependent right sides, under exactly the continuous-positive-factor and independent-box-leaf assumptions stated.
- **PASS:** Theorem 2 as an arithmetic-operation statement and a polynomial bit-complexity statement. A uniform bound is `O((n+1) log(n+2))` rational arithmetic/comparison operations; this is not an `O(n log n)` bit-time bound.
- **PASS:** Endpoint laws, deterministic laws, parallel or coincident leaf lines, zero/one leaf means, zero leading quadratic coefficients, and exact boundary membership.
- **PASS:** The stated `3/250` separation from the intersection of both exact single-anchor star hulls and the full scalar two-anchor hull. I give an independent support-uniqueness proof below.
- **PASS, additional reviewer observation:** Replacing `v=43/10` by `v=4301/1000` makes the witness strictly interior to all three baseline hulls and retains a cut violation of `11/1000`.
- **NOT ESTABLISHED:** Publication priority, broad novelty of simultaneous convexification, benchmark incidence, floating-point cut publication, or whole-solver performance. None of these follows from the proofs or these checks.

The exact statement that passes is as follows. Let `0<a<b`, `n>=0`, and

\[
K=\operatorname{conv}\{(x,x^2,x^{-1},y,xy):x\in[a,b],\ y\in[0,1]^n\}.
\]

Write a candidate as `(m,v,t,q,w)`. Require

\[
a\le m\le b,\quad 0\le q_j\le1,\quad
aq_j\le w_j\le bq_j,\quad
a(1-q_j)\le m-w_j\le b(1-q_j).
\]

Let `mu_*` be the probability law whose call function is

\[
L(s)=\max\{0,m-s,w_j-q_js,m-w_j-(1-q_j)s:j=1,\ldots,n\}.
\]

Write `mu_*=sum_i p_i delta_(r_i)`, with distinct locations and positive masses. It has mean `m` and at most `n+1` atoms. Set

\[
V_*=\sum_i p_i r_i^2,\quad T_*=\sum_i p_i/r_i,
\qquad V_e=(a+b)m-ab,\quad T_e=(a+b-m)/(ab).
\]

For each `z in [a,b]`, define

\[
A_z(x)=\begin{cases}
(2z+a)x-z^2-2az,&x\le z,\\
x^2-az^2/x,&x\ge z,
\end{cases}\qquad
B_z(x)=\begin{cases}
-x^2+bz^2/x,&x\le z,\\
(-2z-b)x+z^2+2bz,&x\ge z.
\end{cases}
\]

Then membership in `K` is equivalent to the elementary bounds above,

\[
V_*\le v\le V_e,\qquad T_*\le t\le T_e,
\]

and

\[
v-az^2t\ge\int A_z\,d\mu_*,\qquad
-v+bz^2t\ge\int B_z\,d\mu_*
\quad\text{for every }z\in[a,b].
\]

The hull is an ordinary compact convex hull. For rational endpoints and candidate coordinates, membership and a strictly separating rational affine inequality on rejection can be computed in the operation bound stated above, with polynomially bounded bit work and output length. This does not include a decomposition algorithm, a polynomial-size conic lift, or a numerical solver implementation.

Here is a complete check of the simultaneous-law issue, which is the most important part of the review. The already retained leaf-law theorem gives precisely

\[
\{\hbox{laws realizing all }(q_j,w_j)\}
=\{\mu\in\mathcal P([a,b]):\mu_*\preceq_{cx}\mu\}.
\]

Convex order includes the mean constraint. The equality is two-sided: a compatible law dominates every displayed leaf line; conversely a dominating call function permits the selected mass and selected first moment for each leaf. Independent functions `Y_j=theta_j(X)` coexist because the generating domain contains the whole box. No independence of the random variables `Y_j` is asserted or needed. This is exactly `paper-convex-order-hulls/sections/05-anchors.tex:55`, Corollary `anchor:leaf-law`, and `:74`, Proposition `anchor:least-law`. The latter also proves the `n+1` atom bound; merely counting all `2n+2` source lines would give a weaker count.

Define the attainable anchor set with the base coordinates fixed by

\[
S=\left\{\left(\int x^2\,d\mu,\int x^{-1}\,d\mu\right):
\mu_*\preceq_{cx}\mu,\ \mu\in\mathcal P([a,b])\right\}.
\]

This set is nonempty, convex, and compact. For example, compactness follows either from the closed call inequalities under weak convergence on a compact interval, or from the fixed-base-coordinate slice of the compact graph hull. Thus showing that every linear lower support of `S` is enforced proves joint sufficiency. It does not require a single support-minimizing law to minimize every direction at once.

The scalar-envelope calculations are exact. Put `phi_A=x^2-az^2/x` and `phi_B=-x^2+bz^2/x`. Direct multiplication gives

\[
\phi_A(x)-[(2z+a)x-z^2-2az]
=\frac{(x-z)^2(x-a)}x,
\]

\[
\phi_B(x)-[(-2z-b)x+z^2+2bz]
=\frac{(b-x)(x-z)^2}x.
\]

Both remainders are nonnegative on `[a,b]`. For `A_z`, the curved branch has second derivative `2-2az^2/x^3>=0` when `x>=z`. Its derivative matches the affine branch at `z`. For `B_z`, the curved branch has second derivative `-2+2bz^2/x^3>=0` when `x<=z`, again with matching derivative. Any convex minorant lies below the endpoint-contact chord on the affine portion and below the original function elsewhere. Therefore these are the exact scalar convex envelopes, including `z=a,b`.

Convex order now gives `int phi_A dmu >= int A_z dmu_*`. This lower bound is attained: an atom `r<z` is replaced by masses `(z-r)/(z-a)` at `a` and `(r-a)/(z-a)` at `z`; all other atoms remain. This is a mean-preserving spread and hence dominates `mu_*`. The chord identity gives equality of the expected objective. The formula is used only when `r<z`, so its denominator is nonzero. For `phi_B`, replace each atom `r>z` by masses `(b-r)/(b-z)` at `z` and `(r-z)/(b-z)` at `b`. Again the replacement is used only with a nonzero denominator. These laws still realize every leaf by the retained leaf-law theorem. This verifies the attainment claims at frozen draft lines 246–275 without assuming an invalid general rule that taking a scalar convex envelope commutes with a convex-order constraint.

For completeness, every mixed-sign support direction is covered. Let `F(z)=int A_z dmu_*` and `G(z)=int B_z dmu_*`. The endpoint family values are

\[
\begin{aligned}
F(a)&=V_*-a^3T_*,& F(b)&=V_e-ab^2T_e,\\
G(a)&=-V_e+ba^2T_e,&G(b)&=-V_*+b^3T_*.
\end{aligned}
\]

For `rho>0`, the minimum of `v-rho*t` over `S` equals

\[
\begin{cases}
V_*-\rho T_*,&\rho<a^3,\\
F(\sqrt{\rho/a}),&a^3\le\rho\le ab^2,\\
V_e-\rho T_e,&\rho>ab^2.
\end{cases}
\]

The middle case is the attained spread above. The first lower bound is the nonnegative combination of the `z=a` family inequality and `(a^3-rho)*t >= (a^3-rho)*T_*`. The last combines the `z=b` inequality with `(rho-ab^2)*(-t) >= -(rho-ab^2)*T_e`. The least law and endpoint law respectively attain the resulting constants.

Similarly the minimum of `-v+rho*t` is

\[
\begin{cases}
-V_e+\rho T_e,&\rho<ba^2,\\
G(\sqrt{\rho/b}),&ba^2\le\rho\le b^3,\\
-V_*+\rho T_*,&\rho>b^3.
\end{cases}
\]

For the small-ratio case, multiply the `z=a` inequality by `lambda=rho/(ba^2)` and add `(1-lambda)*(-v) >= -(1-lambda)*V_e`. For the large-ratio case, add `(rho-b^3)*t >= (rho-b^3)*T_*` to the `z=b` inequality. The stated laws attain both constants. Positive scaling covers arbitrary mixed coefficients. When both coefficients are nonnegative the least law minimizes; when both are nonpositive the endpoint law minimizes. Zero coefficients are the separate-anchor bounds. Thus every support of `S` is enforced, and compact convex separation yields a law attaining the candidate's two moments simultaneously. Selecting all leaves on that law proves membership in `K`. This verifies the full sufficiency argument at frozen draft lines 277–318.

The candidate-dependent functions `F,G` are convex in the base coordinates on the elementary domain. For these continuously differentiable, piecewise twice differentiable convex envelopes,

\[
\int\psi\,d\mu_*=\psi(a)+\psi'(a)(m-a)+\int_a^b\psi''(s)L(s)\,ds.
\]

The weights are

\[
A_z''(s)=(2-2az^2/s^3)\mathbf1_{s\ge z},\qquad
B_z''(s)=(-2+2bz^2/s^3)\mathbf1_{s\le z}.
\]

They are nonnegative; matching first derivatives means there is no missing atom of the second-derivative measure at the join. An affine function plus a nonnegative integral of a maximum of affine functions is convex. This proves the convexity claim and supports the frozen-line affine certificates.

The rational scan derivation also passes. Between consecutive atom locations, use `P_l,M_l,V_l,T_l` for prefix mass and first, second, and reciprocal moments, and suffixes `h` for the remaining atoms. The two slacks are exactly

\[
v-aM_l-V_h+2(aP_l-M_l)z+(P_l+aT_h-at)z^2,
\]

\[
-v+V_l+bM_h+2(M_h-bP_h)z+(bt-bT_l-P_h)z^2.
\]

Their minima on a closed parameter interval occur at an endpoint, or at `-c_1/(2c_2)` when `c_2>0` and this point is inside. For `c_2=0` or `c_2<0`, endpoints suffice; a constant polynomial presents no special difficulty. The formulas agree at every atom because both definitions of `A_z(r)` and `B_z(r)` agree when `z=r`. Include `a,b` even if they are not atom locations. Every candidate parameter and slack is rational. The square roots above establish support completeness for real directions; the actual oracle computes none.

The independent review checker implements a sorted-stack envelope and a true prefix scan, rather than repeating the author's all-intersections envelope and repeated atom sums. This supplies a small executable check of the advertised algorithmic structure; it is not a runtime benchmark. The author's own checker appropriately disclaims that it implements the asymptotic envelope routine, at frozen draft lines 647–651.

A strictly violated nonlinear bound yields a valid affine cut by freezing both its active source-line indices and its interval endpoints, including clipping at the rational separating `z`. Keep each source line's original affine expression in `(m,q,w)`. At the incumbent this integral equals `F` or `G`. At any other feasible base point every frozen source line is still below its call maximum, and the integral weight remains nonnegative. Thus the resulting affine right side is globally valid and equals the violated right side at the incumbent. Ties can be resolved arbitrarily among active lines. No differentiation of a changing active envelope is required.

Only the integrals of `(U-Vs)` and `(U-Vs)/s^3` occur. Their antiderivatives use powers and reciprocals, with rational endpoints and no logarithms. The same construction for `psi=x^2` or `psi=1/x` handles a rejected separate lower bound. Elementary bounds and the two upper bounds already are affine. This establishes every rejection case in Theorem 2, not just the two mixed families.

Sorting `2n+2` rational source lines and maintaining the envelope stack costs `O((n+1)log(n+2))` arithmetic/comparison operations. The law, prefix moments, and two scans cost `O(n+1)` more. A source line involves only a constant number of coordinates, so accumulating the affine certificate sparsely also costs `O(n+1)` operations. A dense-vector update for each segment would unnecessarily lose this bound.

For a direct bit-size check, let `B` bound the binary lengths of individual rational input entries. Every source-line intersection and every individual atom moment uses a fixed number of operations on input-size rationals, hence has `O(B)` length. Prefix sums have polynomial length, for example `O((n+1)B+log(n+2))` under a product-denominator bound. A stationary parameter is a ratio of such sums, so it too has polynomial length. Frozen integration uses a fixed number of powers of these parameters and source intersections. Summing `O(n+1)` contributions retains polynomial length. Consequently all intermediate integers, rational cut coefficients, and the output have polynomial encoding; standard rational arithmetic gives polynomial bit complexity. This argument does not make the bit cost independent of denominator growth or input length.

Boundary degeneracy was checked explicitly, not excluded by a strict-feasibility assumption:

- If `q_j=0`, the elementary bounds force `w_j=0`; if `q_j=1`, they force `w_j=m`. The corresponding call lines duplicate `0` or `m-s` and cause no divisions by a leaf mean.
- Parallel lines are deduplicated by intercept before the stack scan. Repeated intersections with zero-length pieces are removed. Slope jumps must use the exterior slopes `-1,0`, so atoms at `a,b` are retained.
- For `m=a` or `m=b`, the only law is the corresponding endpoint mass. The moment bounds already force both anchors. No endpoint-law mixing fraction is used.
- If `mu_*` is already the endpoint law, both moment intervals collapse; the oracle performs comparisons without dividing by their gaps.
- Even when moment intervals do not collapse, attaining either extreme of one anchor forces the matching extreme of the other. For `v=V_*`, the `A_a` inequality and `t>=T_*` force `t=T_*`. For `t=T_*`, use `B_b` and `v>=V_*`. For `v=V_e`, use `B_a`; for `t=T_e`, use `A_b`. These endpoint-family tests rule out inconsistent boundary moments.
- For `n=0`, `mu_*=delta_m`; the algorithm is constant-size. Positivity `a>0` and nondegeneracy `a<b` remain essential assumptions; the statement does not claim a reciprocal hull at zero.

The draft's strength example passes in full. With

\[
(a,b,m,q,w,v,t)=(1,3,2,1/2,5/4,43/10,13/23),
\]

the leaf law is `mu_*=(delta_(3/2)+delta_(5/2))/2`, so the square interval is `[17/4,5]` and the reciprocal interval `[8/15,2/3]`. Both anchor coordinates are strictly inside these intervals, and all elementary leaf inequalities are strict. The law

\[
\mu_0=\frac3{13}\delta_1+\frac{10}{13}\delta_{23/10}
\]

has exactly mean `2`, second moment `43/10`, and reciprocal moment `13/23`. Thus the intersection baseline includes this point even after imposing every scalar-curve cut valid for `(x,x^2,1/x)`.

There is an independent exclusion argument. Set `z=23/10`. The scalar moments satisfy

\[
\int\left[x^2-\frac{529}{100x}
-\left(\frac{28}{5}x-\frac{989}{100}\right)\right]d\mu=0.
\]

The integrand is `(x-z)^2(x-1)/x>=0`, so any scalar law with these moments is supported on `{1,23/10}`. Its mean fixes it as `mu_0`. But then `E[XY]<= (23/10)E[Y]=23/20<5/4`, contradicting the required leaf moment. This proves exclusion without using Theorem 1.

The draft's explicit affine cut is also valid independently of its integral construction:

\[
v-\frac{529}{100}t\ge
\frac{28}{5}m+\frac{154}{625}w-\frac{74}{125}q-\frac{989}{100}.
\]

For `A_(23/10)`, the supporting lines at `3/2` and `5/2` are respectively

\[
\ell_0(x)=\frac{28}{5}x-\frac{989}{100},\qquad
\ell_1(x)=\frac{3654}{625}x-\frac{5241}{500}.
\]

At every graph point, `(1-y)ell_0(x)+y ell_1(x)<=A_z(x)<=x^2-529/(100x)`. Expanding gives exactly the displayed cut. At the example, its right side is `661/500` and its left side `131/100`, a violation of `3/250` as claimed.

One useful refinement is available if the parent wants a witness interior to the entire baseline. The original scalar pair is on its scalar hull's boundary. This is not a defect in the stated strictness claim, which only asserts strict interiority of the two star anchor intervals. To strengthen the example, retain every coordinate except set `v=4301/1000`.

The scalar-pair hull has a classical exact moment description. Reweight by `dnu=dmu/x`; the unnormalized moments of `nu` through degree three are `(t,1,m,v)`. The interval cubic moment cone requires exactly

\[
\begin{pmatrix}1-at&m-a\\m-a&v-am\end{pmatrix}\succeq0,
\qquad
\begin{pmatrix}bt-1&b-m\\b-m&bm-v\end{pmatrix}\succeq0.
\]

Conversely such an interval measure gives a probability law `dmu=x dnu`, so this is a two-way scalar-hull description, including zero determinant cases. It follows from the projective moment framework in He–Liu–Tawarmalani, Section 5.1, locally retained text lines 520–556, and the classical cubic hull written explicitly in `results/shared-variable-term-links.md:167`–177 after homogenization. It is not a new scalar theorem.

At the perturbed point the two determinants are `1/2300` and `523/2875`; their leading diagonal entries are `10/23` and `16/23`. Both matrices are positive definite. The leaf inequalities and both star anchor intervals remain strict. Thus this point is interior to all three baseline factors, while the same cut still has violation `3/250-1/1000=11/1000`. Continuity gives an open neighborhood of baseline points excluded by the joint cut. This refinement is proved arithmetic, not a conjecture or a numerical observation.

The prior-work comparison supports a narrow additional-result claim. The retained manuscript already supplies the least law, all-leaf selection, both single-anchor star hulls, and the frozen-integral certificate method: `paper-convex-order-hulls/sections/05-anchors.tex:55`, `:74`, `:151`, `:274`; `sections/06-separation.tex:19`, `:94`, `:122`. Its Section 8 joint theorem at `sections/08-joint.tex:72` concerns a different compatibility condition, a lower leaf law below a box-generated upper law with one retained convex anchor. It does not impose the present two prescribed nonlinear moments. The final paragraph of `sections/10-discussion.tex:50` expressly identifies additional prescribed scalar coordinates as requiring extra moment information.

Applying the retained one-anchor theorem separately to `x^2` and `1/x` yields only a rectangle in `(v,t)` at fixed base coordinates. Applying it to a convex envelope of a mixed combination gives a necessary bound; the special mean-preserving spreads above are what establish its exactness for that mixed direction. This is the logical addition to the retained theorem. The claimed contribution should retain that distinction.

The plain scalar curve is established prior mathematics. In `literature/papers/he2024-convexification-techniques-for-fractional-programs/fulltext.md:520`–556, Section 5.1, printed pp.18–19, the authors explain simultaneous fractional/power hulls through moment cones and state the projective correspondence. Some displayed formulas are missing from the local extraction; I have not supplied nonexistent extracted text as a quotation. The mathematical specialization above can be verified directly and is consistent with the explicit local cubic hull. Section 6.3, printed pp.28–29, text lines 821–825, explicitly combines a joint reciprocal scalar hull with McCormick relaxation of leaf products. That readable construction is a relaxation, not an exact arbitrary-leaf common-law theorem. This comparison does not exclude an equivalent stronger construction elsewhere in that paper.

The existing repository scalar-curve separator is `research-20260922/curve-hulls/code/curvehull.py:1` and its report at `research-20260922/curve-hulls/report.md:13`, `:149`. Its exposed object is the hull of `(x,f_1(x),...,f_k(x))`; it obtains directions from a sampled semi-infinite LP and certifies constants through interval/curvature bounds. It has no independent leaf-moment coordinates in that object. The draft's witness satisfies the full scalar hull, so no cut valid for that scalar hull alone can exclude it. This is a precise separation from the scalarcurve approach as retained locally; it does not claim superiority over every possible moment lift or over a new extension of that code to conditional leaf laws. I did not run its solver or benchmarks.

The curvature-ratio and tangent-contact ingredients are also established. `notes/shared-variable-terms-literature.md:45`–104 reports Ballerstein's simultaneous univariate hull theory, including monotone curvature-ratio pairs and triples. Its provenance caveat is material: `literature/papers/ballerstein2013-convex-relaxations-for-mixed-integer/paper.md` is explicitly unread, `fulltext: none`, so the thesis theorems were not freshly checked against a retained primary thesis. The author correctly preserves this uncertainty. The local `solver_improvements/oct25/MINLP-implementation-r243/compiled-source-r243/theory/curvature-ratio-global-tangents.md` gives prior one-inflection global tangent constructions; `theory/aggregate-moment-hull.md` supplies a different aggregate moment hull and rational affine cuts, while warning about retained individual coordinates and slicing. Neither inspected note supplies this full arbitrary-leaf two-anchor membership scan. These are specific source comparisons, not evidence that no equivalent result exists.

Broad tractability and representability claims would be weak. The older audit `notes/common-factor-anchor-novelty.md:52` already explains threshold elimination for one anchor. For the present two anchors, an arbitrary graph objective reduces after eliminating each leaf to

\[
\alpha x^2+\beta/x+\gamma x+\sum_j\min(0,\eta_j+\theta_jx)+c.
\]

Sorting the at most `n` leaf thresholds leaves scalar objectives of the form `alpha*x^2+beta/x+A*x+B`; stationary points solve the fixed-degree cubic `2*alpha*x^3+A*x^2-beta=0`. This elementary observation already gives polynomial weak optimization using ordinary fixed-degree algebraic routines. It does not give the draft's exact rational boundary membership or explicit rational cut without root isolation. Also, fixing all leaf endpoint patterns and applying the known scalar moment hull gives an elementary exact disjunctive conic construction with exponentially many patterns. Hence neither joint convexification as a principle, mere SOCP representability, nor generic polynomial weak optimization is the useful novelty claim.

The narrow candidate addition that survives this review is: an explicit original-coordinate hull description and exact rational separator for the combined square/reciprocal star with arbitrary independently bounded leaves, using the retained least law and two piecewise-quadratic scans, with a strict gap against the specified intersection baseline. The scalar hull, positive projective reweighting, classical convex-order join, fractional selection, single-anchor oracle, and frozen-call cut construction are ingredients or prior results. Historical novelty still needs a source comparison that the locally missing Ballerstein primary text and the broad Oh–Wiecek–Yang abstract cannot settle. An unsuccessful local search proves no priority claim.

Practical relevance is plausible but conditional. A positive state or throughput with graph variables for its square, reciprocal, and many factor products fits exactly; linear cuts can be generated with near-linear arithmetic work and without a growing moment matrix in the oracle. This is evidence of an affordable mathematical block separator, not of its occurrence rate or speed in MINLP instances. Both mixed families contain a negative anchor coefficient. If the anchors are merely upward epigraph budgets, increasing the negatively weighted budget invalidates the corresponding inequality; the graph equalities or another justified sign argument are essential. Additional leaf linking, product bounds, an integer common factor, more anchors, or a box-affine upstream scalar law all require additional analysis for exactness. The draft states these limits correctly at frozen lines 496–535. Floating-point publication also needs coefficient-error compensation, especially near zero or narrow intervals; no claim about that conversion was reviewed or implemented.

The targeted verification command actually run was:

```text
python3 research-20261026-joint-convexification/reviews/two-anchors-r1/verify_review.py
```

It passed with exit code 0 in about 0.89 seconds. This standard-library exact `fractions.Fraction` check loads and replays the frozen author checker under a non-main module name, so it does not execute the author's JSON writer or modify the author's directory. The replay exactly matches the frozen results and is retained as `author-replay.json`.

The independent review checks, retained in `review-check-results.json`, passed:

- 84 sorted-stack least laws, compared exactly with the author's all-intersection construction, on five positive intervals and 0–6 leaves. These include deterministic and endpoint mixtures, zero/one leaf means, repeated and complementary lines, and all three signs of a quadratic's leading coefficient.
- 336 linear prefix scans, compared with the reference minima and direct atom slacks; 56 mixed-support tests were strictly violated by independently selected anchor pairs within their separate intervals.
- 504 extracted sparse rational affine certificates, each checked for exact incumbent contact and at 21 rational factor values while maximizing over the entire leaf box analytically at each value. These finite graph checks corroborate, and do not replace, the integral validity proof.
- 280 inconsistent extreme-anchor pairs rejected by the correct mixed family.
- 1,215 scalar cases compared with the exact two-matrix cubic moment criterion, including endpoint means and invalid points outside the moment intervals.
- Exact determinants and the `11/1000` violation for the additional interior-baseline witness.

The author replay also confirms the draft's 441 envelope identity cases, 80 feasible mixtures, 640 atom/integral comparisons, 640 attained-support spreads, original witness and cut, and two interior-stationary regressions. In particular, testing only law atoms and interval endpoints is insufficient; the stationary tests in the draft are necessary. No project-wide or CI result is asserted. Source reconnaissance used read-only `rg`, `rg --files`, `find`, `sed`, `cat`, and `nl`; snapshot creation and hash checks used short inline Python scripts. No solver, conic optimizer, new dependency, or benchmark was invoked.

There is no blocking revision request for this snapshot. Optional improvements are to adopt the fully interior baseline witness, write the uniform complexity as `O((n+1)log(n+2))`, and explicitly mention sparse coefficient accumulation. The current wording already separates the arithmetic theorem from the brute-force author checker and already preserves the main novelty and modeling qualifications. The parent can accept the mathematical result in the stated scope while keeping publication novelty and empirical usefulness open.
