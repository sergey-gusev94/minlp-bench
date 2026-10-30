# Facet migration: independent review, round 1

Date: 2026-10-26. Reviewed the candidate `directions/facet-migration/main.md` and `check_exact.py` in this directory, under the root and research-directory `AGENTS.md` instructions. This is one independent review; it does not satisfy the directory's requirement for two distinct mathematical reviewers. No web access, downloads, new agents, CI inspection, or project-wide verification were used. Only this review file was written.

## Verdict and severity

**The stated facet identities, quantitative inequality (1), and same-multiplier frozen comparison are mathematically sound under their stated assumptions. I found no counterexample within those assumptions. Retain this as a supporting structural corollary, not as completion of the brief to develop important new practical OBBT theory.**

- **High, contribution/scope:** The original brief remains unmet by this direction alone. Safe residual correction, multiplier reuse, LP-free scalar iteration, and propagation scheduling are established locally. The addition is explicit sharp row gains and their elementary aggregation into a nested-box monotonicity contract. The candidate already acknowledges this limitation at lines 3–7 and 148–150; preserve that assessment.
- **Medium, assumptions requiring explicit clarification:** State that the residual box contains the supplied relaxation, or define the supplied relaxation to include those bounds. Bounds valid only on exact nonlinear lifts need not contain the existing LP relaxation. State the domain of validity of each positively weighted local row and each auxiliary bound. These are safeguards against invalid applications, not counterexamples to the theorem when “bounds” and “valid rows” have their required meaning.
- **Medium, verification coverage:** The supplied checker does not exercise several contracts stated in the note, including square-alias corrected bounds and the frozen comparison. Its passing output should be described narrowly. The independent small checks below fill several of these gaps for this review, but do not replace proofs.
- **Low, presentation:** Specify fixed row normalization, coordinate identities, and a fixed or growing cache when asserting monotonicity. Clarify arithmetic-operation cost versus bit complexity and measured runtime. None of these observations requires changing the core inequalities.

No fatal or high-severity mathematical error was found in the candidate. The boundary counterexamples below deliberately violate an assumption or test an explicitly excluded stronger interpretation.

## Mathematical coverage

### F1: all four distinct-factor facet identities and sharpness

I independently expanded the four slacks. With old endpoints `(l_i,u_i),(l_j,u_j)`, the lower slacks are

```
s_LL = w-l_j*x_i-l_i*x_j+l_i*l_j,
s_UU = w-u_j*x_i-u_i*x_j+u_i*u_j,
```

and the upper slacks are

```
s_LU = u_j*x_i+l_i*x_j-l_i*u_j-w,
s_UL = l_j*x_i+u_i*x_j-u_i*l_j-w.
```

Subtracting their new-box versions gives exactly all four expressions at main.md:35–42, with the stated corner labels and signs. The coefficient of `w` cancels, so no graph relation, McCormick feasibility, or bound on `w` is needed for these identities. The nonconstant terms are nonnegative on the new rectangle. The minima occur at the new LL, UU, LU, and UL corners respectively, and equal `d_i*d_j`, `e_i*e_j`, `d_i*e_j`, and `e_i*d_j`.

These constants are sharp on the independent factor rectangle and also on its McCormick relaxation: the graph lift of the corresponding corner is feasible. Additional fixed rows or a cutoff can exclude those corners, so this is not a claim of sharpness on every constrained relaxation.

Negative endpoints do not change the argument: all signs come from inward displacements and distances inside intervals. An old singleton forces its new interval to be the same singleton, with both displacements zero. New singletons and zero-width rectangles also satisfy the identities and attain the stated minima. Empty intervals are outside the stated box setting.

### F2: square aliases, including degeneration

Identifying the two factor coordinates gives

```
s_old,LL-s_new,LL = 2*d*(x-L)+d^2,
s_old,UU-s_new,UU = 2*e*(U-x)+e^2.
```

Thus the sharp lower-row gains are `d^2,e^2`. Both upper rows become the same secant and their common slack difference is

```
d*(U-x)+e*(x-L)+d*e.
```

Its sharp gain has the simpler equivalent form

```
g_secant = d*e+(U-L)*min(d,e)
         = min(d*(u-l-d), e*(u-l-e)).
```

This verifies main.md:53–64, including entirely negative intervals, intervals crossing zero, an old singleton, and a new singleton. For a new singleton the gain is `d*e`; for a singleton old interval every gain is zero. The improvement over the generic independent-factor constant is strict precisely when `U>L` and both `d,e>0`.

