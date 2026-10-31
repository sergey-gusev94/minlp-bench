# A polynomial full-Shor lift for a star with one positive square

Research author manuscript, 27 October 2026. **PROVISIONAL.** This is neither an independent review nor an accepted result. Two OTHER whole-claim reviews are required, including the extreme-ray argument and every boundary case. The parent and this author independently discussed the direction; neither counts as a reviewer. External priority is unresolved pending the separate repository prior audit.

For a pure star with one positive-square center and arbitrarily many negative-square or loopless leaves, the proposed theorem proves exactness of the complete full Shor/RLT projection. The proof below supplies a polynomial-size SDP formulation, replacing the accepted boundary-state construction's `2^n` component blocks by one PSD block of order `n+2` and `O(n^2)` ordinary RLT rows. It uses all pairwise RLT rows on the auxiliary leaf-leaf entries of the same full matrix; independent exact edge hulls are insufficient.

The requested junction-tree torso formulation was already present in the accepted signed-component corollary and the older graph manuscript. This report does not repackage it as new. The new candidate is a compression for the high-degree boundary of a **single positive vertex**. Its least-law membership formula is also established prior work; the proposed new consequence is exactness of a fixed polynomial-size full-Shor formulation.

## 1. Objects and theorem

Let `x=(t,z_1,...,z_n)` range over `[0,1]^(n+1)`, with no edges except `t*z_i`. Retain the center and leaf means, the `n` star products, the center square, and optionally a square at each leaf. The center square has nonnegative slack; each retained leaf square has nonpositive slack. Write

    K=conv{(t,z,(t*z_i)_i,t^2,(z_i^2)_(i in N)):x in [0,1]^(n+1)},
    H=K + {nonnegative center-square slack,
           nonpositive square slack at i in N},                 (1)

where `N subset {1,...,n}` labels the negative-loop leaves. Leaves outside `N` have no retained square. There are no products between distinct leaves in the target.

Use mean `m=E t`, leaf means `q_i`, star products `w_i`, observed center epigraph `u`, and observed negative-leaf hypographs `d_i`, `i in N`.

**Proposed theorem.** The following fixed extended formulation describes exactly `H`, for every `n>=0`:

    M = [[1, m, q^T],
         [m, v, w^T],
         [q, w, Z]] PSD,                Z_ii=q_i,                (2)
    m-v>=0,
    w_i>=0, m-w_i>=0, q_i-w_i>=0, 1-m-q_i+w_i>=0,
    Z_ij>=0, q_i-Z_ij>=0, q_j-Z_ij>=0,
    1-q_i-q_j+Z_ij>=0                                      (i<j), (3)
    u>=v,                      d_i<=q_i                       (i in N). (4)

The variables `v` and the off-diagonal entries of `Z` are auxiliary. The matrix is shared globally. Explicit mean bounds are redundant: PSD and `v<=m` imply `0<=m<=1`; PSD and `Z_ii=q_i` imply `0<=q_i<=1`.

The formulation has one PSD block of order `n+2`, `1+4n+4*binom(n,2)=2n^2+2n+1` nontrivial ordinary RLT rows, `n` diagonal equations already substituted in (2), one center surplus inequality, and `|N|` negative-square inequalities. It uses `binom(n,2)+1` auxiliary scalar variables if `v` and only the free entries of `Z` are counted. Coefficients are fixed integers of constant magnitude. These are formulation dimensions and row counts, not a polynomial-bit exact-SDP algorithm or runtime claim.

Equivalently, the projection of the usual full Shor/RLT set, followed by the specified signed diagonal rays, equals (1). One may fix the leaf diagonals to their means because increasing them preserves PSD and all RLT constraints, and their surplus can be absorbed in negative square slack.

The theorem does not identify (2) with a joint law preserving every supplied `Z_ij`. It asserts a joint law for the retained star coordinates and the signed square coordinates, with arbitrary alternative auxiliary leaf products allowed. It does not concern exact leaf squares, positive-square leaves, retained leaf-leaf products, or arbitrary additional model rows.

## 2. The key coefficient theorem

Let

    W_n={q(t,z)=a*t^2+b*t+c+sum_i(e_i+f_i*t)*z_i},
    P_n={q in W_n:q>=0 on the full box, a>=0}.                 (5)

