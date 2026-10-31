# Three-role anchor cuts for arbitrary cardinality, with exact quadratic pricing

Research author: 26 October 2026. **PROVISIONAL AUTHOR RESULT.** This is
authorship and self-audit, not an independent review. TWO OTHER complete
whole-claim reviewers must pass the final frozen package before acceptance.
No parallel new audit or parallel three-role author note was read. The
three-role core supplied by the parent is shared work and must be counted
ONCE. This note reconstructs it and develops the cardinality lifting,
complete pricing algorithm, encodings and baseline comparisons.

## 1. Exact domain, retained coordinates and conclusions

Let `n>=3` and let `2<=K<=n-1` be an integer, supplied as part of the input.
Let `h:[0,1]->R` be convex and continuously differentiable, with finite
one-sided endpoint derivatives consistent with the derivative on the
interval. Define

    P_K={z in [0,1]^n: sum z<=K},
    G_h={(s,z,y,t): 0<=s<=1, z in P_K, y_l=s*z_l, t>=h(s)}.

The object is the ordinary epigraph hull `conv(G_h)` retaining ALL coordinates
`(m,q,v,t)`, where `m=E S`, `q=E Z`, `v=E(SZ)` and
`t=E h(S)+xi`, `xi>=0`. In particular `v` is not an independent flow in
this source. No additional joint-law assumption is imposed.

The vertices of `P_K` are precisely the binary vectors of total at most
`K`. Indeed two fractional coordinates can be oppositely perturbed if the
total is tight, and a single fractional coordinate cannot have integral
total `K`. If the total is slack, one fractional coordinate can itself be
perturbed both ways. These perturbations exclude every nonbinary vertex.
The converse follows from the coordinate bounds. Decomposing `z` into these
vertices at FIXED `s` preserves `s,z,sz,h(s)`. Hence binary and continuous
leaves have the same hull in these retained coordinates. This is not a
claim about arbitrary further restrictions before taking a hull.

The graph with `t=h(s)` is compact. Its ordinary convex hull is compact in
finite dimension, and its sum with the nonnegative `t` ray is closed.
To check the last assertion directly, a convergent sequence in that sum
has a convergent subsequence of its compact summands; subtracting these
leaves a convergent sequence on the closed ray. Consequently ordinary and
closed epigraph hulls agree. Probability notation introduces no extra
closure: barycenters of the compact graph lie in its ordinary convex hull.

For ordered distinct `i,j,k`, choose a set `F` of `K-2` other indices.
For a FIXED parameter `rho in [0,1]`, put

    p0=h'(0), p1=h'(1), p=h'(rho), c=h(rho)-rho*p,
    alpha=h(1)-p1, beta=c-alpha,
    R_i=(h(0)-alpha)*q_i+(p0-p1)*v_i,
    H_k=q_k-v_k,
    L_F=sum_{l in F}(1-q_l),
    A=-1+m+q_j+H_k,
    D=R_i+alpha*(2-m-q_j-H_k)+p1*(m-v_j),
    A'=A-L_F, D'=D+alpha*L_F, b=v_j.

