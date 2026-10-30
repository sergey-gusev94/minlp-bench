# Accelerated local responses: bounded native application audit

2026-10-27 UTC. **AUTHOR application/source support only.** No theorem,
completed application reduction or independent full-review vote is claimed.
Any new mapping proposed here remains candidate 0/2 if developed later.
Only repository sources were used. The accelerated source and all accepted
notes, frozen evidence and shared ledgers were left unchanged. Owned path
is this file; no solver implementation or native numerical guarantee was
produced.

**Finding:** no demonstrably useful native accelerated application was
established. The closest source-backed opportunity is plain squared-cost
shortest path in graphs of convex sets (GCS), which has actual compact-set
benchmarks and lacks a uniform positive full-product modulus. A complete
priced local-mode compiler, rational instance data and favorable response
radius/expanded width are still missing. Robust quadratic MRF inference
fits the product-box/finite-mode idea more directly, but its native class
already has stronger exact submodular methods. Authentic time-series
monitoring has good locality but a positive native modulus and strong
decision-diagram baselines. Actual robot/control formulations retain
physical coupling or nonsmooth/nonpolynomial costs excluded by the present
accelerated contract.

## 1. Closest near-fit: plain squared-cost GCS

[Marcucci–Umenberger–Parrilo–Tedrake 2024](../../../literature/papers/marcucci2024-shortest-paths-in-graphs-of/fulltext.md),
physical pp.3–4, Eqs.(2.1)–(2.3), supplies the actual model. Each graph
vertex v has a nonempty compact convex region X_v. A simple source–target
path p selects points x_v in X_v at visited vertices and pays
`sum_(u,v in p) ell_(u,v)(x_u,x_v)`. The paper explicitly includes
`ell_(u,v)=||x_v-x_u||²`, alongside the usual unsquared Euclidean norm.
Thus the squared cost is native, not an invented smooth replacement.

For a fixed path with no additional edge constraints, the continuous
feasible set is the product of its vertex regions; unused vertices may
receive arbitrary feasible positions because the original objective ignores
them. The squared-cost objective is a smooth convex quadratic. In a full
vertex-product representation an unused non-singleton block is flat, so a
uniform positive ambient modulus over all path choices is generally absent.
This is a genuine reason that a merely convex response theorem can cover a
natural class excluded by native strong-contraction assumptions. It does
not establish useful local-mode complexity by itself.

**Discrete compilation is still an obligation.** The primary variable is a
simple path, not the accelerated source's supplied complete local mode and
predicate tables. Theorem 5.7, physical pp.10–11, already proves that its
MICP's binary flows consist of a source–target path plus vertex-disjoint
cycles; nonnegative costs allow the cycles to be deleted. This recovery
principle is established prior. Applying it here would require an explicit
choice of block/mode indices, all degree/flow predicates and table costs,
full invalid-mode polynomial/curvature records, every auxiliary coordinate,
and an exact original path/point recovery. Predicate arities depend on
actual incident degree. Do not call path validity a local unary condition
or assume acyclicity absent from the source. This audit does not supply
or promote that complete compiler.

**Real benchmark dimensions, but no local-response certificate.** Sections
9.1–9.2, physical pp.16–19, test squared costs on polygonal regions and
axis-aligned cubes. The nominal random cases have ambient dimension 4,
50 vertices and 100 directed edges; source/target are singletons and the
other cubes have volume 0.01. Their centers are sampled in the unit cube,
and paths plus random extra edges form graphs with cycles. Four further
batches increase set volume, dimension, edge count or graph size. The
source reports no bounded tree decomposition, neighborhood expansion,
complete native mode table compiler, rational centers/strict margins or
accelerated `C_F` certificate for these actual instances. Average edge
sparsity alone supplies none of those claims.

A useful scale check comes directly from the reported generator, without
claiming an actual rational instance certificate. In the **natural vertex
product**, the sum of squared box diameters from the 48 non-singleton
nominal cubes is `48 * 4 * 0.01^(2/4)=19.2`. Therefore the accelerated
source's own budget would be `C_F=19.2 L` before any compiler changes,
not a dimension-free constant inferred from individual set size. Its
prescribed horizon is determined by `(m+1)(m+2)/4 >= 2 C_F/epsilon`.
For illustration, even an optimistic L=1 requires m=11 at epsilon=1
and m=123 at epsilon=0.01. These are arithmetic scale estimates, **not**
valid L values, graph-radius bounds or certified application runs. Actual
L must cover every complete mode tuple, and the actual compiled graph
and expanded bags must be measured before any speed or small-scope claim.

