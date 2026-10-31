# Independent whole-claim review: pump head-band cuts, second review

**Recommendation: PASS for the stated mathematical and source-specific local-block claims.** I found no mathematical blocker. The six-atom point belongs to the intersection of all three parts of the stated strong baseline, and both proposed cuts strictly separate it by the stated rational margins. The global source-domain deduction holds for both station-D pumps in all six periods without fixing head or operating count.

This is one complete independent review, not a component audit. It does not certify another review's outcome. No parallel report or previous review verdict was read. I first reconstructed the current proofs and witness and obtained an independent exact pass; only then did I consult earlier author notes for the comparison with previous work. No child agents were used.

The contribution remains a source-specific application and strict comparison using classical positivity and localizing machinery. External priority, practical speed, normalized efficacy, full-network relaxation feasibility, and exactness of a variable-head moment hull remain unproved. The note correctly excludes these claims. One nonblocking wording clarification concerns Huang's printed example; see the prior-work discussion below.

## Frozen inputs and review method

All four assigned files were copied before checks into `frozen/`, preserving repository-relative paths. `frozen-inputs.json` records byte counts and SHA-256 digests for these files, `AGENTS.md`, the literal GAMS source, the retained primary literature, and the earlier author notes actually consulted. The primary PDFs were also frozen before extracting their equations. The four assigned digests are:

```text
note.md          03851bd6d7ad29d230cf951e7ef45e2b1d444201d4bc5a8d93e54cab4ddef14a
check_exact.py   907fe622241c273423783415169dc71e295bd1017982a1f7928b43ec0f726818
certificate.json ad9431d46e2d175f62f3e57cd22aa8f894f874b7e49bb3aa0c5d81bc106891c2
commands.md      5d379844a4f4ca7a5ee352d580aef24dfb830c327c4193a43adc0775c5f43f06
```

The GAMS digest is `114c4c1f23c0e572ad615d970bbc74035c2eb71e437d53babecebdbf9ba9d62a`, matching the author's certificate. This verdict attaches to the frozen versions.

`independent_check.py` reads only frozen sources and does not import the author's checker. It reconstructs the six weights by determinant/Cramer formulas, recomputes every retained moment, derives the algebraic polynomial and its coefficient ceilings using exact bisection without floating initialization, constructs the rational matrix polynomial, and checks the whole baseline. It independently records 280 literal row/bound assertions, including cost aliases and gated cubes. Declaration checks are additional. `independent-results.json` retains the resulting rational evidence.

The author checker was run in `author-replay/`, with its expected repository layout copied inside this assigned review directory. This avoids its write to the live author's `certificate.json` and preserves all frozen inputs. The regenerated certificate was byte-identical to the frozen certificate. Neither the author's current files nor any other review directory was written.

## Claim-by-claim disposition

| Claim | Verdict and reason |
| --- | --- |
| Proposition 1 on the full positive product superlevel set | Valid; strict monotonicity and the sixth-power identity establish it analytically. |
| Explicit classical matrix-localizer identity | Valid as an exact polynomial identity, not only on the equality curve. |
| Binary off-state lifting with either sign of beta | Valid; monotonicity on the off-state ray establishes the bound directly. |
| Literal station-D head/flow deductions | Valid for all twelve maps; original declarations, aliases, rows, and bounds were checked. |
| Head lower bound in every period | Valid; initially 12.9, subsequently at least 10. |
| Global `C>=10` without fixed count/head | Valid by `Q>=q>=0` on-state and a separate off-state calculation. |
| Positive product coordinates | Valid; `t>0` and `tu>=delta>0` force `u>0`. |
| Existing-variable cubic compilation | Valid; all ten degree-at-most-three monomials, including the constant, are available. |
| Ungated speed cube versus cost cube | Correct and essential; they differ when the corresponding pump is off. |
| Rational coefficient ceilings and lifted validity | Valid because every monomial being rounded is nonnegative. |
| Rational arrow matrix | Valid PSD representation on the source domain; its coefficients are rational. |
| Proposition 2, order-nine localizer | Valid; all entries use only existing moments and integration preserves PSD. |
| Polynomial-bit PSD check and strict rational direction, including singular inputs | Valid in fixed dimension with rational input; constructive proof below. |
| Sharp bare-curve coordinate box | Valid, with exact endpoint brackets and a monotonicity proof. |
| Six positive, unique rational probabilities | Valid; independently reconstructed with a nonzero system determinant. |
| Entire joint sharp-box cubic/power hull | Membership proved by one common six-atom law, not by a finite relaxation or sample test. |
| Every affine head equality multiplier | Valid; the three spanning expectations vanish exactly. |
| Exact bare input-curve hull on the same first moments | Membership proved analytically by graph/secant characterization and exact strict inequalities. |
| Rounded cut gap greater than `1/5000` | Valid by exact rational comparison. |
| Supplied rational matrix direction gap greater than `9/10` | Valid by two independent exact evaluation routes. |
| All eight earlier head-band RLT rows | Passed; lower rows are zero and upper rows have explicit positive values. |
| Strict strengthening of the stated intersection B | Valid; membership and violation concern the same retained point. |
| New general positivity/moment theorem or dominance over all localizers | Not claimed and not established; the explicit identity identifies prior machinery. |
| Computational discovery history | Current certificate reproduces; historical LP/eigenvector searches were not rerun and are not proof premises. |
| External priority or practical effectiveness | Unresolved, as stated in the note. |

