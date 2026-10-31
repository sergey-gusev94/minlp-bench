# First independent whole-claim review: pump head-band cuts

**Recommendation: accept the mathematical validity, source applicability, and stated local strict comparison for the frozen inputs.** This is one complete independent review, not completion of the required two-review gate. I found no mathematical blocker. The candidate contribution is a source-specific application and a stronger-baseline separation certificate. The positivity, moment, matrix-localizing, and pump-cost-cut ingredients are prior methods. Practical effectiveness and external priority remain unresolved.

I reviewed every substantive claim in `directions/pump-head-band-cuts/note.md`, `check_exact.py`, `certificate.json`, and `commands.md`. Paths beginning with `directions/` in this report are relative to `research-20261026-joint-convexification/`; other source paths are relative to the repository root. I did not read either pump-joint review or any parallel review, and I created no child agent. I reconstructed the complete proof, including membership in all three parts of the comparison baseline, rather than treating an executable replay or a component audit as a review.

The four assigned inputs were copied before substantive examination. Their initial SHA-256 values are:

```text
note.md          03851bd6d7ad29d230cf951e7ef45e2b1d444201d4bc5a8d93e54cab4ddef14a
check_exact.py   907fe622241c273423783415169dc71e295bd1017982a1f7928b43ec0f726818
certificate.json ad9431d46e2d175f62f3e57cd22aa8f894f874b7e49bb3aa0c5d81bc106891c2
commands.md      5d379844a4f4ca7a5ee352d580aef24dfb830c327c4193a43adc0775c5f43f06
```

`input-manifest.json` records the paths, sizes, and SHA-256 values of all fourteen reviewed files, including primary PDFs, the literal GAMS model, AGENTS.md, and the cited earlier authored work. `frozen/` preserves their contents. The primary model hash is `114c4c1f23c0e572ad615d970bbc74035c2eb71e437d53babecebdbf9ba9d62a`. `independent_check.py` reads only that frozen tree, imports no author code, and writes only here. Its exact results are in `independent-results.json`. The author's checker was run on a separate mirrored copy in `author-replay/`, so its certificate rewrite did not modify either the original or the frozen certificate. The regenerated certificate was byte-for-byte identical.

**1. Proposition 1 and the monotone-phi proof: valid on the entire stated superlevel domain.** Assume explicitly that delta>0, c>0, t>0, u>0 and tu>=delta. With x=t/c and y=cu/delta, x,y>0 and xy>=1. The identity

\[
\phi'(v)=3v^2-12v+15=3((v-2)^2+1)>0
\]

holds for every real v. Thus y>=1/x implies phi(y)>=phi(1/x). Expanding the sixth power gives

\[
x^3\{\phi(x)+\phi(1/x)\}
=x^6-6x^5+15x^4-20x^3+15x^2-6x+1=(x-1)^6.
\]

Also D_c/c^3=phi(x)+phi(y), with the constant term -20 split as -10-10. These identities prove Proposition 1 without assuming tu=delta. The denominator x^3 is strictly positive. The equality boundary tu=delta is included; on it the expression is exactly (x-1)^6/x^3. For tu>delta, strict monotonicity makes the first comparison strict. The c=0 expression is t^3 and must be handled separately rather than substituted into x=t/c. The proof does not cover arbitrary negative t,u merely because their product is positive, and the note does not claim that extension. Zero t or u is excluded already by delta>0 and the positive branch assumptions. These domain restrictions are essential and are satisfied in the application.

**2. The explicit matrix-localizer identity: correct, with a precise standard-baseline interpretation.** Write k=u/delta. For v=(t-3c,3c^2-c^3k), direct multiplication of

\[
t(t-3c)^2+2(t-3c)(3c^2-c^3k)+k(3c^2-c^3k)^2
+2c^3(tk-1)
\]

gives

\[
t^3-6ct^2+15c^2t-20c^3+15c^4k-6c^5k^2+c^6k^3.
\]

The t*k cross terms cancel. This is exactly D_c. My independent script also verifies the identity as a generic Laurent-polynomial identity in t,u,c,delta, before substituting the application constants. Since t>0 and det(M)=tu/delta-1>=0, M is PSD, including the singular product-equality boundary. Both terms in (3) are nonnegative.