The dimension of `W_n` is `2n+3`. All leaves are affine in (5).

For the variables `x=(t,z)`, let `C_n` be the global affine-SOS/RLT cone: sums of squares of affine polynomials plus nonnegative multiples of

    x_j*(1-x_j),
    x_j*x_k, x_j*(1-x_k), (1-x_j)*x_k, (1-x_j)*(1-x_k) (j<k). (6)

**Coefficient theorem.** Every member of `P_n` belongs to `C_n`.

The converse after imposing the support and square restrictions in (5) follows immediately from pointwise nonnegativity of the generators. No order restriction on the final PSD block is hidden in this statement: affine squares may involve all `n+1` variables.

### 2.1 Elementary reductions and the induction

We prove the coefficient theorem by induction on `n`, using complete extreme-ray generation at each fixed `n`.

For `n=0`, a nonnegative convex quadratic on `[0,1]` has the required certificate directly. If its unconstrained vertex lies in `[0,1]`, write it as its nonnegative minimum plus an affine square. If the vertex is left of zero, its linear coefficient and constant are nonnegative, so write `a*t^2+b*t+c`, using `t=t^2+t*(1-t)`. If the vertex is right of one, reflect `t`. The affine case uses endpoint interpolation and the same literal identities.

For any `n`, the case `a=0` is elementary. Interpolate in the center:

    q=(1-t)*g_0(z)+t*g_1(z),

where `g_0,g_1` are nonnegative affine functions on the leaf cube. Such an affine function is its attained nonnegative minimum plus a nonnegative combination of leaf literals `z_i` and `1-z_i`. The displayed products are therefore literal-pair RLT generators, together with nonnegative multiples of `t` and `1-t`. Each center literal is an affine square plus `t*(1-t)`. Thus `q in C_n`.

Next write `ell_i(t)=e_i+f_i*t`. If `ell_i` has constant weak sign on `[0,1]`, remove that leaf by an explicit decomposition. If `ell_i>=0`,

    q=q|_(z_i=0) + ell_i(0)*z_i*(1-t) + ell_i(1)*z_i*t.       (7)

If `ell_i<=0`,

    q=q|_(z_i=1) - ell_i(0)*(1-z_i)*(1-t)
                      - ell_i(1)*(1-z_i)*t.                 (8)

The endpoint polynomial is in `P_(n-1)`, so induction certifies it; every other coefficient in (7) or (8) is nonnegative. These identities cover a missing interaction, an identically zero leaf term, zero slope, and a threshold at or outside either box endpoint. Embedding a smaller affine Gram matrix and its RLT rows into the larger variable set preserves its certificate.

The only rays still requiring analysis have `a>0` and, for every leaf, `f_i!=0` and an interior sign-changing threshold. Independently complement leaves to make every `f_i<0`. Complementation preserves (5), its nonnegative-center-square condition, and the certificate cone (6). Put

    alpha_i=-e_i/f_i in (0,1),
    Y_i(t)=0 for t<alpha_i and 1 for t>alpha_i,
    F(t)=min_z q(t,z)=a*t^2+b*t+c+sum_i min(0,ell_i(t)).       (9)

At a threshold the minimizer need not be unique, but the next argument proves that thresholds cannot be zero centers.

### 2.2 Zeros and complete contact domination

Group coincident thresholds, and let `h<=n` be the number of distinct events. The `h+1` open clipping cells have the same strict half-curvature `a>0`. At every threshold, `F` is continuous and its derivative has the strictly negative jump given by the sum of that group's `f_i`.

A zero cannot occur at an interior threshold. Nonnegativity would make it a local minimum, requiring the left derivative to be nonpositive and the right derivative to be nonnegative. Their strictly downward jump makes that impossible. Thus every zero has a unique binary minimizing leaf vector `Y(u)` and strictly nonzero inward leaf gradients. On each clipping cell, a strictly convex quadratic that is nonnegative on that cell has at most one zero in the cell together with any available box endpoint. Two distinct zeros would give strictly negative values between them. Consequently the finite zero-center set has size

    K<=h+1<=n+1.                                           (10)

The assertion includes `K=0`. A zero in `(0,1)` is stationary; an endpoint zero may be stationary or have a nonzero inward derivative. Let `e` count the latter endpoints, so `0<=e<=2`.

