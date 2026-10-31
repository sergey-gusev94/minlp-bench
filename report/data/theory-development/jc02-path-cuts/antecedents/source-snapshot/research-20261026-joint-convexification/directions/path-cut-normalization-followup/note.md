# A modest-coefficient path cut beyond all exact triple hulls

Research author report, 26 October 2026. **PROVISIONAL. This report and
its exact certificates require TWO OTHER independent whole-claim reviews
before acceptance. Neither this author nor the threshold companion's author
counts as either reviewer.**

The accepted scaled fan family has a useful member with coefficients at
most **18**, versus 32768 in the earlier explicit example. An exact rational
moment point satisfies full dense Shor/RLT and every exact three-variable
quadratic graph hull, with all overlaps sharing the same first and second
moments, yet violates this member by more than **1/8**. The comparison uses
the same unit box, retained path moments, baseline, and cut orientation as
the earlier U=128 example. This is a better explicit certificate for an
existing family, not a new cut family or a measured solver improvement.

## 1. Objects and the valid inequality

Let x=(x1,x2,x3,x4) range over [0,1]^4. Retain its means, four squares,
and products x1*x2,x2*x3,x3*x4. The true hull is the convex hull of these
eleven coordinates. The square-epigraph hull also adds arbitrary
nonnegative slack to its four square coordinates.

The baseline has one full shared matrix

    M = [[1,m^T],[m,X]] >=PSD 0,
    X_ii <= m_i,
    X_ij >= 0,  m_i-X_ij >= 0,  m_j-X_ij >= 0,
    1-m_i-m_j+X_ij >= 0                       (all i,j).

In addition, for each of the FOUR three-element subsets T of {1,2,3,4},
the principal coordinates (m_T,X_TT) belong to

    conv{(z,z*z^T): z in [0,1]^3}.

All triples share their degree-two entries through the same m,X. They may
use different laws; shared cubic or higher moments are outside this
baseline. The nonedge products remain shared auxiliaries.

Use the established copositive fan form

    h(a,b,c,d,e)
      = a²+b²+c²+d²+e²-2(ab+bc+cd+de)+2(ac+bd+ce).

Its nonnegativity on the nonnegative orthant follows from the identities

    h=(b-c+d-e)²+a²+2ac+2(e-a)b       if e>=a,
    h=(a-b+c-d)²+e²+2ec+2(a-e)d       if a>=e.

Thus the following existing family member is valid on the unit box:

    q(x) = h(3x1,3x2,1,3x3,3x4)
         = 1+9(x1²+x2²+x3²+x4²)
           -18x1*x2+18x2*x3-18x3*x4
           +6(x1-x2-x3+x4) >= 0.                 (1)

Its true minimum is zero, attained at (0,1/3,0,0). All square
coefficients are positive, so (1) is valid for both the graph and
square-epigraph hulls. The fan itself and this scaling construction are
established ingredients from the accepted path package and its local
primary source, Shaked-Monderer, *SPN graphs: when copositive = SPN*,
Lemma 7.1 (stored original PDF, printed p.16).

## 2. An exact small-denominator point

First define the boundary point

    m = (21/200,69/250,69/250,21/200),

        [3/50    19/200     0       1/100]
    X = [19/200 181/1000    0         0  ].        (2)
        [  0       0    181/1000   19/200]
        [1/100     0     19/200     3/50 ]

The leading principal minors of its constant-first full moment matrix M
are exactly

    1, 1959/40000, 155023/200000000,
    102571/200000000000, 171/4000000000000.

All are positive, so M is positive definite. Direct substitution gives

    L_(m,X)(q) = -67/500.                          (3)

The following explicit laws prove every triple is in its exact quadratic
graph hull. Each row gives a probability followed by its three-coordinate
atom. All probabilities are positive and sum to one; all atoms are in
the unit cube. Exact moment identities are reproduced independently by
the checker, not inferred from a floating-point decomposition.

For coordinate order (1,2,3), use law A:

| Probability | Atom |
| --- | --- |
| 147/800 | (4/7,19/21,0) |
| 578163/1468000 | (0,367/1317,0) |
| 9522/22625 | (0,0,181/276) |
| 102571/66427000 | (0,0,0) |

For coordinate order (1,2,4), use law B:

| Probability | Atom |
| --- | --- |
| 361/2275 | (91/152,1,0) |
| 4/125 | (5/16,0,1) |
| 14247122/23102625 | (0,2031/10676,0) |
| 5329/28000 | (0,0,28/73) |
| 131297/56868000 | (0,0,0) |

For law A, summing w*z and w*z*z^T gives respectively m_(1,2,3)
and X_(1,2,3),(1,2,3) from (2). Law B gives the corresponding indexed
moments for (1,2,4). Reversal (1,2,3,4)->(4,3,2,1) fixes m and X.
Thus the SAME law A in order (4,3,2) supplies triple {2,3,4}, and the
SAME law B in order (4,3,1) supplies triple {1,3,4}. These are all four
triples, including the two containing the nonedge x1*x4.

For transparency, the laws were derived from rational parameters rather
than rationalizing a numerical SDP decomposition. Put

    a=21/200, b=69/250, c=3/50,
    d=19/200, e=1/100, f=181/1000,
    a=d+e, b=d+f,
    B=b-ad/c, G=f-d²/c.

