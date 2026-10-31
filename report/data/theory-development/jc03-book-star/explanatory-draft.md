# JC03 mathematical development: sparse book cuts for bounded stars

A book cut couples one bounded center to four bounded leaves using only means, own squares and center–leaf products. It needs no leaf–leaf product column. This can add mathematical strength beyond full shared Shor/RLT and all exact three-variable quadratic hulls. The possible whole-solver benefit is less branch-and-bound or repeated relaxation work. Discovery, exact arithmetic, row export, LP processing and extra resolves also cost work, so the stronger relaxation does not establish speed.

Both solver implementations and all measurements are **NOT STARTED**. This draft develops the method, its alternatives and its limits. It neither releases solver authors nor makes a recommendation. Root must integrate, build and check the actual report before either implementation begins.

Let the center be `t∈[0,1]` and leaves be `y_i∈[0,1]`, `1≤i≤n`, with `n≥1`. Retain

\[
p=E(t),\quad u=E(t^2),\quad m_i=E(y_i),\quad Q_i=E(y_i^2),\quad V_i=E(ty_i).
\]

The compact graph hull `K_n` is the convex hull of the retained coordinates of actual box points. Its square-epigraph hull `H_n` adds arbitrary nonnegative slack to `u` and every `Q_i`. The expectation notation defines these coordinates; an arbitrary rational query need not have any representing probability law. A graph-valid inequality with a negative square coefficient can fail after upward square slack. Neither hull is an exact convexification after intersection with arbitrary additional model rows.

Start with a supplied rational form

\[
h(r,s,z)=ar^2+2brs+cs^2+\sum_{j=1}^4[d_jz_j^2+2(e_jr+f_js)z_j],\qquad d_j>0.
\]

Its mathematical input contract is **copositivity**: `h≥0` whenever all six arguments are nonnegative. In particular `a,c≥0`. The pricing algorithm does not test this assumption. The forms adopted here receive direct complete proofs below.

Choose for each role a literal `ℓ_j=y_{i_j}` or `1−y_{i_j}` and nonnegative scales `α,β,γ_j`. Physical indices may repeat, including opposite literals of one leaf. The two separate families are

\[
q_{\rm comp}=h(\alpha(1-t),\beta t,\gamma_1\ell_1,\ldots,\gamma_4\ell_4),
\qquad
q_{\rm const}=h(\alpha,\beta t,\gamma_1\ell_1,\ldots,\gamma_4\ell_4).
\]

All arguments are nonnegative at box atoms, proving graph validity. There are no cross-products between different roles, so repetitions create no missing product column. Each physical leaf-square coefficient is the sum `Σ d_jγ_j²` over its roles, hence remains nonnegative under literal complementation. The complementary-hub center-square coefficient is

\[
\kappa(\alpha,\beta)=a\alpha^2-2b\alpha\beta+c\beta^2.
\]

The complementary-hub epigraph family includes exactly the scales with `κ≥0`. All scales are legal when `b≤0`. Constant-hub rows have center-square coefficient `cβ²≥0`, so every scale is epigraph-valid for every copositive `b`. The families are not assumed equal or ordered by strength. Either center orientation can be searched in a second pass.

The sign restriction matters. The copositive form `r²+4rs+s²+Σz_j²`, at `α=β=1`, contains `1+2t−2t²`. Its lifted value tends to negative infinity with upward center-square slack even though it is nonnegative at box atoms.

For the small rational seed, use

\[
(a,b,c)=(7,-5/2,1),
\]
\[
(d_j,e_j,f_j)=(1,-1/2,1/2),\ (3,-9/2,3/2),\ (3,3,-3/2),\ (1,2,-1/2).
\]

For `r>0`, divide by `r²`, write `v=s/r≥0`, and minimize each leaf independently over its nonnegative half-line. The unique minimizing leaves, divided by `r`, are

\[
(1-v)_+/2,\quad(3-v)_+/2,\quad(v-2)_+/2,\quad(v-4)_+/2.
\]

The full reduced minimum is