**Direct baseline is already strong.** The source's perspective MICP (5.5)
has exact original path recovery, not just a heuristic. For nominal squared
costs it reports maximum relaxation gap 2.1% and maximum MICP runtime
0.66 seconds on its stated laptop/MOSEK setup. Increased dimension to 20
and density to 500 edges reach worst cases of 72 and 174 seconds;
250-vertex/500-edge instances return to at most 5.4 seconds. These are
published experiments, not reproduced timings or general performance
bounds. They leave no demonstrated advantage for complete accelerated
local tables on the same data. Singleton regions reduce to ordinary
shortest path; a fixed path is an ordinary convex QP/SOCP restriction.

The local [GCS diagnostic toolkit](../../../research-20260928b/gcs/code/gcslib.py)
has squared-cost and compact box/ball constructors, perspective relaxations,
and simple-path enumeration/convex restrictions. Its
[one-dimensional squared-cost experiment](../../../research-20260928b/gcs/code/t6_squared1d.py)
uses generated interval instances and numerical CVXPY/Clarabel operations.
It supplies useful existing relaxation/recovery baselines, not an authentic
engineering dataset, a rational accelerated certificate or verified
small expanded width. No such script was executed for this audit.

## 2. Product modes without a positive modulus, but dominated: robust MRF

[Gómez–Han 2025](../../../literature/papers/gomez2025-convex-submodular-minimization-with-indicator/fulltext.md),
physical p.11, Eq.(4), literally minimizes

`sum_i (1-z_i) h_i(x_i-a_i) + sum_[i,j] g_ij(x_i-x_j) + sum_i d_i z_i`,
`ell<=x<=u`, `z in {0,1}^V`.

For the paper's quadratic h_i and quadratic difference g_ij cases, with
finite rational bounds/data, this is an original scalar product-domain
model with unary binary outlier modes, unary mode cost, sparse physical
pair factors and no physical feasibility coupling. Graph examples in
physical p.8 include 1D, 2D and spatiotemporal structures. When observations
are discarded, a connected difference-only component can retain translation
null directions; no uniform positive all-mode modulus is automatic.
The direct Eq.(4) is the relevant model. Its alternative auxiliary-w
formulation (5) is not needed to pretend the domain is independent.

This is a credible **eligibility illustration**, conditional on the actual
finite rational instance records and their bounds, but it is not a useful
new optimization win. The same source explicitly proves polynomial
submodular minimization for this robust MRF class on arbitrary graphs and
convex h_i,g_ij. Sections 3–4, physical pp.8–14, retain this stronger exact
baseline, while path/tree and quadratic special methods are already known.
The accelerated method's explicit neighborhood and width cost cannot be
advertised as a tractability improvement on that exact native class.
Unsquared total variation is also nonsmooth and does not satisfy the
accelerated polynomial-smooth input merely because it is convex.

## 3. Authentic local monitoring, but strong native and exact baselines

[Gómez–Han–Lozano 2024](../../../literature/papers/gomez2024-real-time-solution-of-quadratic/fulltext.md),
physical p.2, Eq.(2), studies time-series monitoring

`min_x (1/2)sum_i(y_i-x_i)² + (1/2)x^T R x + mu ||x||0`, `R>=0`.

The actual higher-order-difference and moving-average penalties are
specified in Eqs.(3)–(4); they give small banded scopes. The indicator
model also allows a supplied set Z and the paper explicitly compiles
contiguity constraints through states. This is source-backed locality,
not a dense-design statistical analogy. But the native matrix is `I+R`,
with modulus at least one. The original selected coefficients are unbounded;
finite on/off boxes additionally require proved bounds retaining their
numerical width. Restricting them arbitrarily changes the original model.

The paper already constructs exact decision diagrams and an extended SOCP
hull, with a truncated-diagram FPTAS for fixed bandwidth/conditioning and
unconstrained indicators. Its contiguity examples retain their extra state
costs; do not transfer the unconstrained FPTAS to arbitrary Z for free.
The actual financial experiment uses 214 securities, 7,022 periods and
rolling windows of 200 observations, with thousands of exact shortest-path
reoptimizations after offline preprocessing. The source's condition discussion
and exact/FPTAS/online performance are stronger direct baselines for this
native class than merely replacing a positive modulus by an inverse-square-
root-accuracy response bound. This audit did not fetch its linked dataset
or reproduce those experiments.