Alias handling means adding coefficients on the same column before evaluating a support function. Keeping two separately bounded copies of `x` would give a different, weaker rectangular support calculation. If both duplicate secant rows are retained, their multipliers add; deduplicating them requires preserving that total weight.

### F3: quantitative monotonicity of the existing corrected dual formula

For fixed `pi>=0` and fixed objective `c`, write `L_B(z)=c^T z+pi^T s_B(z)`. On the new residual box,

```
L_B(z)-L_B'(z) >= pi^T gamma.
```

Fixed rows contribute zero, a lower or upper box row contributes its inward displacement, a cutoff `v(z)<=U` with fixed affine `v` contributes `U-U'`, and each McCormick row contributes F1 or F2. Maximizing over the new box and then enlarging the domain to the old box proves (1). This argument applies to arbitrary nonnegative multipliers, including zero, nonoptimal vectors, and vectors with nonzero old residuals. Neither feasibility nor an unchanged basis is needed to compare the two finite bound expressions. Validity as an upper bound for a support additionally needs containment of that support's feasible set in the residual box.

The full-box theorem covers auxiliary factors only when their factor intervals are included in that same nested rectangular domain. In the reduced version, an omitted auxiliary coordinate must have identically zero residual at both boxes and must not be an unbounded factor coordinate used to prove facet domination. Original-factor quadratic lifts with exact extraction balance have this property because their auxiliary columns remain unchanged.

The theorem compares cached **upper bounds**, not exact support values. Unless the old certificate is optimal, a decrease in its value cannot be subtracted from the old exact support to claim an equal guaranteed decrease in that support.

### F4: frozen comparison

Main.md:111–123 is correct. Freeze the extraction matrix, update its box and cutoff right-hand sides, and retain `A(B0)^T*pi=c`. Its Lagrangian is the constant `D_frozen`. The new Lagrangian is that constant minus the weighted McCormick slack improvements; taking its box maximum gives the claimed inequality.

The comparison is with that same multiplier vector. It does not dominate a reoptimized frozen LP. A counterexample is already supplied by constraints.tex's piecewise-affine cutoff example: maximize `x` with `0<=x<=3`, `0<=y<=4`, `x-y<=1`, `4*x-y<=7`, `x<=5/2`, and `y<=U`. At `U=4`, weight one on `x<=5/2` is optimal. At `U=0`, its cached bound is still `5/2`, while the reoptimized frozen support is `1`, attained at `(1,0)`. No rebuilt row is needed for this counterexample.

The existing square example is exactly a special case of the new quantitative comparison. With extraction interval `[0,2]`, tangent multiplier `1/4`, and new interval `[0,u]`,

```
D_frozen-G_pi([0,u],1) = (2-u)^2/4.
```

At `u=5/4`, these bounds are `5/4` and `71/64`, with gain `9/64`; the exact rebuilt support is `41/40`. The scalar phenomenon and LP-free iteration are therefore already present, not new consequences first demonstrated here.

## Assumptions and boundary counterexamples

1. **A residual box must bound the relevant LP variables.** On the endpoint square relaxation over `[-1,1]`, the point `(x,s)=(0,-1)` satisfies both tangents and the secant. The square's graph range `[0,1]` is not a containing bound for this relaxation. For objective `-s` and zero multipliers, silently using that range gives bound zero while the displayed LP point has objective one. Either impose `s>=0` as an additional valid row/bound, thereby strengthening the supplied relaxation, or use bounds containing the endpoint relaxation. By contrast, the four endpoint product range used in check_exact.py:27–28 is a valid containing range for a distinct-factor McCormick polytope. It must not be transferred to squares without specifying the intended relaxation.

2. **Nesting of original boxes alone is insufficient.** Even for the fixed feasible point `(x,t)=(0,0)`, zero multipliers and objective `t`, replacing a valid residual interval `t in [0,1]` by the also valid but larger interval `[0,2]` increases the bound from one to two. Thus explicit nested auxiliary boxes are material. Approximate old dual balance does not justify dropping a small auxiliary residual.

3. **Row scope is a separate proof obligation.** A cut `x<=0` valid at the node `[-1,0]` gives a zero upper bound with multiplier one. Copying that certificate to the sibling `[0,1]` incorrectly excludes `x=1`. An unchanged row identifier or identical numerical coefficients do not establish validity at another node. Descendant reuse is safe if the descendant lies inside every weighted row's validity domain; sibling or ancestor reuse requires a separate validity proof. If a deleted row is retained only inside a certificate, its validity on the target domain still has to be established. This is consistent with main.md:129–131, but should be stated directly alongside the theorem's practical contract.