| Ratio cell | Minimum of `h/r²` |
|---|---|
| `[0,1]` | `0` |
| `[1,2]` | `(v−1)²/4` |
| `[2,3]` | `(−2v²+10v−11)/4` |
| `[3,4]` | `(v−4)²/4` |
| `[4,∞)` | `0` |

The middle polynomial is concave and has value `1/4` at both endpoints, so it is nonnegative on its entire cell. Every other piece is a square or zero. The boundary `r=0` follows from the exact identity

\[
h(0,s,z)=z_1^2+sz_1+3z_2^2+3sz_2+3(z_3-s/2)^2+(z_4-s/2)^2\geq0.
\]

This covers both hubs zero and proves copositivity on the closed orthant. It uses no numerical oracle or non-SPN claim.

The specialization `α=β=1`, `γ=(1,2,2,1)` gives the useful row

\[
\begin{aligned}
q={}&7-19t+13t^2+y_1^2+12y_2^2+12y_3^2+y_4^2\\
&+(2t-1)y_1+(24t-18)y_2+(12-18t)y_3+(4-5t)y_4\geq0.
\end{aligned}
\]

Its largest monomial coefficient is `24`; its coefficient L1 norm including the constant is `149`. Those numbers depend on the coordinate basis and are not efficacy or timing guarantees.

A useful supported extension moves the two zero bands instead of merely changing diagonal scales. Choose rational `0<A<B<C<D` and `W>0`. Define

\[
S=B-A+D-C,\qquad \mu=(BD-AC)/S,
\]
\[
w_1=\frac{W(C-\mu)}{C-A},\quad w_2=\frac{W(\mu-A)}{C-A},\quad
v_1=\frac{W(D-\mu)}{D-B},\quad v_2=\frac{W(\mu-B)}{D-B}.
\]

The identities

\[
\mu-B=(B-A)(C-B)/S>0,\qquad C-\mu=(D-C)(C-B)/S>0
\]

make all four weights positive. Both pairs have total weight `W`, mean `μ` and second moment

\[
\nu=W[(A+C)\mu-AC]=W[(B+D)\mu-BD].
\]

Thus the common hub polynomial has two square decompositions:

\[
H(r,s)=\nu r^2-2W\mu rs+Ws^2
=w_1(s-Ar)^2+w_2(s-Cr)^2
=v_1(s-Br)^2+v_2(s-Dr)^2.
\]

Use `(a,b,c)=(ν,−Wμ,W)` and role triples

\[
(w_1,-w_1A,w_1),\ (w_2,-w_2C,w_2),\
(v_1,v_1B,-v_1),\ (v_2,v_2D,-v_2).
\]

At `r>0`, scalar elimination gives respectively

| Ratio cell | Minimum of `h/r²` |
|---|---|
| `[0,A]` | `0` |
| `[A,B]` | `w₁(v−A)²` |
| `[B,C]` | `w₁(v−A)²−v₁(v−B)²` |
| `[C,D]` | `v₂(v−D)²` |
| `[D,∞)` | `0` |

The middle piece is concave because

\[
v_1-w_1=\frac{W(B-A)(D-C)(C+D-A-B)}{(C-A)(D-B)(B-A+D-C)}>0.
\]

Its endpoint values are `w₁(B−A)²` and `v₂(C−D)²`. Every piece is therefore nonnegative. At `r=0`, the negative-coupling leaf gains subtract `(v₁+v₂)s²=Ws²`, leaving completed squares and nonnegative terms. This proves full copositivity, including the boundary.

Thresholds `(1,2,3,4)`, `W=1` give weights `(1/4,3/4,3/4,1/4)`. Substituting twice each raw leaf gives precisely the seed. Positive diagonal hub scaling multiplies all positive activation ratios by one common factor, while leaf scaling leaves them unchanged. Changing their relative ratios therefore gives forms not generally obtainable by diagonal scaling of one book. This enlarges the certified candidate set; no strict strength dominance or new native gap is proved. Uniform `W` merely rescales the form and gives no new inequality. Strict positive threshold ordering is required. The limit `A=0` is valid, but on the full shared baseline its first role has nonnegative lifted coupling from `w₁s` and a nonnegative square term. Setting that scale to zero leaves at most three useful roles, whose rows are already implied by R15. This boundary is therefore dominated for the intended increment. Collapsed thresholds and zero weights are outside the adopted parameterization and are refused, rather than handled through division by zero. A finite supplied list of rational tuples is covered. Complete optimization over all possible tuples and its practical benefit remain open.

