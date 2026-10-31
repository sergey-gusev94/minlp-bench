# Practical fit of the large-conservation-component result

2026-10-27 UTC. **AUTHOR impact/source audit; not proof review. Every new
mapping or mathematical deduction is CANDIDATE, ZERO of TWO required
later non-author checks.** Only repository sources were used. Earlier
native-applicability artifacts remain frozen. This task owns this file
and [`checks/network_native_applicability/`](../checks/network_native_applicability/README.md).

**No useful authentic nonconvex application satisfying all LC premises
was established in the inspected sources.** The closest explicit
quadratic-cost application has binary-dependent capacities, and the
physical water/gas models retain nonlinear feasibility equations. The
conditional separable-cost cases have stronger convex, scalar or
vertex-enumeration baselines. The most plausible additional scope of LC
is therefore **nonconvex objective factors coupling different cyclic
blocks at small width**, possibly with independent integer variables.
No source-backed application of that kind was verified here.

## 1. What the new theorem would supply

This audit binds [large-conservation-components.md](../directions/large-conservation-components.md)
at SHA-256 `74284b272d44a79156361c300c2b4e3821c613f4a2735d88768df45f17c43889`.
Its independent mathematical reviews and current acceptance are separate
from this application audit.

The exact native domain is continuous bounded flow `Ax=b` with **fixed
input b**, together with independent native integer intervals. No other
constraints or integer-dependent injections/capacities are allowed.
Objective factors are explicit rational polynomials of degree at most four.
The parameters include:

- Maximum original bag cardinality p, covering every full objective scope
  and every complete balance-row support.
- Maximum ambient cycle rank R of a cyclic biconnected edge block.
- Maximum original optimal coordinate-projection count a and original
  quadratic-growth conditioning kappa.

Long paths are compressed to at most `3R` path coordinates per block.
The dyadic multiplicity scaling keeps the original physical Euclidean
metric within a factor four. This avoids a path-length loss in the
growth/curvature reduction. It is a mathematical algorithmic extension,
not evidence that a, kappa, p and R are moderate in an engineering model.
The source's irrational quartic example explicitly supplies scope rather
than an application or speed comparison; it is not reused as practical
evidence here.

Small R alone does not imply small p: a high-degree node's original
balance row already has large support, and a factor coupling many block
coordinates can do the same. No rank, width, projection or growth
certificate was inferred from a model's network terminology or diagram.

## 2. The actual network–simplex predecessor already has a stronger baseline

The [network–simplex foundations](../../paper-network-simplex/sections/01-foundations.tex),
`eq:flow-polytope`, `eq:graph-set`, `prop:disaggregation` and
`lem:block-factorization`, study a bounded fixed-injection flow polytope
P, a simplex Delta and observed products `z_ej=x_e y_j`. Independent
circulations across cyclic blocks, fixed bridge values and shared-simplex
gluing are already proved. [Compression](../../paper-network-simplex/sections/02-compression.tex),
path suppression through `eq:core-domain`, already gives the small path
cores. LC does not newly discover those graph reductions.

For the **base graph S** with a linear objective in `(x,y,z)`, classical
simplex disaggregation gives an exact polynomial-size LP for `conv(S)`.
Linear minimization has the same value on S and `conv(S)`; a decomposition
of an optimal hull point supplies graph points of no smaller optimal
value. Thus the bilinear appearance of the graph equations is not by
itself an application requiring the LC growth/projection algorithm.

The literal existing implementation
[strong_baselines.py](../../code/network_simplex_benchmarks/strong_baselines.py),
`optimize_ef`, assembles a linear objective vector and calls `linprog`
over the state-flow formulation. This is a **numerical LP implementation**,
not an exact bit-certified backend. The mathematical disaggregation
baseline is exact independently of that implementation.

This comparison does not extend exactness to arbitrary extra coordinate
sections. Intersecting the hull with new constraints need not give the
hull of the correspondingly restricted graph. The code supports
`y_fixed` and `extra_rows`, but those options do not establish global
exactness for every original constrained bilinear problem. No such
claim is needed for the base-graph baseline above.

LC's genuine additional mathematical scope is an explicitly nonconvex
polynomial **objective**, including quartic and cross-block factors,
outside this polytope-times-simplex linear-support problem. Its metric
accounting is valuable to that conditional runtime guarantee; it is
not a reason to replace an exact LP on the predecessor's own class.

## 3. Closest explicit nonconvex polynomial application: concave fixed-charge transport

The primary [Lim–Linderoth–Luedtke paper](../../literature/papers/lim2018-valid-inequalities-for-separable-concave/fulltext.md),
Section 6.1, physical p.16/published p.430, gives the literal CFCTP model:

\[
 \min\sum_{i,j}[f_{ij}(x_{ij})+p_{ij}z_{ij}],\qquad
 \sum_i x_{ij}=d_j,\quad \sum_jx_{ij}\le b_i,\quad
 0\le x_{ij}\le u_{ij}z_{ij},\quad z_{ij}\in\{0,1\}.
\]

Its tested nonlinear costs are genuinely quadratic:

`f_ij(x)=w_ij x-q_ij x^2`, with `q_ij=w_ij/(2u_ij)`.

The source chooses w from supplier–customer distances and derives q
accordingly. Literal rational coefficient encodings would still need to
be supplied for a bit-certified instance; an analytic distance expression
is not automatically rational.

The capacity row `x_ij<=u_ij z_ij` violates LC's independent-integer
domain. The supplier inequalities can be converted to fixed-supply flow
equalities with slack arcs, but the **transformed** graph, balances, row
supports and ranks must then be charged. This does not remove the
binary-dependent capacity. The generated supplier–customer networks are
not accompanied by bounded cyclic-block rank or LC4 growth/projection
certificates.

Fixing all openings produces a **conditional** continuous flow problem;
it does not solve the original design problem. Even if the conditional
graph happened to have small R, separable concavity supplies a simpler
baseline. After the existing path compression, the objective separates
across cyclic blocks and remains concave on each compact core polytope.
A minimum occurs at a core vertex. Directly enumerate those vertices and
compare their rational quadratic costs independently per block. This
needs no finite-optimum-projection or growth promise. It is a standard
concave-minimization/graph-factorization deduction, retained here only
as a candidate baseline comparison, not a new theorem or implementation.

For a rank-one cycle, even a nonconcave separable quartic arc objective
collapses to one univariate polynomial on an interval. Endpoints and
its derivative roots are a direct scalar baseline. Many independent
cycles with a block-separable objective remain independent scalar
problems. LC becomes more relevant when objective factors couple these
blocks; that coupling was not found in this source.

**Verdict:** authentic nonconvex degree-two objective; original LC domain
fails. Its conditional small-rank separable case does not establish a
practical advantage for LC.

## 4. Native physical/design models retain the excluded constraints

**Water network.** In native
[waternd_modena.gms](../../research-20260922/scouting/brainstorm2-app-probes/waternd_modena.gms):

- e2–e4, lines 2119–2123, are fixed-demand affine balances.
- e270, line 2655, contains
  `SignPower(x273,1.852)-16.4056941079681*(1.27323954473516*x590)**2.435*(x1-x16)=0`.
- e587, line 3606, imposes `x273<=2*x590`.
- e1221, line 4874, ties pipe-area variable x590 to binary pipe choices.

The flow/head/area/selection equations are native feasibility, not
objective factors. Their fractional powers also lie outside the explicit
degree-four polynomial representation. Keeping only fixed-demand balance
and flow bounds gives a transport relaxation, not an original feasible
water-network result. Fixed b and sparse topology do not change that.

**Network design.** Native
[nd_netgen-2000-3-4-b-a-ns_7.gms](../../research-20260929/publication/minlplib-status/pages/models/gms/nd_netgen-2000-3-4-b-a-ns_7.gms)
has binary variables and row e2 at line 3012,
`x2002<=42*b2`. Its e6076 at line 15616 and e8051 at line 19566
are quadratic inequalities involving squares of several continuous
variables. They are perspective/SOC-style feasibility rows, not a
nonconvex objective on LC1. Their quadratic appearance alone must not
be counted as a fitting polynomial-objective application. Removing
activation or conic rows changes the model.

The primary [Pfetsch et al. potential-flow overview](../../literature/papers/pfetsch2026-potential-based-flowsan-overview/fulltext.md),
physical pp.4–5, equations (3a–g), similarly retains
`pi_u-pi_v=beta_a psi(x_a)`, potential bounds and switch-dependent
feasibility. Gas uses `psi(x)=x|x|`; water uses signed powers 1.852
or 2. Those equations cannot be dropped from an original-model guarantee.
On the passive fixed-injection model **without flow/potential bounds**,
Theorem 1, p.6, instead computes the unique physical flow from a strictly
convex energy minimization. That convex/unique-flow baseline is stronger
than invoking a generic nonconvex-objective LC algorithm. No quantitative
LC growth constant follows just from uniqueness or strict convexity.

Two nearby primary classes also do not fill the missing application:

- [Zhang–Boyd](../../literature/papers/zhang2025-solving-large-multicommodity-network-flow/fulltext.md),
  pp.2–4, maximizes concave traffic utility. Its equivalent minimization
  is convex, traffic is endogenous, and edge capacities are shared across
  commodities. It is not a fixed-b nonconvex quartic example.
- [Magnanti–Stratila](../../literature/papers/magnanti2012-a-separable-concave-piecewise-linear/fulltext.md),
  Sections 5–5.1, has fixed commodity demands and a concave cost of total
  edge flow. Its model there is **uncapacitated** buy-at-bulk; it must
  not be described as the Zhang–Boyd shared-capacity model. The tested
  costs include fractional powers `a+b x^c`, not degree-four polynomials.
  Summing commodities inside each cost also enlarges objective scopes.
  No small R/p or LC4 certificate is supplied. Replacing the costs by
  a polynomial or imposing a finite box needs its own no-loss/error proof.

## 5. A stronger block-separable baseline remains a prospect

The parent suggested a broader baseline than concave vertex enumeration:
if the continuous objective separates across cyclic blocks, path
compression leaves only `f(R)` variables, constraints and degree-four
monomials per independent block. A fixed-dimension real-algebraic solver
could then avoid LC4 and a entirely. This is a serious overlap question,
not an accepted new runtime theorem in this audit.

I inspected actual local primary solver contracts:

- [Basu–Pollack–Roy, Algorithm 14.9](../../literature/papers/basu2006-algorithms-in-real-algebraic-geometry/original.pdf),
  printed/physical pp.567–568, returns the infimum and an attaining
  algebraic minimizer of a polynomial on a semialgebraic set. Its displayed
  complexity is `s^(2k+1) d^O(k)` in arithmetic operations over the
  coefficient domain. The PDF was visually read because its text
  encoding is garbled. This is an actual constrained optimizer, unlike
  a box-only primitive.
- [Renegar, Part III, Theorem 1.1](../../literature/papers/renegar1992-on-the-computational-complexity-and/fulltext.md),
  physical p.2, explicitly supplies integer-coefficient bit-model
  quantifier elimination and output coefficient-height bounds. With
  variable/constraint counts bounded by f(R) and fixed degree, it is
  a plausible bit-decision building block.
- [Greuet–Safey El Din](../../literature/papers/greuet2014-probabilistic-algorithm-for-polynomial-optimization/fulltext.md),
  Assumption R and Theorem 6.10, physical pp.3 and 24, instead assumes
  an algebraic set with regularity properties and gives arithmetic/sign
  complexity. Its statement cannot silently be used as a general bit
  optimizer for arbitrary degenerate box-sliced core polytopes.

The complete `f(R) poly(I+q)` **rational feasible-output and replay**
claim still needs a proof joining these interfaces: coefficient heights,
lower-dimensional affine cores, algebraic value/point refinement,
an exactly feasible rational approximation, and error allocation across
independent blocks. The local
[constant-base polynomial component primitive](../../research-20261002/new-direction/polynomial-component-primitive-limit.md),
Sections 1 and 6–7, is explicitly box-based. Coordinatewise clipping of
its approximants does not preserve a core balance equation. Its output
contract cannot simply be transferred without that missing argument.

This audit therefore records the stronger baseline as a **well-supported
prospect**, not as a completed competing theorem. It reinforces where
LC's additional scope should be tested: cross-block polynomial factors
at small width, or genuine objective interactions with independent
integer choices. No synthetic construction is counted as native evidence.

## 6. Decision and bounded evidence

Retain LC as a conditional structural result while its two full proof
reviews finish. Do not present water-network design, fixed-charge
transport, convex utility flow or the old network–simplex base hull as
validated new practical applications. The practical source gap is an
original balance-plus-box network with a genuinely interacting nonconvex
polynomial objective and defensible p/R/a/kappa—not graph compression.

The [source manifest](../checks/network_native_applicability/source-manifest.json)
records the exact LC version, predecessor sources/code, native model
hashes, primary PDF hashes and bounded read locators. Read-only helpers
located the CFCTP and native constraints; I independently reread the
consequential equations/rows and the actual predecessor code. Book page
images are preserved with the extracts. Snapshotting a source does not
claim to have reviewed its entire proof.

Targeted work used bounded `sed`, `rg` inventory/search, `pdftotext` for
the named primary pages, `pdftoppm` and local image inspection for the
encoded book pages, and owned source/integrity checks. The book text
extraction was unreadable, so the argument uses the inspected PDF images;
rendering warned about Type 3 glyph boxes but produced readable pages.
No native model, theorem checker, solver benchmark, project-wide test
or CI inspection was run. Every new mapping/baseline deduction remains
candidate for the user's two later non-author checks.