Law A has weights a²/c, B²/G, b²/f at the first three displayed atoms,
with the residual at zero. For law B put Q=4/125 and

    P=d²/(c-e²/Q).

The first two atoms are (d/P,1,0) and (e/Q,0,1), with weights P,Q.
The remaining nonzero atoms are on the x2 and x4 axes, realizing residual
means b-P,a-Q and squares f-P,c-Q. A scalar mean B0 and square G0 are
realized by atom G0/B0 with probability B0²/G0. This gives exactly the
listed law B. All signs, probabilities, and bounds are checked exactly.

## 3. Strict pairwise feasibility with a large raw gap

Let v=(1/2,1/2,1/2,1/2), and mix (2) with its true graph point:

    m' = (999/1000)m+(1/1000)v,
    X' = (999/1000)X+(1/1000)v*v^T.                 (4)

This gives

    m' = (21079/200000,4316/15625,4316/15625,21079/200000),

         [6019/100000 19031/200000  1/4000      32/3125]
    X' = [19031/200000 181069/1000000 1/4000   1/4000 ].
         [1/4000       1/4000 181069/1000000 19031/200000]
         [32/3125      1/4000 19031/200000 6019/100000]

The moment matrix remains positive definite because it is a positive
multiple of a positive definite matrix plus a positive semidefinite one.
All ordered-pair RLT slacks, including diagonal cases, are strictly
positive; their minimum is **1/4000**. Explicitly, (4) adds 1/4000
to the three zero product entries, and its true atom contributes 1/4
to every pairwise RLT expression. The inherited expressions from (2)
are nonnegative because each pair belongs to a displayed exact triple law.
Means are strictly between zero and one.

Every exact triple law for (4) is obtained by multiplying each listed
probability by 999/1000 and adding probability 1/1000 at (1/2,1/2,1/2).
They retain the same indexed moments. Since q(v)=11/2,

    L_(m',X')(q) = -(999/1000)(67/500)+(1/1000)(11/2)
                 = -64183/500000 < -1/8.            (5)

This is strict separation from the strongest baseline stated in Section 1.
It establishes no statement about a formulation sharing higher moments.

## 4. Fixed coefficient normalization

A raw gap changes when a row is multiplied by a positive number. Here
the unit-box variables and monomial coordinates are fixed, so compare
the sum of absolute values of ALL coefficients, including the constant.
For the same unreflected family member q_U this norm is

    ||coeff(q_U)||_1 = 1+10U²+8U.

The norm is **115** for (1), and its gap divided by that norm is

    64183/57500000 > 0.001116.

The earlier U=128 certificate has gap 4/17 and norm 164865; its
corresponding normalized gap is 4/2802705. The ratio of the new
normalized gap to that earlier normalized gap is strictly between
**780 and 785**. This compares these two explicit witnesses and rows,
not optimal normalized separation over either feasible set or the full
family. It also does not establish numerical conditioning, prevalence,
separation speed, or branch-and-bound performance.

For an optional second transparent convention, omit the constant and
take the Euclidean norm of the eleven remaining monomial coefficients.
Its square is 16U²(U²+1), hence 1440 at U=3. The ratio of the two
normalized gaps is between 940 and 945 under that convention. This
quantity changes with the coordinate representation; it is evidence for
an improved explicit certificate in these stated coordinates only.

## 5. Provenance, checks, and separate threshold result

Existing R2 supplies the fan family, proof of validity, and constant-size
pricing. The U=128 example and its exact triple laws are in
`reviews/positive-path-cuts-r1/review.md`, Section 5, with two independent
full reviews in `reviews/positive-path-triples-first-r2/review.md` and
`reviews/positive-path-triples-second-r2/review.md`. Those reports review
the earlier result, not this new witness. This report makes no external
priority claim under the repository-only restriction.

Numerical discovery used installed CVXPY/CLARABEL and the established
six-order-simplex DNN4 encoding for each exact triple. Some discovery
runs returned `optimal_inaccurate`; their values are not mathematical
evidence. The exact rational construction in Sections 2–3 and the standard
library checker establish the claimed certificate without any numerical
SDP witness. No numerical optimum is claimed.

The companion `analysis-child/threshold.md` proposes a sharp threshold
for this uniform-scale family: no gap for 0<U<=1, while a strict gap over
the same full baseline exists for every U>1. It has its own full proof,
source pins and exact checks. It is a SEPARATE PROVISIONAL claim and is
not a premise of any result in this note. Two OTHER whole-claim reviews
must cover it before it can be accepted; a review of this finite witness
does not automatically cover the quantified threshold theorem.

`check.py` independently sums all four rational laws, verifies exact
cube bounds and probabilities, computes positive full leading minors,
checks every strict pairwise RLT slack for (4), evaluates the cut at both
points and a zero atom, and verifies both normalization comparisons by
rational arithmetic. The exact results are in `checks.json`; the actual
commands and their limited scope are in `commands.md`. These checks guard
the certificate, while the algebra and convex-combination proof establish
its validity and baseline membership. No project-wide checks, CI, network,
downloads, installation, solver integration, or commits were performed.