For exact fixed-embedding pricing, first expand the query moments of each literal. Positive literals have

\[
(A_i,B_i,D_i)=(m_i-V_i,V_i,Q_i).
\]

Complemented literals have

\[
(A_i,B_i,D_i)=(1-p-m_i+V_i,p-V_i,1-2m_i+Q_i).
\]

These evaluate `(1−t)ℓ_i`, `tℓ_i`, `ℓ_i²`. Complementary hubs use

\[
(H_{rr},H_{rs},H_{ss})=(1-2p+u,p-u,u).
\]

Constant hubs instead use `(1,p,u)` and replace `A_i` by `m_i` or `1−m_i`. Their `B_i,D_i` are unchanged. For either family the row value is

\[
aH_{rr}\alpha^2+2bH_{rs}\alpha\beta+cH_{ss}\beta^2+
\sum_j[d_jD_{i_j}\gamma_j^2+2(e_j\alpha A_{i_j}+f_j\beta B_{i_j})\gamma_j].
\]

Handle nonpositive query squares before division. If some literal has `D_i<0`, set one role scale to one and both hubs to zero; its square row evaluates to `d_jD_i<0`. If `D_i=0` and either endpoint coupling `e_jA_i` or `f_jB_i` is negative, choose that hub endpoint. Let its hub cost be `C` and the negative coupling be `L`. If `C<0`, use the hub-only row. Otherwise choose `γ=(C+1)/(−2L)` and obtain value exactly `−1`. Both hub endpoints are epigraph-legal. If both couplings are nonnegative for every relevant role, the zero-square literal never helps and may be dropped. These are exact signs; tiny positive numbers are not zero. A bounded implementation can instead refuse such inputs, but then cannot claim complete coverage.

After these screens, useful squares have `D_i>0`. A negative vector cannot have both hubs zero, so homogeneity permits

\[
\alpha=1-x,\qquad\beta=x,\qquad0\leq x\leq1.
\]

Every leaf scale is divided by the same positive original hub sum. This normalization includes both hub endpoints. For fixed role literals put

\[
L_j(x)=e_j(1-x)A_{i_j}+f_jxB_{i_j}.
\]

The exact unique optimal scale is

\[
\gamma_j(x)=\max(0,-L_j(x))/(d_jD_{i_j}).
\]

The reduced objective is

\[
F(x)=aH_{rr}(1-x)^2+2bH_{rs}x(1-x)+cH_{ss}x^2-
\sum_j\min(0,L_j(x))^2/(d_jD_{i_j}).
\]

Each of four affine couplings has at most one interior rational zero. Their roots partition `[0,1]` into at most five cells, each with a rational quadratic `F`. Check every distinct endpoint and every interior vertex of a positive-curvature piece. Linear, constant and flat pieces need only endpoints; coincident roots are grouped and identically zero couplings add none. There are at most six endpoints and five vertices, hence eleven distinct candidates. A negative candidate recovers rational scales and a sparse rational row.

This is complete for the chosen embedding in compact graph mode, complementary-hub epigraph mode with `b≤0`, and every constant-hub mode. It uses constant rational operations and storage for four roles, with polynomial bit cost and output length. It answers whether this specified family contains a violated row. It does not compute exact support of the whole star hull, test hull membership or recover a joint law.

Complete global embedding pricing is possible because repeated roles are allowed. At fixed `x`, each role chooses its literal independently. With `N=n` or `2n` literal candidates define

\[
E_j(x)=\max\left(0,\max_i\frac{-e_jA_i+(e_jA_i-f_jB_i)x}{\sqrt{D_i}}\right).
\]

