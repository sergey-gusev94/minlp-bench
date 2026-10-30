# JC02 exact examples, scope, and cheap scale extension

Contributor: `/root/derive_examples`, inherited GPT gpt-6.1-sol. This is an independent derivation/check contribution, not a final whole-packet review. All new files are inside the assigned JC02 directory. No solver, notes, shared report, branch, PR, build, or experiment was changed or run.

The independently reconstructed `U=3` example proves a strict mathematical increment over one shared full Shor moment matrix, all pairwise unit-box RLT inequalities including diagonal caps, and all four exact compact quadratic triple hulls using the same degree-two entries. It says nothing about native activation, solver runtime, or formulations identifying higher moments across triples. The different triple probability laws need not come from a single four-variable law.

## Exact modest-coefficient certificate

For nonnegative `a,b,c,d,e`, define

`h=a²+b²+c²+d²+e²−2ab−2bc−2cd−2de+2ac+2bd+2ce`.

The polynomial identities

`h=(b−c+d−e)²+a²+2ac+2(e−a)b`

and

`h=(a−b+c−d)²+e²+2ec+2(a−e)d`

prove copositivity by choosing the first when `e≥a` and the second when `a≥e`. Equality of `a,e` permits either. This proof includes zero arguments. The known fan matrix and its copositivity are credited in the source to Shaked-Monderer, *SPN graphs: when copositive = SPN*, Lemma 7.1; neither the matrix nor positive diagonal scaling is a new contribution here.

Substitute `(a,b,c,d,e)=(3x1,3x2,1,3x3,3x4)`. The result is

`q3=1+9Σxi²−18x1x2+18x2x3−18x3x4+6(x1−x2−x3+x4)≥0`.

It uses four means, four squares, three path products, and a constant; it requires no nonedge product carrier. Its square coefficients are positive, so arbitrary upward slack in the physical square coordinates preserves validity. Its true unit-box minimum is zero at `(0,1/3,0,0)`.

The boundary query is

`m=(21/200,69/250,69/250,21/200)` and

```
X = [3/50,   19/200,      0,       1/100
     19/200, 181/1000,    0,       0
     0,      0,           181/1000,19/200
     1/100,  0,           19/200,  3/50].
```

The five constant-first leading principal minors of `M=[[1,mᵀ],[m,X]]` are

`1, 1959/40000, 155023/200000000, 102571/200000000000, 171/4000000000000`.

They are all positive, proving full positive definiteness by Sylvester's criterion. The exact evaluated row is `L(q3)=−67/500`.

The following probabilities/atoms realize triple `(1,2,3)`:

| Probability | Atom |
| --- | --- |
| `147/800` | `(4/7,19/21,0)` |
| `578163/1468000` | `(0,367/1317,0)` |
| `9522/22625` | `(0,0,181/276)` |
| `102571/66427000` | `(0,0,0)` |

For triple `(1,2,4)`, use:

| Probability | Atom |
| --- | --- |
| `361/2275` | `(91/152,1,0)` |
| `4/125` | `(5/16,0,1)` |
| `14247122/23102625` | `(0,2031/10676,0)` |
| `5329/28000` | `(0,0,28/73)` |
| `131297/56868000` | `(0,0,0)` |

Reversal `(1,2,3,4)→(4,3,2,1)` fixes `m,X`. The same atom lists in orders `(4,3,2)` and `(4,3,1)` realize the other two triples. All weights are positive, sum exactly to one, and all atom coordinates are in `[0,1]`. Summing each first and second moment gives the indexed entry of the same `m,X`. These explicit laws prove full triple-hull membership rather than merely testing a finite list of triple cuts.

Mix the query with weight `ε=1/1000` at the true graph atom `v=(1/2,1/2,1/2,1/2)`:

`m'=(1−ε)m+εv`, `X'=(1−ε)X+εvvᵀ`.