For `p in W_n`, impose at each zero center `u` the value contact

    p(u,Y(u))=0,

and also the center contact

    partial_t p(u,Y(u))=0  whenever F'(u)=0.                (11)

The total contact rank is at most `2K-e`.

**Complete domination lemma.** Every `p` satisfying (11) obeys `|p|<=A*q` on the entire box for some finite `A`.

To prove this, choose a small center neighborhood of each zero that does not meet a threshold, so the minimizing binary pattern is constant. There,

    q(t,z)=F(t)+sum_i |ell_i(t)|*|z_i-Y_i(u)|.              (12)

Every `|ell_i|` is bounded below positively on that closed neighborhood. Also

    p(t,z)=R(t)+sum_i ell_i^p(t)*(z_i-Y_i(u)),
    R(t)=p(t,Y(u)),                                       (13)

with bounded affine coefficients `ell_i^p`. At a stationary zero, `F=a*(t-u)^2` on the cell and (11) makes `R` vanish to order at least two, so `|R|<=A*F`. This applies also to a stationary box endpoint. At a nonstationary endpoint zero, `F` has a simple inward zero, while the value contact gives the same or higher root order for `R`; the same bound follows on a sufficiently small one-sided neighborhood. Equations (12)–(13) control all leaf deviations by their strict inward gradients. Away from these finitely many neighborhoods, the continuous `F` has a positive lower bound, so compactness bounds `|p|/q`. If there are no zeros, use the positive global minimum of `q` directly. This proves complete domination.

No leaf derivative contacts are missing here: all zero centers are strictly away from thresholds, so every minimizing leaf is at a bound with a strictly positive inward derivative. The lemma would not hold with this short contact list in the strictly positive leaf-curvature setting; the present proof uses affine leaves essentially.

### 2.3 Every remaining extreme ray is a serial chain

Suppose a ray in the remaining case is extreme in `P_n`. The vector space of perturbations satisfying (11) includes `q`. If the contact rank were below `dim(W_n)-1=2n+2`, that space would contain a `p` not proportional to `q`. Complete domination gives `q+epsilon*p,q-epsilon*p>=0` on the whole box for sufficiently small `epsilon>0`. Shrink `epsilon` to retain the strict positive center coefficient `a`. Both perturbed polynomials lie in `P_n`, contradicting extremality. Thus

    2n+2 <= contact rank <= 2K-e <= 2n+2-e.                (14)

Equality forces `K=n+1`, `e=0`, and `h=n`: all thresholds are distinct, every clipping cell has one stationary zero, and there are no nonstationary endpoint zeros. Relabel the leaves in threshold order. Write their zero centers as

    0<=r_0<r_1<...<r_n<=1,
    Delta_i=r_i-r_(i-1)>0.

The strict ordering follows because the zeros belong to distinct cells with a threshold strictly between them. The outer zero centers may equal the center endpoints, and are stationary there.

On cell `j`, the reduced quadratic is exactly `a*(t-r_j)^2`. The first cell has all leaves zero, giving `b=-2a*r_0` and `c=a*r_0^2`. Passing through threshold `i` adds the affine term `ell_i`, so

    ell_i(t)=a*(t-r_i)^2-a*(t-r_(i-1))^2
            =-2a*Delta_i*t+a*Delta_i*(r_i+r_(i-1)).         (15)

In particular `alpha_i=(r_i+r_(i-1))/2`, including all endpoint configurations above. Hence the polynomial is exactly the following global certificate:

    q = a*(t-r_0-sum_i Delta_i*z_i)^2
        + a*sum_i Delta_i^2*z_i*(1-z_i)
        + 2a*sum_(j<i) Delta_i*Delta_j*z_i*(1-z_j).          (16)

Expanding the affine square gives the desired star products. The leaf-square terms cancel against the second sum, and every forbidden leaf-leaf product cancels against the third sum. Its leaf-linear coefficient is

    a*Delta_i*(2*r_0+Delta_i+2*sum_(j<i)Delta_j)
      =a*Delta_i*(r_i+r_(i-1)),

as required by (15). All multipliers in (16) are nonnegative. Complementing the leaves back preserves the SOS/RLT class.

Repeated thresholds cannot be missed extreme rays: before (14) they give `h<n`, hence `K<=h+1<n+1`, and the contact rank is too small. Endpoint thresholds were already handled by (7)–(8), including zero inward derivatives there. Missing and zero interactions were handled by the same sign-fixed decomposition.

