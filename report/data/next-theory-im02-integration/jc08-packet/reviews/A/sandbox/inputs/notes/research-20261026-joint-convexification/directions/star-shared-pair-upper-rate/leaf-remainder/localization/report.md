# Exact localization with one positive-curvature core variable

Author helper, **27 October 2026**. **PROVISIONAL; zero author/helper,
parent or root review votes.** Three OTHER complete reviews are required
for any promoted parent result. This new component leaves the previously
frozen remainder package unchanged. Its older28October header is preserved;
this report uses the current tool date supplied by the parent.

There is a complete degree-two certificate when only one own-square
coefficient of the structured remainder can be positive. Full shared
Shor/RLT ALONE evaluates that remainder nonnegatively; actual hulls on
the core plus outside pairs are unnecessary in this case. This is not
a result for two or more positive-curvature core variables, and it
supplies no sharper uniform hierarchy exponent.

The proof first reduces binary minimization to ordered prefixes. A lower
convex hull pools those prefixes into blocks. Each discarded block term
is a nonnegative submodular quadratic, already pair-RLT exact. The remaining
term is a box-nonnegative one-center star, to which accepted R18 applies.
The prefix reduction alone would not prove that certificate.

## 1. Full statement and accepted coefficient theorem

Let x,z_1,...,z_N lie in[0,1]. For arbitrary real A(x)=r x²+v x+c and
s(x)=s0+s1 x, positive tau and nonnegative weights w_i, consider

    p(x,z)=A(x)+sum_i[k_i-2s(x)w_i]z_i
                       -2tau sum_(i<j)w_i w_j z_i z_j. (1)

There are NO outside own-square terms. Assume p>=0 on its whole box.
No extremality or all-real-center premise is imposed, and r may be
positive, zero or negative.

**Theorem.** The polynomial p belongs to the cone of global affine SOS
plus nonnegative multiples of all ordinary box RLT quadratics in(x,z).
Thus every mass-one full shared PSD/RLT moment matrix has L(p)>=0.
The PSD block may grow with N; this does not claim a bounded-block
representation or preservation of a prescribed auxiliary joint law.

The one nontrivial imported coefficient theorem is accepted R18:
EVERY box-nonnegative star polynomial

    q(x,u)=r x²+v x+c+sum_B(e_B+f_B x)u_B, r>=0,

has a global affine-SOS/full-RLT certificate. Its exact source is
[the signed-torso manuscript](../../../signed-torso-width/note.md), SHA
439974c790963c384a740ef5f66c13a8b9a1e035e7e4e12ef3f9fc571ec90e13,
accepted in parent-checks/signed-star-polynomial-acceptance/acceptance.json.
The FULL source and exact receipt were read. The needed statement is its
Section2 coefficient theorem, not a guessed hull statement with extra
edges, not R19's qualitative curvature insertion, and not a theorem
restricted to extreme q. Both its support and nonnegative center-curvature
hypotheses will be checked explicitly below.

## 2. Zero weights and exact prefix minimization

If w_i=0, its only term is k_i z_i. Write

    k_i z_i=min(0,k_i)+g_i(z_i),

where g_i=k_i z_i for k_i>=0 and g_i=(-k_i)(1-z_i) otherwise. Each g_i
is a nonnegative literal. Subtract their simultaneous minimum and remove
those variables. The reduced polynomial stays nonnegative because it is
an endpoint restriction of p. Add the literals back at the end. If no
positive weight remains, the reduced polynomial is univariate and has
the usual degree-two interval certificate; this is also covered below
by taking no blocks. Hence assume w_i>0.

For fixed x, p is multiaffine in z, so its minimum occurs at a Boolean
vertex. For Boolean z, W=sum_i w_i z_i and

    -2tau sum_(i<j)w_i w_j z_i z_j
                 =-tau W²+tau sum_i w_i² z_i.

Using -tau W²=min_u[tau u²-2tau u W], minimization over binary z gives

    min_z p(x,z)
      =min_u {A(x)+tau u²
          +sum_i min[0,k_i+tau w_i²-2(s(x)+tau u)w_i]}. (2)

This minimum exists: the finite binary set is compact and each u branch
is coercive. Sort the fixed thresholds

    theta_i=(k_i+tau w_i²)/(2w_i)                    (3)

in nondecreasing order. For a given u, every negative-cost bit precedes
every positive-cost bit. All tied zero-cost bits can be chosen together
as0 or1 without changing the value. At a jointly minimizing u, make one
such complete tie-group choice. It is a prefix in any fixed ordering
within ties and attains the joint minimum. Minimizing u again for that
prefix cannot lower the global minimum. Therefore

    min_z p(x,z)=min_(j=0,...,N)p(x,1_{1,...,j}).       (4)

This proof includes ties and arbitrary weights. It does not assert that
ALL minimizers are prefixes. In particular p is box-nonnegative iff ALL
N+1 core prefix polynomials are nonnegative on the core interval.