Then global pricing minimizes the hub quadratic minus `Σ E_j(x)²/d_j`. The zero line is essential; maximizing an absolute line would incorrectly reward positive leaf couplings. Every envelope is convex with at most `N+1` affine pieces. Sort slopes, retain the greatest intercept at equal slopes, and construct the envelope with a monotone intersection stack. Every line enters and leaves at most once. Fixed index rules settle identical lines; concurrent knots are grouped, and a line visible only at a singleton tie can be dropped without changing values.

The four diagrams have `O(N)` total events. On each merged cell, the four winners are fixed, and squaring cancels their denominator radicals. The resulting `F` is a rational quadratic. Check its endpoints and any admissible positive-curvature vertex. For complementary-hub epigraph mode restrict to

\[
J=\{x\in[0,1]:a(1-x)^2-2bx(1-x)+cx^2\geq0\}.
\]

Insert its at-most-two quadratic boundary roots and examine legal intervals and isolated endpoints. Compact and constant-hub modes use all of `[0,1]`.

The exact arithmetic needs only bounded-degree radical records. A line is stored as `(kx+l)/√D`; slopes are compared by signs before squared magnitudes. An intersection lies in `Q(√(D_iD_j))`, so has a constant-size record `A+B√D`. A zero rationalizing norm means the relevant radical is the explicit rational square root given by an absolute rational ratio; no integer factorization is needed. Comparing two knots reduces to the sign of `A+B√D+C√E`. First determine `X=A+B√D` by signs and `A²−B²D` when signs oppose. If `X` opposes `C√E`, compare squared magnitudes through the one-radical expression

\[
A^2+B^2D-C^2E+2AB\sqrt D,
\]

and multiply its sign by `sign(X)`. Handle zeros first. A cell endpoint is evaluated in its own quadratic field. No growing field containing every input radical is constructed.

Complete decision and algebraic recovery use `O(n log(n+1))` rational arithmetic and sign operations and `O(n)` rational words for a fixed four-role form. These are not bit-time bounds. Events, comparisons and each cell use a constant number of input entries and constant-depth formulas, so all rational bit lengths and total bit work are polynomial in total rational input length. The sparse row has polynomially bounded coefficient length and four `O(log n)` index records. Dense-baseline verification is excluded from these costs. Searching `k` supplied forms costs `k` times the per-form bound.

For compact mode, `b≤0` complementary-hub epigraph mode, and every constant-hub mode, fix a winning assignment at a negative global point and run the rational eleven-candidate repricer. This preserves a violation and stays within the legal domain, giving rational output in the same global operation bound. The accepted source prototype returns legal algebraic scales for generic `b>0` complementary-hub epigraph queries. A further supported extension recovers a rational row with extra bit-dependent work: on each rational clipping cell, add the roots of its rational `F` and of `κ`, then examine their sign cells. Since `a,c≥0` and `b>0`, `κ` is convex with nonnegative endpoint values. An irrational legal boundary has a neighboring legal interval; if `F<0` there, continuity supplies a negative legal open neighbor. Only rational box endpoints can be isolated legal components. Exact dyadic isolation between distinct degree-two roots therefore finds a rational legal negative point. Common roots are coalesced, rational endpoints are checked directly, and the final rational signs `F<0`, `κ≥0` are verified. Fixed-degree root separation gives `2^{-O(B)}` spacing for `B`-bit coefficients after common factors are removed, so polynomial bit work and `O(B)` output bits suffice. This proves rational existence and recovery, not the unchanged near-linear rational-operation recovery bound or a new source-prototype interface.

A simpler practical proposer samples finitely many rational `x` values. At each sample, rank literal gains `max(0,−L)²/(dD)` by rational cross-products, choose four winning role literals, then reprice each chosen embedding exactly over all scales. This costs `O(n)` rational operations per sample, needs no radicals and is complete over assignments at that sample. Floating proposals are also sound because the independent repricer owns publication authority. Either bounded approach can miss a narrow negative interval or an embedding that wins only elsewhere. Full repricing may find a violation away from its proposal point but does not make discovery globally complete. No finite fixed grid is proved complete at arbitrary precision.