## Independent positivity and lifting proofs

Write

\[
\phi(v)=v^3-6v^2+15v-10,
\qquad \phi'(v)=3((v-2)^2+1)>0.
\]

For `c,delta>0`, set `x=t/c` and `y=cu/delta`. On the claimed domain both are positive and `xy>=1`, so `y>=1/x`. Dividing the proposed cubic by `c^3` gives exactly `phi(x)+phi(y)`. Monotonicity yields

\[
\frac{D_c(t,u)}{c^3}
\ge \phi(x)+\phi(1/x)
=x^3+x^{-3}-6(x^2+x^{-2})+15(x+x^{-1})-20
=\frac{(x-1)^6}{x^3}\ge0.
\]

The last equality is the binomial expansion of `(x-1)^6/x^3`; it is not an interpolation or finite-test assertion. At the product boundary the proof remains valid. Equality in this proof requires `x=y=1`. For a strict product superlevel the first inequality is strict. Zero `t` or `u` is excluded by the hypotheses and cannot occur on the source domain. At `c=0` the displayed polynomial reduces directly to `t^3`, as the note says; division by `c` is not used in that case. No claim for negative `c`, zero `delta`, or a negative-product branch is justified or needed.

For the matrix identity, let

\[
M=\begin{pmatrix}t&1\\1&u/\delta\end{pmatrix},\qquad
v=\binom{t-3c}{3c^2-c^3u/\delta}.
\]

Its diagonal is positive and its determinant is `tu/delta-1>=0`; hence `M` is PSD, including at determinant zero. Expanding its quadratic form gives

\[
v^TMv=t^3-6ct^2+15c^2t-18c^3
-2c^3tu/\delta+15c^4u/\delta-6c^5u^2/\delta^2+c^6u^3/\delta^3.
\]

Adding `2c^3(tu/delta-1)` gives exactly the claimed `D_c`. Both summands are nonnegative on the domain. This is an explicit certificate from an affine matrix localizer and the scalar product constraint. In the comparison witness the scalar product residual has zero expectation. More generally the identity does not license dropping that scalar inequality when comparing arbitrary finite matrix relaxations. The note's claim about classical machinery is correct; it does not assert that a lone unspecified matrix block implies every other domain inequality.

For the off-state ray `t=u=w`, partial differentiation gives

\[
\partial_tD_c=3((t-2c)^2+c^2)>0,
\quad
\partial_uD_c=\frac{3c^4}{\delta}\left((cu/\delta-2)^2+1\right)>0.
\]

Thus `w -> D_c(w,w)` is strictly increasing. When `z=0` and `w>=w_L`, `D_c>=D_c(w_L,w_L)=beta_c`. When `z=1`, Proposition 1 gives `D_c>=0`. These two cases prove `D_c>=beta_c(1-z)` for binary `z`. A negative beta causes no reversal or other difficulty. No assertion for a fractional gate without the corresponding convexified source hull follows from this case analysis alone; the resulting linear moment row is valid for the convex hull by linearity.

For the stated source constants and `c=3/2`, independent exact evaluation gives

\[
\beta_c=
\frac{254679074815663151300262414883391}
{8000000000000000000000000000000}
\approx31.834884351957893>0.
\]

The proof uses only `w>=.7`, so it also covers an off pump sharing the speed of another active pump. It does not incorrectly require the whole station to be off.

## All twelve literal source maps and the global deduction