Every triple law mixes with the same weight at `(1/2,1/2,1/2)`. Positive definiteness remains because the first summand of the full moment matrix is positive definite and the second is positive semidefinite. Every ordered-pair RLT expression is the convex combination of a nonnegative inherited value and `1/4`, and some inherited product values vanish. Thus their exact minimum is `1/4000`. Diagonal caps are included in this statement through `m_i−X_ii`. The strict evaluated gap is

`L'(q3)=(999/1000)(−67/500)+(1/1000)(11/2)=−64183/500000<−1/8`.

Full strict PSD/RLT does not imply that every exact triple marginal is an interior point of its triple hull. No such stronger interior assertion is used.

The sum of the absolute values of all coefficients of the uniform-scale row, including its constant, is `N(U)=1+10U²+8U`. It equals `115` at `U=3`, so the corresponding normalized gap is `64183/57500000`. Against the old `U=128` witness this is between `780` and `785` times larger under this exact convention. This compares two explicit row/query pairs in fixed unit-box monomial coordinates. It proves neither optimal normalized separation nor better numerical conditioning nor faster solving.

## The older strong-gap example and its qualification

The original positive-tree source's `U=64` moment witness has full strict PSD/RLT and fan value `−4/17`, but it violates the ordinary triangle row `m1−X12−X14+X24≥0` by `−1/34816`. It therefore cannot establish improvement over triple strengthening.

The reviewer antecedent repairs this by retaining

```
R = [52,55,1,1,22
     55,102,55,1,1
     1,55,102,55,1
     1,1,55,102,55
     22,1,1,55,52]
```

and setting `U=128`, `I=(1,2,4,5)`, `m_i=R_(3,I_i)/(102U)`, `X_ij=R_(I_i,I_j)/(102U²)`. Positive definiteness follows from diagonal congruence of `R`, whose leading minors are `52,2279,81106,1364285,2506404`. All ordered RLT slacks are positive, with minimum `1/1671168`, and `L(q128)=−4/17`.

The independent checker contains the antecedent's two explicit four-atom laws in orders `(3,1,2)` and `(4,1,2)`, plus their reversals, and reconstructs every full triple moment exactly. Those probability laws establish the old strong-baseline gap. The `U=3` example improves coefficient size and the explicitly stated normalized certificate, while remaining in this same existing fan family.

## A supported cheaper extension: exact uniform-scale pricing

For any selected path and any of its legal whole-variable box reflections, the uniform-scale family is

`qU=1+U²(Σxi²−2x1x2+2x2x3−2x3x4)+2U(x1−x2−x3+x4)`.

For a rational query its evaluation is exactly

`P(U)=1+AU²+2BU`,

where `A=ΣQii−2Q12+2Q23−2Q34` and `B=m1−m2−m3+m4`. On any fixed rational closed interval `[Umin,Umax]⊆[0,∞)`, exact complete pricing needs just its endpoints and `−B/A` if `A>0` and this stationary point lies in the interval. Concave, linear, and constant cases require only endpoints. Thus this family can improve a fixed-`U` proposal at constant exact rational work per path/orientation, with no simplex enumeration or PLQ infrastructure. It remains incomplete over independently scaled fan roles and over unexamined paths.

On checked node/edge PSD/RLT data, `A≥0` because it is the query evaluation of `(x1−x2)²+(x3−x4)²+2x2x3`. If `A=0`, every nonnegative summand vanishes. The first two zero-square evaluations and PSD make the corresponding differences orthogonal to the constant, so `m1=m2` and `m3=m4`; hence `B=0`. Therefore unrestricted nonnegative uniform-scale pricing under that contract is also simple: `A=0` yields no cut; `A>0,B≥0` yields no cut; and `A>0,B<0` has its minimum at the rational scale `−B/A`, with a cut exactly when `B²>A`. Arbitrary epigraph/query data need not satisfy this auxiliary PSD argument. Bounded interval pricing still applies to them because it relies only on a valid row family's evaluation.