Exhaustive ordered role assignment plus exact repricing is a simple complete alternative in the practical rational-output modes, at `O(n⁴)` rational operations and constant auxiliary storage beyond the query and output. It can serve small stars or an independent oracle. A stopped enumeration is only bounded discovery. The near-linear envelope stack is justified if admitted models expose missed violations or excessive discovery cost; its asymptotic theorem alone does not establish whole-solver benefit.

Center reversal uses

\[
p'=1-p,\quad u'=1-2p+u,\quad V_i'=m_i-V_i,
\]

with `m_i,Q_i` unchanged. Leaf complements double the literal list. Both add constant-factor work and preserve physical square signs after expansion. Positive rational diagonal rescaling of a supplied book is absorbed by inverse rescaling of its free embedding scales, so it produces no new all-scale family. Normalizing the seed's `d=3` diagonals to one would introduce needless irrational coefficients; the rational representation is retained.

The distinct-leaf conclusion needs a stronger promise than valid row generation. Full shared Shor/RLT uses one matrix

\[
M=\begin{pmatrix}1&m^T\\m&X\end{pmatrix}\succeq0
\]

on center and all leaves, with diagonal caps `0≤X_ii≤m_i` and all pair constraints `0≤X_ij≤m_i,m_j`, `X_ij≥m_i+m_j−1`. Hidden leaf–leaf entries belong to this same matrix and satisfy the same rows. The epigraph version adds observed-square slack after this compact system. Accepted antecedent R15 says the retained projection for at most three physical leaves is exactly its compact star hull; adding square rays gives its epigraph hull. It does not preserve a specified hidden completion or assert a common higher law. This is an explicitly imported theorem, not newly proved by the envelope argument.

A violated valid four-role row on that promised baseline cannot use at most three physical leaves, because restriction to those leaves belongs to the exact R15 hull. Thus all nonzero roles use four different physical leaves, even if repeated or opposite literals were initially allowed. Every distinct embedding is already in the repeated family, so its complete separator also separates the distinct family on this promise. Without the promise a repeated row remains valid but does not solve distinct-only pricing. Reading the `O(n)` retained star data does not verify the dense completion promise. Native solvers are not assumed to satisfy it.

There is an important stronger redundancy screen. The seed satisfies two polynomial identities: completing its first two leaf squares leaves only nonnegative terms when `s≤0≤r`; completing its last two leaves does the same when `r≤0≤s`. Together with copositivity this proves `h≥0` for nonnegative leaves whenever at least one hub is nonnegative. The movable-band extension has the same argument using its two weighted square representations and nonnegative thresholds. Both hub substitutions therefore give a nonnegative polynomial for every real center, not merely for `t∈[0,1]`.

Write such a row as `A₀t²+B₀(y)t+C₀(y)`. If `A₀>0`, completing the unrestricted center gives

\[
q=A_0\left(t+\frac{B_0(y)}{2A_0}\right)^2+P(y),\qquad
P=C_0-\frac{B_0^2}{4A_0}\geq0
\]

on the selected leaf cube. A full shared PSD matrix makes the affine square nonnegative in moments. The exact full quadratic graph hull on those selected at most four physical leaves makes `P` nonnegative. If `A₀=0`, unrestricted-center nonnegativity forces the affine coefficient `B₀` to vanish identically, and the leaf hull alone suffices. Nonnegative physical square coefficients then allow observed-square slack. Hence this stronger baseline already implies the entire family, including all scales, complements and repetitions. One unrelated four-leaf hull elsewhere in a larger model is insufficient. No center-law gluing or finite SDP representation of that exact leaf hull is inferred.

All-binary stars with represented pair McCormick marginals are another negative case. The four probabilities of each center–leaf binary pair are `V_i`, `p−V_i`, `m_i−V_i`, `1−p−m_i+V_i`. They share the center marginal `p`. Condition on the center and draw leaves independently from their pair conditional laws. Zero-probability center states can use arbitrary conditionals. This joint law reproduces every retained coordinate, with squares equal to means. Thus no valid star row can strengthen that retained hull; dense all-binary connectivity alone is not a useful speed target.

