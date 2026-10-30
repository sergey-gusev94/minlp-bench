# Independent whole-claim review: ordered pump anchor strength

Reviewed package: `research-20261026-joint-convexification/directions/pump-order-anchor-strength/`, including the entire note, manifest, exact checker and results, discovery scripts, and all named inputs. The reviewed note has SHA-256 `a2b9f4acad8f9e4fa90293e230bf55106e07d7c3a6da0baaec08c871256827aa`. Reviewer workspace: `research-20261026-joint-convexification/reviews/pump-order-strength-first-r1/`. Date: 26 October 2026.

**Whole-claim mathematical verdict: PASS.** The displayed row is redundant under the declared strong linear baseline; the selectable-contact family can strengthen that baseline; one additional classical quadratic gap localizer dominates the entire family; and that localizer still gives a strict relaxation of the exact ordered-pair hull. Both strict comparisons survive projection to retained source coordinates. The exact examples, all single-gate branch laws, shared coordinates, source bounds, and rational margins check out. There is no mathematical blocker requiring an author correction.

This is a useful negative screening result for this local direction. It is not evidence for a new major relaxation method, general novelty, full-network feasibility of either example, or a runtime benefit. This review supplies one independent whole-claim pass; it does not substitute for the other required reviewer or the parent's closeout.

## 1. Independence, input freeze, and review scope

I reconstructed the complete mathematical argument and both examples from the frozen author package and original primary sources before reading the assigned audit, parent note, or any prior review verdict. The independent phase included the exactness proof of the cubic cone, all baseline definitions, both redundancy proofs, both strict examples, all projection arguments, endpoints and zero masses, and encoding assumptions. Its proof text and exact checks were locked before the later dependency comparison; the lock and manifests are in this directory.

`input-manifest.json` records 18 frozen files: the nine named inputs, seven author artifacts, author manifest, and assignment brief. All 16 author-listed hashes matched when frozen. Four additional primary files (both original PDFs and their metadata) are frozen under `frozen/` and hashed in `additional-primary-manifest.json`. The assigned dependency hashes match:

- `audits/cardinality-native-applications/report.md`: `8b6e1fef46586525ff3c410c4cf6e3eb81e265b490efaff9247e4a67a5f06abc`.
- `directions/pump-cardinality-transfer/note.md`: `b9def7c816121a0cf7fe6c1293afbf1cbacb1d976e0ac43e0d18f7113a041c83`.

Those two relative paths are under `research-20261026-joint-convexification/`. Freezing a dependency did not entail reading its verdict before the reconstruction. The original GAMS source hash is `114c4c1f23c0e572ad615d970bbc74035c2eb71e437d53babecebdbf9ba9d62a`. No file outside the assigned review directory was written. No child agent, external browsing, download, installation, solver run, commit, CI query, or project-wide check was used.

The mathematical scope is the whole new package, not only row (7) or the source mapping. The package's old dependencies are not re-promoted by this review. No new independent research result is proposed here; the additional calculations below are review certificates for the submitted claims. Any later promotion of a genuinely new claim would still require two other reviewers.

## 2. Literal source mapping and the true local graph — PASS

The original source is `research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`. I read the actual declarations, equations, bounds, and every occurrence of the retained variables in the frozen copy, rather than accepting an audit's paraphrase. The mapping is

\[
w=x524,\quad B=x950,\quad C=x951,\quad
(q_1,q_2,q_3)=(b2,b8,b14),\quad
(P_1,P_2,P_3)=(x555,x585,x615),\quad l=3/5.
\]

The exact primary locators are:

| Original locator | Literal fact used |
| --- | --- |
| Binary declaration, line 122 | `b2,b8,b14` are binary. |
| e450, line 1129 | `-0.4*b2+x524 <= 0.6`. |
| e474/e480, lines 1177/1189 | `b2>=b8>=b14`. Both local order rows matter. |
| e954/e959, lines 2191/2201 | `x950=sqr(x524)` and `x951=POWER(x524,3)`. |
| e960/e961/e962, lines 2203/2205/2207 | `x555=b2*x951`, `x585=b8*x951`, `x615=b14*x951`. |
| Bounds, line 3092 | `x524.lo=0.6; x524.up=1`. |
| Bounds, lines 3302–3303 | `x950 in [0.36,1]`, `x951 in [0.216,1]`. |

The decimals are exact rationals: `0.6=3/5`, `0.36=9/25`, `0.216=27/125`, and `0.4=2/5`. The three P variables occur in the general variable declaration, are absent from the positive-variable declaration, and have no explicit `.lo`, `.up`, or `.fx` assignment. Their nonnegative bounds follow from the product graph, not an invented source annotation.