## 3. Lower-hull blocks and RLT-exact discarded terms

Use the threshold order(3). Define prefix weights and binary costs

    W0=K0=0,
    Wj=sum_(i<=j)w_i,
    Kj=sum_(i<=j)k_i-2tau sum_(i<l<=j)w_i w_l.

All Wj strictly increase. Take the LOWER convex hull path of the N+1
points(Wj,Kj), from index0 to N. Collinear intermediate vertices may be
removed; all retained segment slopes are then strictly increasing.
Keeping them instead would merely replace strict by weak increase.
Every segment lies below all intermediate prefix points. These elementary
finite convex-hull properties require no optimizer or conditioning premise.

Consecutive hull vertices a<b define a block B={a+1,...,b}. Let

    W_B=Wb-Wa,
    sigma_B=(Kb-Ka)/W_B,
    lambda_B=sigma_B+2tau Wa.

The intrinsic binary cost of all leaves in B is
sum_B k_i-2tau sum_(i<j in B)w_i w_j=lambda_B W_B. Set

    D_B(z_B)=sum_(i in B)k_i z_i
        -2tau sum_(i<j in B)w_i w_j z_i z_j
        -lambda_B sum_(i in B)w_i z_i.              (5)

This polynomial has no core variable and no own-square terms. Its
thresholds under(3) are theta_i-lambda_B/2, so their order is inherited
from the global order. By(4), its minimum is an INTERNAL prefix of B.
For that prefix ending at j, its value is exactly

    Kj-Ka-sigma_B(Wj-Wa)>=0,                         (6)

because the lower-hull segment lies below the intermediate point.
Thus D_B>=0 on the whole cube, including all non-prefix vertices by
its own prefix minimization theorem and all non-Boolean points by
multilinear interpolation.

Moreover D_B is already PAIR-RLT exact. Its pair coefficients are
nonpositive. For any mass-one RLT functional with means m_i and supplied
pairs X_ij<=min(m_i,m_j), negative coefficients give

    L(D_B)>=D_B evaluated with X_ij=min(m_i,m_j).

One common uniform random U0 and bits1[U0<=m_i] realize those comparison
pairs. The right side is E D_B(bits)>=0. This comparison does not preserve
the input X and does not need a global joint law for it.

For an actual coefficient certificate, finite LP duality applies to the
bounded mean/pair RLT polytope: the argument proves its minimum for D_B
is zero, attained at the empty/full binary vertices. Strong finite LP
duality therefore expresses D_B as a nonnegative combination of literal
and ordinary pair-RLT polynomials. The literal terms themselves lie in
the affine-SOS/RLT cone. No matrix-size, encoding or exact Gram recovery
bound is inferred from this existence statement.

## 4. The remaining polynomial is a valid one-center star

Put u_B=sum_(i in B)w_i z_i/W_B, which belongs to[0,1]. Subtracting(5)
from p leaves the exact polynomial

    p_tilde(x,u)=A(x)+sum_B[lambda_B-2s(x)]W_B u_B
                     -2tau sum_(B<C)W_B W_C u_B u_C.

Here A includes the constants from any zero-weight variables already
peeled. Define

    q_chain(x,u)=A(x)+sum_B W_B[sigma_B-2s(x)]u_B.

The exact identity is

    p(x,z)=sum_B D_B(z_B)+q_chain(x,u(z))
                 +2tau sum_(B<C)W_B W_C(1-u_B)u_C,   (7)

plus the nonnegative peeled zero-weight literals. All cross-inversion
multipliers are nonnegative. No term of degree three or four occurs.

The slopes sigma_B are ordered. At ANY fixed x, minimizing q_chain over
independent u_B selects precisely the negative coefficients
sigma_B-2s(x), so a block prefix is a minimizer. Tied zero coefficients
may again be chosen together as a prefix. At such a prefix ending at
hull vertex j,

    q_chain(x,1_prefix)=A(x)+Kj-2s(x)Wj
                     =p(x,original prefix j)>=0.

Consequently q_chain>=0 on its ENTIRE box. It has exactly one center x,
no u_B own squares, no u_B u_C products, and center-square coefficient r.
For r>=0 it therefore satisfies EVERY premise of the accepted R18
coefficient theorem. That theorem supplies its global affine-SOS/RLT
certificate. It imposes no extremality or independent-page assumption.

For r<0 no R18 premise is needed. Interpolation in x gives

    q_chain=(1-x)q_chain(0,u)+x q_chain(1,u)-r x(1-x).

The endpoint functions are nonnegative affine functions of u, each equal
to its attained nonnegative minimum plus nonnegative leaf literals. The
products with x or1-x are ordinary RLT products; -r>=0 multiplies its
cap. Thus this boundary case has a degree-two RLT certificate as well.
This includes a collapsed list of blocks; r=0 is also covered by R18's
explicit affine-center case.

