# Sparse three-role anchor cuts from weighted packing rows

Parent-authored candidate, 26 October 2026. Prose-only revision r2. This
corrected version needs TWO fresh OTHER complete independent reviews
before acceptance. The underlying
three-role idea is also being authored in `directions/three-role-cuts`.
This note supplies a standalone proof, its weighted-row transfer, pricing
over all independent contractions, and an exact heterogeneous-row example
for binary leaves. Validity and pricing also cover continuous leaves.
The shared three-role core must be counted once, not as two contributions.

## 1. Model and precise conclusions

Let h be convex and C1 on [0,1], with finite consistent one-sided endpoint
derivatives. Consider the ordinary epigraph hull of

    0<=s<=1, 0<=z<=1, w^T z<=B, y=s*z, t>=h(s),          (1)

where B>0 and w>=0. Binary z may be imposed; validity and family pricing
below also hold without it. The comparator memberships and strict
strengthening in Section 4 concern the binary specialization of (1).
Retain m=E s, q=E z, v=E(sz) and t. There are no other
assumptions about the joint probability law. The compact graph hull plus
its nonnegative t ray is closed, so the ordinary and closed epigraph
hulls agree. The proof uses pointwise rows, then finite expectations.

Put

    a_l=min(1,2*w_l/B), Q_l=a_l*q_l, V_l=a_l*v_l.         (2)

Weights equal to zero give a_l=0. Since a_l<=2*w_l/B,
the contracted variables r_l=a_l*z_l satisfy 0<=r<=1 and sum r<=2.
This is a sufficient embedding into a continuous packing set. It does
not assert that this set equals the original weighted domain.

For distinct roles i,j,k and rho in [0,1], define

    p0=h'(0), p1=h'(1), p=h'(rho), c=h(rho)-rho*p,
    alpha=h(1)-p1, beta=c-alpha,
    R_i=(h(0)-alpha)*Q_i+(p0-p1)*V_i,
    H_k=Q_k-V_k,
    A=-1+m+Q_j+H_k,
    D=R_i+alpha*(2-m-Q_j-H_k)+p1*(m-V_j).

Then the following affine row is valid for the entire hull (1):

    t >= D+A*c+V_j*p.                                   (3)

The parameter rho and roles are fixed when this is issued as a row.
The row uses at most three original indicators, their three products
with s, the scalar mean and anchor. Its coefficients are explicitly

    constant 2*alpha-c;  m: p1-alpha+c;
    q_i: a_i*(h(0)-alpha); v_i: a_i*(p0-p1);
    q_j: a_j*beta;         v_j: a_j*(p-p1);
    q_k: a_k*beta;         v_k: -a_k*beta.                (4)

The best row over all distinct roles and rho is priced with O(n)
arithmetic operations, comparisons and h,h' evaluations. This count also
holds over EVERY independent replacement of a_l by a value in [0,a_l].
It prices only this explicit family, not all valid rows of the hull.
For an arbitrary h it is an exact evaluation/comparison-oracle count.
For h=s^2 and h=1/(1+s), rational query data give rational output of
polynomial bit length and polynomial bit work. No solver integration,
measured runtime or external publication priority is claimed.

## 2. Standalone validity proof

First work with any three variables r_i,r_j,r_k in [0,1] whose sum is
at most two. Complete them pointwise to five roles by setting

    r_1=r_i, r_4=r_j, r_5=r_k,
    b=2-r_i-r_j-r_k, r_2=min(1,b), r_3=max(0,b-1).

These five variables lie in [0,1] and sum to two. The hypersimplex is
the convex hull of the ten binary pair vectors: a vertex cannot have two
fractional entries, and cannot have exactly one when the sum is integer.

For completeness, the established five-role tangent row has right side

    c+(p1-eta)*s+(h(0)-c)*r_1+eta*(r_2+r_3)
      +(p0-p1)*s*r_1+(p-p1)*s*r_4+eta*s*r_5,            (5)

where eta=alpha-c=-beta. Let L0,Lr,L1 be the tangents at 0,rho,1,
and delta=c+p-h(1). Supporting lines give delta<=0. Convexity gives

    c>=h(1)-p1+rho*(p1-p)>=alpha,

so eta<=0 and beta>=0. At the ten pair vertices, (5) equals

| Pair | Value |
| --- | --- |
| 12,13 | L0(s)+eta*(1-s) |
| 14 | L0(s)+delta*s |
| 15 | L0(s) |
| 23 | L1(s)+eta*(1-s) |
| 24,34 | L1(s)+delta*s |
| 25,35 | L1(s) |
| 45 | Lr(s) |