Thus the declared local graph S is precisely the graph of `B=w²`, `C=w³`, `P_i=q_i C` on `[l,1]`, with ordered binary states `000,100,110,111` and `w<=l+(1-l)q1`. These retained source restrictions are all included. Other source equations involving flow, head, energy, other periods, and network variables are deliberately omitted. For example, e948–e953, e955–e958, and the cost equations e642/e648/e654 involve omitted coordinates. Every full-model feasible projection lies in S; the reverse inclusion is neither established nor claimed. The examples are points of convex relaxations of S, not graph points or full-network solutions.

The most consequential source fact is that `q1=0` forces `w=l`. For every mixture of S,

\[
M-Y_1=(1-q_1)(1,l,l^2,l^3),\qquad C-P_1=l^3(1-q_1).
\]

An offspeed upper bound alone is insufficient for the later proof unless the branch's complete moments are fixed in this way. The retained object is a **graph hull**. B cannot be enlarged freely as in an epigraph formulation. S is a compact finite union of graph pieces, hence its finite-dimensional convex hull is compact and closed.

## 3. Cubic cone and all exact single-gate hulls — PASS

For `y=(y0,y1,y2,y3)`, let

\[
H_0(y)=\begin{pmatrix}y_0&y_1\\y_1&y_2\end{pmatrix},\quad
H_1(y)=\begin{pmatrix}y_1&y_2\\y_2&y_3\end{pmatrix},\quad
L=H_1-lH_0,\quad U=H_0-H_1.
\]

The submitted `K={y:y0>=0,L(y)⪰0,U(y)⪰0}` is exactly the homogeneous cone of moments through degree three of finite nonnegative measures on `[l,1]`. Here is a reconstruction including every rank case.

A nonnegative measure makes L and U the integrals of `(w-l)(1,w)(1,w)'` and `(1-w)(1,w)(1,w)'`; necessity follows. Conversely, `(L+U)/(1-l)=H0⪰0`. If `y0=0`, PSD of H0 forces `y1=0`. The first diagonal of L is then zero, so PSD forces its off-diagonal `y2` to zero. The remaining diagonals `y3` and `-y3` force `y3=0`. The zero measure attains y.

If `y0>0` and H0 has rank one, set `r=y1/y0`; then `y2=y0 r²`. Its kernel contains `(-r,1)`. L and U are PSD and their sum vanishes on that vector, so both annihilate it. Their lower components yield `y3=r y2`. The upper diagonal inequalities give `l<=r<=1`. The measure `y0 δ_r` attains y, including `r=l` and `r=1`.

If H0 is positive definite, equip `R²` with inner product `a'H0 b`, and set `T=H0^{-1}H1`. T is self-adjoint in this inner product, `l I<=T<=I` as quadratic forms, and `T e0=e1`. Its spectral measure at e0 is nonnegative, supported on its at most two eigenvalues in `[l,1]`. Its moments of degrees zero to three are `y0,y1,y2,y3`: the second moment is `<Te0,Te0>=y2`; the third is `<e1,T e1>=y3`. This proves sufficiency, finite attainment, and all zero-mass assertions. General rational moment data need not have rational spectral atoms; no such general rational-atom claim is needed.

The baseline's total vector is `M=(1,w,B,C)`. Each single-gate on vector is `Yi=(qi,Ai,Hi,Pi)`. Every occurrence of M is the same vector. Every occurrence of a particular Ai or Hi is also the same auxiliary variable, including in different state differences; gate i does not share Ai or Hi with another gate. The constraints are `Yi in K`, `M-Yi in K` for all three i, `M in K`, and the fixed first-off equality above. Each branch has an attaining interval law by the cone theorem; assigning its gate label constructs exactly that single-gate graph hull. Conversely, conditioning a graph mixture gives these moments. Gate 1's off law is restricted to l; the other gates' off laws need not be.

These separately attainable laws have a common total **moment vector**, not necessarily a common measure or a simultaneous ordered joint law. Assuming a shared distribution would illegitimately strengthen the baseline. Keeping Ai and Hi as genuine shared coordinates of each Yi also avoids the opposite error of using incompatible independent extensions in different certificates. M is redundant once one complete split is present, but retaining it is harmless. All branch masses are in `[0,1]`, and the moment theorem bounds every branch moment. Thus all declared lifts and their projections are compact; no unbounded-projection closure issue is hidden.

## 4. Strong baseline, all retained rows, and exact disjunction — PASS