The primary application source is
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`.
All constants below use its exact decimal semantics. The original file declares the relevant flows and costs positive (lines 96–120) and gates `b44`–`b55` binary (lines 122–125).

The maps independently checked against actual defining rows are below. Each row lists the coordinates for
`(gate,q,w,qw,q2,w2,qw2,q2w,q3,w3)`; `w3` is always ungated.

```text
period pump gate q    w    qw   q2   w2   qw2 q2w q3   w3
1      1    b44  x362 x542 x147 x926 x986 x766 x767 x927 x987
1      2    b50  x374 x542 x171 x938 x986 x796 x797 x939 x987
2      1    b45  x364 x543 x153 x928 x988 x771 x772 x929 x989
2      2    b51  x376 x543 x175 x940 x988 x801 x802 x941 x989
3      1    b46  x366 x544 x155 x930 x990 x776 x777 x931 x991
3      2    b52  x378 x544 x178 x942 x990 x806 x807 x943 x991
4      1    b47  x368 x545 x160 x932 x992 x781 x782 x933 x993
4      2    b53  x380 x545 x180 x944 x992 x811 x812 x945 x993
5      1    b48  x370 x546 x164 x934 x994 x786 x787 x935 x995
5      2    b54  x382 x546 x184 x946 x994 x816 x817 x947 x995
6      1    b49  x372 x547 x169 x936 x996 x791 x792 x937 x997
6      2    b55  x384 x547 x187 x948 x996 x821 x822 x949 x997
```

The following row families establish the claim for every table entry, not just the illustrative first pump:

- `e44`–`e55`, lines 317–339, give `H_pump=a w^2+bqw-d0 q^2` after the explicit square aliases.
- `e168`–`e179`, lines 565–587, and `e222`–`e233`, lines 673–695, give `.24z<=q<=.58z`.
- `e564`–`e575`, lines 1357–1379, and `e618`–`e629`, lines 1465–1487, set `H_pump=H_station` when the corresponding gate is one. Substitution of `z=1` in both inequalities gives opposite bounds of zero on the head difference.
- `e75`–`e80`, lines 379–389, alias network and station flow; `e516`–`e521`, lines 1261–1271, set `Q=q_1+q_2`. Both flows are nonnegative, so `Q>=q` separately for either pump.
- `e240`–`e251`, lines 709–731, give the two pressures as `90+level_2` and `103+level_3`. `e264`–`e269` and `e282`–`e287`, lines 757–803, combine these pressures with the station head and network loss.
- `e720`–`e731`, lines 1723–1745, give that loss as `5Q^2`, with the correct flow-square aliases. Consequently `H_station=13+level_3-level_2+5Q^2`.
- `x254.fx=4.1` and `x266.fx=4` (lines 2860 and 2872) make the first-period `h` exactly 12.9. For periods 2–6, the literal start-level bounds `level_2<=5` and `level_3>=2` (lines 2862–2882) give `h>=10`. Their complementary bounds also give `h<=16.5` in these later periods.
- `x542`–`x547` have `.7<=w<=1` at lines 3110–3115.

Let `d=d0+5=68.61644904`. For a running pump, all of the above imply

\[
C(q,w):=aw^2+bqw-dq^2
=h+5(Q^2-q^2)\ge10.
\]

This uses `Q>=q>=0`. It neither solves for equal pump flows nor fixes how many pumps operate. For an off pump the flow inequalities force `q=0` exactly; hence

\[
C(0,w)=aw^2\ge a(7/10)^2
=17.1143901026>10.
\]

This separate off-state argument is necessary: an off pump's head need not equal the station head. It also completes the argument for every operating pattern, including a fully off station.

With `e=b/(2a)`, `R=d/a+e^2`, `r=sqrt(R)>0`, `delta=10/a`, and `s=w+eq`, completing the square gives

\[
s^2-Rq^2=C/a,
\qquad t=s+rq,
\qquad u=s-rq,
\qquad tu=C/a\ge\delta>0.
\]

Here `a,b,d>0`, `q>=0`, and `w>=.7`, so `t>0` and therefore `u>0`. At `q=0`, both transformed variables equal `w`, as required by the off-state lifting. There is no unexamined negative branch.

Every expansion through degree three uses only `1,q,w,qw,q^2,w^2,qw^2,q^2w,q^3,w^3`. Their literal definitions and aliases are in `e900`–`e947` (lines 2083–2177) and `e1170`–`e1235` (lines 2623–2753). In particular, the cost aliases `x768=x927`, etc., are actual linear equalities, not an assumed identification.

The gates multiply a different coordinate in the cost equations. For example `e1178` defines `x987=w^3`, whereas `e1179` defines `x765=b44*x987`. On `b44=0`, `x987>=.343` while `x765=0`; substituting `x765` into the proposed cubic would change the off-state inequality and is invalid. The same distinction was checked in all twelve blocks, including `e1233`–`e1235` in the final period. On the active comparison slice the two coordinates agree, which correctly permits the stated active power polynomial there.

## Rational compilation and exact coefficient ceilings

For every monomial exponent `(i,j)` in this expansion, `q^i w^j>=0` on the source domain, including off-state `q=0`. If `a_ij` is the exact coefficient and `a_hat_ij` its ceiling at spacing `10^-10`, then

\[
\widehat D_c-D_c
=\sum_{i+j\le3}(\widehat a_{ij}-a_{ij})q^iw^j\ge0.
\]

Thus both `Dhat>=0` and `Dhat>=beta_c(1-z)` are valid. This proof would not allow indiscriminate coefficient ceilings on a sign-changing box, but that issue is absent here. The constant is exactly `-20(3/2)^3=-135/2` and rounds to itself.

The ten rational coefficients in `certificate.json` all match the independent expansion and exact least-ceiling calculation. Each error is nonnegative and strictly less than `10^-10`. The author's quadratic-field sign comparison is correct: for opposite signs of the rational and radical parts, comparison of their squares determines the sign, with the rational part's sign supplying the direction. Equality is handled too. Floating estimates in the author's ceiling routine only initialize an exact-search loop; they do not establish validity. My separate implementation brackets using integers and bisects with exact comparisons.

No optimization over the parameter `c` is needed to validate the displayed row, and the note makes no complete separation claim for the one-parameter family. Arbitrary coefficient scaling and a small positive ceiling error say nothing about numerical conditioning or practical cut selection.

## Rational arrow localizer and strict certificate extraction

Consider the claimed matrix

\[
N(q,w)=\begin{pmatrix}
s&Rq&\delta\\
Rq&Rs&0\\
\delta&0&\delta s
\end{pmatrix}.
\]

All coefficients are rational. Because `R,delta,s>0`, its lower diagonal block `diag(Rs,delta s)` is positive definite. The Schur complement is

\[
s-\frac{R^2q^2}{Rs}-\frac{\delta^2}{\delta s}
=\frac{s^2-Rq^2-\delta}{s}
=\frac{C/a-\delta}{s}\ge0.
\]

Hence `N` is PSD on the source domain. At `C=10`, this complement is zero; the proof still holds and the matrix is singular. No strict positivity of the complement is assumed. Source `s>=.7` prevents singularities in the lower block or division by zero. At an off-state point, `q=0` and the earlier strict bound implies a positive Schur complement.

Let `b=(1,q,w)` and retain `m_ij=ell[q^iw^j]`, `i+j<=3`, with `ell[1]=1`. The `((i,a),(j,b))` entry `ell[N_ij b_a b_b]` is an affine expression in these ten coordinates, since `N` has affine entries. Pointwise `N tensor (bb^T)` is PSD. Averaging against any source probability law gives the order-nine PSD condition, including for laws supported on singular matrices. Equivalently, for three affine functions `f_i`,

\[
V^TLV=\ell[f^TNf]\ge0.
\]

This proves Proposition 2 and that each direction defines a linear inequality in the original retained coordinates. It does not prove sufficiency for a source moment law.

Here is a constructive exact certificate procedure for any rational symmetric matrix of order at most nine. It also fills in the singular case in the note:

1. A negative diagonal entry is witnessed by its coordinate vector.
2. If a zero diagonal entry `A_ii=0` has `b=A_ij!=0`, first note that step 1 has left all diagonal entries nonnegative. Put `c=A_jj>=0` and choose `x_i=1`, `x_j=-b/(c+1)`, all other coordinates zero. Direct evaluation gives `x^TAx=-b^2(c+2)/(c+1)^2<0`. Thus there is a rational strict direction even when a pivot is zero. A zero diagonal with an entirely zero row/column can instead be removed.
3. If a positive pivot remains, permute it first and write `A=[[a,r^T],[r,B]]` with `a>0`. Compute the rational Schur complement `S=B-rr^T/a`. The exact congruence says `A` is PSD iff `S` is PSD. For a negative direction `y` of `S`, `x=(-r^Ty/a,y)` satisfies `x^TAx=y^TSy<0`.
4. Recurse until a strict direction is found or only zero/positive PSD pieces remain. A zero matrix is accepted.

There are at most nine levels and a fixed number of rational arithmetic operations. Numerators and denominators undergo a fixed number of products, sums, and divisions; their bit lengths are bounded by a constant multiple of the input encoding length. Standard exact integer arithmetic therefore gives polynomial bit work and a rational output of polynomial encoding length. This is an exact inertia/congruence calculation, not an assertion about exact SDP optimization. Matrix order fixed at nine and rational candidate coordinates are essential hypotheses of the stated bound.

The independent implementation verifies this construction on the actual witness and four diagnostic boundaries: the zero matrix, a nonzero singular PSD matrix, an indefinite matrix with zero diagonal, and an indefinite matrix whose first positive pivot leaves a zero-diagonal Schur complement. These finite checks support the implementation; the preceding proof establishes the general statement. It also checks the supplied direction independently through both the expanded polynomial `f^TNf` and the assembled matrix.

Pointwise equivalent matrix representations need not give comparable truncated localizers. Neither the gate lifting nor the relation between the two matrix representations is strengthened beyond what the note actually proves.

## Reconstruction of the full six-atom comparison

### The physical slice and sharp coordinate box

For the comparison, use the first pump active, the second off, and `h=10`. This is a local later-period head slice: start levels `level_2=5`, `level_3=2` obey their literal later-period bounds. It is not an initial-period slice and is not claimed reachable in a complete feasible horizon. With `Q=q`, the head equation is

\[
g(q,w)=aw^2+bqw-dq^2-10=0.
\]

Completing the square yields its only positive-speed root

\[
w=f(q)=-eq+\sqrt{Rq^2+\delta}.
\]

The other quadratic root is negative on the positive flow domain. Direct differentiation gives

\[
f'(q)=-e+\frac{Rq}{\sqrt{Rq^2+\delta}},\qquad
f''(q)=\frac{R\delta}{(Rq^2+\delta)^{3/2}}>0.
\]

At `q=.24`, both sides of the comparison for `f'>0` are positive. Squaring reduces that comparison exactly to
`R(R-e^2)(.24)^2>e^2 delta`, which the independent rational check confirms. Since `f''>0`, `f'>0` throughout `[.24,.58]`.