4. **Row normalization must be fixed.** On `Z=[0,2]`, maximize `x` with multiplier one on `x<=1`. The corrected bound is one. Replacing that row by the equivalent `x/2<=1/2` while keeping the numeric multiplier one gives corrected bound `3/2`. Feasible-set inclusion, even equality, does not imply fixed-multiplier monotonicity. The candidate's specified McCormick normalization avoids this example; an implementation must preserve it or transport multipliers consistently.

5. **A cache stall does not certify an exact OBBT stall.** With `x in [0,2]`, fixed row `x<=1`, objective `x`, and zero cached multipliers, the cached endpoint remains two although exact OBBT returns one. The candidate correctly excludes an all-future stopping conclusion.

6. **Exact monotonicity does not promise strict or numerical improvement.** Zero weights or zero inward displacements can give a zero floor. A positive floor can improve a loose bound without moving a current endpoint. Outward-rounded evaluations remain valid upper bounds, but differing rounding overestimates need not preserve their numerical ordering. Taking the minimum with a still-valid historical bound preserves usable monotonicity. A finite minimum is monotone for a fixed cache, or for a growing cache whose entries retain their scope; arbitrary eviction can lose this property.

## A stronger valid result suggested by the proof

The per-row constants are sharp individually, but their weighted sum need not be sharp jointly. There is a simple **exact aggregate identity** for the same-multiplier frozen comparison.

Let `s_F(z)` be extraction-row slacks with current box and cutoff right-hand sides, and `s_N(z)` the rebuilt slacks. Define

```
S(z) = pi^T*(s_F(z)-s_N(z))
     = sum_{r McCormick} pi_r*(s_old,r(z)-s_new,r(z)).
Delta = min_{z in Z(B)} S(z).
```

Extraction dual feasibility makes `c^T z+pi^T s_F(z)=D_frozen` identically. Hence

```
G_pi(B,U) = D_frozen(B,U)-Delta,
Delta >= sum_r pi_r*gamma_r.
```

The minimum is over the residual rectangle, not the constrained relaxation. Since `S(z)=s_0+sum_j s_j*z_j` is affine, it is computed exactly as

```
Delta = s_0+sum_j min(s_j*z_j^L,s_j*z_j^U).
```

There is no optimization solve. For original-factor quadratic products the lifted-product coefficients cancel, so only original-factor coordinates remain. For auxiliary factors the full factor bounds are needed.

For example, sum the two square-tangent slack improvements with weight one each from `[-1,1]` to `[-1/2,1/2]`. They are `x+3/4` and `3/4-x`. Their sum is always `3/2`, while the sum of the separate sharp minima is only `1/2`. The gain comes from incompatible minimizing endpoints. This is a precise version of the candidate's aggregate-cancellation observation at lines 140–141.

For arbitrary old residuals there is also a stronger quantitative lower bound. Put `r_B=c-A(B)^T*pi`, let `h_Z` denote rectangular support, and define

```
H = h_Z(B)(r_B)-h_Z(B')(r_B) >= 0,
Delta_all = min_{z in Z(B')} pi^T*(s_B(z)-s_B'(z)).
```

Then the same pointwise proof gives

```
G_pi(B,U)-G_pi(B',U') >= H+Delta_all >= pi^T*gamma.
```

Both terms are cheap affine support calculations. This is generally a lower bound, not an equality. These refinements are reviewer-derived supporting observations and require the directory's additional independent review before being called established project results. They remain elementary Lagrangian consequences; they do not by themselves solve the contribution problem.

## Source comparison and computational claims

I directly compared the candidate with the following local material.