The exact useful witness has `M=N/10¹⁰`, in order `(1,t,y₁,y₂,y₃,y₄)`, where

```text
N = [[10000000000,5898069406,779780943,2108359793,683629389,654879006],
     [5898069406,4354913824,59975931,537977862,613836624,654853996],
     [779780943,59975931,329948035,537968333,25000,59975930],
     [2108359793,537977862,537968333,1043312856,25000,25000],
     [683629389,613836624,25000,25000,118602003,174445403],
     [654879006,654853996,59975930,25000,174445403,325026215]].
```

It evaluates the modest row to `−50583631/10¹⁰`. The independent `checks/witness_check.py` reconstructs the certificate with exact rational arithmetic. It proves positive definiteness of the full shared matrix by Sylvester determinants, checks every ordered and diagonal box RLT row with minimum slack `1/400000`, checks all fifty positive-definite entrywise-positive order-four blocks, and verifies all ten triple reconstruction identities. Each triple uses the five tetrahedra whose central vertices are `000,110,101,011` and whose remaining tetrahedra contain one odd vertex and its three even neighbors.

The classical theorem `CP₄=DNN₄` turns each block into nonnegative rank-one factors. A factor vector `w` supplies a cube atom `Vw/(Σw)` with mass `(Σw)²`; zero factors contribute nothing. The common homogeneous entry makes masses sum to one. Thus each triple has an actual real probability law matching the same shared degree-two matrix. Rational factors or atoms are not claimed, and different triples need not share higher moments. The witness has zero square slack and establishes a genuine gap for both graph and epigraph versions of the stated baseline. It does not establish a missing native row against every solver-specific cut or extra model constraint. Its source is the accepted book6/flat-band certificate, SHA256 `1e565778343b28f8015d3e313043a2eeb307d25b8f21c3af1151a71da7c8a508`; this campaign independently checks it rather than claiming a new gap.

For source normalization, let original variables satisfy finite bounds `x∈[l_x,u_x]`, `y∈[l_y,u_y]`, with positive widths `w_x,w_y`. The exact identities are

\[
t=(x-l_x)/w_x,\quad t^2=(x^2-2l_xx+l_x^2)/w_x^2,
\]
\[
ty=(xy-l_xy-l_yx+l_xl_y)/(w_xw_y).
\]

The analogous leaf-square identity is required. Fixed variables are eliminated before division; infinite, reversed or numerically unusable widths are refused. Global source boxes support global rows; local boxes only local rows with the corresponding lifetime. Exact original-to-transformed affine mappings are part of the proof. A product carrier must denote the actual product on feasible graph extensions. A lower or upper estimator, implicit auxiliary expression, or relaxed inequality is not automatically a product equality. An upward square carrier is usable through its authenticated epigraph semantics and nonnegative coefficient. A negative diagonal coefficient requires a graph identity instead.

Actual stored finite binary64 query entries are treated as exact dyadic rationals, not as intended decimal values. An approximate proposer has no publication authority. The exact checker reconstructs literal choices, scales, moment maps and the row independently. A negative exact query evaluation proves separation of that stored query; copositivity and source identities establish validity for feasible points. Nonfinite data, ambiguous carriers, wrong scopes, unsupported transformations, overflow or exhausted arithmetic/storage budgets produce no row. Interrupted or refused work is not a global no-cut certificate and never gives an infeasibility cutoff.

Export needs a directed validity reserve. After expanding affine maps and coalescing repeated physical columns, suppose the exact row is `aᵀz≥b`, source graph ranges are finite `z_k∈[L_k,U_k]`, and exported coefficients are `a′`. Compute exactly or with directed intervals

\[
\Delta=\sum_k\min\{(a'_k-a_k)L_k,(a'_k-a_k)U_k\}.
\]