For the strict `U=3` fixture, `A=51199/500000`, `B=−170829/500000`. Its exact raw-gap maximizing uniform scale is `U*=170829/51199`, yielding `P(U*)=−3583047241/25599500000`, smaller than `P(3)=−64183/500000`. This confirms that fixed `U=3` alone leaves a concrete cheap improvement. The much larger rational coefficients at `U*` also explain retaining `U=3` as a simple seed and applying export/coefficient budgets to exact repricing. This raw objective optimum is not the optimum under a coefficient norm.

If a fixed-coordinate all-coefficient `L1` normalization is desired, differentiating `P(U)/N(U)` gives a numerator proportional to

`(4A−10B)U²+(A−10)U+(B−4)`.

Exact candidates then include algebraic roots of a quadratic, in addition to endpoints. This is a supported optional proposer/quality calculation. It is not necessary for exact sign separation: a rational negative scale already exists at the raw stationary point whenever the unrestricted family violates under the checked contract. Added radical handling is therefore deferred for a first simple separator, with exact rational output authority retained separately.

## Supported scale threshold and limits

For every real `0<U≤1`, the exact identity

`qU=(Ux2−1+Ux3−Ux4)²+U²x1²+2U²x1(1−x2)+2U(1−U)x1+2U²x2x4`

is a nonnegative affine-SOS/RLT certificate. The final linear term is also in that cone because `x1=x1²+x1(1−x1)`. Such scales cannot add strength over an actually enforced full Shor/RLT baseline.

For every real `U>1`, a strict gap beyond shared full Shor and all exact independent triple quadratic hulls exists. A self-contained separation argument works on `[0,U]^4`, in coordinates `(a,b,d,e)=U(x1,x2,x3,x4)`. The fan row vanishes on three open segments:

`(0,t,1−t,0)` for `0<t<1`, `(0,0,1+t,t)` and `(t,1+t,0,0)` for `0<t<U−1`.

Suppose the row were a sum of affine squares and four triple-supported cube-nonnegative quadratic polynomials. Every summand must vanish on all three segments. An affine form vanishing on these segments is a multiple of `b+d−a−e−1`, so the SOS summand equals `λ(b+d−a−e−1)²`, `λ≥0`. Vanishing identities and zero partial derivatives in every interior coordinate restrict the four triple summands respectively to nonnegative multiples/combinations of `be`, of `ad,ae`, of `be,ae`, and of `ad`. The independent exact rank checker reproduces precisely the nullities `1,2,2,1` and verifies the displayed monomial bases. Thus a decomposition would have to be

`q=λ(b+d−a−e−1)²+αad+βbe+γae`, with all coefficients nonnegative.

Comparing `a²` gives `λ=1`, while comparing `ae` would force `0=2+γ`, a contradiction.

To infer an actual strict moment gap from nonmembership, the sum certificate cone must be closed. On the finite-dimensional space of quadratics over the full-dimensional compact cube, the integral of the absolute value is a norm. In a convergent sequence of cone elements, every nonnegative summand has bounded integral and hence bounded coefficients. The triple nonnegativity cones are closed. The affine-SOS summand also has a convergent Gram subsequence: its PSD Gram matrices have bounded trace after pairing with the cube's positive definite affine moment matrix. In this degree-two affine case the symmetric Gram matrix in the basis `(1,a,b,d,e)` is also uniquely determined by the polynomial coefficients, which provides a second proof of closedness for that summand. Taking subsequences proves closedness of the sum cone.

Closed-cone separation gives a nonzero linear functional nonnegative on the certificate cone and negative on `q`. Its affine moment matrix is PSD. Its mass is positive: zero mass makes means zero by PSD, then the valid triple polynomials `a(U−a)` and analogues force all diagonal moments to zero, hence every moment to zero, contradicting negativity. Normalize mass to one. Nonnegativity on every triple-nonnegative quadratic proves each triple moment vector lies in its exact compact graph hull by finite-dimensional separation. Rescaling gives the claimed unit-box query.

This establishes existence for every real `U>1`. It does not establish an explicit rational witness or a uniform quantitative gap bound for every such `U`. The finite rational `U=3` example remains the explicit practical certificate. Stronger formulations sharing higher moments, full four-variable moment hulls, and whole-solver performance remain outside this result.

