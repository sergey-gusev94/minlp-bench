# The same objective floor becomes q-effective after a partner-envelope rebuild

2026-10-27. **FER0–FER4 and every helper, example and cost claim remain
0/2 fresh full independent reviews.** This is a generic single-product
boundary example, **not a literal retained PQ instance**. No numerical
LP, nonlinear solve, integration or publication-priority claim is made.

An original-valid lower objective row leaves the nominal LP's entire q
projection unchanged. After installing an already LP-implied positive
partner lower bound and rebuilding its McCormick planes, that **same**
row tightens q's upper support by 1/24. An attempted old radial transport
then fails one rebuilt plane by 1/48 while still satisfying the positive
flow lower bound. The issue is a changed envelope family, not different
installation orders for the same final constraints.

## FER0. Original model, incumbent and valid floor

All variables are continuous. The original model is

```
0<=q,y,w<=1,    w=q*y,    2w=y,    5y<=6q,
minimize f=-y.
```

The original-feasible incumbent `(q,y,w)=(1/2,1/2,1/4)` has value
U=-1/2; retain the upper cutoff `f<=U`, equivalently y>=1/2, in every
LP below. For the uncut original model, y=0 implies w=0 and value 0.
For y>0, the two equalities imply `y(q-1/2)=0`, hence q=1/2. The cap
then gives y<=3/5, attained at `(1/2,3/5,3/10)`. Thus the original
minimum is exactly M=-3/5. The floor

```
f>=-5/8, equivalently y<=5/8,
```

is valid for every original point and strictly below M. The floor is
inert for **q support in one nominal LP**, not inert for its objective.
Its objective effect is reported separately below.

## FER1. Nominal envelopes and a bound-only redundant update

On q,y in[0,1], the ordinary four planes are

```
w>=0,   w>=q+y-1,   w<=q,   w<=y.
```

Keep every box, `2w=y`, cap and upper cutoff. Eliminating w=y/2 gives

```
y>=1/2,    q>=5y/6,    q<=1-y/2,
```

with the remaining box/plane conditions redundant for the stated extrema.
Consequently q>=5/12 and q<=3/4. Both are attained at y=1/2,w=1/4,
with q respectively 5/12 and 3/4. These points also satisfy the lower
objective floor because 1/2<=5/8. Convexity supplies every intermediate
q, so **with or without the floor** the exact projection is

```
projection_q = [5/12,3/4].
```

The upper cutoff already states y>=1/2. Replacing y's declared lower
box endpoint 0 by 1/2 while retaining the OLD four planes therefore deletes
no current LP-sublevel point. It produces exactly the same feasible LP,
with or without the floor. This is the LP-sound bound-only operation.
It does not yet rebuild any coefficient.

The bound-only update does remove the zero section from the **uncut**
model, since y=0 violates the new box. Those zero points were already
outside the negative upper cutoff. Its q-floor invariance nevertheless
continues here by direct proof; loss of the zero-section premise is a
reason to revalidate, not by itself proof that the conclusion fails.

## FER2. Rebuild all four planes, then compare the same floor

Rebuild on q in[0,1], y in[1/2,1]. Every old side row, original box,
upper cutoff and objective stays present. The four planes become

```
w>=q/2,  w>=q+y-1,  w<=q,  w<=y+q/2-1/2.
```

Using `2w=y`, these imply respectively

```
q<=y,    q<=1-y/2,    q>=y/2,    q>=1-y.
```

The cap adds q>=5y/6. Mixing the last bound q>=1-y with q>=5y/6
gives q>=5/11; it is attained at `(5/11,6/11,3/11)`. Mixing q<=y
with q<=1-y/2 gives q<=2/3, attained at `(2/3,2/3,1/3)`.
The rebuilt LP without the floor therefore has exact q projection

```
[5/11,2/3].
```

Now impose the **same** original-valid row y<=5/8, without any further
envelope-box changes. Since q<=y, it gives q<=5/8. The lower attainer
above remains admitted because 6/11<5/8. The upper support is attained
at `(5/8,5/8,5/16)`. Thus

```
rebuilt projection with floor = [5/11,5/8],
upper-support tightening due to this floor = 2/3-5/8 = 1/24.
```

The new lower plane has introduced q<=y. Previously upper q support
used the smallest y=1/2, which the floor did not cut. After rebuilding,
upper support balances q<=y and q<=1-y/2 at y=2/3. The floor excludes
that larger-y support and makes q<=5/8 active. This is the mechanism of
the interaction.

These are the exact fixed states being compared:

| State | Exact q projection | Exact LP minimum f |
| --- | --- | --- |
| Nominal planes, no floor | [5/12,3/4] | -3/4 |
| Nominal planes, floor | [5/12,3/4] | -5/8 |
| Only declared y lower bound changed, old planes | [5/12,3/4] | -3/4 |
| Same bound-only state, floor | [5/12,3/4] | -5/8 |
| Rebuilt planes, no floor | [5/11,2/3] | -3/4 |
| Rebuilt planes, floor | [5/11,5/8] | -5/8 |

Without the floor, cap and `q<=1-y/2` give y<=3/4, attained at
`(5/8,3/4,3/8)` in both envelope states. With the floor, y<=5/8 is
attained at `(5/8,5/8,5/16)`. In particular, the floor ALREADY improves
the nominal objective by 1/8; the new effect after rebuilding is its q
support tightening. The rebuilt-plus-floor original gap is exactly

```
M-(-5/8) = -3/5+5/8 = 1/40.
```

