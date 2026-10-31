# Polynomial modes, conditional growth, and certified analytic evaluation

Each result below has two complete independent non-author full accepts.
Each corresponding digest section also has two scoped accepts. The three
results have separate contracts; their combination into one theorem has not
been established. Repository comparison establishes no worldwide priority
or solver advantage.

The main practical question is how to retain a global certificate when
physical costs are nonlinear, operating modes change physical bounds, or
factor values require finite numerical enclosures. These drafts extend the
reviewed [polynomial product-box result](polynomial-finite-projections.md)
in three directions.

| Result | Additional model feature | Structural parameters in the running-time bound |
| --- | --- | --- |
| [CMP](../directions/conditional-mode-polynomials.md) | Native finite operating modes, local logic, and mode-dependent physical intervals | Bag size `p`, menu size `K`, global optimal physical projection count `a`, global growth ratio `kappa` |
| [SG](../directions/slice-growth-mode-polynomials.md) | The same model, with growth toward each mode slice's own optimum | `p,K`, projection-union count `a_c` over every allowed slice, conditional growth ratio `kappa_c` |
| [E](../directions/certified-evaluation-grids.md) | Certified finite-bit evaluation on a native product box, including a bounded exponential class | `p`, global optimal projection count `a`, global growth ratio `kappa`, for a fixed evaluator and verifier |

Here a native physical coordinate is continuous or integer on its specified
interval. Every objective factor's entire scope belongs to a supplied tree
decomposition; `p` is maximum bag cardinality. Input length `I` includes
the complete explicit data, decomposition, and certificates. Polynomial
numerical degree is charged in the encoding. There is no arbitrary nonlinear
optimization oracle or extra physical feasibility coupling in these models.

For nonnegative integer `q`, each proposed running-time bound has the form
`f(structural parameters) (I+q+1)^C`, with computable `f` and an absolute,
unspecified exponent `C` for the fixed encoding and verifiers. The same
bound covers the produced certificate and its replay. The structural
promises concern running time and eventual success. The returned lower
certificate is checked on the original domain without trusting growth,
optimal projections, or correct parameter guesses.

## CMP: physical nonlinearities with operating modes and local logic

The model supplies actual rational mode labels with at most `K` choices
per mode, explicit local predicate tables, complete local bound tables,
and complete sparse polynomial coefficient tables. Bounds may include
an off singleton and a positive on interval. Integer bounds are rounded
inward. Every original native bound record is nonempty. Each objective,
bound, and predicate scope must fit a bag.

A sound polynomial-time verifier checks a rational upper coordinate
curvature bound `L` on each full continuous fixed-mode physical box,
including fractional values of native integer coordinates. If `S` is the
original global optimal set, CMP assumes

```
a = max_i |projection_i S| < infinity,
F(v) - f* >= g dist(v,S)^2 on the original domain,
kappa = max(1,L/g).
```

The distance includes the actual physical coordinates and mode labels.
For `L>0`, the claimed output is a rational original-feasible `v`, a rational
`beta`, and an original-domain replay with

```
beta <= f* <= F(v),       F(v) - beta <= 2^-q.
```

Physical grid states are shared across records, but admissibility and
curvature corrections use the active bound record. Filtering uses a full
physical-plus-selector marginal and preserves every original predicate.
Polynomial recovery produces approximate physical anchors; it does not
require rational optimal coordinates or exact stationary-point recovery.
Initial predicate feasibility is decided by finite bag DP. Verified `L=0`
has an exact endpoint-DP branch without the growth promise.

The [separate author audit](../directions/conditional-mode-polynomial-audit.md)
rederives the interfaces, gives counterexamples to shortcuts, and provides
an activation family with irrational optima and native integer coordinates.
It is supporting author work and requires its own mathematical coverage.

## SG: conditioning that does not depend on gaps between modes

For each allowed original full mode vector `z`, let `X_z` be its original
physical box, `f_z*` its minimum, and `S_z` its optimal physical set. SG
replaces global growth by