### 2.4 Extreme-ray generation and closure

The cone `P_n` is closed, convex and pointed. Pointedness follows because a polynomial and its negative cannot both be nonnegative on a box with interior unless the polynomial is zero. Let `I(q)` be its box integral. A nonzero nonnegative polynomial has positive integral. The function `integral |q|` is a norm on the finite-dimensional space `W_n`, equivalent to a coefficient norm. Therefore

    A_n={q in P_n:I(q)=1}

is compact and convex. Its extreme points correspond to the extreme rays of `P_n`. The finite-dimensional compact extreme-point theorem expresses every point of this base as a finite convex combination of extreme points. For each ray, either (7)–(8) and induction, the `a=0` argument, or (16) supplies its certificate. Thus every `q in P_n` is in `C_n`, completing the induction and the coefficient theorem.

For completeness, the certificate cone `C_n` is itself closed. Every generator in (6) has positive integral. The Gram integral `J=integral (1,x)(1,x)^T` is positive definite. In a coefficientwise convergent sequence of certificates, positivity of all summands bounds each RLT multiplier and bounds `tr(JG)` for the PSD Gram matrix `G`; hence it bounds `G`. A convergent common subsequence supplies a certificate for the limit. This is a direct boundedness argument, not a claim that arbitrary SDP images are closed.

## 3. Proof of the signed hull theorem

A valid affine inequality for (1), including its constant, pulls back to a box-nonnegative sparse quadratic

    Q=a*t^2+b*t+c+sum_i[d_i^coef*z_i^2+(e_i+f_i*t)*z_i],
    a>=0,       d_i^coef<=0 for i in N,
    d_i^coef=0 for i not in N.                             (17)

The square signs are forced by the signed rays. Avoid confusing the coefficient `d_i^coef` with an observed negative square coordinate `d_i`.

For each negative coefficient use established endpoint interpolation in that leaf:

    rho_i Q=Q+d_i^coef*z_i*(1-z_i).

It is nonnegative because it interpolates two nonnegative endpoint restrictions. It removes exactly the negative square coefficient and changes no mixed coefficient. Repeating gives

    Q=Q_0+sum_(i in N)(-d_i^coef)*z_i*(1-z_i),
    Q_0 in P_n.                                           (18)

This is the established cap-cone decomposition from the repository, used with its explicit support preservation. By Section 2, `Q_0` has a global SOS/RLT certificate. At any feasible matrix (2)–(3), moment evaluation is nonnegative on every certificate summand and evaluates each leaf cap to `q_i-Z_ii=0`. Thus `L(Q)>=0`. Substituting observed center square `u>=v` and observed negative square `d_i<=q_i` can only increase the valid inequality, because their coefficients have the signs in (17). Every point of the proposed formulation satisfies every affine inequality valid for `H`.

The target `H` is closed: its compact true-moment hull plus its closed signed coordinate cone is closed, by passing to a convergent subsequence in the compact part. Convex separation therefore places the formulated point in `H`.

Conversely, independently round every leaf of an original box atom to a Bernoulli variable with its conditional original mean, keeping the center fixed. Means and star products are preserved, center square is unchanged, and leaf square becomes its mean. Negative square slack then restores any original negative square value, since `z_i^2<=z_i`; loopless leaves have no square obligation. The resulting finite joint law supplies a matrix in (2)–(3), while (4) restores the signed coordinates. Mixtures prove the other inclusion. This completes the proposed hull theorem.

Starting instead from full Shor/RLT with unfixed compact leaf diagonals, increase each such diagonal to `q_i`. This adds a nonnegative diagonal matrix, preserves PSD, preserves all off-diagonal RLT rows, and retains the diagonal cap. Negative observed squares can still be recovered by downward slack. Consequently that conventional signed full-Shor projection is exactly the formulation (2)–(4).

At homogeneous mass `p>=0`, replace the leading 1 and every RLT constant 1 by `p`; retain `Z_ii=q_i`, `v<=m`. At `p=0`, PSD kills all means; the diagonal relations and cap kill all diagonal moments; PSD then kills every mixed entry. The compact part has only zero at zero mass. The only remaining visible zero-mass directions are precisely the specified signed square rays. Normalized pre-slack variables are bounded by one, so their projection is compact and addition of signed rays remains closed.