The equation `f(q_L)=.7` has a unique positive solution. Exact signs are

```text
g(.33255,.7)>0,    g(.33256,.7)<0,
g(.58,.95646)<0,   g(.58,.95647)>0.
```

Because `g` increases with positive `w` and the curve increases with `q`, these establish

\[
.33255<q_L<.33256,
\qquad .95646<f(.58)<.95647.
\]

In particular the lower flow endpoint is above `.24`, and the upper speed endpoint is below `1`. Thus the exact bare curve inside the original active box has parameter interval `[q_L,.58]`, and its sharp coordinate box is `[q_L,.58] x [.7,f(.58)]`. This is the bare input curve, before any power-cap restriction. The note does not silently identify it with the cost-aware physical coordinate hull.

### One common law for the entire cubic/power hull

Let the six ordered atoms be

\[
(1/3,7/10),\ (1679/5000,7/10),\ (3203/7500,317/400),\
(7627/15000,7/10),\ (4313/7500,19/20),\ (8663/15000,19/20).
\]

Solving normalization, `E q=11/25`, `E w=2019/2500`, and `E g=E qg=E wg=0` gives these exact probabilities in that order:

```text
137218019933391595028170455343416148243384457719
 /2216910832776149574143317792931932482201304574375

229238313761393152119687076446395507513269707876
 /1092843368269932888662198912008699110944305071875

15959669219330006116495850003660043155207872
 /33755779714901401966399966394091092229939925

6047752149764038633363029939627723691595006499
 /77591879147165235095016122752617636877045660103125

193578709127864949284521793732970182298634948
 /843894492872535049159999159852277305748498125

22006540325671579296355232133594570909845829
 /843894492872535049159999159852277305748498125
```