The exact moment-level consequence of this identity is worth stating carefully: the affine-vector localizer of M, **together with** ell[tu/delta-1]>=0, implies ell[D_c]>=0. In the fixed-head comparison the scalar residual is zero by ell[g]=0, since tu/delta-1=g/10. Thus the family is already included in that standard stronger construction. Equation (3) should not be paraphrased as proving containment in an isolated M-localizer after dropping the scalar product row. This is a precision point about the note's prior-method discussion, not a failure of its stated comparison. No containment between the rational N-localizer and M-localizer, or between either representation and the gate-lifted family, follows merely from pointwise equivalence of their domains. The note properly declines such a claim.

**3. The binary off-state lifting: valid, including either sign of beta.** Let F(w)=D_c(w,w). The same representation gives

\[
F'(w)=c^2\phi'(w/c)+(c^4/\delta)\phi'(cw/\delta)>0.
\]

Consequently F(w)>=F(w_L)=beta_c whenever w>=w_L. In the binary off state, t=u=w, so this proves the right side beta_c(1-z)=beta_c. In the on state it is zero and Proposition 1 applies. There is no need to assume beta_c>=0 for the proof. Validity for convex combinations follows because the expanded row is affine in retained moments and z; this does not require applying the nonlinear argument directly at fractional original inputs. The proof establishes this coefficient's validity, not maximality among general liftings or an exact disjunctive hull.

For the numerical application,

```text
beta = 254679074815663151300262414883391 /
       8000000000000000000000000000000 > 0.
```

It is about 31.83488435, consistent with the note. Rational delta,c,w_L give rational beta. At c=0 the separate off-state version is w^3>=w_L^3; division by c remains unnecessary. Binary z is an assumption in the statewise argument; validity of a relaxation row then follows by taking the convex hull of those two states.

**4. All twelve literal pump/period source maps and the unfixed-count/head deduction: valid.** The primary source is `research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`. I checked its binary declarations, gated flow rows e168--e179 and e222--e233, head rows e44--e55, both active-head inequalities e564--e575 and e618--e629, total-flow aliases e75--e80 and balances e516--e521, pressure rows e240--e251, network/station head rows e264--e269 and e282--e287, and squared-loss definitions e720--e731. Relevant source positions include lines 317--339, 565--587, 673--695, 709--803, 1261--1271, 1357--1487, and 1723--1745. Exact equation names are the durable anchors.

In period j, these imply P2=90+level2, P3=103+level3, the intervening network pressure P3+5Q^2, and H_station=P3+5Q^2-P2. Therefore h=13+level3-level2. In the first period the literal fixed bounds x254=4.1 and x266=4 give h=12.9. In the other five periods the relevant even-indexed level2 variables have upper bound 5 and level3 variables lower bound 2. The resulting lower bounds are exactly (12.9,10,10,10,10,10), not an inference from only the initial-period mapping. Source bounds are at lines 2860--2882; speeds x542--x547 have bounds [.7,1] at lines 3110--3115.

For either pump, z=1 makes both big-M inequalities force H_pump=H_station. Flow bounds make q=0 if z=0 and q>=.24 if z=1. They also give nonnegative flow for the other pump. Since Q=q1+q2, Q>=q>=0 and Q^2-q^2>=0. Subtracting 5q^2 from the literal head equation yields

\[
C(q,w)=a w^2+bqw-(d_0+5)q^2=h+5(Q^2-q^2)\ge10
\]

in every on state. In an off state q=0 and C>=.49a=17.1143901026>10. No count, head, equality of active flows, symmetry argument, or flow-root argument is needed. This is a globally valid consequence for each of the twelve blocks of every feasible source-model point, with literal decimal constants interpreted as rationals. It does not assert equivalence to the full source projection.

Completing the square gives

\[
s^2-Rq^2=w^2+2eqw-(d/a)q^2=C/a,
\quad R=d/a+e^2>0.
\]

Hence tu=C/a>=delta. Here e>0, r=sqrt(R)>0, w>=.7 and q>=0 imply t=w+(e+r)q>0. Dividing the positive product by t gives u>0, without assuming it in advance. If the pump is off, q=0 makes t=u=w exactly. Thus the hypotheses of both the unlifted and lifted global cuts hold for all twelve blocks.