Choose a downward-rounded `b′≤b+Δ`. Then `a′ᵀz≥b+Δ≥b′` on every source graph point. Graph square ranges cannot bound unbounded epigraph slack. Either use actual finite carrier ranges, or prove the converted row on graph atoms and preserve nonnegative exported physical square coefficients so monotonicity extends validity to the authenticated epigraph. Check those signs after expansion and physical-column coalescing. A coefficient that is exactly zero must not become negative. Re-evaluate the exported row at the query and require a strict remaining violation after validity loss and solver row tolerance. Refuse rows whose reserve vanishes or whose coefficient range, output length or exact-bit work exceeds limits. Positive rescaling, including powers of two, may help export but changes no mathematical strength. Tiny positive query squares can create huge scales; refusal is sound but loses completeness. Solver feasibility tolerance alone does not justify coefficient rounding.

The planned Discopt contract starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. It already has moment maps, square/product carriers, PSD and RLT mechanisms and other optional families. Existing dense clique PSD cuts require leaf–leaf products that this sparse row does not use. The proposed increment is the certified four-leaf common-center coupling, not generic lifting infrastructure. Read-only source inspection does not establish the real benchmark owner or an eligible original-source cohort. The Python PSD map alone is not native activation. A proposed independent default-off switch is a plan; no implementation, candidate commit or qualified source exists, and unrelated options must not be enabled merely to make a fixture fire.

The planned SCIP contract starts from frozen corrected baseline `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. Existing nonlinear auxiliary generation, RLT, interminor and other convexification mechanisms remain relevant. A future optional separator must authenticate expression ownership, distinguish explicit bilinear columns from implicit auxiliary estimators, account for every affine coefficient and scope, and capture/release carriers correctly. Eligibility of generated carriers and actual callback reach remain unresolved. Both solvers need bounded work and output, default-off behavior that does nothing beyond switch reading, exact-option activation, source-bound off-equivalence checks, and separate production/test reviews after the theory gate.

The substantial alternatives have concrete dispositions. The rational seed, useful literal/center complements, both hub families, complete fixed-embedding repricing, movable-band finite candidates, and directed export are adopted mathematical options. The bounded exact rational proposer is the simpler scoped implementation option; globally complete envelopes remain the supported alternative when diagnosed misses or cost justify them. Exhaustive quartic enumeration is retained only for small stars or independent checking. Diagonal and uniform rescalings are equivalent families rather than stronger mathematics. Generic positive-coupling rational recovery is a supported polynomial-bit extension, unnecessary for the initial negative-coupling seed. Arbitrary distinct-only pricing without the shared-baseline promise, complete continuous threshold optimization, generic book synthesis, and hull completeness stay outside the established method. Their absence does not weaken the validity of proposed repeated-role rows. Native admission, conditioning policy and whole-solver benefit remain later evidence questions.

Actual antecedents are the positive-star fixed-book clipping proposition; the accepted near-linear envelope theorem and explicit radical prototype; the book6 and flat-band seed/witness packages; R15 only for the distinctness promise; and the selected-leaf-hull screen. Full current SHA256 identities, tracking status and exact acceptance scopes belong to `receipts/sources.json`. Many scientific notes are untracked, so notes HEAD alone does not reproduce their accepted bytes. Historical provisional headings are not current acceptance status. Classical ingredients include quadratic elimination, line-envelope stacks, sign-aware squaring, PSD/RLT certificates, tetrahedron moment representations and `CP₄=DNN₄`. Earlier exact star support algorithms optimize a supplied objective, a different task from simultaneous scale and embedding pricing. External priority is not asserted.

Newly developed here are the movable-band construction and screen, the clarified rational sample proposer, and positive-coupling polynomial-bit rational recovery. Final independent whole-packet reviews must cover these extensions together with the complete theory, antecedents and actual checking code. The root's report integration/build/readback gate still remains afterward. No solver PR, build, server experiment, performance row or ON/OFF advice is produced by this draft. Any later qualified comparison uses the current protocol's full set, 60 seconds, **24 workers and automatic CPU placement**; the template's older 48-worker text is stale.