All numerators and denominators are positive, their sum is one, and the independent solve reproduces all six source fractions. For the equation ordering `(1,q,w,g,qg,wg)`, the system determinant is

\[
\frac{1257683665421235409045712533052269171434558022785149}
{79101562500000000000000000000000000000000000000000000000}>0.
\]

This establishes uniqueness, rather than assuming it from a numerical LP basis. The probabilities are approximately
`(.0618960483,.2097631924,.4727981209,.0000779431,.2293873355,.0260773598)`.

Every atom has `q>.33256`, `q<=.58`, `.7<=w<=.95<.95646`, so it lies in the true sharp box, including the allowed lower speed boundary. Define the literal active power polynomial

\[
p=17.4714791w^3-39.98407808qw^2+134.55943082q^2w-135.88441782q^3.
\]

Its exact values at the six atoms are

```text
48949618709/10000000000
30559652496536726951/6250000000000000000
1025508388016223198053/150000000000000000000
141736893636008179249/56250000000000000000
24984738813782176597/2343750000000000000
596284613907718729391/56250000000000000000
```

They are nonnegative and at most `kappa*Gmax`, with the exact literal `kappa=.309838295393634` and `Gmax=42.066542469172`. Setting `gamma_i=p_i/kappa` gives respectively about
`(15.79844,15.78096,22.06545,8.13252,34.40554,34.21338)`, all within `[0,Gmax]`. The exact inequalities, not these displays, were checked. GAMS `e684`–`e695` and all cost aliases/caps validate this interpretation; positive-variable declarations supply the cost lower bound.

