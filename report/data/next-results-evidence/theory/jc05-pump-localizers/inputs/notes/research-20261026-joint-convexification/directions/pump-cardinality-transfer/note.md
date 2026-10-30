# Pump gate ordering simplifies the anchor transfer

Parent-authored candidate, 26 October 2026. **Provisional: two OTHER complete reviews are required.** This is a classical disjunctive consequence and a practical screening result, not a new general convexification method.

The source audit [report](../../audits/cardinality-native-applications/report.md) gives a literal pump mapping. In this mapping, gate ordering permits a stronger row with fewer coordinates. No improvement over the full strong local baseline or solver runtime is established.

## 1. General implication and dominance

Let h be finite, convex and C1 on [0,1], with consistent finite endpoint derivatives. For a fixed rho in [0,1], define
```
p0=h'(0), p1=h'(1), p=h'(rho),
alpha=h(1)-p1, c=h(rho)-rho*p, beta=c-alpha,
Ri=(h(0)-alpha)*qi+(p0-p1)*vi.
```
The true source has s in [0,1], selectors zi,zj in [0,1] with zi+zj<=1, true products vi=s*zi,vj=s*zj, and anchor t>=h(s). Its retained moment coordinates are m=E s,q=E z,v=E(sz),t>=E h(s). Extra source constraints are allowed; exactness of their relaxation is not claimed.

The valid affine row is
```
t >= alpha+p1*m+Ri+beta*qj+(p-p1)*vj.               (1)
```
All coefficients and rho are fixed before issuing the row.

Proof: the triangle {zi,zj>=0:zi+zj<=1} has vertices (0,0),(1,0),(0,1). At these three vertices the right side is respectively the tangent to h at 1, 0 and rho. Each is at most h(s). Affinity in the selectors proves pointwise validity on the triangle, followed by validity on finite convex combinations, their closure and the upward epigraph hull. This proof uses no compatibility of separately chosen scalar distributions.

For comparison, the accepted three-role row for distinct i,j,k is
```
t >= Ri+alpha*(2-m-qj-Hk)+p1*(m-vj)
     +(-1+m+qj+Hk)*c+vj*p,       Hk=qk-vk.         (2)
```
At rho=1, beta=0. Otherwise beta is still nonnegative: the supporting tangent at 1 implies
c-alpha >= rho*(p1-p) >= 0.
Replacing Hk in (2) by 1-m gives exactly (1). The difference between the right sides of (1) and (2) is
```
beta*(1-m-Hk)=beta*(1-m-qk+vk).                    (3)
```
Consequently (1) dominates this particular three-role row on every queried relaxation point satisfying the ordinary McCormick row vk>=m+qk-1. This is algebraic dominance, including signed other query coordinates, beta=0 and all endpoints. It is not strict dominance over every assignment of the three-role family, nor over the exact three-state hull.

A small disjunctive baseline uses the three states (0,0),(1,0),(0,1) and their bounded scalar moment hulls. It already implies (1). Thus (1) is an existing convex-disjunction mechanism written in original coordinates; this note makes no priority claim for that mechanism.

## 2. Literal station-A map and rational row

Use the exact stored source
`research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms`.
Interpret decimals as exact printed rationals. The source markers are:

- e474, line 1177: b2>=b8; e480, line 1189: b8>=b14; all are binary.
- x524=w in [3/5,1], line 3092; e450, line 1129, also fixes w=3/5 when b2=0.
- e954/e959, lines 2191/2201: x950=w^2, x951=w^3.
- e960/e961/e962, lines 2203/2205/2207: x555=b2*x951, x585=b8*x951, x615=b14*x951.

Write B=x950,C=x951,P1=x555,P2=x585,P3=x615, a=27/125,d=98/125 and set
```
s=(C-a)/d, t=-B, h(s)=-(a+d*s)^(2/3),
zi=1-b2, zj=b8, zk=b14,
vi=(C-P1-a*(1-b2))/d,
vj=(P2-a*b8)/d, vk=(P3-a*b14)/d.
```
Every product is a true product s*z at original source points. The implication b8<=b2 gives zi+zj<=1. Positive w and the power equations imply t=h(s). The function has
```
h'(s)=-(2*d/3)*(a+d*s)^(-1/3),
h''(s)=(2*d^2/9)*(a+d*s)^(-4/3)>0.
```
The derivatives are finite because a>0. These establish every premise of (1); no added variable or at-most-two operating-pump assumption is needed. This proof is valid on the full source feasible set and its convex hull, but gives no full-network exactness claim.

Choose tangent speed 4/5, so rho=37/98. The exact constants are
```
h(0)=-9/25, p0=-196/225, p1=-196/375,
alpha=-179/375, c=-59/150, p=-49/75, beta=21/250.
```
Substituting into (1) yields
```
x950 <= 3/25+(10/9)*x951+(16/75)*b2
        -(4/9)*x555-(3/25)*b8+(1/6)*x585.           (4)
```
The audited three-role source row is
```
x950 <= 159/700+(253/252)*x951+(16/75)*b2
        -(4/9)*x555-(3/25)*b8-(3/28)*b14
        +(1/6)*x585+(3/28)*x615.                   (5)
```
Its upper right side minus that of (4) is exactly
```
(3/28)*(1-x951-b14+x615).                          (6)
```
This is nonnegative under the ordinary bound-product McCormick row
P3>=C+b14-1 for C in [0,1]. The tighter C range [27/125,1] also implies it. Thus (4) is at least as strong as (5) on that relaxation, with fewer gate/product terms.

There is also a direct full-interval source proof. For the four ordered gate states 000,100,110,111, the right side of (4) is respectively
```
3/25+(10/9)*w^3,
1/3+(2/3)*w^3,
16/75+(5/6)*w^3,
16/75+(5/6)*w^3.
```
For any positive tangent speed u,
```
u^2/3+2*w^3/(3*u)-w^2
    =(w-u)^2*(2*w+u)/(3*u) >= 0.
```
Use u=3/5,1,4/5 respectively. This proves (4) for every speed in the source interval, including all-off at the fixed lower speed.

## 3. Encoding, practical scope and overlap

A fixed rational tangent speed gives rational normalization, derivatives, intercepts and issued row. Exact construction uses a fixed number of rational operations of polynomial bit size in the encoded tangent speed and source constants. Arbitrary-moment optimal pricing for the power anchor can require algebraic values; no square/reciprocal rational pricing or specialized one-SOC theorem is imported here.

The inspected baseline must retain the scalar cubic moment hull, each single-gate anchored moment hull, all ordering and off-speed rows, and their declared RLT consequences. No point in that baseline violating (4) is supplied. The exact four-ordered-state scalar moment formulation dominates both rows. Equation (6) establishes only the stated comparison with (5) plus McCormick. It does not establish practical importance.

The mechanism in Section 1 is the classical convex hull of a three-way disjunction, with independently chosen branch tangents. Relevant repository antecedents are the accepted three-role note, the source audit, the disjunctive/perspective sources named there, and the repository's exact bounded cubic scalar hull in `results/shared-variable-term-links.md`. The source audit also identifies earlier pump moment and head-band results. The useful screening consequence is to avoid paying for a third role when an actual binary implication already permits the smaller stronger row. External priority and measured benefit remain unresolved.

The accompanying targeted check records source-row assertions, exact coefficient identities and the full polynomial factorization. It does not replace the written proof or either OTHER whole review. No numerical solver, project-wide check or CI inspection is part of this note.