Define `D0=M-Y1`, `D1=Y1-Y2`, `D2=Y2-Y3`, `D3=Y3`. At a true graph law these are state moments for `000,100,110,111`. In the relaxation they are formal differences and need not lie in K.

For each D, B_R requires nonnegative mass and the four coefficient pairings with

\[
(1-w)^3,\quad(w-l)(1-w)^2,\quad(w-l)^2(1-w),\quad(w-l)^3.
\]

I independently expanded all four coefficients; they agree with Section 3 of the note. There are no binomial factors in the definition of these beta values. Normalizing the interval to `[0,1]` would introduce a common positive factor `(1-l)^{-3}`, not change signs or the stated unnormalized rational beta values.

Every interval product `(w-l)^a(1-w)^b` with `a+b<=3` is a nonnegative linear combination of these four cubics. Multiply it by

\[
\frac{((w-l)+(1-w))^{3-a-b}}{(1-l)^{3-a-b}}=1
\]

and expand. This covers all ten such products. It does **not** assert all affine RLT on arbitrary nonlinear carriers. In addition, the defined B_R explicitly retains speed, square and cube bounds, all adjacent moment-order bounds, `1>=q1>=q2>=q3>=0`, and offspeed. Each of the two examples passes all of them in the independent checker. The exact on/off K splits imply all four McCormick inequalities for gate times `w`, `B`, or `C` using the actual lower bounds `l,l²,l³`. In particular zero is not substituted for the positive lower bounds on B and C.

If gate-pair coordinates are retained, their values are forced by order: `Gij=q_max(i,j)`, including `Gii=qi`. All their Boolean McCormick inequalities hold. The common gate-only matrix including the constant coordinate is

\[
\sum_{j=0}^{3} d_{j0}v_jv_j',\qquad
v_j=(1,000),(1,100),(1,110),(1,111),
\]

so it is PSD. I verified this common Gram decomposition for both examples. It is not a completed Shor matrix for `(w,B,C,Pi)`; the package correctly makes no assertion about products such as `BC`, `C²`, or `PiPj`.

B_Q adds only `Q(D1)=H0(D1)⪰0`, a standard quadratic localizer for `(q1-q2)(a+bw)²>=0`. Its entries already exist in the lift. Relative to the submitted exact single-gate baseline it costs one additional 2-by-2 PSD/rotated SOC constraint and no variables. Neither this cone nor the terminology of localizers is new.

For comparison, `Dj in K` for all four states with fixed D0 gives the exact local four-state hull. Necessity is conditioning. For sufficiency, take an attaining law from each state cone and assign it that state's binary label. The fixed D0 law ensures offspeed on state 000, all other states permit any speed in `[l,1]`, and summing gives all retained coordinates. Zero masses have zero moment vectors. This constructs an actual finite joint graph mixture and proves exactness and closure. The exact pair version simply uses D0,D1,Y2. The four-state model dominates B_Q because a genuine nonnegative D1 law has Q(D1) PSD. It is an existing benchmark, and may cost less overall than maintaining all separate gate splits; the incremental one-cone statement is not a global minimality claim.

## 5. Displayed cut: full redundancy certificate — PASS

For positive r define

\[
T_r(w)=r^2/3+2w^3/(3r),\qquad
F_r(y)=r^2y_0/3+2y_3/(3r)-y_2.
\]

In the power coordinate `z=w³`, the anchor `-z^{2/3}` is convex on the positive interval. Its tangent at `z=r³` gives `B<=T_r(w)`. Direct expansion, independent of that interpretation, gives

\[
T_r(w)-w^2=\frac{(w-r)^2(2w+r)}{3r}. \tag{A}
\]

Since `w>=3/5` and `r>0`, the factor multiplying `(w-r)²` is strictly positive. A genuine nonzero interval law has zero F residual exactly when concentrated at r. Hence `Fr>=0` on K.

The displayed row is

\[
B\le \frac3{25}+\frac{10}{9}C+\frac{16}{75}q_1-\frac49P_1
-\frac3{25}q_2+\frac16P_2.
\]

Its right side minus B is exactly `F_l(D0)+F_1(D1)+F_(4/5)(Y2)` with the submitted coefficients, before eliminating any moments. `F_l(D0)=0` by the fixed first-off law. `F_(4/5)(Y2)>=0` follows from the exact gate-2 on cone. Finally,

\[
T_1(w)-w^2=\frac{11}{6}(1-w)^3+
\frac52(w-3/5)(1-w)^2.
\]