**Declared boxes matter.** In both floor comparisons y's upper endpoint
used for constructing envelopes remains1; the floor is an additional
row. Encoding y<=5/8 into that box and regenerating more planes would
be another state and is not silently performed. For the fixed final
state above, adding the floor and installing the already specified
rebuilt rows commute. No row-installation-order phenomenon is claimed.

## FER3. Exact pointwise transport failure and a simple preservation boundary

The old rebuilt upper witness is `(2/3,2/3,1/3)`, of value-2/3 below
the floor-5/8. The nominal zero-section recipe would hold q fixed and
scale y,w by alpha=(-5/8)/(-2/3)=15/16, obtaining

```
p_scaled=(2/3,5/8,5/16).
```

This point satisfies every variable box including y>=1/2, the raw side
rows, the upper cutoff, the floor and all old nominal McCormick rows.
Among the rebuilt rows it fails **only** the new LL plane:

```
q/2-w = 1/3-5/16 = 1/48 > 0.
```

Thus the failure is not merely that scaling moves below the positive
y lower bound; the displayed scaled point does not. The same-q zero
origin for q=2/3 is itself excluded after rebuilding: it violates the
y lower box by 1/2, LL by 1/3 and UL by 1/6. An unchecked old zero origin
cannot justify convex transport in this changed family.

**Simple companion statement.** Suppose fixed side rows admit
`(q,0,0)` for every admissible q, y has lower endpoint 0, w's box contains0,
and the product is a distinct direct w=q*y. Then q-only linear
restrictions and non-q upper-bound tightenings still admitting0 preserve
that zero-section feasibility. Rebuilding after changing y's upper
endpoint to any d>=0 also preserves it, as long as its lower endpoint
stays0. On q in[l,u], the four planes at y=w=0 reduce to

```
0>=0,    0>=d*(q-u),    0<=d*(q-l),    0<=0.
```

They hold for every q in its new interval; degenerate q or d intervals
cause no division. Fixed side rows and new q-only rows hold by premise,
and the new upper boxes still contain0. Under the unchanged objective
f=-y, its zero value is preserved as well. This proves the statement,
not a generic model-adapter or useful-feasibility oracle.

This is preservation of a structural **property**, not preservation of
old full points or q projections across changed envelopes. A positive
partner lower endpoint can destroy the property, as this example shows.
It is not claimed that every positive partner lower bound makes every
objective floor q-effective, or that all flow-bound changes have that
effect.

## Short exact row certificates and independent checks

Use <= rows `C=5y-6q<=0`, `K=-y<=-1/2`, `F=y<=5/8`,
`L=c*q-w<=0`, `H=q+y-w<=1`, `B=w-c*q-y<=-c`, and equality
`E=2w-y=0`; here c is the lower y endpoint used for the envelopes.
Equality weights may have either sign; every inequality weight below
is nonnegative. The checker verifies complete coefficients and RHSs:

| State/bound | Weighted rows |
| --- | --- |
| Nominal q>=5/12 | C/6+5K/6 gives -q<=-5/12 |
| Nominal q<=3/4 | H+E/2+K/2 gives q<=3/4 |
| Rebuilt q>=5/11 | C/11+10B/11-5E/11 gives -q<=-5/11 |
| Rebuilt q<=2/3 | 2L/3+2H/3+2E/3 gives q<=2/3 |
| Rebuilt-floor q<=5/8 | 2L+E+F gives q<=5/8 |
| Both no-floor states y<=3/4 | C/8+3H/4+3E/8 gives y<=3/4 |

The explicit witnesses above prove attainment; convexity proves each
whole projection interval. `check_exact.py` additionally eliminates
the exact equality w=y/2 and independently enumerates all intersections
of two nonparallel boundary lines in(q,y), checking every inequality
before retaining a vertex. It obtains all reported extrema and objective
values for all six states, with 3 or 4 vertices each. Bound-only vertex
sets exactly equal their nominal counterparts. No numerical LP or
sampling claim is involved.

## FER4. Costs, interpretation and fresh review

For k reduced inequalities the small checker considers at most
binomial(k,2) line pairs; each exact candidate is checked against at most k rows; all k must pass before retention.
Its arithmetic bound is O(k^3), with O(k^2) stored candidate/vertex
entries plus the rows. Parallel determinants are tested before division;
duplicate vertices coalesce. Actual coefficient and intermediate
numerator/denominator bits, gcds, comparisons and JSON output are charged.
This is a narrow exact validator, not a new LP implementation or an
asymptotic optimization result inferred from author tests.

The example marks a revalidation boundary: a bound may be implied by
the current cutoff LP, yet regenerating its domain-dependent envelopes
can remove old LP witnesses and activate another existing row's effect.
Caprara's domain-dependent relaxation analysis, reviewed EC's implied
bound/rebuild gain and the adaptive manuscript's fixed-family warnings
are direct antecedents. The distinct data here are the SAME original-valid
floor's change from q-inert to q-effective and the exact 1/48 transport
failure despite satisfying the new flow box. There is no literal
retained pooling claim, installation-order dependence, solver-time or
net performance conclusion, and no publication-priority clearance.

| Every new unit/helper/example/cost | Fresh full coverage |
| --- | --- |
| FER0 original optimum/incumbent and floor validity/signs | 0/2 |
| FER1 nominal and bound-only projection equality and all attainers | 0/2 |
| FER2 rebuilt projections, same-floor1/24 effect, all objectives/gap and final-state scope | 0/2 |
| FER3 scaled-point1/48 failure, origin diagnostics and companion zero-section preservation cases | 0/2 |
| FER4 row certificates, complete exact enumeration, bit/output costs and source/interpretation boundary | 0/2 |