## Improvement dispositions

| Alternative | Disposition | Concrete reason |
| --- | --- | --- |
| `U=3` as only tested scale | Dominated as a complete per-path pricing policy | Constant-work exact uniform-scale minimization can find additional negative rows. Keep it as a simple fixed seed. |
| Bounded rational uniform-scale pricing | Adopted as a supported cheaper option | Complete on a declared interval, all degeneracies explicit, rational output, constant arithmetic work per embedding. |
| Unrestricted uniform-scale pricing on checked PSD/RLT | Adopted in theory | `A≥0`; flat case forces `B=0`; remaining minimum is rational and finite. Scale/export budgets can still refuse native use. |
| `0<U≤1` for strength beyond full Shor/RLT | Dominated | Explicit SOS/RLT certificate proves redundancy under that baseline. |
| All-role nonnegative scale pricing | Retain as stronger supported option | Uniform pricing is a strict subset; 31-face oracle provides complete fixed-embedding pricing with all singular cases handled. |
| Exact best `L1` normalized uniform violation | Deferred | Supported quadratic-root calculation adds arithmetic infrastructure without improving existence/sign separation; practical efficacy benefit is unmeasured. |
| Larger `U` as an unconditional improvement | Disproved | Raw violation is row-scale dependent, coefficients grow quadratically, and `U=3` already gives a much better stated normalized certificate than `U=128`. No monotonic practical advantage follows. |
| Full exact four-variable hull separation | Deferred | Stronger valid oracle family exists as antecedent, but it needs more general cone machinery and may require nonedge carriers; no supported cheaper sparse replacement follows. |
| General all-`U` explicit rational gap construction | Open outside established method | The separation proof is existential and supplies neither denominator nor gap control; no such stronger promise is needed for the rational fixture or fixed-embedding oracle. |

## Check command and source identities

Command run successfully, exit `0`:

```
python3 -B /home/sgusev/work/minlp-theory-speed-20261030/theory/jc02/checks/independent_examples.py > /home/sgusev/work/minlp-theory-speed-20261030/theory/jc02/checks/independent_examples.results.json
```

The checker uses only standard-library `Fraction`, basic polynomial dictionaries, exact Gaussian elimination/determinants, and explicit rational atom lists; it imports no author checker or solver. It establishes the finite polynomial identities, rank/basis consequences, exact examples and reported rational comparisons. Quantified threshold closedness/separation, the stationary-support oracle, global PLQ complexity, and numerical export still require proof/review in the final packet; a PASS result is not their proof.

Read source bytes and SHA256:

| Source relative to `research-20261026-joint-convexification/` | SHA256 |
| --- | --- |
| `directions/positive-tree-lifts/note.md` | `b73b6042a843c0c5a27b859f11d824783f8997ce662669ae1b9550ddfd6a00db` |
| `directions/path-cut-normalization-followup/note.md` | `ae2f52d713a870a88a4a1c8cdd069cc4f37ab6b78084c52c3d1cf27d6ff6d60d` |
| `directions/path-cut-normalization-followup/analysis-child/threshold.md` | `dbb70b6756ea4342414bdac0f9c3d183ce989469ab3c53e576b97cb5e2246825` |
| `reviews/positive-path-cuts-r1/review.md` | `45ce03b9af395ae4d81c4953f3fe37b0de263ca7d258d68906556fed0c6ff311` |
| `parent-checks/path-normalization-acceptance/acceptance.json` | `9fe67b8dc517b6c3ea2f80a7709a98bfcfd084c9bbe14bf0eca3fe9dead895b9` |

The current acceptance receipt accepts the `U=3` witness, the explicit coefficient normalization comparison, and the real-`U` threshold with its existence-only large-scale scope. Its process/coordination qualifications remain recorded there. Stale provisional headers do not override that receipt. The old `U=64` limitation remains visible in the reviewer source. Notes HEAD alone does not reproduce untracked source bytes; these content hashes identify what was actually read.
