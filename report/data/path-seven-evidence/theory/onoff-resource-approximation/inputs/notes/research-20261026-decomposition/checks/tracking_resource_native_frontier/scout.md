# Native model fit for tracking costs and one total-output row

2026-10-27 UTC. Bounded repository-only AUTHOR-support application scout.
**No full native mapping was authenticated.** No theorem, algorithm or
mathematical review vote is supplied. Any future mapping remains candidate
0/2 until separately checked. The moving author source/scout was not read.
Only this new directory was edited; older packages remain unchanged.

The inspected sources contain the two sides separately: sparse MRFs have
the tracking/pair objective and on/off bands, while allocation and commitment
models have physical output rows. No inspected original model combines
the requested objective, positive fees, common positive active band, one
unit total-output row and useful sparse objective width. The report supports
a **formal published-objective specialization with an added row**, not a
claim that a real benchmark is already covered or accelerated.

## 1. What a complete fit must retain

The target objective is the complete original nonnegative sum
`G=sum a_i(x_i-t_i)^2+sum w_ij(x_i-x_j)^2+sum c_i z_i`,
with `a_i>0,w_ij>=0,c_i>0`, off zero/on `[1,2]`, and one original
unit row `sum x_i<=b` or `sum x_i=b`. The actual objective graph needs
a supplied useful decomposition and the actual `diag(a)+L_w` needs its
numerical conditioning certificate. Neither sparsity in a model description
nor boundedness alone supplies those quantitative premises.

Minimum loads, fees, tracking constants, sign of the physical row and every
other physical constraint matter. In particular, a constraint on the number
of active labels is not a constraint on their total continuous output.
No physical row is replaced by a price or discarded in this audit.

## 2. Closest objective: sparse MRF inference, without the resource row

[Gómez–Han, cached primary](../../../literature/papers/gomez2025-convex-submodular-minimization-with-indicator/original.pdf),
physical pp.8–10, Eq.(2)–(3), is the closest genuine objective family.
Its continuous MRF has convex nonnegative unary tracking functions
`h_i(x_i-observation_i)` and pair functions `g_ij(x_i-x_j)`.
The sparse model adds `d_i z_i`, `d_i>=0`, and native
`l_i z_i<=x_i<=u_i z_i`. Quadratic positive unary coefficients,
nonnegative quadratic pair coefficients, positive prices and `[1,2]`
are literal parameter choices of that published family.

There is **no total-x resource row** in Eq.(3). Adding one is a new model
restriction, not an application mapping recovered from that equation.
Without the row, exact submodular minimization, paying the conditional
convex box solves, is a stronger native baseline and needs no objective
treewidth promise. Figure 1's 1D/2D/3D topologies provide model context,
not a dataset-specific width and condition certificate for the new row.

The actual synthetic study, Section 6.1, pp.27–30, is also different.
It uses common `[2,10]`, dense all-pairs interactions and a printed diagonal
row-sum construction, with no supplied positive unary-ridge and useful
conditioning certificate for the proposed class. It does not authenticate
a small-width interacting instance with a physical output budget.

The common band must not be silently normalized away: `x=2y` changes
`[2,10]` to `[1,5]`; pure scaling preserves the upper/lower ratio. A common
scale would preserve a hypothetical unit row after dividing its right side,
but cannot turn this band into `[1,2]`. An activation-dependent translation
would change the resource and pair structure; no such reduction is claimed.

Section 6.2's robust time-series experiment, pp.30–32, leaves signal values
free and gates outlier corrections. It explicitly replaces an earlier
cardinality restriction by a price. These are neither positive-output
bands nor an original total-output row. The source's exact SFM methods
and the compared MICP/perspective formulations remain the direct baselines.

## 3. Authentic financial tracking has different domains and interactions

[Gómez–Han–Lozano2024](../../../literature/papers/gomez2024-real-time-solution-of-quadratic/original.pdf),
pp.1–3 Eq.(2), has genuine squared tracking, a positive-semidefinite
smoothness term and a sparsity fee: `sum(y_i-x_i)^2+x^T R x+mu ||x||_0`.
Its active x values are unrestricted signed reals, with no native positive
band and no physical total-x row.

The actual financial experiments, Section 6.1, pp.22–24 Eq.(21), use
moving-average residuals of lengths k=2 or 3. Squaring such a residual
creates positive cross terms between predecessor coordinates, so that
objective cannot simply be relabeled a sum of attractive pair differences.
Optional contiguity Boolean rows are part of the model when imposed.
Standardizing observations to mean zero does not impose `sum x_i=0`
on decisions. It would also be incompatible with interpreting every
active x as positive output.