## 4. A polynomial SDP for the square and reciprocal common-factor hulls

The pure-star theorem also gives an exact compact square-anchor formulation when no leaf squares are retained. Let

    K_square=conv{(t,t^2,z,t*z):0<=t<=1, z in [0,1]^n}.

Then (2)–(3), with the observed square fixed to `v`, describes `K_square` exactly. Indeed, Section 3 with no negative-loop coordinates first supplies a true law with center square at most `v`. The diagonal cap gives `v<=m`. Partially round the center to its conditional Bernoulli value, preserving every mean and star product, until its square reaches `v`; the mixture parameter is `(v-s)/(m-s)` when the true square is `s<m`. If `s=m`, the bounds force equality. Thus the supplied center square is attained. Conversely every true law can have its leaves conditionally binaryized and supplies (2)–(3). This is the established cap/rounding mechanism, not a new gluing principle.

An affine scalar change gives the same compact formulation on any known interval `[l,h]`, `l<h`: use a full matrix of unnormalized mass `p`, scalar first moment `r`, scalar square `s`, leaf means `Q`, and scalar-leaf products `W`. Its scalar cap is `(l+h)r-s-lh*p>=0`; its scalar-leaf RLT rows are

    W_i-l*Q_i>=0, h*Q_i-W_i>=0,
    r-W_i-l*(p-Q_i)>=0, h*(p-Q_i)-(r-W_i)>=0.

Leaf-pair RLT uses mass `p` and means `Q`, and leaf diagonals equal `Q`. This follows by a fixed affine congruence from (2)–(3), including the normalization `p>0`. It is an exact square-coordinate formulation, without center slack after fixing `s`.

**Reciprocal corollary.** Fix `0<a<b`. The compact graph hull

    K_rec=conv{(X,1/X,Y,X*Y):a<=X<=b, Y in [0,1]^n}

has the following polynomial-size affine SDP lift. Write its retained coordinates as `(m,t,q,w)`, and put `l=1/b`, `h=1/a`. Impose `a<=m<=b`, introduce a symmetric auxiliary leaf matrix `Z`, and require

    A=[[m, 1, w^T],
       [1, t, q^T],
       [w, q, Z]] PSD,                 Z_ii=w_i,              (19)
    (l+h)-t-lh*m>=0,
    q_i-l*w_i>=0, h*w_i-q_i>=0,
    1-q_i-l*(m-w_i)>=0, h*(m-w_i)-(1-q_i)>=0,
    Z_ij>=0, w_i-Z_ij>=0, w_j-Z_ij>=0,
    m-w_i-w_j+Z_ij>=0                         (i<j).          (20)

There is one PSD block of order `n+2`, `2n^2+2n+1` scalar RLT rows, the two explicit scalar mean bounds, and `binom(n,2)` auxiliary scalar variables after substituting the diagonal. Every coefficient is rational when `a,b` are rational. The claim is polynomial formulation size, not a polynomial-size SOCP or polynomial-bit exact SDP method.

Here is the full projective proof. From a finite reciprocal graph law, replace each atom weight `theta` by `theta*X/m` and set `S=1/X`, retaining the same leaf value. The new law has

    E S=1/m, E S^2=t/m, E Y=w/m, E(SY)=q/m.

Thus `A/m` is exactly the compact square-anchor moment matrix on `[l,h]` under this reweighted law, with binary leaves if needed. Its homogeneous RLT rows are precisely (20), so the law lifts.

Conversely any feasible point has `m>=a>0`. Normalize `A/m`. The square-anchor consequence proved above, after the fixed affine interval change, supplies a finite law of `(S,Y)` on `[l,h] x [0,1]^n` with exactly the four displayed moment vectors. Replace each normalized law weight `lambda` by `m*lambda*S` and put `X=1/S`. These weights are nonnegative and sum to `m*E S=1`. Their moments are

    E X=m, E(1/X)=t, E Y=q, E(XY)=w.

This proves exactness of (19)–(20), including both directions and all endpoint or zero leaf-mass cases. No zero-mass projective division occurs because `m>=a>0`. Only unretained auxiliary leaf products are allowed to change in the representing law.