The candidate row is valid:

    t >= D+A*c+v_j*p-beta*L_F
       = D'+A'*[h(rho)-rho*h'(rho)]+b*h'(rho).       (1)

All roles, `F` and `rho` are constants when issuing this affine row. It
uses at most `K+1` indicator coordinates and ONLY THREE product coordinates.
Expanded coefficients are

    constant: 2*alpha-c-(K-2)*beta
    m:        p1-alpha+c
    q_i:      h(0)-alpha       v_i: p0-p1
    q_j:      beta             v_j: p-p1
    q_k:      beta             v_k: -beta
    q_l, l in F: beta          v_l, l in F: 0.         (2)

The theorem has four parts, proved below:

1. Row (1) is valid for every stated C1 convex anchor. For `K>=3`, each
   filler penalty `beta` is individually minimal with the other core
   coefficients fixed, and all these minimal penalties are simultaneously
   valid. Larger penalties weaken a lower-bound row.
2. The maximum right side over ALL ordered roles, ALL filler sets and ALL
   parameters is computed in `O(n^2+n log n)` arithmetic operations,
   comparisons and anchor/derivative queries, with at most `2n(n-1)`
   fixed-family parameter optimizations. This holds for signed, infeasible
   queried coordinates too, and for variable `K`.
3. Each fixed `(i,j,k,F)` family for a square or shifted reciprocal has an
   exact one-SOC extended formulation, with no sign restriction on `A',b`.
4. For every `K>=2`, an explicit `n=K+3` fiber gives square gap `7/144`
   and reciprocal gap `1/80` over every separately exact real weighted
   aggregate graph-anchor hull. For the square this remains a strict gap
   after adding the exact ordinary rank-one cost comparator defined below.

These are results about this explicit family, not the full hull, the best
normal or normalized efficacy. Added original constraints preserve validity;
they do not imply exactness of the resulting constrained hull. The existence
of examples for `n=K+3` is not a strict-gap assertion at every dimension,
including the distinct pricing boundary `K=n-1`.

## 2. Standalone pointwise proof and exact minimal penalties

Let `L0(s)=h(0)+p0*s`, `Lr(s)=c+p*s` and `L1(s)=alpha+p1*s`
be the three supporting lines. Monotonicity of the derivative and support
at `1` give

    c >= h(1)-p1+rho*(p1-p) >= alpha,
    beta>=0, delta:=c+p-h(1)<=0.                       (3)

Define the unlifted core at a graph point by substituting `m=s,q=z,v=sz`
in `D+A*c+v_j*p`. Its exact eight-pattern table is

| `(z_i,z_j,z_k)` | Core at scalar `s` |
| --- | --- |
| 000 | `L1(s)-beta*(1-s)` |
| 001 | `L1(s)` |
| 010 | `L1(s)+delta*s` |
| 011 | `Lr(s)` |
| 100 | `L0(s)-beta*(1-s)` |
| 101 | `L0(s)` |
| 110 | `L0(s)+delta*s` |
| 111 | `L0(s)+Lr(s)-L1(s)` |

This table follows by collecting the constant and `s` coefficients in (2)
with `F` empty. Every entry except `111` is at most `h(s)` by (3).
In the last case,

    core-h(s) <= Lr(s)-L1(s)
               = beta+(p-p1)*s <= beta.              (4)

At `s=0`, the last bound is an equality, since `L0(0)=h(0)`.

For binary `z`, if the triple has total at most two, subtracting the
nonnegative quantity `beta*sum_F(1-z_l)` preserves validity. If it has
total three, `F` together with the triple has `K+1` distinct indices, so
`sum z<=K` forces at least one inactive filler. Subtracting the penalty
therefore removes the possible defect in (4). For `K=2`, `F` is empty
and the `111` pattern is infeasible. This proves (1) pointwise on all
binary source points and on the entire scalar interval.

For `K>=3`, consider arbitrary real replacement penalties `lambda_l` in
`core-sum_F lambda_l*(1-z_l)`. For each `l in F`, set `s=0`, switch on
the triple and all of `F\{l}`, and switch off every remaining index.
There are exactly `3+(K-3)=K` active indices. The bare defect is exactly
`beta`, and the only nonzero filler deficit is that of `l`. Thus validity
forces `lambda_l>=beta`, regardless of the other penalties. Conversely
`lambda_l>=beta` for all fillers suffices by the preceding proof. The
valid penalty vectors for this fixed core and fixed `F` are therefore
EXACTLY `[beta,infinity)^(K-2)`. This includes `beta=0`. Minimality is
coordinatewise with every other row coefficient fixed; it does not prove
facet status or optimality in a larger class of lifted inequalities.

At a continuous `z in P_K`, use its binary-vertex decomposition at this
same `s`. The lifted expression is affine in `z` when `y=sz`; average the
binary inequalities to obtain the inequality at `z`. Finally average
graph points and add epigraph slack to obtain (1) on `conv(G_h)`.
There is no fractional failure-count argument: `sum_F(1-z_l)>=1`
was used only on binary points with the `111` pattern.

At `rho=1`, derivative consistency gives `p=p1,c=alpha,beta=0`.
At `rho=0`, it gives `p=p0,c=h(0)`. All identities and signs remain
valid. Affine anchors and flat intervals are allowed. Arbitrarily chosen
independent subgradients at coincident endpoints are NOT covered; the
existing repository correction explicitly excludes that extension.

## 3. Exact whole-interval parameter optimization

For fixed roles and fillers, write the objective as

    f(rho)=D'+A'*c(rho)+b*p(rho).                    (5)

If `A'>0`, a maximizer is `rho=clip(b/A',0,1)`. If `A'<=0`, compare
`rho=0,1`. Evaluating both endpoints in every branch is harmless.
These rules hold for all real `A',b,D'`; they do not assume feasible
moments, `b>=0`, second derivatives, or strict convexity.

Here is a proof of every branch. For fixed real `x` and `u<v`, the
supporting-line identity

    L_v(x)-L_u(x)
      =L_v(u)-h(u)+(x-u)*(h'(v)-h'(u))

is nonpositive if `x<=u`. If `v<=x`, the alternative identity

    L_v(x)-L_u(x)
      =h(v)-L_u(v)+(x-v)*(h'(v)-h'(u))

is nonnegative. Thus `rho -> L_rho(x)` rises to `x` and falls afterward
on `[0,1]`, interpreting an outside `x` as a monotone case. Its maximum
is at the clipped `x`, and its minimum is at an endpoint. For `A'>0`,
(5) is `D'+A'*L_rho(b/A')`; for `A'<0`, maximizing it selects a
minimum of that line value. When `A'=0`, (5) is `D'+b*h'(rho)`;
monotonicity of the derivative again gives an endpoint maximum. This
proves the rule including `b=0`, signed ratios and flat regions.

For a generic anchor, exact value and derivative evaluation and exact
comparison are explicit oracle assumptions. A constant number of those
calls is not a statement that an arbitrary function encoding admits
polynomial bit computation. Rational square and shifted-reciprocal data
have the stronger encoding conclusion in Section 6.

## 4. Two choices of `k` for each ordered `(i,j)`

Fix `i,j` and put `d=K-2`. Sort all indices by decreasing `q_l`, using
increasing index to resolve ties. Let `H_ij` be the first `d` eligible
indices after excluding `i,j`, and put

    Lbase=d-sum_{l in H_ij} q_l.

This order depends only on the queried `q`, not on `rho`. For fixed
roles and parameter, `beta>=0` means that the best filler set consists
of the `d` largest `q_l` outside the triple: it minimizes `L_F`.
This remains true if some deficits are negative, if `q` is infeasible,
or if `beta=0`. The filler cardinality is exactly `d`, so negative
scores are not omitted.

If `k` is outside `H_ij` and distinct from `i,j`, the best filler set is
`H_ij`. The entire `k` contribution to the row is `beta*H_k`. Select

    k_out in argmax {q_k-v_k: k outside H_ij, k!=i,j}. (6)

If `k` is inside `H_ij`, let `r` be the first eligible index outside
`H_ij`. The best fillers are `H_ij\{k}` plus `r`, with

    L_F=Lbase+q_k-q_r.

The `k` contribution after lifting is

    beta*(H_k-q_k)+beta*q_r = -beta*v_k+beta*q_r.

All remaining terms are independent of `k` in this inside case. Select

    k_in in argmin {v_k: k in H_ij}.                  (7)

Both choices work for EVERY `rho` simultaneously. At `beta=0` all choices
in a case tie, so these same representatives remain valid. The outside
case is nonempty: there are `n-2-d=n-K>=1` eligible outside indices.
The inside case is omitted when `d=0`. These observations handle `K=2`,
all ties and `K=n-1` without an exception or a numerical tolerance.

For any fixed parameter, a maximizing assignment with the fixed `(i,j)`
has one of these two representatives and its stated fillers. Therefore
the maximum over the original assignments and parameters equals the
maximum over the two representative families and their parameters. This
does not exchange a supremum with an approximation: a finite maximum
over assignments commutes with a maximum over the compact interval, and
the representative domination is pointwise in `rho`. Apply Section 3
to each of those at most two families.

## 5. Prefix implementation and exact cut recovery

The following preprocessing is done ONCE per query:

* The global decreasing-`q` order `order[0:n]`, inverse positions `pos`,
  and prefix sums `Qsum[p]=sum_{a<p} q_order[a]`.
* For every prefix `[0,p)`, its top THREE distinct indices by `-v_l`.
* For every suffix `[p,n)`, its top THREE distinct indices by `q_l-v_l`.

All score lists use increasing index as secondary order. Each adjacent
list is obtained from the preceding list and one new distinct index by
retaining the best three of at most four entries. Thus preprocessing
costs `O(n log n)` sorting plus `O(n)` work and `O(n)` storage. Keeping
three indices, rather than three score values, matters when scores tie.

For each ordered pair `i!=j`, find a prefix length `p` satisfying

    p - 1[pos_i<p] - 1[pos_j<p] = d.                 (8)

Start `p=d`. While the left side is less than `d`, increase `p` by its
deficit. At most two such increases occur: a deficit counts excluded
indices already inside the prefix, and each of the two exclusions can
cause only one increment of the required length. Newly entering excluded
indices cause the possible second increase. The final length satisfies
`p<=d+2=K`. It need not be the shortest such prefix; in particular, for
`d=0`, `p=0` is sufficient. In every case `H_ij` is exactly the eligible
part of this prefix, because (8) gives exactly `d` eligible entries.

Compute its total in constant time:

    sum_H q = Qsum[p] - sum_{l in {i,j}, pos_l<p} q_l.

The first suffix-top-three entry not equal to `i,j` is `k_out`.
Among three distinct entries at most two are excluded; if the suffix
has fewer than three entries, nonemptiness of its eligible part still
ensures success. The first prefix-top-three entry not equal to `i,j`
is `k_in` when `d>0`, by the identical argument. The replacement `r`
is the first of `order[p],order[p+1],order[p+2]` that exists and is
not `i,j`. It exists because at most two entries are excluded and there
is an eligible outside index. This chooses by `q`, whereas `k_out`
chooses by `q-v`; those two scans have different purposes.

For the outside representative, use `L=Lbase`. For the inside
representative, use `L=Lbase+q_k-q_r`. Form `A',b,D'` in constant
work and optimize its parameter. There are `n(n-1)` ordered pairs
and at most two representatives each. Maintain the best value and the
descriptor `(i,j,k,p,case,r,rho)`; do not materialize `F` at each
candidate. The total pricing cost is

    O(n^2+n log n), with <=2n(n-1) parameter optimizations. (9)

For the winning descriptor, enumerate its prefix, remove `i,j` and, in
the inside case, replace `k` by `r`. Because `p<=K`, recovering `F`
and the nonzero coefficient list (2) costs `O(K)`. Store `rho` and
evaluate the chosen tangents exactly before freezing the row. Maximizing
the right side also maximizes violation at fixed queried `t`, since
the coefficient of `t` is always one. This is not maximum efficacy after
an arbitrary rescaling or norm normalization.

The `price` function in `check.py` implements this descriptor algorithm,
with constant work per representative and one final filler reconstruction.
Additional diagnostic loops materialize fillers to cross-check every
descriptor; that extra diagnostic work is not part of (9). No enumeration with exponent
depending on `K` occurs in that algorithm. For `K=2` the older shared
three-role family has linear pricing; the quadratic bound here remains
correct. If one extends the family definition to `n<K+1`, it is empty;
`K=0,1` are outside the main theorem.

## 6. Exact encoding and the two fixed-family SOCs

For rational `m,q,v` let `B` denote their total binary input length,
including `n,K`. The prefix sums may accumulate denominators from ALL
input entries. A common denominator is bounded by the product of the
input denominators, whose bit length is their summed bit length. Prefix
numerators add only the corresponding input magnitude and `O(log n)`
bits. Thus each prefix sum has `O(B+log n)` bits up to a fixed constant;
the correct argument is a total-input bound, not a constant-local-input
bound. An exact rational accumulator with reduction does not require
superpolynomial intermediate lengths. All score comparisons, descriptor
values, ratios, clipping and row coefficients subsequently use bounded
depth rational expressions in these prefix sums and query entries.

For `h(s)=s^2` and `h(s)=1/(1+s)`, every selected parameter and every
output coefficient is rational of polynomial bit length, and polynomially
many standard exact rational operations give polynomial bit work. The
arithmetic count (9) is not a unit-cost bit-time assertion. For arbitrary
real inputs or a generic C1 anchor it is only the specified real/oracle
model; irrational coefficients may be unavoidable. No conditioning or
floating-point reliability result follows.

We use the following classical interval-quadratic fact, with its full
elementary proof. For any real `a,B,G`, the polynomial

    P(r)=a-2*B*r+G*r^2

is nonnegative on `[0,1]` if and only if there exists `lambda>=0` with

    M_lambda=[[a, -B-lambda/2],
              [-B-lambda/2, G+lambda]] positive semidefinite. (10)

Sufficiency follows from
`P(r)=[1,r] M_lambda [1,r]^T+lambda*r*(1-r)`.
For necessity write `e=a-2B+G`. Endpoint nonnegativity gives `a,e>=0`.
If `a>=B`, choose `lambda=2(a-B)`. Then

    M_lambda = a*[[1,-1],[-1,1]]+e*[[0,0],[0,1]],

which is PSD. If `a<B`, then `B>0` and
`G=e-a+2B>=2B-a>B>0`. Its vertex `B/G` is interior;
nonnegativity there gives `a*G>=B^2`. Choose `lambda=0`.
This covers all real coefficients and degeneracies. In both cases
`lambda=2 max(a-B,0)` is a certificate. Equivalently (10) is one SOC

    norm((2B+lambda, a-G-lambda),2) <= a+G+lambda,
    lambda>=0.                                      (11)

The SOC enforces both diagonal signs as well as the determinant. Zero
diagonals, endpoint roots, affine polynomials and singular matrices require
no limiting convention. In particular no constraint `G>=0` is imposed.

For the square, (1) is

    t>=D'+2*b*rho-A'*rho^2, 0<=rho<=1.

Set `a=t-D'`, `B=b`, `G=A'` in (10)-(11). One SOC and one
nonnegative auxiliary scalar enforce the ENTIRE parameter interval for
this FIXED `(i,j,k,F)`.

For the reciprocal set `u=1/(1+rho) in [1/2,1]`. Then
`p=-u^2,c=2u-u^2`, so its right side is

    D'+2*A'*u-(A'+b)*u^2.

Substitute `u=(1+r)/2`, `r in [0,1]`, and define

    C=D'+(3*A'-b)/4, B=(A'-b)/4, G=(A'+b)/4.

The right side becomes `C+2B*r-G*r^2`. Use `a=t-C` in the
same certificate. This proves another one-SOC representation for the
entire fixed family on arbitrary signed coordinates. These are classical
quadratic interval certificates applied to the displayed family, not new
general convexity results, one cone for all assignments, or hull exactness.

## 7. Uniform strong-baseline example and its exact joint minimum

For EVERY integer `K>=2`, take `n=K+3`, label five original leaves
`1,...,5`, and introduce `K-2` fillers `6,...,K+3`. Define

    m=1/2,
    q_old=(1/4,1/4,1/4,1/2,3/4),
    v_old=(0,1/4,1/4,1/12,5/12),
    q_f=1, v_f=1/2 for each filler f.

Thus `sum q=K,sum v=K*m`. The law

    mu=(delta_0+delta_(1/3)+delta_(2/3)+delta_1)/4       (12)

has scalar mean `m`. Its square expectation is `7/18`, and its
reciprocal expectation is `57/80`.

Choose roles `i=1,j=4,k=5`, `F` equal to all fillers and `rho=1/4`.
Here `L_F=0`, `A'=1/3`, `b=1/12`, and the right side of (1)
for ANY admissible anchor simplifies to

    h(0)/4+h(1/4)/3+5*h(1)/12.                      (13)

For example collecting the `h(0),alpha,p1,c,p` coefficients gives
`1/4,5/12,5/12,1/3,1/12`; use `alpha+p1=h(1)` and
`c+p/4=h(1/4)` to obtain (13).

The bound is the EXACT attained joint minimum on this padded fiber.
With each filler on, the six atoms `(s, old pair, mass)` are

    (0,14,1/6), (0,15,1/12), (1/4,45,1/3),
    (1,23,1/12), (1,25,1/6), (1,35,1/6).             (14)

Their masses sum to one and direct summation yields the displayed
`m,q,v`. Every atom has exactly `K` indicators on. Their anchor
expectation is (13), proving attainability together with valid row (1).

For completeness the least-law argument also reconstructs the source
geometry. In any representation, `q_f=1` forces every filler on almost
surely. Since `sum q=K` and `sum Z<=K`, the total is `K` almost surely;
the old five leaves therefore have total exactly two. Nonnegativity and
`v_1=0` force `Z1=0` on `S>0`; `q_l-v_l=0`, `l=2,3`, force
`Z2=Z3=0` on `S<1`. In the interior scalar interval the total forces
`Z4=Z5=1`. Hence `Pr(S=0)>=1/4`.
Let `W=Z2+Z3+Z5-Z4`. It is zero on the open interval, `S*W=0`
at zero and `W=2-2Z4<=2` at one. Thus

    5/6=v2+v3+v5-v4=E(S*W)<=2 Pr(S=1).

Subtract the nonnegative measures `delta_0/4` and `5 delta_1/12`
from the scalar law. The residual has mass `1/3` and first moment
`1/12`; Jensen gives (13). This last Jensen statement also holds for
every continuous convex anchor, although the parameterized tangent theorem
in this note retains its C1 contract. It is a statement about this fiber,
not a least-law theorem for arbitrary cardinality fibers.

The exact numbers are

| Anchor | Baseline candidate `t=E_mu h` | Exact joint minimum | Gap |
| --- | --- | --- | --- |
| `s^2` | `7/18` | `7/16` | `7/144` |
| `1/(1+s)` | `57/80` | `29/40` | `1/80` |

These are inherited five-role gaps preserved by the new lifting, not new
five-role examples. In the shifted variable `X=1+S`, the reciprocal is
the ordinary positive reciprocal on `[1,2]`, with no pole.

## 8. Every separately exact real weighted aggregate graph hull passes

Here is a standalone all-aggregate certificate, including its finite
verification data, before adding fillers. For a subset `B` of the old
five leaves of size `r`, the exact binary-pair count range is

    l_B=max(0,r-3), u_B=min(2,r).

The following conditional count values at the four scalar atoms in
(12) have mean `sum_B q_l` and product mean `sum_B v_l`, and lie in
that interval. The empty subset is zero. The remaining subsets of size
three, four or five are obtained from complements by `Y_B=2-Y_Bc`.
Thus the sixteen displayed rows certify all 32 subsets.

| `B` | `Y_B(0)` | `Y_B(1/3)` | `Y_B(2/3)` | `Y_B(1)` |
| --- | --- | --- | --- | --- |
| empty | 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 1 |
| 3 | 0 | 0 | 0 | 1 |
| 4 | 1 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 | 1 |
| 12 | 1/2 | 0 | 3/2 | 0 |
| 13 | 1/2 | 0 | 3/2 | 0 |
| 14 | 2 | 1 | 0 | 0 |
| 15 | 1 | 1 | 2 | 0 |
| 23 | 0 | 0 | 0 | 2 |
| 24 | 1 | 0 | 2 | 0 |
| 25 | 0 | 2 | 0 | 2 |
| 34 | 1 | 0 | 2 | 0 |
| 35 | 0 | 2 | 0 | 2 |
| 45 | 1 | 2 | 2 | 0 |

These are the exact conditional counts emitted and verified by `check.py`.
They need not be compatible with a common conditional pair law.

For any real threshold `a`, let
`C(a)=E_mu(S-a)_+`, `P(a)=E_mu(a-S)_+`. Each conditional count
certificate gives the pointwise support bounds

    l_B*C(a)-u_B*P(a)
       <= v(B)-a*q(B) <= u_B*C(a)-l_B*P(a).           (15)

Now let `w in R^5` be ANY real aggregate weights, used on both `q` and
`v`. Sort them decreasingly by permutation `pi`, write
`Delta_r=w_pi(r)-w_pi(r+1)>=0`, and let `B_r` be the first `r`
indices. Then

    w=w_pi(5)*1+sum_{r=1}^4 Delta_r*1_Br,
    U=2*w_pi(5)+sum Delta_r*u_Br,
    L=2*w_pi(5)+sum Delta_r*l_Br.                    (16)

Here `U,L` are the actual largest and smallest pair weights: the two
largest weights attain all nested upper count bounds, and the two smallest
attain all nested lower bounds. Multiply the upper inequalities (15) by
the nonnegative differences and use `sum(v-aq)=2(m-a)` and
`C(a)-P(a)=m-a`. This gives

    w^T(v-aq)<=U*C(a)-L*P(a).

The lower counterpart follows from the lower inequalities in exactly the
same sum, giving `L*C(a)-U*P(a)`. The possibly negative constant
`w_pi(5)` multiplies an equality, so signed weights cause no reversal.
The weighted mean lies in `[L,U]`: for example `q` is the average of
pairs `24,35,45,15`. No common conditional pair law was used here.

These inequalities are sufficient to realize the weighted moments under
the SAME scalar law `mu`. To see this explicitly, the possible pairs
`(E Y,E S Y)` with conditional `Y(s) in [L,U]` form the compact convex
set `sum_s mu(s)[L,U]*(1,s)` in `R^2`. Its support for a normal
`(a0,a1)` with `a1!=0` is one of the two threshold bounds above after
division by `a1`; for `a1=0` it is a mean bound. If the proposed moments
were outside this compact set, a separating line would contradict one
of those bounds. Thus suitable four conditional values exist. When
`L<U`, randomize each such value between one fixed minimizing pair and
one fixed maximizing pair. Their weighted sums are `L,U`, so this gives
actual binary pair atoms without changing `mu`. When `L=U`, use any
fixed pair; the equalities force its constant aggregate moments.

It follows that `(m,w^T q,w^T v,E_mu h)` lies in the exact graph-anchor
projection for EACH `w`. This is the graph hull certificate, which also
certifies the corresponding epigraph hull. Different `w` may use different
conditional pairs. It proves no compatibility of their full joint laws.

For the padded problem take arbitrary real weights on ALL `K+3` leaves.
Let `a_F` be the sum of their filler weights and let `w` be the old five
weights. Use the preceding certificate for `w` and keep all fillers on
in every atom. The aggregate is shifted by `a_F`, its product by
`a_F*S`, so its retained means are exactly

    w^T q_old+a_F, w^T v_old+a_F*m.

Every such atom is a legal cardinality-`K` point, hence is also legal in
the full at-most-`K` source. Its scalar law is still `mu`, preserving the
anchor coordinate. The exact aggregate hull of the full source can only
contain more points than this restricted padded-pair hull. Thus every
separately exact real weighted aggregate graph-anchor hull for the full
source accepts the padded candidate.

The exact indicator polytope also accepts it via the four equally likely
padded pairs `24,35,45,15`. Scalar convex graph bounds hold because `mu`
is an actual scalar law. Ordinary McCormick bounds
`max(0,m+q_l-1)<=v_l<=min(m,q_l)` hold directly, including fillers.
Intersecting all these exact projections in the common retained coordinates
therefore accepts the same candidate, and row (1) rejects it by the table
in Section 7. This is not a comparison against a hull jointly retaining
several aggregate laws, or one retaining arbitrary unrelated weight vectors
on `q` and `v` together. The all-aggregate certificates use the same scalar
law but need not use the same conditional leaf law.

## 9. Exact ordinary rank-one cost comparator and the stronger benchmark

For the square define the actual comparator on original-sized vectors:

    D_<=K={(z,y,T): z binary, sum z<=K,
           0<=y<=z, y_l*(1-z_l)=0 for all l,
           (sum y)^2<=K^2*T}.                       (17)

Every square source point maps to (17) with `y=sz,T=t`: since
`sum z<=K` and `s>=0`, `sum y<=K*s` and
`(sum y)^2<=K^2*s^2<=K^2*t`. Thus `conv(D_<=K)` is a valid
relaxation after projection onto `(q,v,t)`. We compare this projected
hull, with `m` retained through the other conditions. One may additionally
attach `m=(sum y)/K`: this still contains every source point on the
saturated face `sum q=K`, where every representing indicator point has
total `K`. This attached equality is not valid for the full source.

The padded square candidate belongs to the EXACT ORDINARY hull of (17).
Use four atoms of mass `1/4`, each with `T=7/18`, old selected pairs
`24,35,45,15`, and respective old flows

    (0,1,0,0,0), (0,0,1,0,0),
    (0,0,0,1/3,2/3), (0,0,0,0,1).

In EVERY atom switch on every filler and give it flow `1/2`. Then
`sum z=K`, `0<=y<=z`, all inactivity equations hold and

    sum y=1+(K-2)/2=K/2,
    K^2*T-(sum y)^2=K^2*(7/18-1/4)=5*K^2/36>0.

The average indicators are exactly `q`; the average flows are exactly
`v`. This is a finite hull membership certificate, stronger than merely
passing a selected collection of rank-one inequalities. Even the saturated
attached scalar equality gives `m=1/2` at each atom. The exact indicator
hull, all separate aggregate graph-anchor hulls, scalar conditions and
McCormick conditions from Section 8 still hold at their common average.
Thus row (1) strictly strengthens their intersection with the exact hull
of (17), by `7/144`.

The comparator uses `sum z<=K`, so it is a relaxation of the full source.
Replacing this by `sum z=K` would NOT be valid on the full domain;
the equality is appropriate only when analyzing the saturated face.
The four flow atoms have unequal selected flows. They need not obey
McCormick or `y=sz` pointwise with a common attached scalar; intersecting
those restrictions before taking their hull would be a different baseline.
There is no claim of dominance over such an equal-selected-flow lift,
over every application of indicator theory, or over a jointly retained
aggregate-law formulation. The exact hull of a weaker rank-one epigraph
also accepts this witness by inclusion, but no description of that hull
or solver integration is needed here.

The immediate stronger benchmark is the classical exact disjunctive hull
over ALL subsets `B` with `|B|<=K`. For square epigraphs it has masses
`pi_B>=0`, first moments `u_B` and costs `r_B`, with

    sum pi_B=1, 0<=u_B<=pi_B,
    [[pi_B,u_B],[u_B,r_B]] PSD,
    m=sum u_B, q=sum pi_B*1_B, v=sum u_B*1_B,
    t>=sum r_B.                                     (18)

To prove epigraph exactness, grouping a finite source law by its selected
subset and using Jensen gives one inclusion. Conversely if `pi_B>0`,
choose the constant scalar `u_B/pi_B` in that subset with mass `pi_B`.
Its cost is `u_B^2/pi_B<=r_B`. If `pi_B=0`, the bounds force `u_B=0`
and PSD gives `r_B>=0`; dropping that cost does not hurt `t>=sum`.
The assembled graph mixture has the required moments and anchor at most
`t`, so epigraph slack finishes the representation. This also treats
zero-mass subsets without a hidden negative recession cost. Formulation
(18) uses `sum_{a=0}^K binomial(n,a)` cones. It is stronger than the
proposed family because it is exact; (9) offers polynomial separation of
selected sparse consequences, with no measured performance comparison.
When that disjunct count is already small it is an especially important
practical benchmark.

## 10. Local source comparison, self-audit and scope of the contribution

The following repository sources were actually inspected. This is a bounded
local comparison, not an external literature clearance.

* `directions/three-role-packing-transfer/note.md`, SHA-256
  `d13f25c216c0d2e689d3ad678412e8dbb318d614598ed3cf84a02663b6c455f7`:
  the shared three-role core, complete five-role/ten-pair proof, parameter
  rule and top-three role selection at capacity two. Its weighted-packing
  contraction and heterogeneous example are separate content. This note
  does not count the core again or reuse its constant-local-bitlength
  argument for the new prefix sums.
* `reviews/cardinality-rankone-final-r5/review.md`, Sections 2--10, and
  `reviews/cardinality-scope-confirmation-r4/review.md`: the accepted C1
  contract, old fiber, six-pair attainer, all-real-weight aggregate proof,
  interval-square SOC and exact ordinary rank-one-flow witness. These
  baseline results are inherited. `directions/scalar-matroid/REVIEW-CORRECTIONS.md`
  binds the exclusion of arbitrary coincident-endpoint subgradients.
* `directions/matroid-anchor-theory/note.md`, the Section 7 comparison
  locators and related-work boundary, together with r5's exact row
  comparison: the old five-role numerical cuts already occur elsewhere
  modulo compulsory total equations. No additional novelty is assigned
  to those old rows, examples or laws.
* `research-20261008-discopt/rank-one/cardinality-extension.md`, its scope
  discussion and matroid-independence extension: fixed-on groups consuming
  cardinality and fixed-scalar greedy selection are already used locally
  for a different objective. Polynomial selection and padding are not
  new general mechanisms.
* `literature/papers/espinoza2010-lifting-tilting-and-fractional-programming/fulltext.md`,
  Introduction and Section 3: lifting a row valid on a face, including
  simultaneous fixed-bound faces, is established. Its optimization sign
  convention differs; here a LARGER subtracted deficit penalty weakens
  the lower-bound row. Our precise minimum-penalty statement is in Section 2.
* `literature/papers/gu2023-lifting-convex-inequalities-for-bipartite/fulltext.md`,
  Sections 1.1--1.3, Theorem 1 and Example 1: seed restrictions, affine
  lifting, sequence-independent lifting and conic bilinear cover cuts
  are established. Its domain and seed differ from this one. We claim no
  new general lifting theorem or unproved nonderivability from its framework.
* `literature/papers/atamturk2022-supermodularity-and-valid-inequalities-for/fulltext.md`,
  Section 2.2, Definition 1, Proposition 2 and Theorems 1--2: lifting
  projected set-function rows and optimizing continuous coefficients is
  established. Some displayed formulas in this extraction are missing;
  this comparison uses its readable theorem prose to delimit scope, not
  to infer an unverified exact formula or a nonderivability theorem.
  No supermodularity hypothesis for this family is asserted.
* `literature/papers/ceria1999-convex-programming-for-disjunctive-convex/fulltext.md`,
  Section 2, Proposition 1 and the following characterization discussion:
  higher-dimensional disjunctive convex hulls and closure/recession care
  are established. Formula (18) is proved directly here and is not a new
  general hull construction.

The potentially useful new consequence is the exact combination of the
cardinality filler penalties with ALL-role, ALL-filler, continuous-parameter
pricing in `O(n^2+n log n)` for arbitrary `K`, while retaining only three
product coordinates per row. The penalty itself is a direct cover/lifting
calculation. The two-representative cancellation `H_k-q_k=-v_k` is what
avoids subset enumeration; it is fully proved above. The padded comparison
shows that the lifted family preserves a concrete strong-baseline gap.
These precise statements are provisional until two OTHER full reviews.
External priority, usefulness at scale, model prevalence, conditioning and
numerical speed remain unresolved. No general convexity principle, generic
best normal, full-hull characterization on all fibers or solver performance
is claimed. Optimizing over other capacity rows or weights is outside (9).

Author self-audit, explicitly NOT independent review:

* The binary table covers all eight patterns, including the sole defect.
  Leaf integrality is proved before the continuous extension. The argument
  never treats a fractional deficit as a binary failure count.
* The one-inactive-filler contacts prove necessary penalties coordinate by
  coordinate, including zero `beta`, and the global bound proves all are
  simultaneously sufficient. There is no claim of a maximal penalty.
* The parameter proof covers `A'<0`, `A'=0`, signed `b`, clipped ratios,
  flat pieces and consistent endpoints without differentiating twice.
* Both candidate choices are independent of `rho`; the replacement entry
  is ranked by `q`, not by `q-v`. Top-three lists contain distinct indices;
  ties and the one-eligible-outside boundary remain covered.
* Pricing stores descriptors and reconstructs ONE cut at the end. Prefix
  sums are accounted for using total input bit length. Generic oracle
  complexity is distinguished from rational bit work.
* Baseline laws are explicit and use the ordinary hull. Fillers are on in
  each law, not only in their means. The full comparator has `<=K`; the
  exact total equation is used only on the saturated fiber. Separate
  aggregate witnesses are never treated as a joint law.
* The exact all-subset disjunctive hull is acknowledged as stronger.
  The one-SOC assertion is per FIXED assignment and filler set.

`check.py` is an author-owned standard-library exact checker. Its finite
tests corroborate the proofs; they neither prove the universal C1 theorem
nor replace independent review. It compares exhaustive roles/fillers and
their exact parameter maxima with the prefix representatives on small
dimensions, signed queries, ties, affine/flat anchors and `K=n-1`.
It also checks the formal table, whole-scalar-interval square/reciprocal
residual minima, minimal-penalty contacts, continuous-leaf affinity, frozen
row coefficients, signed SOC equivalence, reciprocal reparameterization,
subset certificates and padded baselines at several larger `K`.
Actual commands and final counts are recorded in `commands.md` and
`checks.txt`. A source manifest and final handoff hashes identify the
read-only inputs and frozen authored package. No project-wide checks or
CI observations are part of these results.