Now assign *every* retained monomial coordinate by

\[
m_{ij}=\sum_{k=1}^6\lambda_k q_k^i w_k^j,
\quad i+j\le3,
\qquad \bar\gamma=\sum_k\lambda_k\gamma_k.
\]

Each summand is a true joint monomial graph point in the sharp box with the bounded power epigraph. Their common positive mixture is therefore in the entire joint graph/power hull in B's item 1. This covers all cubic coordinates and cost simultaneously. No appeal to separate scalar hulls, a sampled moment relaxation, or completeness of a finite family of box inequalities is involved.

### Every affine head multiplier

The same law gives exactly `E g=E(qg)=E(wg)=0`. Consequently for arbitrary real constants `alpha,beta,chi`,

\[
\ell[(\alpha+\beta q+\chi w)g]
=\alpha\ell[g]+\beta\ell[qg]+\chi\ell[wg]=0.
\]

These span every affine multiplier in the two input variables, and the products have degree at most three. Thus B's item 2 holds for the very same retained point. The atoms need not satisfy `g=0` individually; allowing incompatible laws across separately convexified constraints is exactly what the comparison tests.

### Exact bare input-curve hull, with its own realizing law

For any continuous convex graph on `[L,U]`, Jensen gives `E f(q)>=f(E q)`, and the endpoint secant `S` gives `E f(q)<=E S(q)=S(E q)`. Conversely fix a mean `m` in `[L,U]`. The Dirac law at `m` has ordinate `f(m)`. The endpoint law assigning probabilities `(U-m)/(U-L)` and `(m-L)/(U-L)` has the same mean and ordinate `S(m)`. Mixing those two laws realizes every ordinate in between. At endpoints the laws coincide. Thus this region is the exact convex hull, with no omitted boundary cases.

Here `m=11/25=.44` lies strictly between `q_L` and `.58`. The ordinate is `n=2019/2500=.8076`. Direct rational substitution gives

\[
g(m,n)=\frac{68749914435457}{312500000000000}>0.
\]

Since `g(m,w)` increases with positive `w` and vanishes at `f(m)`, this proves `n>f(m)`.

The rational lower bound for the true endpoint secant at `m` is

\[
S_0=.7+(.95646-.7)\frac{.44-.33256}{.58-.33256}.
\]

For `S(L,F)=.7+(F-.7)(m-L)/(.58-L)`, its derivative in `L` is `(F-.7)(m-.58)/(.58-L)^2<0`, and its derivative in `F` is `(m-L)/(.58-L)>0`. The brackets `q_L<.33256` and `f(.58)>.95646` therefore give `S_true(m)>S_0`. Independently,

\[
S_0-n=\frac{580949}{154650000}>0.
\]

It follows that `f(m)<n<S_true(m)`, which proves B's item 3 exactly. For an explicit realizing law, let `theta=(n-f(m))/(S_true(m)-f(m))`, so `0<theta<1`; mix the endpoint law with weight `theta` and the Dirac law at `m` with weight `1-theta`. This is a law on the bare physical graph with the required first moments.

That law is not required to reproduce the cubic moments or cost assigned by the six-atom law. B imposes the input hull only on first moments. Requiring one common cost-aware physical-curve moment law would change B and exclude this point, because both candidate cuts are valid for such a law. The distinction in the note is mathematically necessary and correctly maintained.