## 4. Actual motion/control and sensor boundaries

- [Marcucci et al. 2023 motion planning](../../../literature/papers/marcucci2023-motion-planning-around-obstacles-with/fulltext.md),
  Eq.(5d) and Section 5.3, physical pp.9–10, retains edge constraints
  coupling Bézier pieces through endpoint/derivative continuity. Section
  5.4 has norm length and quadratic-over-time energy bounds, not just
  smooth explicit polynomials. Region membership being convex does not
  make those physical pieces a product. Removing continuity or replacing
  lengths by squares is a different trajectory model.
- GCS 2024 Section 8's minimum-time/hybrid-control examples impose
  `state_v=A state_u+B action_u` through edge domains/costs that are
  infinite off the dynamics graph. These are original inter-block physical
  constraints, not finite mode-only predicates. Eliminating a full dynamic
  trajectory may create dense objective/constraint scopes and needs its
  own exact paid reparameterization; none was established here.
- [Buehrle–Taş–Stiller 2025](../../../literature/papers/buehrle2025-optimal-control-of-hybrid-systems/fulltext.md),
  Sections II–III, retains occupation-measure transport and incoming/
  outgoing boundary-measure matching. Its finite moment approximations
  use PSD cones rather than only the accelerated affine/SOC product
  records. Treating those SDP relaxations as original physical products
  would lose both model fidelity and original trajectory recovery.
- Sensor-placement metadata was screened for possible fit. The inspected
  A-optimal/posterior-eigenvalue/trace-information design descriptions
  involve global inverse-information or nonlinear dynamics, not a ready
  local polynomial product-domain model. They were not promoted on the
  basis of those keywords. The frozen [regression scout](../spectral_regression_frontier/scout.md)
  already records dense Gram, finite-bound and stronger sparse-regression
  baselines; its negative native-data finding was not repeated as a new
  application argument.

No inspected physical coupling was dropped, no missing mode constraints
were replaced by a favorable graph, and no published norm cost was quietly
squared. A disk-Laplacian mathematical fixture remains a fixture; it was
not used as native engineering evidence.

## 5. Decision and provenance

Do not promote a native accelerated application from this audit. If the
parent wants one bounded next candidate, plain squared-cost GCS is the most
defensible starting source because its actual original objective/domains
and experiments are known. Before claiming usefulness it needs a complete
priced native mode compiler, actual rational instance/center records,
full invalid-mode smoothness evidence, `C_F`, required horizon, expanded
bags and original output recovery, followed by its own two independent
checks. It must be compared with the existing perspective MICP and graph
search rather than a weak McCormick baseline. The existing nominal examples
may be too easy or too globally expanded to justify that work.

The source comparison used accelerated note SHA
`f7da5cb257514d81da0b8762a263b4a3626e4104ccce8a67c2fd93bde2033e4f`.
This is a binding at audit time, not a review vote or a perpetual status
claim. Metadata was read before primary selection. The supporting read-only
GCS scout inspected literal primary equations, path/cycle theorem,
application constraints and experimental sections. It changed no files.

| Primary PDF | SHA256 |
| --- | --- |
| GCS 2024 | `493b909e322781621c385b9d1a98c4eb4f882e46cfb253ce07246206b4239361` |
| Motion planning 2023 | `1b76b910b39fca1460f2d8e5f1445bfa7df1c19a33d11492714e281e5aac40fe` |
| Gómez–Han 2025 | `abe5af790cb1dea6b6acedb0b1959a9230f120ed24b9723fd1bfbf496a2d80ec` |
| Banded monitoring 2024 | `a2ebfce30b11405d5dc2e2a15aa381da7517b07f87f46991dddee8463f7b8133` |
| Hybrid control measures 2025 | `0e0e7996ebbd4084f9a68994a10d991c45292796d30065f4d17a628cc8ec4f0e` |

Targeted work consisted of metadata/fulltext/PDF reads, named GCS code
inventory, the displayed arithmetic scale check and Markdown link/source-
hash checks. No solver run, network, CI inspection or project-wide check
was performed. This audit and all conclusions are author support only;
no new mathematical result or application mapping has been accepted.