Therefore `F1(D1)=(11/6) beta10+(5/2) beta11>=0`. This proves redundancy using exactly the two stated ordered-gap cubic RLT rows plus the fixed off law and gate-2 on hull. No full pair hull, third-gate compatibility, or numerical optimization is used. All auxiliary square moments cancel in the final source row. The general-contact family is a separate claim; this endpoint certificate alone would not settle it.

## 6. Entire selectable-contact family and the quadratic screen — PASS

For all `r0,r1,r2 in [l,1]`, the proposed family is

\[
B\le \frac{r_0^2}{3}(1-q_1)+\frac{2}{3r_0}(C-P_1)
+\frac{r_1^2}{3}(q_1-q_2)+\frac{2}{3r_1}(P_1-P_2)
+\frac{r_2^2}{3}q_2+\frac{2}{3r_2}P_2. \tag{B}
\]

At states 00,10,11 of the first two ordered gates, this is exactly the applicable tangent in (A). Equivalently its residual is

\[
F_{r_0}(D_0)+F_{r_1}(D_1)+F_{r_2}(Y_2). \tag{C}
\]

This identity holds for any common formal lift, not only a true joint law. It proves graph-hull validity by conditioning. It is conventional disjunctive tangent summation.

The first term is `(1-q1)(T_r0(l)-l²)`. It is nonnegative and vanishes for `r0=l`, which therefore gives a dominating choice. Substituting the exact off identity reduces the first branch contribution to `l²(1-q1)`. The submitted displayed row uses `(r0,r1,r2)=(3/5,1,4/5)`. If `r1=r2`, the other terms combine into a single exact first-gate on tangent, so a common contact needs no gap consistency.

The decisive inheritance calculation uses the **same** M, Y1, and Y2:

\[
L(D_1)=L((M-Y_2)-(M-Y_1))=L(M-Y_2)\succeq0,
\]

because `M-Y1=(1-q1)(1,l,l²,l³)` and L annihilates that entire endpoint moment vector. This is why having the first off branch fixed at the actual lower endpoint is crucial. A generic off law would yield a difference of PSD matrices, with no PSD conclusion; even a fixed interior atom generally has nonzero L. The quadratic order cone alone is not the proof.

Set `a_r=(-r,1)'`. Direct expansion, with l and r treated as parameters, yields

\[
3r F_r(d)=a_r'\{2L(d)+(2l+r)Q(d)\}a_r. \tag{D}
\]

For `d=D1`, inherited L and the added Q are PSD and `2l+r>0`. Thus `Fr(D1)>=0` for every positive r, and in particular for the entire specified interval of selectable contacts. The D0 and Y2 terms in (C) are nonnegative from their actual laws. This proves B_Q dominates **all** rows (B) in one argument. No finite parameter grid, pair-law assumption, or full disjunction is needed. The dependence on positive contacts and the source's positive l is explicit; no singular `r=0`, negative contact, collapsed interval, or arbitrary offspeed extension is claimed.

## 7. First rational example and strict source-coordinate strength — PASS

I reconstructed all moments from unnormalized weights, using rational arithmetic independently of `check.py`:

| Branch | Attaining law |
| --- | --- |
| Gate 1 off | `(7/20) δ_(3/5)` |
| Gate 1 on | `(14/25) δ_(3/4)+(9/100) δ_1` |
| Gate 2 on | `(7/25) δ_(9/10)` |
| Gate 2 off | `(18/25) δ_(13/20)` |
| Gate 3 on/off | Zero / the total gate-1 law |

Every mass is nonnegative; the first split masses are `7/20+13/20=1`, and the second are `7/25+18/25=1`. All speeds are in the printed box. The two different total distributions agree through degree three:

\[
\begin{aligned}
M&=(1,18/25,531/1000,8037/20000),\\
Y_1&=(13/20,51/100,81/200,261/800),\\
Y_2&=(7/25,63/250,567/2500,5103/25000),\quad Y_3=0,\\
D_1&=(37/100,129/500,891/5000,12213/100000).
\end{aligned}
\]

The attaining laws certify every scalar and single-gate cone, including both branches of the zero third gate. Sharing M through all four coordinates is exact. They do not certify a single simultaneous ordered joint law, which is intentionally absent from the baseline.

The four D1 cubic beta values are `(847,441,63,9)/100000`. D0, D2=Y2, and D3=0 have actual nonnegative laws. I additionally checked all declared state mass bounds, speed/square/cube bounds, moment-order bounds, all four McCormick inequalities for every gate and each of `w,B,C`, offspeed, gate order, all gate-pair equations and Boolean rows, and the gate-only Gram decomposition. In particular `18/25<=43/50`, so offspeed holds, and the actual positive lower bounds on B and C hold. Thus this is a complete witness in the declared B_R, not a witness for a weaker component baseline.