I independently tied every coordinate below to its numbered square/cube/product definition and alias, and compared the resulting records with the complete certificate. In each record the ordered coordinates are `(q,w,qw,q2,w2,qw2,q2w,q3,w3)`:

```text
period 1 pump 1 b44: (x362,x542,x147,x926,x986,x766,x767,x927,x987)
period 1 pump 2 b50: (x374,x542,x171,x938,x986,x796,x797,x939,x987)
period 2 pump 1 b45: (x364,x543,x153,x928,x988,x771,x772,x929,x989)
period 2 pump 2 b51: (x376,x543,x175,x940,x988,x801,x802,x941,x989)
period 3 pump 1 b46: (x366,x544,x155,x930,x990,x776,x777,x931,x991)
period 3 pump 2 b52: (x378,x544,x178,x942,x990,x806,x807,x943,x991)
period 4 pump 1 b47: (x368,x545,x160,x932,x992,x781,x782,x933,x993)
period 4 pump 2 b53: (x380,x545,x180,x944,x992,x811,x812,x945,x993)
period 5 pump 1 b48: (x370,x546,x164,x934,x994,x786,x787,x935,x995)
period 5 pump 2 b54: (x382,x546,x184,x946,x994,x816,x817,x947,x995)
period 6 pump 1 b49: (x372,x547,x169,x936,x996,x791,x792,x937,x997)
period 6 pump 2 b55: (x384,x547,x187,x948,x996,x821,x822,x949,x997)
```

Source anchors for those definitions are e900--e947 and e1170--e1235. This audit also checked the twelve cost-cube aliases, twelve gated speed-cube definitions, twelve cost inequalities e684--e695, their identical literal kappa, positive cost-variable declarations, and the twelve identical upper cost bounds 42.066542469172. Thus the local comparison's cost data really apply in later periods as well as the initial period.

The ungated/gated distinction is real. For example e1178 defines x987=w^3 while e1179 defines x765=b44*x987. When b44=0, x765=0 but x987>=.343. Replacing x987 by x765 in the global polynomial would change the off-state row and invalidate the given proof. Conversely, on the active comparison slice z=1 they coincide. Flow-cube x768 aliases x927 by e903; the analogous aliases hold for all twelve pumps. No missing cubic moment or hidden extra moment is needed.

**5. The coefficient ceilings and rational lifted rows: valid.** Linear substitution of t,u produces a polynomial of total degree at most three in q,w. All ten monomials, including the constant, occur in the retained block. For nonnegative q,w every monomial is nonnegative; replacing its coefficient by a larger rational number increases the polynomial pointwise. This remains true for negative coefficients. Therefore Dhat>=D proves both rational rows in (7), with the unchanged beta on the right. It is a pointwise validity argument followed by linearization, not a claim that arbitrary formal moments have nonnegative rounding error without domain constraints.

The certificate's coefficients, in powers of q,w, are exactly:

```text
1       -135/2
w        2989793874319/10000000000
w^2     -5648252085529/10000000000
w^3      972674433473/2000000000
q       -1578988981983/5000000000
qw       3000546113311/2000000000
qw^2    -9972329124553/5000000000
q^2     -10658729007567/10000000000
q^2w     27499668448741/10000000000
q^3     -12526086689373/10000000000
```

The author checks their ceilings with exact quadratic-field comparisons after a floating initial guess. I checked them independently by expanding in the polynomial ring Q[q,w,r], reducing r^2=R, enclosing sqrt(R) in a certified rational dyadic interval of width 2^-160, and verifying that both coefficient endpoints have the same ceiling at scale 10^10. For each coefficient the actual error lies in [0,10^-10), including exact grid coefficients. This also independently reconstructs the algebraic cut value recorded in the certificate. Floating estimates do not decide any retained sign. The fixed-example checker is not a general polynomial-time compiler for arbitrarily scaled algebraic input; no such implementation claim is needed here.

**6. Rational arrow matrix, nine-by-nine localizer, and strict extraction: valid, including singularity.** All coefficients in N are rational because a,b,d and delta are rational. For s>0, R>0, delta>0, its lower diagonal block diag(Rs,delta*s) is positive definite. Its Schur complement is