The positive projective correspondence itself is established prior work, explicitly applied to this square/reciprocal pair in the anchor manuscript. The useful new consequence, if the coefficient theorem passes review and the prior audit finds no equivalent result, is a **polynomial-size fixed SDP** for the entire arbitrary-leaf reciprocal block. The existing manuscript gave polynomial original-coordinate oracles and a generic exponential-size SOCP formulation, while explicitly leaving polynomial conic size unestablished. If the scalar interval collapses to `a=b>0`, the reciprocal hull instead has the direct linear description `m=a`, `t=1/a`, `w=a*q`, `0<=q<=1`; the nondegenerate projective normalization need not be used. A collapsed square-factor interval likewise fixes its scalar coordinate and every scalar-leaf product linearly.

This corollary closes that local formulation-size question conditionally on the present new proof; it does not replace or claim the established least-law oracle as new.

## 5. What is established prior work and what remains open

The torso-junction-tree mechanism is already in the accepted `directions/signed-star-component-lift/note.md` and `paper-box-quadratic-hulls/sections/07-graphs.tex`, `graph:small-components`. For one positive vertex joined to `n` negative leaves, its component boundary is the entire leaf set, so its torso is `K_n` despite the original graph being a tree. That construction has one local component block per binary boundary state. The proposed theorem replaces that exponential dependence for this specific pure-star class.

The exact least common scalar law is also established in `paper-convex-order-hulls/sections/05-anchors.tex`, `anchor:least-law`, `anchor:leaf-law`, and `anchor:general-hull`. On the unit center box its call function is

    max{0,m-s,w_i-q_i*s,m-w_i-(1-q_i)*s:i=1,...,n},

and it minimizes the scalar square moment. The paper's positive lower endpoint convention can be met by the harmless translation `X=1+t in [1,2]`; no reciprocal or endpoint-zero projective argument is needed. This provides an independent established membership characterization but does not itself give a polynomial-size fixed conic lift. The paper explicitly distinguishes polynomial separation from polynomial conic formulation size.

The repository's page-gluing example already proves failure of independent edge laws with shared center first and second moments. It is excluded by full Shor/RLT, so it cannot refute the proposed theorem. Prior comparisons retaining additional leaf-leaf products concern a different projection. The present claim applies to all negative leaf square coefficients, which reduce to affine leaves through (18), not to arbitrary positive leaf curvatures.

The needed classical tools are affine SOS/RLT positivity, box complementation, elementary polynomial root orders, finite-dimensional compact extreme-point generation, and closed convex separation. The proposed chain classification in Section 2 is reconstructed here rather than imported from the different positive-three-leaf classification. The theorem does not use the accepted star3 result, a copositive graph theorem, or a convex-order theorem as an unproved mathematical input.

No polynomial-size SOCP lift with uniformly bounded block order is established here; the reciprocal corollary supplies only the displayed polynomial SDP. The single PSD block grows with `n`. No extension to retained leaf products, other positive components, nonempty negative interaction graphs, exact leaf squares or arbitrary added model rows follows. Prior and publication novelty remain unresolved under the repository-only source restriction.

## 6. Exact checks and review obligations

The targeted standard-library checker verifies (16) by exact coefficient expansion for arbitrary rational serial examples, their zero centers and contact ranks; it covers all leaf complements, stationary center endpoints, coincident interior thresholds that are nonextreme, both threshold endpoints and sign-fixed removals, missing/zero leaf terms, the affine-center reduction, and negative-square interpolation. It also evaluates rational full-moment examples after binary leaf rounding with signed slack and verifies the reciprocal reweighting, direct matrix, every transformed RLT row, inverse weights, and collapsed reciprocal interval. These are algebra and boundary regression checks; they do not replace the quantified extreme-ray and domination proofs.

Inputs and exact commands are recorded in `source-manifest.json` and `commands.md`. All writes are confined to this directory. No browsing, network access, downloads, installation, solver integration, numerical solver, project-wide verification or CI inspection was used. No child agents were spawned by this author. The report needs two OTHER complete reviews before promotion, with particular attention to the strict downward-jump zero exclusion, complete domination at stationary and nonstationary endpoints, the contact-rank dimension, induction through sign-fixed leaves, extreme-point generation, the exact signed projection in Section 3, and the entire compact-square/reciprocal formulation and reweighting in Section 4.