Contacts `(r1,r2)=(7/10,9/10)`, with the first contact l, reduce to

\[
B\le \frac9{25}-\frac{59}{300}q_1+\frac8{75}q_2
+\frac{20}{21}P_1-\frac{40}{189}P_2.
\]

Independent exact substitution gives `B-RHS=61/42000>0`. The original displayed row instead has slack `2219/75000>0` at this point, consistent with its redundancy. These are unscaled margins in the stated source coordinates, not normalized solver violations or tolerances.

The shown lift has `det Q(D1)=-63/100000` and `(-7/10,1) Q(D1) (-7/10,1)'=-17/10000`. These values correctly diagnose missing quadratic gap consistency, but a single failed lift would not by itself rule out another lift of the same source point. The stronger conclusion follows because the violated family row is expressed **only** in retained source coordinates and (D) proves that row for **every** B_Q completion. Therefore no alternative Ai,Hi choices can rescue this source point in B_Q. This establishes strict source-coordinate strengthening of B_R by at least one family row, and also a strict B_R/B_Q distinction, without assuming uniqueness of the first example's auxiliary moments.

## 8. Second example: quadratic screen remains weaker than exact pair hull — PASS

The second attaining laws are:

| Branch | Attaining law |
| --- | --- |
| Gate 1 off | `(1/50) δ_(3/5)` |
| Gate 1 on | `(19/50) δ_(3/5)+(3/10) δ_(4/5)+(3/10) δ_1` |
| Gate 2 on | `(2/5) δ_(3/5)` |
| Gate 2 off | `(3/10) δ_(4/5)+(3/10) δ_1` |
| Gate 3 on/off | Zero / the total gate-1 law |

They give

\[
\begin{aligned}
M&=(1,39/50,159/250,27/50),\\
Y_1&=(49/50,96/125,393/625,1674/3125),\\
Y_2&=(2/5,6/25,18/125,54/625),\quad Y_3=0,\\
D_1&=(29/50,66/125,303/625,1404/3125).
\end{aligned}
\]

I checked the same complete B_R constraint list as for the first example. Here the four D1 beta values are `(7/6250,3/1250,3/1250,27/1250)`. Also `d10>0`, `d12>0`, and `det Q(D1)=3/1250>0`; hence Q is PSD. The inherited L is PSD. All other state differences have genuine interval laws. Thus the point is in B_Q, and the all-parameter proof in Section 6 guarantees every family row, independently of any finite tests.

However,

\[
(-4/5,1)U(D_1)(-4/5,1)'=-1/3125.
\]

This value is also obtained directly from the signed law

\[
D_1=(3/10)\delta_{4/5}+(3/10)\delta_1-(1/50)\delta_{3/5}
\]

by integrating `(1-w)(w-4/5)²`: the positive atoms vanish and the negative endpoint atom contributes `-(1/50)(2/5)(1/5)²=-1/3125`. This is an exact failed upper localizer, not a rounding effect.

A failed U for the displayed lift alone would not prove exclusion after projection. Here it does extend to a projection proof for the stated reason. Retained `P2=l³ q2` forces **any** nonnegative gate-2 on law to be concentrated at l, since `w³-l³` is nonnegative on the positive source interval and vanishes only at l. Consequently any true joint law has the same A2 and H2 as displayed. The first gate's off law is forced at l by the source, and retained M then fixes A1 and H1. Therefore any ordered-pair completion has exactly the same D1, contrary to the negative integral above. No hidden moment completion can repair it. The retained source point is outside the exact ordered-pair hull. It is also outside the four-state hull; in this example q3=0 already forces its zero on law.

The witness is feasible in the relaxation and locally attained in each single-gate hull, not feasible in the original graph. It supplies neither a full-network solution nor a statement that Q is an exact gap cone. It establishes precisely the strict comparison advertised.

## 9. Endpoints, contacts, and degeneracies — PASS

All denominators satisfy `r>=3/5>0` and `1-l=2/5>0`. Factorization (A) covers both endpoints and interior contacts without a limiting argument; its only zero on `[l,1]` for a contact in that interval is `w=r`. Repeated contacts are allowed in the family; no inverse contact difference appears. For `r1=r2`, the single-gate on cone alone handles their combined residual. For `r0=l`, the all-off residual is exactly zero, while another r0 can only weaken the row by its nonnegative constant off contribution.