\[
s-\frac{(Rq)^2}{Rs}-\frac{\delta^2}{\delta s}
=\frac{s^2-Rq^2-\delta}{s}
=\frac{C/a-\delta}{s}\ge0.
\]

This proves N>=0 for all source points. It remains valid on C=10, where the Schur complement vanishes and N is singular. Here s=w+eq>=.7, so no division by zero occurs, including q=0 off state. The excluded degeneracies R=0 or delta=0 are not inputs to this proposition.

For b=(1,q,w), the pointwise matrix N tensor bb^T is PSD: its quadratic form at a nine-vector V is f(q,w)^T N(q,w)f(q,w), where each f_i is the affine function whose three coefficients are the corresponding block of V. Integrating against any actual source-point distribution preserves PSD. Each entry is a polynomial of degree at most three before applying ell; hence all entries and each fixed V row are affine expressions in the existing retained coordinates. This proof works for correlated q,w and does not assume that an arbitrary candidate already has a physical representing law.

For completeness, the rational strict-certificate argument can be made constructive without eigenvalues. Let A be a rational symmetric matrix. A negative diagonal gives a unit-vector certificate. If A_ii=0 and b=A_ij!=0, set v_j=1, v_i=-(A_jj+1)/(2b), and all other entries to zero. Then v^T A v=-1 exactly. Otherwise every zero diagonal has a zero row and column and can be removed without changing PSD. If anything remains, choose a positive diagonal pivot a and partition the matrix as [[a,b^T],[b,C]]. The quadratic form is

\[
a(x+b^Ty/a)^2+y^T(C-bb^T/a)y.
\]

Recursing on the Schur complement either proves PSD or produces rational y with a negative value; x=-b^Ty/a lifts it to a strict certificate for A. A zero or singular terminal matrix is accepted as PSD rather than requiring a false strict-positive-pivot condition. This proves correctness in all cases claimed by Proposition 2, not just nonsingular candidates.

With matrix order fixed at nine there are at most nine stages and a constant number of rational operations. Intermediate numerators and denominators have polynomial bit length in the candidate's rational encoding length; equivalently the fixed-size Schur-complement entries can be expressed by ratios of fixed-order minors. The lifted vector therefore has polynomial encoding length and gives a rational affine row whose candidate value is strictly negative. This is an exact finite-matrix separation statement. It is not a polynomial-time procedure for optimizing over the physical moment hull or for exact SDP optimization. It assumes rational candidate coordinates and the fixed rational model coefficients; an ordinary floating solver candidate must first be given a specified rational encoding if this guarantee is invoked.

My script implemented this elimination and obtained an exact negative direction for the witness's L. It also checked singular PSD, the all-zero matrix, zero-diagonal/off-diagonal indefiniteness, a positive-pivot case leading to a zero-diagonal obstruction, singular indefiniteness, and a negative diagonal. The six checks support the implementation; the preceding congruence proof establishes the general claim. Large rational intermediate coefficients are possible and do not imply good numerical conditioning.

**7. The exact bare input curve and sharp coordinate rectangle: valid.** This is the local comparison slice with one active pump, the other flow zero, and h=10, so Q=q and g=C-10=0. The local source level box permits h=10 in later periods by level2=5 and level3=2. This establishes admissibility of the head slice within that local box; it does not prove the existence of a full-network trajectory attaining it. No global feasibility is used in the comparison.

Since w+eq>0, solving the quadratic head equation selects precisely

\[
w=f(q)=-eq+\sqrt{Rq^2+\delta}.
\]

The other square-root branch has negative w and is outside the source box. Differentiating gives f'=-e+Rq/sqrt(Rq^2+delta) and f''=R*delta/(Rq^2+delta)^(3/2)>0. At q=.24, positivity of f' follows from the exact inequality R(R-e^2)(.24)^2>e^2*delta; both sides of the unsquared comparison are positive. Since f''>0, f' stays positive throughout [.24,.58]. Thus the curve meets w=.7 at a unique q_L and has maximal speed f(.58). The upper source speed bound 1 is inactive on this curve, as f(.58)<.95647<1.

The exact sign tests are g(.33255,.7)>0>g(.33256,.7) and g(.58,.95646)<0<g(.58,.95647). Positive w+eq makes these the required comparisons with the positive curve. Consequently

