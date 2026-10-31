# Pricing all three-role anchor cuts from binary knapsack covers

Parent-authored candidate, 26 October 2026. TWO OTHER complete independent
reviews are required. This is a specialization of the shared three-role
tangent family, not a new knapsack-cover inequality or a separate discovery
of that family. Only repository sources are used.

## 1. Binary source domain and the row family

Consider the ordinary hull of

    s in [0,1], z in {0,1}^n, w^T z<=B,
    y=s*z, t>=h(s),                                     (1)

with B>0, w>=0 and h convex C1 on [0,1], using finite consistent endpoint
derivatives. Retain m=E s, q=E z, v=E(sz) and t. The binary domain may
be replaced by any domain known pointwise to satisfy the triple-cover
inequalities used below. Continuous knapsack feasibility alone is not
sufficient for this uncontracted construction.

A triple of distinct indices is a cover here when

    w_i+w_j+w_k>B.                                      (2)

It need not be minimal. Nonnegative weights and binary z imply
z_i+z_j+z_k<=2 on every feasible atom. Other indicators cannot compensate
for activating all three. Thus the uncontracted three-role row applies:

    p0=h'(0), p1=h'(1), p=h'(rho), c=h(rho)-rho*p,
    alpha=h(1)-p1,
    R_i=(h(0)-alpha)*q_i+(p0-p1)*v_i, H_k=q_k-v_k,
    A=-1+m+q_j+H_k,
    D=R_i+alpha*(2-m-q_j-H_k)+p1*(m-v_j),

    t>=D+A*c+v_j*p,   rho in [0,1].                    (3)

This row retains at most three indicators and their scalar products.
Its validity proof is the five-role dummy completion and ten-pair tangent
table in `directions/three-role-packing-transfer/note.md`, Sections 1--2,
SHA-256 `d13f25c216c0d2e689d3ad678412e8dbb318d614598ed3cf84a02663b6c455f7`.
That note gives the full proof rather than relying on the unfinished
parallel three-role author. The older corrected five-role C1 theorem is
already supported by two other complete reviews. No raw five-subset
rank equation or arbitrary subgradient extension is imported.

## 2. Whole-family pricing in quadratic time

**Candidate theorem.** All rows (3), over every ordered assignment of
distinct indices satisfying (2) and every rho in [0,1], can be priced in
O(n^2+n log n) arithmetic operations/comparisons and h,h' evaluations.
There are at most n(n-1) one-triple parameter optimizations. A generic
anchor uses an exact evaluation/comparison oracle; square and shifted
reciprocal anchors with rational data give polynomial bit work and
rational output of polynomial encoding length. There is no claim that
this is the most violated normalized inequality of the full hull.

For a fixed ordered pair j,k and any rho, the only term depending on i
is R_i. This is independent of rho. Choose a maximum-score i subject to

    i not in {j,k}, w_i>B-w_j-w_k.                       (4)

This one choice simultaneously dominates every other eligible i for all
rho. Therefore it can be made BEFORE optimizing rho. This commutation is
why enumerating all ordered cover triples is unnecessary.

Sort indices in nondecreasing weight, breaking ties by index. Precompute
for every suffix its three largest R scores with a deterministic tie rule.
This costs O(n) after sorting: insert one entry into a list of at most
three when scanning from the right. For a threshold theta, the eligible
weights form one suffix of entries STRICTLY greater than theta. At most
two indices j,k must be excluded. Some maximum eligible score outside
them is among that suffix's top three; if none of those three is usable,
there is no eligible index outside the excluded pair.

For each j, scan k in nondecreasing weight and maintain a suffix-start
pointer p, initially n (empty). The threshold B-w_j-w_k is nonincreasing.
Move p left while the preceding weight is strictly larger than the
current threshold. The resulting suffix is exactly the eligible set.
At most n pointer moves occur in this entire scan for one j. Obtain i
from the suffix top-three list, omit k=j and unusable triples, and price
rho for the remaining assignment. Repeated weights and equality in (2)
are handled by the strict comparison; no general-position assumption is
used. This proves the O(n^2+n log n) bound without a hidden logarithmic
search per ordered pair.