Zero gate-on or gate-off mass in K forces all four moments to zero by Section 3. The same is true of each formal state difference with zero mass in the declared B_R because its explicit `l^k d0<=dk<=d0` bounds force the other entries to zero. This distinction matters: Q and inherited L alone can admit `(0,0,0,d3)` with `d3>0`, so they must not be used to assert a representing zero-mass law without the baseline's other rows. Identity (D) would still give nonnegative F in that case; domination does not rely on this false inference.

If q1=0, gate order forces all gates off and the fixed first-off identity sets `M=(1,l,l²,l³)`. If q1=1 the off vector is zero and inherited L still holds. If q1=q2, D1 is zero in the baseline and no gap tangent contribution remains. If q2=0, Y2 is zero and the family reduces to the gate-1 split. If q2=1 then q1=1, `M-Y2=0`, and the family reduces to a single total-law tangent. The third gate can have any ordered admissible value; neither domination proof uses an omitted third-gate inconsistency, and both examples explicitly include all its branch constraints.

The exact cone proof covers H0 rank zero, rank one at any interval point, and positive definite H0. It does not divide by a zero mass or require strict PSD. The independent finite boundary checks cover all four binary states, endpoint and interior speed atoms, repeated contacts, and zero branches (270 source/contact evaluations). These exercise the checker; the symbolic identities and analytical arguments, not those finite evaluations, establish the continuum claims.

## 10. Representation, bit claims, and practical interpretation — PASS with stated limits

A row at given positive rational contacts has rational coefficients. If each input rational has at most b encoding bits, fixed powers of degree at most two, reciprocals of nonzero rationals, and a fixed number of sums/products produce coefficients of O(b) bits, up to fixed constants. Reducing fractions cannot enlarge that bound. This is a row-construction statement for supplied rational contacts; it is not a claim that an optimizing contact or a general attaining measure has rational coordinates, nor that exact optimization over the family has a rational polynomial-time oracle.

The final rows use only B,C,q1,q2,P1,P2 (and constants); w is retained for the baseline even though it cancels from the issued row. The lift adds Ai,Hi for three gates; the first pair can be eliminated using the exact off identity. B_R adds finitely many fixed-size linear rows. B_Q adds one 2-by-2 cone on existing difference moments. For a real symmetric matrix `[[a,b],[b,c]]`,

\[
\|(2b,a-c)\|_2\le a+c
\]

is exactly PSD, including nonnegative diagonals: the norm inequality implies `a+c>=0` and `4ac>=4b²`; conversely PSD gives both. A determinant constraint alone would be insufficient, especially at degeneracies. All data in the comparisons and examples are exact rationals.

The one-cone screen is incremental relative to an already selected exact single-gate lift. The exact four-state formulation is an equally relevant implementation baseline and may use fewer cones than duplicated single-gate formulations. No timing, conditioning, separation frequency, presolve cost, exact optimal pricing, or solver-performance claim follows from the algebra. Finite exact examples establish strict local set comparisons; they cannot establish general usefulness, completeness of a cut method, novelty, or priority.

## 11. Primary literature, normalized anchor, and later dependency comparison

The following are the actual primary sources I inspected, with exact local locators. The PDF extractions were made from frozen originals, not accepted from an author summary. The Markdown fulltexts omit some displayed formulas, so the PDF inspection is material.

- `literature/papers/he2024-convexification-techniques-for-fractional-programs/original.pdf`, PDF and printed page 18, Section 5.1, the displayed odd-degree moment-hull characterization: `H(mu1,...,mud)-a H(mu0,...,mu[d-1])⪰0`, `b H(mu0,...,mu[d-1])-H(mu1,...,mud)⪰0`, `mu0=1`. Taking degree three, `a=l`, `b=1`, gives the submitted two matrices exactly. Page 19 explicitly homogenizes this description by dropping `mu0=1`; Section 3 supplies an independent proof that includes its zero-mass face. Corollary 5 on page 19 concerns powers/inverse powers and moment-cone slices. It is relevant established machinery, not a new theorem of this package. Frozen PDF SHA-256: `482f9333a90a4dc761a7ed1037645f9eb0c0e804b1e0fbd8389003dcdfae5967`. The review extraction is `he2024-pages18-19.txt`.
- `literature/papers/huang2019-optimal-operation-of-water-supply/original.pdf`, printed pp.120–121 / PDF pp.130–131, Algorithms 5.2–5.3 in Section 5.4: established construction of supporting hyperplanes for bivariate polynomial graphs. Printed pp.122–123 / PDF pp.132–133, Section 5.5, equation (5.23), Figure 5.20, and Example 5.41: variable-speed pump cubic cost polynomials on the n9p3a11 network, six-to-eight hyperplanes in the general procedure, and six hyperplanes for the worked pump. Printed pp.124–125 / PDF pp.134–135, Figure 5.21 and Table 5.1 show the six planes and their coefficients. The example's speed box is `[0.85,1]` and flow box `[0.4,0.7]`; they are not station A's `[0.6,1]` speed bounds and must not replace the literal GAMS data. The example is pump-cost precedent, not a proof of the specific gate-gap identity in this note. Frozen PDF SHA-256: `e58a54965e1967721af66336a5c8fedd0d40f8cbd974841a47e5bc10c1ba7d30`. Review extractions are `huang2019-pdfpages130-131.txt` and `huang2019-pdfpages132-136.txt`.
- `results/shared-variable-term-links.md`, lines 167–177, section “The exact hull of `(x,x^2,x^3)` in Gurobi”: the exact scalar cubic hull is already present as two rotated cones with all nonnegative diagonal factors. This is repository prior work, distinct from the primary-paper evidence. Its benchmark tables were not rerun and are not evidence for this new family.