These are real financial data and a genuinely small-bandwidth objective,
but do not supply the remaining native premises. The paper's exact or
approximate decision diagrams, shortest-path reoptimization, hulls and
Mosek perspective models are the relevant native solver comparators.
The tracking term supplies positive ridge; it does not by itself document
the desired full condition bound at every benchmark parameter setting.

## 4. Output rows in commitment and allocation do not complete the match

| Actual primary model | Native rows, objective and types that must remain | Consequence and stronger baseline |
| --- | --- | --- |
| [Frangioni–Gentile2006](../../../literature/papers/frangioni2006-perspective-cuts-for-a-class/original.pdf), Eq.(11), physical p.7 | `sum_i p_it=d_t` **for every period**; generator-specific `[pmin_i,pmax_i]` gates; minimum up/down schedules; production `a_i p_it²+b_i p_it+c_i u_it` | Multiple physical rows and heterogeneous bands remain. Costs are separable; their perspective branch-and-cut directly addresses this native UC model |
| [Bacci et al.2024](../../../literature/papers/bacci2024-new-mixed-integer-nonlinear-programming/original.pdf), pp.7–11, Eq.(17) | Per-period demand equalities, initial conditions, ramps, minimum times, startup/shutdown variables and startup histories | Pair differences appear as hard ramp constraints, not the proposed pair penalties. The exact single-unit hull is a strong restricted baseline; it does not make the full demand-coupled model the target instance |
| [Qu2023 pumped hydro](../../../literature/papers/qu2023-convex-hull-model-for-a/original.pdf), Eq.(1a)–(1m), p.2 | Generation and **negative pumping**, startup/shutdown, minimum periods, ramps, reservoir bounds and interperiod reservoir balances | A one-positive-output-row substitution loses physical types and constraints. Its interval DP explicitly pays the fixed-binary dispatch solve |
| [Dubois-Taine–d'Aspremont2025](../../../literature/papers/taine2025-frank-wolfe-meets-shapley-folkman/original.pdf), Eq.(46)–(48), p.35 | Generator-specific gates, history-dependent turn-on/off charges and `sum_i g_it>=D_t` **lower-demand** rows for every period | Lower demand is not an upper budget/equality. The native unit conjugate DP and Shapley–Folkman recovery remain relevant comparators on that actual model |
| [Bai–Cardonha, cached v2](../../../literature/papers/bai2023-cardinality-constrained-continuous-knapsack-problem/original.pdf), pp.6–7 | Exact unit upper capacity, additional cardinality limit, separable utility **maximization**, and `[0,omega_i]` | No minimum on-load, positive fixed activation fee or coupled tracking objective. Its own relative FPTAS is a stronger native baseline; changing utility to loss does not preserve the requested relative minimization objective |
| [Frangioni–Gorgone2013](../../../literature/papers/frangioni2013-a-library-for-continuous-convex/fulltext.md), pp.1–3; [Patriksson–Strömberg2015](../../../literature/papers/patriksson2015-algorithms-for-the-continuous-nonlinear/fulltext.md), pp.1–2 | One exact resource row and boxes, but continuous separable convex costs | These authenticate the fixed-mode allocation subproblem, not the discrete coupled model. Classical scalar-multiplier/convex-QP methods are stronger on that subproblem |

Zero pair weights are allowed by the proposed class, so separability alone
is not an exclusion. It does mean the interaction-based theorem should not
be credited for work already handled by direct allocation or UC methods.
The other native rows, bands, fees and objective distinctions still prevent
a full mapping of the inspected models.

Two arithmetic cautions are consequential. Completing `a p²+b p` into a
tracking square introduces a constant; dropping or adding it changes the
original relative-error objective. Separately normalizing generator bands
by `p_i=s_i y_i` changes demand to `sum s_i y_i=d`. It remains a unit row
only for a verified common scale. No inspected native data establishes a
shared `[s,2s]` band together with all remaining premises and favorable
conditioning. A single-period or zero-ramp restriction would be a formal
specialization, not evidence that the original benchmark is covered.

## 5. Scoped conclusion and evidence

No useful complete original model, data instance or numerical certificate
was found. The strongest authentic provenance is the published MRF
objective family; its physical output row would still be an explicitly
added assumption. None of the financial, robust-MRF, UC, storage or
allocation benchmarks inspected here should be advertised as a full
application of the pending theorem.

A future practical claim needs the actual common band and physical unit
row, every remaining native constraint, the original nonnegative objective
including its constant, a useful objective decomposition and a checked
conditioning bound. This audit does not design that model or infer a speed
advantage over the native SFM, convex allocation, DP or MICP baselines.

The [receipt manifest](source-receipts/manifest.json) binds exact sources
and bounded primary extracts. Two read-only helpers supplied source support
only. No network, solver, numerical diagnostic, old validator, project-wide
check or CI was used. All owned files freeze after final handoff.