For completeness, parameter pricing uses

    D+A*[h(rho)-rho*h'(rho)]+v_j*h'(rho).

When A>0, choose rho=clip(v_j/A,0,1). When A<=0, compare endpoints.
The full proof from monotonicity of supporting tangents, including signed
queries and A=0, is in the cited standalone note, Section 3. The choice
does not require h'', strict convexity or nonnegative queried v_j.

If there is no cover triple, the family is empty and the oracle returns
no row. It does not silently substitute an invalid triple. For n<3 it
is empty by definition. Weights zero, infeasible original binary domains,
ties and signed queried moment vectors do not break the algorithm. On an
empty original domain all proposed rows are vacuously valid, but the
algorithm is still defined just by its cover test. It does not solve
knapsack feasibility, separate every cover of arbitrary cardinality, or
identify a best aggregation of several resource rows.

## 3. A strict comparison beyond the whole simple-contraction family

Use B=2, w=(9/10,1/2,1/2,1,1), and

    m=1/2,
    q=(1/4,1/4,1/4,1/2,3/4),
    v=(0,1/4,1/4,1/12,5/12).                            (5)

Every pair is feasible, and triple 123 is feasible with weight 19/10.
The cover 145 has weight 29/10>2. Choose roles i=1,j=4,k=5 and rho=1/4.
The uncontracted row (3) gives 7/16 for the square and 29/40 for the
shifted reciprocal. Unlike a general unscaled three-role row on the
continuous knapsack set, these rows are valid here because 145 is a
genuine binary cover.

The full simple-contraction family means EXACTLY the family in
`three-role-packing-transfer/note.md`: a_l=min(1,2*w_l/B), every independent
smaller scale a'_l in [0,a_l], all ordered roles and rho. It is not the
family of every conceivable valid embedding of the binary knapsack hull.
At (5) its exact best bounds are

| Anchor | Whole simple-contraction bound | Cover bound | Difference |
| --- | --- | --- | --- |
| s^2 | 33/80 | 7/16 | 1/40 |
| 1/(1+s) | 23/32 | 29/40 | 1/160 |

This is a finite rational certificate, not a sampled parameter search.
For each of 5*4*3=60 ordered roles, inspect all eight zero/full scale
choices; these suffice because the row is affine in scales at fixed rho.
For each of these 480 triples, the proved parameter rule gives its exact
maximum over the entire interval. The saved `checks.json` records the
maximum for each middle role as well as the overall maximum for each
anchor. Direct exhaustive pricing and the independent suffix/parameter
implementation agree. The complete finite enumeration is a proof of
the table on this specified rational point, not a proof of a universal
new envelope or publication priority.

Both cover bounds are attained by a feasible common law at (5). Use the
six atoms (s,pair,mass)

    (0,14,1/6), (0,15,1/12), (1/4,45,1/3),
    (1,23,1/12), (1,25,1/6), (1,35,1/6).               (6)

Every pair obeys the weighted row. Their m,q,v equal (5) exactly, and
their anchor expectations are 7/16 and 29/40. Thus these are the exact
attained anchor minima on this one fiber of the larger weighted binary
domain. This does not assert generic full-hull exactness of the cover
family. It also proves that the priced cover maxima here cannot exceed
the displayed values, since every cover row is valid on (6).

## 4. Stronger-baseline membership at the contraction boundary

Set t=33/80 for the square or 23/32 for the reciprocal. By the exhaustive
certificate, (5,t) satisfies the ENTIRE simple-contraction family,
including all zero/full/interior contractions and all role parameters.
The cover row separates it by the differences in the preceding table.

It also survives every separately exact real weighted aggregate anchor
hull of the weighted binary domain, the exact indicator polytope, scalar
graph/epigraph hull and ordinary product McCormick conditions. Here is a
precise transfer of the existing strong certificates.

The old pair-domain point at t0=7/18 or 57/80 has, separately for every
aggregate, a representation on binary pairs with scalar law
mu=(delta_0+delta_(1/3)+delta_(2/3)+delta_1)/4. These accepted certificates
are the full all-weighted-aggregate result in
`reviews/cardinality-rankone-final-r5/review.md`, Sections 2--5. Every
binary pair is feasible in (1), so each representation transfers to the
new domain. Law (6) is a TRUE joint representation of the SAME m,q,v at
t1=7/16 or 29/40. For each aggregate separately, mix its old representation
with (6) using probability 17/35 of (6) in the square case or 1/2 in the
reciprocal case. The anchor expectation becomes exactly 33/80 or 23/32.
All other retained aggregate moments agree before mixing. This proves
membership even in the separately exact aggregate GRAPH hulls, without
assuming their cost coordinate is upward closed. It does not produce one
joint law agreeing across all aggregates at the smaller t.

For square, the exact ordinary hull of the weighted rank-one cost set

    z binary, w^Tz<=2, 0<=y<=z, y_l*(1-z_l)=0,
    (w^T y)^2<=4T                                      (7)

also contains the candidate at T=33/80. Use four equal-mass atoms on
pairs 24,35,45,15, with flows respectively

    (0,1,0,0,0), (0,0,1,0,0),
    (0,0,0,1/3,2/3), (0,0,0,0,1),

and T=33/80 in every atom. Their means are q,v, every pair is feasible,
and each w^Ty<=1, giving (w^Ty)^2<=1<33/20=4T. Set (7) is a valid
relaxation of (1) for the square since w^T(sz)<=2s. The incorrect
unweighted condition (sum y)^2<=4T is NOT used on a domain permitting
three active indicators.

Consequently the cover row strictly strengthens the intersection of the
whole specified simple-contraction family, all those separately exact
aggregate/indicator/scalar/McCormick conditions, and, for square, the
exact weighted rank-one cost hull. This is not a claim against the exact
joint disjunctive hull, against jointly retained aggregate directions,
or against formulations keeping every selected flow equal to one scalar
before convexification. No solver bound or speed is inferred.

## 5. Attribution, verification and scope

Triple-cover inequalities are classical knapsack consequences. The
tangent family and fixed-role parameter rule are shared prior/local
ingredients. This note's candidate contribution is the explicit
cover-restricted quadratic-time role/pricing algorithm and the exact
comparison with the whole simple-contraction family on a heterogeneous
packing fiber. The top-three suffix rule is an elementary score-selection
algorithm; it is not a general knapsack-separation method. External
priority remains unresolved and requires comparison with retained
mixing/perspective/knapsack sources, not absence of a matching search hit.

The two source notes' full proofs and corrected C1 scope are required
dependencies. Both independent reviewers must inspect them, reconstruct
the weighted strong-baseline transfers, and verify the finite exact
certificate rather than count this author report or its checks as review.
No nonsmooth arbitrary-subgradient claim or continuous-knapsack cover
validity is asserted. The new note does not change any source under review.

The targeted checker uses rational arithmetic, tests strict cover ties,
zero/repeated weights and signed query values, compares exhaustive triples
with suffix pricing, verifies every attaining and baseline atom, and
reconstructs all 480 contraction maxima for the displayed point. Tests
of finite examples do not prove the general pricing theorem. Commands,
source hashes and output are recorded alongside this note.