For consistency with the assigned parent and audit, let `a=27/125`, `d=98/125`, `s=(C-a)/d`, `t=-B`, and `h(s)=-(a+d s)^(2/3)`. At graph points `t=h(s)`, and

\[
h'(s)=-\frac{2d}{3}(a+d s)^{-1/3},\qquad
h''(s)=\frac{2d^2}{9}(a+d s)^{-4/3}>0.
\]

The positive `a` makes endpoint derivatives finite. A contact at speed r corresponds to normalized contact `theta=(r³-a)/d`. Its slope is `-2d/(3r)` and its intercept is `-r²/3-2a/(3r)`. Substituting `s=(C-a)/d` cancels the normalization constants and gives the upper power tangent `r²/3+2C/(3r)` used in this review. At speed `4/5`, `theta=37/98`, slope `-49/75`, intercept `-59/150`; at speeds `3/5` and 1 the slopes are `-196/225` and `-196/375`. These constants and the all-parameter substitution were checked exactly in `normalization-and-replay.json`. A rational speed gives rational constants; an arbitrary rational normalized theta need not do so. The negative anchor is a mathematical retained coordinate, not a negative operating-cost assumption.

Only after completing and locking Sections 1–10 and the independent checks did I read the audit and parent note. Their relevant pump source mapping, exact-decimal conventions, negative cube-power anchor, fixed-speed all-off state, and existing disjunctive baselines agree with the reconstruction. Their limited row-to-row comparison is not used as a substitute for the stronger comparisons reviewed here. The older `pump-moment-hull/note.md`, Sections 1–2, and `pump-head-band-cuts/note.md`, Sections 2 and 5, document earlier source mappings and substantial mixed-cubic/head work; their other-station theorems are not required premises for the new proof and are not re-reviewed or promoted here.

I then inspected the relevant pump, baseline, prior, encoding, and final-verdict passages of the two completed dependency whole-pair reviews:

- `research-20261026-joint-convexification/reviews/cardinality-applications-first-r1/review.md`, SHA-256 `d20e37f1ecbcd13bbc5186e21cf715f12c87a2c0d4963cc2172ad7cf552abab4`.
- `research-20261026-joint-convexification/reviews/cardinality-applications-second-r1/review.md`, SHA-256 `3f8f480185b497361c1b22d579f896a3e7aae960a697ce1906063a6f599cca99`.

Both identify exactly the assigned audit and parent hashes and recommend PASS for both complete older reports with their explicit limits. Both expressly withhold strong-baseline strength and runtime conclusions. The new note supplies the sharper negative answer for its displayed row and the entire defined tangent family. There is no inconsistency or unresolved objection from those older reviews affecting this package. Parent closeout of the older pair remains a parent responsibility. Their verdicts were a later comparison, not premises for my mathematical conclusions. I did not read the simultaneous new reviewer’s report.

The ingredients are established: interval moment cones, single-gate conditioning, ordered-state disjunctions, interval RLT, scalar tangents, and quadratic localizers. The meaningful source-specific consequence is the exact two-row redundancy certificate and the transfer of L from the endpoint off law that makes one Q cone screen every selectable contact. The retained sources inspected here do not settle whether that precise consequence has previously appeared elsewhere. Repository search absence and finite certificates do not settle external priority. No new literature search or broad novelty claim is warranted.

## 12. Targeted commands, actual results, and remaining limits