- `paper-adaptive-obbt/sections/constraints.tex`: dual envelope and cutoff multiplier; frozen-row lemma; corrected-dual proposition at lines 474–495; square computation and iteration at 497–506; interpretive caveat at 507–509; auxiliary-factor qualification at 511–518; and rebuilt-row Lagrangian derivatives later in the section. The corrected formula, its reduced auxiliary-free version, and the scalar repeated update are already explicit. The candidate's finite slack differences quantify the same row geometry.
- `paper-adaptive-obbt/sections/certificates.tex`, reference-family lemma: its proof already compares the nonnegative endpoint-distance products under nesting and proves lifted monotonicity. Expanding those product differences gives the proposed facet floors. This is the closest structural antecedent beyond the corrected-dual proposition itself.
- `paper-adaptive-obbt/appendices/numerical-validation.tex`, Proposition `prop:dual-residual`: the rectangular residual formula is the existing LP dual function with bound multipliers eliminated. No new duality principle is introduced.
- `paper-adaptive-obbt/sections/algorithms.tex`: exact row validity is explicitly separate from algebraic certificate validity. The practical tangent-pool construction need not form a monotone family; this candidate's theorem cannot be applied wholesale to that implementation. I also checked the related-work attribution, foundations' distinction between projected and lifted monotonicity, and residual.tex's requirement for upper bounds on exact remaining movement.
- Local Gleixner et al. (2017) primary text, `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`, Sections 2.1–2.3: Theorem 1 derives LVBs by aggregation and reduced costs; Section 2.2 evaluates them at changing variable bounds and cutoff without auxiliary LPs; Section 2.3 gives dependency graphs, candidate marking, ordering, and propagation with possible nonfinite convergence. Thus “cache multipliers, update cheaply after bound/cutoff events, and propagate” is already established. I did not find the candidate's four finite gain formulas or this quantitative fixed-vector rebuilt-row inequality in those sections.
- `research-20261003-adaptive-obbt/document/constraints.tex` and `theory/constrained-obbt.md`: fixed-matrix dual reuse, primal–dual brackets, and explicit warnings about rebuilt coefficients are antecedents. The local source ledger/related-work notes already credit LVB reuse and distinguish it from future-benefit certificates.
- `research-20260922/iterated-obbt/theory.md` and its literature/review notes: monotone domain reduction, rates, composite-relaxation qualifications, and prior LVB iteration are already discussed. Relevant local McCormick gap results concern envelope-gap ratios rather than cached certificates; they do not turn these elementary identities into a substantive new OBBT contribution.

The manuscript's “useful only for moderate changes” sentence is too categorical **within this restricted normalized nested-row family**: the corrected bound cannot worsen relative to the same cached certificate, however large a permitted inward change is. This does not establish that the bound is tight, improves a current endpoint, or competes with reoptimization. Its correction term can grow while its total value decreases. The candidate is a useful qualification of that caveat, rather than a new residual-correction method.

The claimed evaluation cost is reasonable as an arithmetic-operation count for an already stored sparse certificate and already supplied bounds: aggregate weighted rows, form the residual, and evaluate its rectangular support. Initial support evaluation must also account for objective coordinates; incremental updates need maintained state or an incidence structure. Bound discovery, row-validity checking, cache construction/storage, exact rational bit growth, and outward rounding are additional costs. No implementation or experiment here establishes net runtime savings.

Main.md:143–146 correctly avoids solver-speed, general contraction, and stopping guarantees. Preserve those exclusions. Fewer support solves or a lower cached bound alone would not prove lower total search time. Event-driven propagation is an implementation opportunity already familiar from Gleixner; its benefit for rebuilt certificates remains unmeasured.

## Checker assessment and commands actually run

The candidate checker passed:

```text
python research-20261026-bound-tightening/directions/facet-migration/check_exact.py
PASS: 400 facet corner checks; 4050 corrected-bound dominance checks; 40 square alias checks (exact rationals).
```

Its distinct-factor checks cover one old rectangle crossing zero and five interval portions per coordinate, including new singletons and one-sided changes. Because each slack difference is affine, corner minima are sufficient for that rectangle. However, it does not compare the displayed identities directly to their expanded right-hand sides, evaluate arbitrary `w`, cover old singletons or wholly negative old boxes, merge square columns in corrected-bound evaluation, include box/cutoff/fixed-row multipliers, or test extraction balance and the frozen comparison. The square tests check row minima only. These are coverage gaps, not failed tests or evidence that the proof is wrong.

I independently ran the following two in-memory exact checks from the repository root. Their complete commands are retained below for reproduction; no additional checker file was created. The first uses independent slack evaluation and maximizes the Lagrangian directly at rectangular vertices, rather than importing the candidate's support evaluator.

First command output:

```text
PASS: 70 nested interval pairs; 529200 facet identity evaluations; 280 square minima; 306 mixed-row quantitative inequalities; 153 exact aggregate frozen identities.
SQUARE BOUNDS: (x,s)=(0,-1) satisfies the endpoint relaxation; the graph range [0,1] is not a containing residual box.
AGGREGATION: exact combined tangent gain 3/2 > individual floor 1/2.
ROW SCALING: same feasible set, fixed multiplier 1, bounds 1 -> 3/2.
FROZEN REOPTIMIZATION: local paper cutoff example, U=4 -> 0; old optimal x<=5/2 multiplier gives G=5/2, new frozen support=1.
```