\[
.33255<q_L<.33256,\qquad .95646<f(.58)<.95647,
\]

and the sharp coordinate rectangle is [q_L,.58] times [.7,f(.58)]. Its two algebraic endpoints need not be rounded away: the rational brackets suffice to place all six atoms strictly within the flow endpoints and below the speed upper endpoint. Some atoms lie on w=.7, which is an allowed closed boundary. These are sharp bounds for the bare input curve, not a claim about global network bounds or a cost-aware physical moment hull.

**8. Six-atom membership in the entire joint box cubic/bounded-power hull, and all affine head multipliers: valid exactly.** The atoms are those in note (11). I solved the six-by-six system independently by permutation determinants and Cramer's rule, rather than importing the author's Gaussian elimination. Its determinant is

```text
1257683665421235409045712533052269171434558022785149 /
79101562500000000000000000000000000000000000000000000000 != 0.
```

The unique probabilities are:

```text
137218019933391595028170455343416148243384457719 /
2216910832776149574143317792931932482201304574375

229238313761393152119687076446395507513269707876 /
1092843368269932888662198912008699110944305071875

15959669219330006116495850003660043155207872 /
33755779714901401966399966394091092229939925

6047752149764038633363029939627723691595006499 /
77591879147165235095016122752617636877045660103125

193578709127864949284521793732970182298634948 /
843894492872535049159999159852277305748498125

22006540325671579296355232133594570909845829 /
843894492872535049159999159852277305748498125
```

Every numerator and denominator is positive; their sum is exactly one. The weights are approximately (.06189605,.20976319,.47279812,.0000779431,.22938734,.02607736). The small fourth weight must not be rounded to zero in an exact reconstruction. All ten moments are obtained from this one law, ell[q^i w^j]=sum_k weight_k q_k^i w_k^j, i+j<=3, with ell[1]=1.

To make the first baseline component unambiguous, take the convex hull of tuples consisting of the complete cubic monomial graph and gamma, subject pointwise to the sharp rectangle, 0<=gamma<=Gmax, and kappa*gamma>=p(q,w). This is at least as strong as imposing those cost inequalities only after averaging. The six atoms themselves belong to that pre-head set: their exact powers are those in certificate.json, with approximate values (4.8949618709,4.8895443994,6.8367225868,2.5197669980,10.6601552272,10.6006153584). Each is nonnegative and at most kappa*Gmax. Choose gamma_k=p(q_k,w_k)/kappa. This makes every atom satisfy the cap and epigraph. Their convex combination therefore belongs to the **entire** joint graph/power hull, regardless of whether any finite box-moment description is complete. Its mean gamma is the corresponding weighted sum. This is stronger evidence than checking selected scalar or RLT inequalities.

The same law satisfies exactly ell[g]=ell[qg]=ell[wg]=0 and has means ell[q]=11/25, ell[w]=2019/2500. Therefore for every affine a0+a1*q+a2*w, ell[(a0+a1*q+a2*w)g]=0. These are all affine equality multipliers, with no omitted constant multiplier. They do not mean g(q_k,w_k)=0 atomwise, which would be a much stronger condition. There is no division by a residual or numerical tolerance in these equalities.

**9. Membership in the exact bare two-dimensional input-curve hull: valid, using a separate law.** Let qbar=11/25 and wbar=2019/2500. The exact evaluation

\[
g(qbar,wbar)=68749914435457/312500000000000>0
\]

implies wbar>f(qbar), because wbar+e*qbar>0. For the upper boundary, the rational lower secant in note (13) exceeds wbar by exactly

\[
580949/154650000>0.
\]

For fixed interior qbar and right endpoint U=.58, the secant height .7+(H-.7)(qbar-L)/(U-L) increases with H and decreases with L: its derivative in L is (H-.7)(qbar-U)/(U-L)^2<0. Replacing the true q_L by its larger rational bracket .33256 and the true H=f(.58) by its smaller bracket .95646 therefore decreases the secant. This proves that wbar is strictly below the actual endpoint secant, not just below an unrelated rational line.