```
F(x,z) - f_z* >= g_c dist(x,S_z)^2 for every allowed z and x in X_z,
A_i = union over every allowed z of projection_i S_z,
a_c = max_i |A_i| < infinity,       kappa_c = max(1,L/g_c).
```

It claims the same feasible approximation and lower replay as CMP, with
running-time parameters `p,K,a_c,ceil(kappa_c)`. No distances between mode
labels enter this growth promise. Neither slice minima nor conditional
optimizers are supplied. A failed outer solve fixes its witness's modes
and runs finite approximate recovery on that slice's **original** box,
even when outer filtering has removed its conditional minimizers.

The price is the union over **all** allowed slices, including globally
suboptimal ones. Separate small projection counts within each slice do
not bound this union. Finite projection packing and original-domain replay
remain essential. The SG and CMP promise classes are not identified.

In SG's path activation example, on coordinates have `[1,2]`, off
coordinates are zero, and quartic residual squares force the conditional
optimum `x_i=sqrt(2) z_i`. Local predicates forbid adjacent on modes.
Adding the field `epsilon sum_i z_i`, for rational `epsilon>0`, preserves
`p<=4,K=2,a_c=2,g_c=4,L=46`, so `kappa_c<=23/2`. The best global
full-metric growth constant is at most `epsilon/3`; with the same `L`,
the global growth ratio is at least `138/epsilon`. Thus this example
separates the two conditioning requirements. Its exposed residual squares
make it an illustrative family, not a performance benchmark.

## E: finite-bit analytic values with a replayable enclosure

E uses a native product box without operating modes or local physical
constraints. Fix an evaluator and a sound curvature verifier before taking
inputs. At a rational point of bit length `B`, each factor evaluator must
return rational bounds of width at most `2^-ell` in fixed polynomial time
and output length in `I+B+ell+1`. Its soundness follows from the fixed
representation's proof; a transcript does not supply an unchecked oracle.

Under the product-box global growth and finite optimal projection promises,
E claims a rational feasible `y` and rational `beta,u` satisfying

```
beta <= f* <= F(y) <= u,       u - beta <= 2^-q.
```

The two corrected outer objectives share the same lower tables. Outward
rounded upper tables provide feasible incumbent bounds. Evaluation error
is charged once per selected factor, and explicit slack is retained in
filtering, proximal recovery, and separated-anchor progress. Replay
recomputes the original-domain lower bounds and the final upper enclosure.
It does not compare exact transcendental values.

A concrete implementation accepts explicit rational polynomials in
`exp(x_i)` with `x_i` in `[0,1]` and charged numerical degree. Rational
Taylor sums and a factorial remainder supply the evaluator; signed term
bounds supply the curvature verifier. The path family

```
sum_i (exp(x_i)-2)^2 + (1/16) sum_i (exp(x_i)-exp(x_(i+1)))^2
```

has unique optimum `x_i=log(2)`, `a=1,g=1,L=42`, and `p<=2`.
Unbounded exponential arguments, arbitrary circuits, exact transcendental
objective output, and arbitrary optimal continua are outside this result.

## Evidence and remaining work

Every theorem, example, limitation, and complexity assertion remains tied
to its full source and its own review scope. Author finite diagnostics
supplement proofs; they are not independent reviews, CI, or solver timings.
The three full review pairs accept every claim in the unchanged CMP and separate
audit notes, SG, and E, with no required repair. Their corresponding scoped
digest accepts cover the reviewed text preserved in
[the parent checkpoint](../checks/continuation_parent/reviewed-digest.md).
Only this digest's status paragraphs changed after those checks. Exact
source/report hashes and the limited status diff are checked by
[the parent binding record](../checks/continuation_parent/results.json).
See [CMP A](../reviews/continuation-mode-a-r1.md),
[CMP B](../reviews/continuation-mode-b-r1.md),
[SG A](../reviews/continuation-slice-a-r1.md),
[SG B](../reviews/continuation-slice-b-r1.md),
[E A](../reviews/continuation-evaluation-a-r1.md), and
[E B](../reviews/continuation-evaluation-b-r1.md). No review of one engine
is treated as acceptance of another or of a combined theorem.
