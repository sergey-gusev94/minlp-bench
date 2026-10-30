# Nonnegative fees: exact zero detection and a positive rational lower scale

2026-10-27. **Bounded AUTHOR support, CANDIDATE 0/2.** Root and supporting
readers are coauthors, never review votes. No moving main or future reviewer
preparation/report was read. This separate addendum changes no source,
accepted theorem, frozen package or shared ledger. It is not adoption of
an ellipsoid/resource theorem or a new convex-optimization principle.

**Finding:** strict positive fees are unnecessary for the frozen
[heterogeneous-band scout](../heterogeneous_bands_frontier/scout.md)'s
initial scale, provided its complete nonnegative SPD quadratic model is
retained. Exact rational linear algebra decides the zero case and otherwise
produces a strictly positive lower bound of polynomial encoding height.
The remaining clipping/cost-state arguments use only nonnegative fees.
All new case/proof/bit/example claims require two later full reviews.

## 1. Exact frozen model and preserved constants

The ENTIRE 376-line scout was read at SHA256
`a7b4dbcf91b3b994243e0e80748c80d199a68d036a626f93a78def2fa7d6d32f`.
It is author candidate, not an accepted premise. Its native class is

```
G(x,z)=G0(x)+sum_i c_i z_i,
G0(x)=sum_i a_i(x_i-t_i)^2
      +sum_e w_e(p_e x_i+q_e x_j-r_e)^2,
x_i=0,z_i=0 or ell_i<=x_i<=u_i,z_i=1,
a_i>0, w_e>=0, 0<ell_i<=u_i<infinity, d_i>0, d^T x<=b.
```

The only proposed change is c_i>=0. Pairs have distinct endpoints and
explicit rational data, possibly signed coefficients/nonzero residual
offsets; the original objective graph/decomposition contract stays intact.
There are no extra rows, predicates or physical integers. In particular
G0 is globally nonnegative and has positive definite quadratic matrix

```
K=diag(a)+sum_e w_e v_e v_e^T,
h=(a_i t_i)_i+sum_e w_e r_e v_e,
C0=G0(0)=sum_i a_i t_i^2+sum_e w_e r_e^2.
```

EVERY pair's residual constant contributes to C0; offsets also contribute
to h. A shifted or indefinite quadratic with the same Hessian is not this
contract. For n>=1 compute rational B=K^-1, y=B h and gamma=G0(y), checking
KB=I, Ky=h and evaluation of the ORIGINAL nonnegative squares. For all real x,

```
G(x,z)=gamma+(x-y)^T K(x-y)+sum_i c_i z_i,
gamma=C0-h^T y>=0.                                      (ZF1)
```

SPD follows from a_i>0 and nonnegative squares; B is SPD. Let E(x) denote
the energy (x-y)^T K(x-y). The same quadratic Cauchy–Schwarz identity gives

```
(x_i-y_i)^2<=B_ii E(x),
[d^T(x-y)]^2<=(d^T B d) E(x).                            (ZF2)
```

These are original-coordinate identities; no chart scaling or optimizer
oracle is involved. All-off is native-feasible whenever b>=0 and has
ACTUAL original cost C0, including every pair residual.

## 2. Complete ordered case rule and proof

Handle n=0 first: the unique empty point has cost/resource zero, feasible
exactly when b>=0. For n>=1, b<0 is infeasible since every native x_i>=0.
For b=0, d_i>0 forces x=0, hence z=0 because ell_i>0; return the exact
original optimum C0. No inverse or positive lower scale is needed for
these direct branches. In what follows n>=1,b>0; all-off supplies UB=C0.
A C0=0 shortcut returns the exact all-off zero optimum if desired.

Use the FIRST applicable case, and the first offending input index where
one is needed. All comparisons are exact rational tests.

1. **gamma>0:** take LB=gamma. ZF1 proves G(x,z)>=LB for every real x and
   every nonnegative fee vector. No native restriction is needed here.
2. **gamma=0, y not native:** choose i with y_i outside
   `{0} union [ell_i,u_i]`. Compute exact rational
   `delta_i=min(|y_i|,max(ell_i-y_i,0,y_i-u_i))>0`.
   Every native x_i has |x_i-y_i|>=delta_i. ZF1–ZF2 give
   `LB=delta_i^2/B_ii>0` as an all-original-point lower bound.
3. **gamma=0, y native but d^T y>b:** let g=d^T y-b>0. For every resource-
   feasible x, `d^T(x-y)<=-g`, so ZF1–ZF2 give
   `LB=g^2/(d^T B d)>0`. Here d is nonzero and B SPD, so its denominator
   is strictly positive. No feasibility tolerance or row relaxation is used.