`commands.md` records the actual topic-scoped source inspections, freeze operations, PDF extraction commands, independent checks, and author replay. The executed computational verification commands include:

```sh
python3 -B research-20261026-joint-convexification/reviews/pump-order-strength-first-r1/independent_check.py
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/check.py > research-20261026-joint-convexification/reviews/pump-order-strength-first-r1/author-check-replay.json
python3 -B research-20261026-joint-convexification/directions/pump-order-anchor-strength/freeze.py --verify
python3 -B research-20261026-joint-convexification/reviews/pump-order-strength-first-r1/verify_freeze.py
```

Results: all passed. The independent checker uses `fractions.Fraction` for branch laws, PSD minors, all declared baseline rows, exact margins, gate Gram decompositions, and boundary data; SymPy checks coefficient identities for arbitrary symbolic contacts and the interval-elevation identities. It imports no author checker or prior review. `independent-results.json` records two complete branch-law systems, all ten lower-degree interval elevations, all-parameter identities, and 270 boundary source/contact evaluations. The independent analytical proof above establishes exactness and parameter-wide validity; the finite checks only verify arithmetic and implementation consistency.

The author exact checker was replayed without modifying it and reproduced the frozen `checks.json` exactly. The read-only author manifest verification also passed. `verify_freeze.py` verifies frozen and live input bytes, the 25,073-byte reconstruction prefix against its pre-prior hash, and the author manifest's declared hashes. Its results are in `finish-verification.json`. No author discovery LP or SOCP was rerun. I inspected those scripts and their command record: their numerical optima, finite speed grid, inaccurate statuses, and corrected NumPy scalar conversion are discovery history. The final claims rely on written proofs and exact certificates, and do not require believing those numerical results.

The first discovery listing had truncated output and reported that the then-uncreated assigned output directory did not exist; it changed no file. Subsequent discovery and reads used named topic paths. Several long combined read outputs were truncated; the mathematically relevant source/prior passages were then read with focused commands, including the original PDF formulas. No failed verification assertion, source mismatch, or mathematical counterexample remained.

These are local targeted review checks, **not** CI or project-wide validation. No CI status or logs were inspected. No solver integration, performance experiment, other-project access, downloads, installations, messages to third parties, commits, or child agents occurred. All writes were confined to this assigned review directory.

## 13. Final claim-by-claim recommendation

| Claim | Verdict and necessary scope |
| --- | --- |
| Literal original station-A local graph, exact bounds, products, both order rows, fixed all-off moments | PASS; omitted network constraints remain omitted. |
| Cubic K and exact scalar/single-gate graph hulls, including rank and zero-mass cases | PASS; shared moments do not imply a common underlying distribution. |
| Declared B_R with every gate hull and all specified interval/gate/order/offspeed rows | PASS; no unclaimed full Shor or all-affine-RLT completion. |
| Displayed row (7) and its redundancy under two gap RLT rows | PASS; exact common-lift residual certificate. |
| Whole three-contact negative-power-anchor family | PASS; full positive-contact factorization and graph validity. |
| One quadratic gap localizer dominates the entire family | PASS; inherited L, fixed lower-endpoint off law, and identity (D) are essential. |
| First example: all single-gate attaining laws and strict `61/42000` family gap before Q | PASS, including strict source projection; not a full-network point. |
| Second example: in B_Q but outside exact ordered-pair and four-state hulls | PASS, including exclusion of every possible auxiliary-moment completion. |
| Boundaries, repeated contacts, zero masses, compactness and closure | PASS for the stated `l=3/5`, contacts in `[l,1]`, graph model. |
| Rational row encoding and incremental one-cone representation | PASS; fixed rational contacts, no exact rational optimal-pricing promise. |
| Existing ingredients, meaningful contribution, and practical conclusion | PASS as a local negative screening result, with existing machinery attributed. |
| Full-network feasibility, measured speedup, major new cut method, external priority | Not established; the note does not claim them. |

**Corrections and blockers:** none for the frozen mathematical package at its stated scope. Preserve the explicit baseline and shared-moment definitions, the all-off endpoint equality, both projection arguments, and the distinction between a graph hull and an epigraph. Weakening any of these explanations would obscure what the strict examples and the dominance proof actually establish.

**Final recommendation: whole-claim PASS.** Count this as one OTHER independent whole-claim review of the exact new note hash and full package. Combine it with the separate independent whole-claim review before promotion. Keep the contribution as a practical reason to stop this particular tangent-cut-strength direction at the cheap localizer screen. Do not promote a solver-benefit, full-network, priority, or broader-family conclusion from these certificates, and do not start another topic on this review's authority.