Every entry is at most h(s). Affinity in the five leaves proves (5)
for their entire hypersimplex. Substitute r_2+r_3=2-r_i-r_j-r_k
and take expectations. Direct collection gives (3). This proof never
assumes that an arbitrary five-coordinate subset of a larger block has
sum two. It uses only the actual three-coordinate upper bound.

Applying it to r_l=a_l*z_l proves (3) on (1). Taking any smaller
nonnegative contractions preserves sum r<=2 and proves their validity
as well. Consistent derivatives at rho=0 or 1 are essential; arbitrary
independent subgradients at coincident endpoints are excluded. Flat
parts and affine anchors are allowed.

## 3. Complete linear-time family pricing

For a fixed rho, (4) is a constant plus the three role scores

    R_i,  J_j(rho)=beta*Q_j+(p-p1)*V_j,  beta*H_k.        (6)

Maintain the three largest R values and three largest H values by a
single scan, with deterministic tie-breaking. There is a maximizing
assignment with i in the first list: after fixing j,k, at most two
indices are excluded. Among that list some available index has score at
least the old i. Next fix the resulting i,j and replace k from the H
list; beta>=0 makes this safe. The new k does not remove i from its
list. This proof works with signed, infeasible queried moment vectors,
ties, beta=0, zero contractions and either sign of H.