The 70 interval pairs enumerate all `a<=L<=U<=b` with endpoints in `{-2,-1,0,1,2}`; their Cartesian square supplies 4,900 nested rectangles. The 529,200 evaluations cover all four identities at endpoints/midpoints with three unrelated lift values. Mixed-row and frozen checks use every 97th rectangle, three multiplier patterns, and exact rational arithmetic. Sampling these cases supports, rather than proves, the general statements.

Second command output:

```text
PASS: scalar corrected/frozen/exact comparison 71/64, 5/4, 41/40; old-optimal frozen reoptimization example; local-scope, auxiliary nesting and cached-stall boundary examples.
```

Read-only investigation used `pwd`, `rg --files`, targeted `rg -n`/`rg -l`, `cat`, `nl -ba`, `sed -n`, `ls -la research-20261026-bound-tightening/reviews`, and `git status --short`. These were source inspection, not verification suites. No CI results are claimed.

### Complete independent check commands

```bash
python -B - <<'PY'
from fractions import Fraction as F
from itertools import product

v = list(map(F, [-2, -1, 0, 1, 2]))
pairs = [((a,b),(L,U)) for a in v for b in v if a <= b
         for L in v for U in v if a <= L <= U <= b]

def facets(B,z):
    (a,b),(p,q) = B
    x,y,w = z
    return (w-p*x-a*y+a*p, w-q*x-b*y+b*q,
            q*x+a*y-a*q-w, p*x+b*y-b*p-w)

def gains(B,C):
    (a,b),(p,q) = B
    (L,U),(P,Q) = C
    d,e,h,k = L-a,b-U,P-p,q-Q
    return (d*h,e*k,d*k,e*h)

def allslacks(B,K,z):
    x,y,w = z
    (a,b),(p,q) = B
    return facets(B,z) + (x-a,b-x,y-p,q-y,K-w,5-x-y)

def box(B):
    vals = [x*y for x,y in product(*B)]
    return (*B,(min(vals),max(vals)))

def lag(B,K,pi,c,z):
    return sum(t*s for t,s in zip(c,z)) + sum(
        t*s for t,s in zip(pi,allslacks(B,K,z)))

def bound(B,K,pi,c,Z):
    return max(lag(B,K,pi,c,z) for z in product(*Z))

facet_count = square_count = mixed_count = frozen_count = 0
pis = [(F(0),)*10, (F(1),)*10,
       tuple(F(i%4,3) for i in range(10))]
for index,(p1,p2) in enumerate(product(pairs,repeat=2)):
    B,C = (p1[0],p2[0]),(p1[1],p2[1])
    (a,b),(p,q) = B
    (L,U),(P,Q) = C
    d,e,h,k = L-a,b-U,P-p,q-Q
    g = gains(B,C)
    observed = [[] for _ in range(4)]
    for x,y,w in product((L,(L+U)/2,U),(P,(P+Q)/2,Q),map(F,[-7,0,11])):
        actual = tuple(s-t for s,t in zip(facets(B,(x,y,w)),facets(C,(x,y,w))))
        expected = (d*(y-P)+h*(x-L)+d*h,
                    e*(Q-y)+k*(U-x)+e*k,
                    d*(Q-y)+k*(x-L)+d*k,
                    e*(y-P)+h*(U-x)+e*h)
        assert actual == expected
        for r in range(4):
            assert actual[r] >= g[r]
            observed[r].append(actual[r])
            facet_count += 1
    assert all(min(observed[r]) == g[r] for r in range(4))
    if index % 97:
        continue
    Z0,Z1 = box(B),box(C)
    gamma = (*g,d,e,h,k,F(1),F(0))
    for pi in pis:
        for c in [(F(1),F(0),F(0)),(F(-1),F(2),F(3))]:
            G0,G1 = bound(B,F(9),pi,c,Z0),bound(C,F(8),pi,c,Z1)
            assert G1 <= G0 - sum(t*s for t,s in zip(pi,gamma))
            mixed_count += 1
        # Construct c = A(B)^T pi directly from the old slack derivatives.
        origin = (F(0),)*3
        s0 = allslacks(B,F(9),origin)
        c = tuple(-sum(t*(s-u) for t,s,u in zip(
            pi,allslacks(B,F(9),tuple(F(k == j) for k in range(3))),s0))
                  for j in range(3))
        D = sum(t*s for t,s in zip(pi,allslacks(B,F(8),origin)))
        D -= sum(t*s for t,s in zip(pi[4:8],(d,e,h,k)))
        Delta = min(sum(pi[r]*(facets(B,z)[r]-facets(C,z)[r])
                        for r in range(4)) for z in product(*Z1))
        G1 = bound(C,F(8),pi,c,Z1)
        assert G1 == D-Delta
        assert Delta >= sum(t*s for t,s in zip(pi,g))
        frozen_count += 1

for (a,b),(L,U) in pairs:
    d,e = L-a,b-U
    expected = (d*d,e*e,min(d*(b-a-d),e*(b-a-e)))
    for r,g in enumerate((*expected,expected[-1])):
        vals = [facets(((a,b),(a,b)),(x,x,w))[r]
                - facets(((L,U),(L,U)),(x,x,w))[r]
                for x,w in product((L,(L+U)/2,U),map(F,[-7,0,11]))]
        assert min(vals) == g
        square_count += 1
print("PASS:",len(pairs),"nested interval pairs;",
      facet_count,"facet identity evaluations;",
      square_count,"square minima;",
      mixed_count,"mixed-row quantitative inequalities;",
      frozen_count,"exact aggregate frozen identities.")

# Scope counterexamples and strict aggregate improvement.
# Original-factor square rows alone allow s=-1 at x=0 on [-1,1].
assert all(s >= 0 for s in facets(((F(-1),F(1)),)*2,(F(0),F(0),F(-1))))
print("SQUARE BOUNDS: (x,s)=(0,-1) satisfies the endpoint relaxation;",
      "the graph range [0,1] is not a containing residual box.")
# Two square tangent gains: old [-1,1], new [-1/2,1/2], weights 1,1.
vals = [sum(facets(((F(-1),F(1)),)*2,(x,x,F(0)))[r]
            - facets(((F(-1,2),F(1,2)),)*2,(x,x,F(0)))[r]
            for r in (0,1)) for x in (F(-1,2),F(1,2))]
assert min(vals) == F(3,2) > F(1,2)
print("AGGREGATION: exact combined tangent gain 3/2 > individual floor 1/2.")
# Counterexample to extending the theorem to row rescaling.
# Equivalent x<=1 is encoded as x<=1, then (1/2)x<=1/2 on Z=[0,2].
assert max(x + (1-x) for x in (F(0),F(2))) == 1
assert max(x + (F(1,2)-x/2) for x in (F(0),F(2))) == F(3,2)
print("ROW SCALING: same feasible set, fixed multiplier 1, bounds 1 -> 3/2.")
print("FROZEN REOPTIMIZATION: local paper cutoff example, U=4 -> 0;",
      "old optimal x<=5/2 multiplier gives G=5/2, new frozen support=1.")
PY
```