4. **gamma=0, y native/resource-feasible with a positive ACTIVE fee:**
   choose i with y_i!=0 and c_i>0; take `LB=min(c_i,y_i^2/B_ii)>0`.
   Every original point either has z_i=1 and pays at least c_i, or has
   z_i=0, x_i=0 and energy at least y_i^2/B_ii. All remaining terms are
   nonnegative. The lower is valid on every original point, not merely
   a support near y or a fixed-support optimum.
5. **No preceding case:** y is native/resource-feasible, gamma=0 and
   all fees at its nonzero coordinates vanish. Put z_i=1[y_i!=0]. This
   is an original rational point with G(y,z)=0. Return beta=u=0 exactly.
   Positive fees at OFF coordinates do not obstruct this branch.

The split is exhaustive. In fact, for b>0, zero optimum occurs IF AND ONLY
IF case5's conditions hold: a zero original value in ZF1 requires energy
zero, hence x=y by SPD, and every active fee zero. Compactness gives an
attained optimum on the finite union of bounded original support polytopes.
Native singleton bands need no special argument; all tests include them.

Every positive case has `0<LB<=OPT<=C0`. The first inequality was proved
pointwise; the upper follows from the feasible all-off point. In particular
C0 must be positive in those cases. This can also be checked directly:
gamma<=C0; when gamma=0, ZF2 at x=0 bounds y_i^2/B_ii<=C0, while native
distance<=|y_i|, and the resource-gap case uses g<=d^T y for b>=0.
Do not replace these scales by min_i c_i, which can be zero.

## 3. Bits, downstream change and exact replay

Exact inversion/linear solves have polynomial intermediate/output heights
in the expanded rational input; determinant/minor or standard rational
elimination bounds apply. C0,y,B,gamma, each tested native distance and
all squared/divided candidate scales therefore have polynomial rational
height. Nonzero B_ii and d^T B d prevent division by zero. This pays the
actual input coefficient/matrix/endpoint bits, not a unit-cost inverse.

For a positive returned LB, doubling U from LB through the first U>=C0
has polynomially many probes in the actual endpoint heights, since
log2(C0/LB) is bounded by the sum of their binary lengths. Each guess
remains polynomial height. A tiny rational scale is permitted; no loop
polynomial in its numerical reciprocal is introduced. A good probe lies
in [OPT,2OPT] by the usual first-crossing argument. The tolerance remains
an explicit positive rational input; the exact zero branch precedes it.

The frozen scout's energy/coordinate-gradient bounds use G0<=G only,
which follows from c_i>=0. Its same-support downward rounding preserves
fees exactly; its factor ceilings, cap monotonicity and minimum-exact-
resource DP require nonnegative costs, not strict fee positivity. Thus
this addendum proposes replacing ONLY its cmin/zero initialization and
its zero-fee exclusion, plus wording attributing G0<=G to strict fees.
It does not establish a new menu, resource or entire FPTAS theorem.

A later complete main/checker must validate all signs/native rows, KB=I,
Ky=h, the ORIGINAL gamma/C0 identities, exact ordered case tests and
its rational lower formula, or the direct zero/forced-all-off witness.
These identities and ZF1–ZF2 justify the lower on every original point.
Existing clipping/cost DP must still receive its own full review and retain
complete original-domain coverage/replay. No moving main's proof or review
status is inferred here. Both later independent full reviewers must cover
this case split, all numerical/bit/zero/upper branches and every example.

## 4. Distinct finite evidence and boundary

The new targeted command was

```
python3 -B research-20261026-decomposition/checks/ellipsoid_zero_fee_frontier/check_cases.py
```

It passed on its first run. [results.json](results.json) records 11 exact
rational fixtures, 800 global original-square/energy identities, 1,600
coordinate and 800 resource energy Cauchy checks, and 614 feasible-native
sample lower comparisons. These are finite cases, not a continuous optimizer,
full clipping/DP implementation or independent proof review.

The fixtures cover all five cases, n=0 feasible/infeasible, b<0, b=0,
nonzero affine-pair residual constants and signed pair coefficients,
native singleton bands, active-fee versus active-energy lower minima,
and an exact zero with C0=2 despite a positive OFF fee. A tight active-energy
example returns LB=27/8, attained by the original point (7/4,0).
A rational target 2^-120 gives LB=2^-240 with 243 doubling probes, exercising
actual bit length rather than a numerical reciprocal. No old program or
validator was imported or rerun. [Source receipts](source-receipts.json)
bind the exact sole frozen mathematical input and new evidence.

This compact support folder freezes at handoff. It supplies author input,
not an independent review vote, adopted theorem, main-source amendment,
new application or priority claim. No network, future reviewer-preparation/
report read, moving weighted/ellipsoid main read, project-wide/CI check,
prior artifact or shared-ledger edit occurred. All new claims remain0/2.