### Both exact violations and the prior RLT baseline

Using all ten moments from the six-atom law, the independently rounded cubic has value

\[
\ell[\widehat D_{3/2}]=
-\frac{547732227834749620562731678776138112873883247192381273013}
{2736955112019032591870267545466845315941075000000000000000000}
\approx-0.00020012466606757442<-1/5000.
\]

The excess violation over `1/5000` is the positive rational

\[
\frac{341205430943102188678169682769049685668247192381273013}
{2736955112019032591870267545466845315941075000000000000000000}.
\]

On this comparison the gate is one, so the lifted and unlifted right sides coincide at zero. The cut is valid for the physical slice by the global proof above and violates a point already proved to belong to the full intersection B.

For the rational matrix cut, use the stated order `(1,q,w)` within each of three blocks and

```text
V=(496,701,-1000, -391,-738,890, -241,195,192).
```

Expanding the three affine functions and `f^TNf` gives the same exact answer as assembling the order-nine matrix and computing `V^TLV`:

\[
-\frac{1418639976309915762829386484589578564476314958888979941914643807716143488536437}
{1457718712098739669880883365818085398873928456359629994167519052517947500000000}
\approx-0.973191854186628<-9/10.
\]

Its excess over `9/10` is positive; the exact fraction and the complete expanded rational row are retained in `independent-results.json`. Multiplying `V` scales this value quadratically. The displayed margin is a strict algebraic certificate, not normalized cut efficacy.

The eight prior head-band rows use four affine box slacks `q-.24`, `.58-q`, `w-.7`, `1-w` and the factors `C-10=g`, `16.5-C=6.5-g`. Since every affine multiplier of `g` has expectation zero, their four lower values are zero and their four upper values are exactly

\[
13/10,\quad91/100,\quad3497/5000,\quad6253/5000.
\]

All are nonnegative. The same argument also works with the true sharp-box affine slacks. Hence failure of a prior degree-three head-band RLT row cannot explain the new strict separation.

## Original-source and previous-work boundary

The retained primary literature was inspected locally, including its actual PDF equations where the Markdown extraction omitted them:

- `literature/papers/he2024-convexification-techniques-for-fractional-programs/original.pdf`, printed pp. 18–19, Section 5.1: odd/even interval moment matrices, homogenization, Corollary 5 for inverse/power moments, Lemma 3 and Proposition 4 for the transformed curve. The corresponding `fulltext.md` markers are Section 5.1 at line 520, moment representations beginning line 536, Corollary 5 at line 556, Lemma 3 at line 566, and Proposition 4 at line 574. Page 20 starts Section 5.2. This is retained prior moment/projective machinery; the present audit does not turn it into a new theorem or claim this paper is the origin of all matrix localizers.
- `literature/papers/huang2019-optimal-operation-of-water-supply/original.pdf`, Chapter 5: Section 5.4 begins printed p. 105; Algorithms 5.2 and 5.3 are printed pp. 120 and 121 (PDF pages 130 and 131). The general cubic power model is equation (5.23), printed p. 122; the network n9p3a11 and its box-domain pump-cost strengthening are on pp. 122–123. Example 5.41 is printed p. 123, its plots p. 124, Table 5.1 p. 125, and the reported computation Table 5.2/Figure 5.22 pp. 126–127. Corresponding Markdown anchors include lines 3696–3866. This directly establishes prior bivariate pump-cost cuts on the same network.

For any correctly instantiated affine underestimator of the literal station-D power polynomial on its original box, the sharp box is a subset of that box. Each of our atoms satisfies its pointwise bounded epigraph, so the mixture satisfies that underestimator. More generally the entire joint graph/power hull implies all affine inequalities valid for that set. This is the precise reason Huang-style *station-D* box-domain cost rows are covered by B's item 1.

**Nonblocking clarification:** Huang's printed Example 5.41 is a different pump: its displayed cubic coefficients are `(25.9267,18.1348,22.1276,-42.6895)` on `w in [.85,1]`, `q in [.4,.7]`. They are not the station-D coefficients or box. Its six numerical Table 5.1 rows cannot be copied verbatim into this local B and called valid station-D inequalities. The note's reference is sound as a method/prior-work comparison; the sentence “Those box-domain cuts are contained in item 1” should be read, or tightened to say, “All valid box-domain pump-cost underestimators instantiated for this station-D polynomial are implied by item 1.” This clarification does not affect the strict comparison or any retained coefficient.