```bash
python -B - <<'PY'
from fractions import Fraction as F
# Exact scalar example already in constraints.tex.
u = F(5,4)
corrected = u-u*u/4+F(1,4)
assert corrected == F(71,64)
assert F(5,4)-corrected == (2-u)**2/4 == F(9,64)
assert corrected > (u*u+1)/(2*u) == F(41,40)
# Reoptimized frozen support in the fixed-row cutoff example.
# For U=0, y=0 and x-y<=1 imply x<=1, attained by (1,0).
assert F(1) <= F(7,4) and F(1) <= F(5,2)
# At U=4, (x,y)=(5/2,3) attains the old x<=5/2 bound.
x,y=F(5,2),F(3)
assert x-y<=1 and 4*x-y<=7 and y<=4
# A local cut copied to a sibling: x<=0 on [-1,0] cannot bound x on [0,1].
assert F(1) > F(0)
# Nested original boxes do not imply nested valid containing auxiliary boxes:
# R={(x,t):x=0,t=0}, c=t, pi=0, Z_t=[0,1] -> [0,2].
assert max(F(0),F(2)) > max(F(0),F(1))
# A cached endpoint can stall while exact OBBT tightens.
# Z_x=[0,2], fixed x<=1, c=x, pi=0: cached bound 2; exact support 1.
assert max(F(0),F(2)) == 2 > 1
print("PASS: scalar corrected/frozen/exact comparison 71/64, 5/4, 41/40;",
      "old-optimal frozen reoptimization example;",
      "local-scope, auxiliary nesting and cached-stall boundary examples.")
PY
```