It suffices to inspect at most nine (i,k) pairs and every remaining j.
For one triple the parameter objective is

    D+A*[h(rho)-rho*h'(rho)]+V_j*h'(rho).                (7)

If A>0, a maximizer is rho=clip(V_j/A,0,1). If A<=0,
one of rho=0,1 maximizes it. Here is a proof without h'': for x<=u<v,
the tangent values satisfy

    L_v(x)-L_u(x)
      =L_v(u)-h(u)+(x-u)*(h'(v)-h'(u))<=0.

For u<v<=x, use L_u(v)<=h(v) to obtain the reverse monotonicity.
Thus L_rho(x) rises until x and falls afterward when x is in the
interval; outside it, its best endpoint is the nearest one. Its minimum
over the interval is at an endpoint in all cases. Apply these facts to
A*L_rho(V_j/A) when A is nonzero. When A=0, (7) is D+V_j*h'(rho),
whose maximum is at an endpoint by monotonicity. This also proves all
signed and limiting cases. Evaluate endpoints as a harmless uniform rule.

To price ALL independent contractions a'_l in [0,a_l], fix roles and
rho first. The right side (4) is affine separately in the three used
contractions. Its maximum over their box occurs with each equal to zero
or a_l. Add THREE distinct dummy indices with Q=V=0, then price the
ordinary full-contraction family on these n+3 entries. A zero endpoint
choice can be replaced by its own dummy; conversely a dummy corresponds
to a zero contraction for the omitted role. At most three real roles
are used, so for n>=3 unused original indices complete any dummy roles
with contraction zero. This proves equality of the two family maxima,
not only an upper bound. For n<3, define three extra identically zero
physical leaves from the outset; they give valid cuts by the same proof.

The top-three scans and at most 9(n+1) parameter optimizations therefore
price the whole contraction/role/parameter family in O(n+1) work. Only
three dummy entries are added. A chosen dummy disappears from the final
original-coordinate row. Returning a violated row requires no iteration
over all triples or a nonlinear search. No most-efficacious-row claim is
made under another coefficient normalization.

## 4. A heterogeneous weighted row with strict binary-baseline gaps

Use n=5, B=2 and

    w=(9/10,1/2,1/2,1,1).

Every binary pair is feasible. The triple {1,2,3} is also feasible,
since its weight is 19/10. Thus the weighted binary domain is genuinely
larger than the at-most-two binary domain; a raw unscaled cardinality row
is unjustified. All comparator hulls in this section use binary leaves.
Contractions (2) are a=(9/10,1/2,1/2,1,1).

Take the established retained candidate

    m=1/2, q=(1/4,1/4,1/4,1/2,3/4),
    v=(0,1/4,1/4,1/12,5/12).

For i=1,j=4,k=5 and rho=1/4, (3) gives

| Anchor | Candidate t | New row lower bound | Strict gap |
| --- | --- | --- | --- |
| h(s)=s^2 | 7/18 | 33/80 | 17/720 |
| h(s)=1/(1+s) | 57/80 | 23/32 | 1/160 |

These values are cut evaluations, not claimed exact envelope values for
the larger weighted binary domain. The uncontracted old role-i score is 1/4
for the square and 1/16 for the reciprocal. Scaling it by 9/10 loses
1/40 and 1/160 from the old valid bounds 7/16 and 29/40; all other
used contractions equal one. This derives every table entry exactly.

Both candidates pass the exact indicator polytope of the weighted binary
domain and EVERY separately exact real weighted aggregate anchor hull,
using the same scalar law

    mu=(delta_0+delta_(1/3)+delta_(2/3)+delta_1)/4.

This imports the accepted five-role all-aggregate certificate: each
aggregate there is realized by a law on binary PAIRS. Every such pair is
feasible here, so that identical separate law witnesses membership in
the corresponding aggregate projection of the larger weighted binary domain.
All q and v coordinates are kept for the comparison; representations of
different aggregates need not agree. The exact indicator-polytope law is
the uniform distribution on pairs 24,35,45,15. Scalar anchor and ordinary
McCormick constraints also retain their established certificates. No
comparison with a hull jointly retaining several aggregate directions is
inferred.

The square candidate also belongs to the exact ordinary hull of

    D_w={ (z,y,T): z binary, w^T z<=2, 0<=y<=z,
          y_l*(1-z_l)=0, (w^T y)^2<=4*T }.              (8)

The exact ordinary hull conv(D_w) is a valid relaxation of the binary
specialization of (1) for the square, after projection onto (q,v,t) and
identification T=t. For each binary source point, y=s*z gives 0<=y<=z
and 0<=w^T y=s*w^T z<=2s, so (w^T y)^2<=4s^2<=4t.
This comparator does not relax unrestricted continuous-leaf (1).
Using the unweighted expression (sum y)^2<=4T would be invalid for a
binary source domain that permits three selections.
Four atoms, each of mass 1/4 and T=7/18, are

    (24,(0,1,0,0,0)), (35,(0,0,1,0,0)),
    (45,(0,0,0,1/3,2/3)), (15,(0,0,0,0,1)).

Their means are exactly q,v. Each pair is feasible, every flow is bounded
by its indicator and w^T y<=1, so (w^T y)^2<=1<14/9=4T.
Hence, for the binary specialization of (1), the intersection of this
exact weighted rank-one indicator-cost
hull with every separately exact weighted aggregate anchor hull, exact
binary indicator hull and scalar/McCormick conditions still admits the candidate.
The square row removes it by 17/720. Equality of all selected flows to
one common scalar is the coupling this baseline fails to preserve.
There is no dominance claim over formulations retaining that coupling
before convexification.

## 5. Source positioning, encoding and limits

The five-role C1 theorem, its all-aggregate obstruction and the unweighted
rank-one example are existing reviewed work, not results first proved
here. Precise local sources are `reviews/subset-obstruction-r1/review.md`,
Sections 4--7; the binding corrected scope in
`directions/scalar-matroid/REVIEW-CORRECTIONS.md`; and the full frozen
proof in `reviews/cardinality-rankone-final-r5/review.md`, Sections 2--9.
Its second OTHER confirmation is scope-confirmation-r4. Their original
source comparisons identify classical tangents, disjunctive/perspective
hulls and the exact ten-pair formulation. They do not establish external
priority for the new all-role pricing observation.

The three-role core, including the top-three rule, was supplied by the
parent to the parallel author and prior auditor. It is one shared result.
The present additional content is the explicit packing-row transfer,
pricing over all smaller contractions, and the heterogeneous weighted binary
comparison. The transfer itself is elementary linear implication; it is
not a new general lifting theorem. Full exact knapsack/disjunctive hulls
may be much stronger. A direct source search remains the responsibility
of the independent reviewers before any novelty language is retained.

For rational w,B,q,v,m and square/shifted-reciprocal anchors, each chosen
parameter uses a bounded-depth rational expression and clipping, and
each score scan retains only three entries. No product of denominators
over n indices is formed. The row and optimum have polynomial encoding
length, and exact comparisons yield polynomial bit work. Arbitrary real
weights or a generic C1 evaluation oracle give only the corresponding
real/oracle model, not rational coefficients by assertion.

The family is valid with additional constraints because it already holds
pointwise on (1). Exactness for a constrained hull is never asserted.
Several packing rows may be used separately; optimizing over their
aggregations is a separate problem and is not included in the O(n) bound.
No branch, count or head-specific physical interpretation is needed.

`check.py` performs targeted exact arithmetic diagnostics, including
signed candidate pricing, endpoint contractions and both strict weighted binary
comparisons. Finite tests are not the universal proof or either required
independent review. Actual commands and results are recorded separately.