Earlier repository context, consulted after current independent reconstruction:

- `results/shared-variable-term-links.md`, section “The exact hull of (x, x^2, x^3) in Gurobi,” lines 167–202, already gives the two classical scalar cubic cones and qualified implementation observations. Those are weaker than item 1 here, and none of their solver observations establish speed for the present rows.
- `paper-open-minlplib/sections/B8-waterno2.tex`, model subsection and `eq:waterno2-model` (lines 12–51), records the network model, source auxiliaries, station-D constants, initial levels and off-station speed semantics. `lem:waterno2-levels` and its proof (around lines 155–181) use initial-head operating-count deductions. The current global `d=d0+5` proof is directly verified from GAMS and does not assume that fixed-count argument.
- `directions/pump-moment-hull/note.md`, Theorem 1/Section 3, is the prior fixed-head joint-fiber treatment; Theorem 4/Section 7 is the eight-row head-band RLT family. The current witness passes those eight rows, as explicitly checked above.
- `directions/pump-cubic-ideal-followup/note.md`, Sections 1–3, uses `d=83.61644904`, `h=12.9`, two active pumps, and a four-atom law. Its square-over-positive-power identity on the fixed-head equality is the preceding ingredient. The current note extends pointwise validity to a product superlevel domain, establishes a count-independent source application, and supplies a different witness against sharp coordinates plus the exact bare input hull. The earlier four-atom review outcomes have not been used or assumed.

The meaningful candidate contribution is therefore the literal global twelve-block deduction, its valid implementation as rational rows or a fixed-order rational localizer using existing variables, and a rigorous stronger-baseline separation that survives sharp input bounds, every affine head multiplier, and the exact bare input hull simultaneously. The positivity identity, PSD integration, interval moments and bivariate pump-cost relaxation principle are existing ingredients. The retained sources do not settle external publication priority, and finite experiments cannot do so.

## Verification record, limitations, and final recommendation

`commands.md` in this review directory records the actual targeted commands. The substantive checks were:

```sh
python3 -B research-20261026-joint-convexification/reviews/pump-head-band-second-r1/independent_check.py
python3 -B research-20261026-joint-convexification/reviews/pump-head-band-second-r1/author-replay/research-20261026-joint-convexification/directions/pump-head-band-cuts/check_exact.py
```

Both passed. The independent script was rerun after changing its RLT display to the exact original four box slacks; all eight values above passed. A separate byte comparison found that the replayed author certificate equals the frozen author certificate. Local `pdftotext` extracts inspected the cited primary PDF equations; no installation or external access was used. Final hash validation is recorded in `input-integrity.json`.

The author's `check_exact.py` correctly supports the current exact claims. Its 146 recorded literal checks reproduce, and the independent audit supplements them with declaration checks, complete cost cube/flow cube alias checks, every cost row/cap and the singular-direction proof. Generic positivity, exact graph-hull characterization and polynomial-bit complexity are analytic proofs; their correctness is not inferred from finite tests.

The historical floating LP grid, failed coarse-grid attempts and rounded eigenvector discovery were not rerun. The current artifacts do not independently establish when those historical searches ran. They are unnecessary to the retained proof, since the weights, ceilings, source maps and both violations reconstruct exactly. Likewise the absence of prior installations or other parent-session actions cannot be audited from a source script; this review itself performed none of the prohibited actions.

There was no external browsing, download, installation, commit, solver integration, project-wide verification, or CI status/log inspection. Searches stayed within this repository; after an oversized filename-only initial listing, all content reads were narrowed to the assigned direction and its cited sources. No other review report was read. All writes stayed in the assigned directory.

The small scalar cut gap has substantial coefficient cancellation, and the matrix direction has arbitrary integer scaling. Exact validity does not establish conditioning, effective normalized separation, or solver speed. A fixed nine-dimensional rational certificate procedure is cheap in a mathematical representation sense; practical usefulness remains to be measured. No additional network rows or cost-aware physical moment hull were shown to accept this point, and neither candidate localizer is proved exact.

**Final recommendation:** accept the frozen note's scoped mathematical results and the exact certificate, subject to the parent's separate independent-review requirement. Preserve the stated baseline and prior-work qualifications. Tightening the Huang containment sentence as described above is advisable but is not a mathematical blocker. This review proposes no new candidate research claim for promotion; its added algebra and singular-boundary checks justify claims already assigned for review.