## 5. Pulling the certificate back to original physical variables

An affine square in(x,u) becomes an affine square in(x,z), preserving
its degree and global PSD meaning. For distinct blocks, literal products
expand as positive weighted sums of original pair literal products,
since1-u_B=sum_(i in B)gamma_i(1-z_i), gamma_i=w_i/W_B.
The same holds between x and one aggregate. The only additional check
is a single aggregate cap:

    u_B(1-u_B)=sum_i gamma_i z_i(1-z_i)
                 +sum_(i<j in B)gamma_i gamma_j(z_i-z_j)². (8)

All coefficients are nonnegative, and the second summands are affine
squares. The identity follows by expanding and using sum gamma_i=1.
Therefore EVERY generator in the accepted q_chain certificate pulls back
into the original global affine-SOS/RLT cone. Equivalently any full
original PSD/RLT matrix induces a valid full PSD/RLT matrix on the core
and all aggregates by one fixed affine congruence. Its aggregate caps
follow from(8), not from an unsupported claim about the original joint law.

The D_B terms and cross inversions in(7) are RLT-certified already.
Adding all these certificates proves the theorem. The physical support
can involve all outside variables through global affine squares and
aggregates. This is an exact implication of the full shared matrix, not
a claim that the remainder has support only on the core or one small block.

## 6. Consequence for p_T and the adaptive bound

A structured remainder p=C-B²/(4a)>=0, a>0, may have arbitrary signs
r_i=d_i-f_i²/(4a) on its own squares. For ANY singleton T, the Bernoulli
truncation

    p_T=p+sum_(i notin T)r_i y_i(1-y_i)

is box-nonnegative: conditionally round outside coordinates independently
to bits of their original means and take the expectation of p. Its outside
own-square coefficients vanish. After literal alignment its outside pair
coefficients are negative rank one, and all core–outside coefficients are
proportional to the same weights. It has exactly form(1), with tau>0;
zero f_i become the peeled zero weights. Thus the theorem gives

    L(p_T)>=0 under global PSD/RLT.                  (9)

If r_T<=0 this also follows from the older all-nonpositive-own-square
threshold/cap argument. The present pooling proof handles r_T>0. Hence
no exact hull constraint on T alone, T plus one leaf, or T plus two leaves
is necessary for the singleton-core result: the global PSD/RLT premise
is sufficient.

For the original remainder, let E_i=max(r_i,0)L(y_i-y_i²)>=0. Choosing a
singleton with largest E_i in(9) improves the prior adaptive estimate to

    L(p)>=-sum_i E_i+max_i E_i,                       (10)

with the maximum taken as zero when there are no leaves. This is a
fixed-objective, query-dependent bound. It does not prove that its tail
has o(k^-2) decay, and it does not resolve localization for TWO or more
positive-curvature core variables. The accepted zero-defect gap remains
compatible with(10); no allowance vanishing solely with completion-square
energy has been proposed.

## 7. Targeted evidence, failed screens and limits

The independent Fraction checker imports no scientific source module.
Its FIRST run passes3,815 exact assertions on seven prescribed construction
fixtures. These include threshold ties, a single pooled block, multiple
blocks, collinear lower-hull points, zero weights, all-zero weights and
positive/zero/negative core curvature. It verifies complete Boolean minima
against ALL prefixes, each block's vertex/RLT nonnegativity, every exact
decomposition term in(7), aggregate caps(8), and all scalar prefix minima.
Finite fixtures guard algebra; Sections2–5 prove the all-N theorem.

Before this proof was found, the parent requested targeted screens of
three already ACCEPTED four-leaf/all-actual-triple witnesses. Each singleton
curvature truncation had POSITIVE moment value in all twelve cases. The
old/scaled orthant rows also yield invalid all-real-center or truncated
remainders in some cases. These were failed counterexample attempts,
not newly feasible gaps or a general exactness proof. check-results.json
records each exact value and each true truncated-cube minimum; their
baseline provenance is the pinned accepted R16/R17 receipts. No original
certificate writer was run, and no unverified triangle-only point was
relabeled as an actual-triple witness.

The full R18 source and receipt were read; they certify precisely the
leaf-affine star needed in Section4. Their auxiliary moments need not be
preserved by a true law, but their coefficient theorem provides the direct
SOS/RLT implication used here. No extra-edge hull extension is assumed.
Other new working sources and ongoing reviews were excluded. No numerical
optimizer, parameter search, external network, installation, original writer
replay, project-wide/CI check, commit or integration was used.

All new files are confined to this NEW localization owner, with canonical
resolved guards before every mkdir/write/output. The prior frozen remainder
package and its old date remain unchanged. This is a substantive exact
singleton localization result, requiring multiple OTHER complete reviews;
no broader locality order, uniform convergence exponent, encoding bound,
solver benefit or external priority is claimed.