Here is the complete input-hull argument. Any law on the graph of a continuous convex f has its mean height at least f(mean q) by Jensen and at most the endpoint secant by pointwise domination of f by that affine line. Conversely, at any prescribed interior qbar, the Dirac law at (qbar,f(qbar)) attains the lower height. The endpoint law with masses (U-qbar)/(U-L) and (qbar-L)/(U-L) attains the upper height at the same qbar. Mixing those two laws attains every intermediate height, including wbar. This proves necessity and sufficiency for the exact two-dimensional hull, including its boundary cases; the particular mean is strictly interior in both comparisons.

This realizing law need not have the cubic moments or costs of the six-atom law. The third component of B constrains only the same two first moments and is explicitly the bare input hull, so separate realizing laws are permitted. Requiring a common curve-supported law for all cubic moments, or imposing the cost-aware physical curve/power moment hull, would change B and would reject any violation of a valid physical-moment row. The stated baseline contains neither requirement. This distinction is central to the comparison and is handled correctly in the note.

**10. Both strict gaps and all eight earlier head-band RLT rows: valid.** Evaluating the ten rounded coefficients against the moments gives exactly

```text
-547732227834749620562731678776138112873883247192381273013 /
 2736955112019032591870267545466845315941075000000000000000000
```

or about -0.00020012466606757442. The excess of the positive violation over 1/5000 is

```text
341205430943102188678169682769049685668247192381273013 /
2736955112019032591870267545466845315941075000000000000000000 > 0.
```

Thus note (14) is exact, even though the strict margin beyond the requested threshold is relatively small. The unrounded algebraic value is about -0.00020012482138983702, consistent with the reported floating discovery objective -0.0002001248. The difference is the upward coefficient rounding; it is not an unexplained discrepancy.

In the specified block ordering, V=(496,701,-1000,-391,-738,890,-241,195,192) defines three affine functions on (1,q,w). I formed N symbolically with rational coefficients, formed L by applying the reconstructed moments, and separately expanded f^T N f. Both evaluations agree exactly with the certificate's value

```text
-1418639976309915762829386484589578564476314958888979941914643807716143488536437 /
 1457718712098739669880883365818085398873928456359629994167519052517947500000000
```

which is about -0.973191854186628 and strictly below -9/10. No negative floating eigenvalue is used as proof. The rational polynomial coefficients obtained by expanding this already claimed V row are preserved in `independent-results.json`; they are a verification representation of the existing claim, not a proposed additional result.

Because ell[g] and all affine g multipliers vanish, the four lower-band rows ell[g*slack] vanish for slack in {q-.24,.58-q,w-.7,1-w}. The corresponding upper-band rows for [10,16.5] are ell[(6.5-g)*slack]=6.5*ell[slack]. In that order the four values are exactly 13/10,91/100,3497/5000,6253/5000, all positive. The same reasoning works if the sharp rectangle's affine slacks are used instead. These are precisely the rows in `directions/pump-moment-hull/note.md`, Theorem 4, equation (13), specialized to the one-active-pump branch. Thus ordinary affine head multipliers and those earlier eight head-band rows do not explain away the example.

Combining claims 8 and 9 proves membership in every part of B simultaneously. Combining claims 1--6 with either negative evaluation proves that adding the corresponding globally valid cut strictly shrinks B. The witness is distinct from the earlier four-atom initial-head/two-active example: here d=d0+5, h=10, six positive atoms are used, and the exact bare input hull and sharp coordinate rectangle are explicitly included. No part of this argument claims the witness extends to all network rows.

**11. Existing ingredients, meaningful contribution, executable evidence, and historical claims: properly bounded.** The primary retained prior sources support the note's conservative attribution:

- `literature/papers/he2024-convexification-techniques-for-fractional-programs/original.pdf`, Section 5.1, printed pp.18--19: interval moment PSD descriptions, homogenization, Corollary 5, Lemma 3 and Proposition 4. The corresponding fulltext is at lines 520--580. The PDF was inspected because some displayed formulas are missing in the Markdown extraction. This establishes substantial prior moment/projective machinery; it is not evidence that the present pump-specific strict comparison was previously proved there.
- `literature/papers/huang2019-optimal-operation-of-water-supply/original.pdf`, Chapter 5, Algorithms 5.2 and 5.3 on printed pp.120--121; equation (5.23), the n9p3a11 discussion, and Example 5.41 on pp.122--123; Table 5.1 and computational discussion on pp.125--127 in the retained fulltext. Fulltext lines 3696--3866 contain the cited passage. The PDF pages are ten higher than the printed numbers. These are existing bivariate cubic pump-cost supporting cuts for this network, not new work in the candidate. Example 5.41 itself uses a different pump polynomial and [.85,1] by [.4,.7] box; its numerical hyperplanes are not station-D cuts. The containment statement is about valid box-domain supporting cuts for the same local polynomial and box: every atom in baseline component 1 satisfies each such valid affine row, so its mixture does too.
- `results/shared-variable-term-links.md`, especially lines 167--198 and its limitations, already treats the classical scalar cubic hull and records qualified computational observations. This review does not rerun or independently validate those solver experiments.
- `paper-open-minlplib/sections/B8-waterno2.tex`, lines 12--49 and the station-D/count deductions around lines 170--181, supplies earlier network semantics and operating-count work. The present global C>=10 consequence was checked directly from GAMS and does not depend on accepting that manuscript's broader computational claims.
- `directions/pump-moment-hull/note.md`, Theorem 1 and Theorem 4, and `directions/pump-cubic-ideal-followup/note.md`, Sections 1--3, already supply physical-fiber moment machinery, eight ordinary head-band RLT rows, and a weaker fixed-head/box comparison. I read their relevant authored statements, not their verdict files. This review does not count their reviews toward the new result.

Accordingly the meaningful demonstrated increment is the unfixed-count/unfixed-head source deduction for all twelve blocks, its specialization to rational cuts in already stored cubic coordinates, and the strict certificate against the sharper, explicitly stated baseline. These are useful structural facts to retain for subsequent solver research. They do not establish a new positivity theorem, a new general moment theorem, or an externally novel relaxation principle. Even a repository-only failure to locate an equivalent application cannot settle external priority.

The author checker uses standard-library modules only, reads the single literal GAMS file, and writes only its adjacent certificate. Its exact execution replay passed with `source_checks=146`; this count is the checker’s recorded list of literal checks, not a count of independent proofs. The full regenerated JSON equals the frozen JSON, including all twelve maps, six weights, power values, beta, algebraic coefficients/value, rational ceilings/value, integer V and its exact value. My independent reconstruction agrees on those mathematical fields by a separate determinant solver, a separate algebraic expansion/ceiling method, and extra literal cost/gate/alias checks. The finite matrices, atoms and source data are exactly the stated example; they do not establish general hull completeness.

`commands.md` accurately distinguishes the exact check from independent proof review and says the LP/eigenvector computations were discovery only. All six atoms are exactly on the reported 101-by-101 rational discovery grid, and their unrounded objective agrees with the reported approximate value. I did not rerun SciPy, a discovery LP, or a floating eigendecomposition. The supplied four files do not contain raw historical discovery logs, so the exact history of the parent’s runs, failed coarse-grid searches, elapsed times, and absence of past installations/network access is not independently certified by this review. None is needed for the exact result. Claims about prior failed searches are not mathematical impossibility results. My own work used no external access, downloads, installations, solver integration, commits, project-wide verification or CI inspection.

**12. Corrections, limits, and final recommendation.** No mandatory mathematical correction is required for the frozen note as scoped. Two wording precisions would make future summaries harder to overstate: retain the scalar product row when describing the stronger baseline implied by identity (3), and describe h=10 as permitted by the local later-period level box rather than asserting a globally attainable network trajectory. Those are the interpretations used above and are consistent with the note's explicit limits.

The finite certificate proves strict local relaxation improvement, and the fixed-size rational separation proof establishes the claimed bit complexity under rational representation assumptions. It does not establish normalized cut efficacy, favorable conditioning, model-level bound improvements, practical speed, complete head-band hulls, containment between the different matrix representations, cost-aware physical moment-hull strength, or feasibility in the full network relaxation. The integer V scaling makes its raw violation especially unsuitable for comparing efficacy with the cubic row.

I recommend retaining this candidate as **passed by the first complete independent review**, pending the second independent whole-claim review of the same frozen inputs. This report introduces no additional research claim for promotion. Any new result proposed from these checks or any broader interpretation would require the user's separate two-other-reviewer gate. Actual targeted commands and their results are recorded in this directory's `commands.md`; none are CI results.
