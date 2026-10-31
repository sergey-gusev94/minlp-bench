# Weighted packing with tracking costs: bounded source comparison

2026-10-27. **Source-only author support; zero independent mathematical
review votes.** Any later new reduction or mathematical claim remains
candidate 0/2. This audit did not read the moving weighted-resource main
note, author scout or design proof. It does not check or endorse a proposed
algorithm. Only repository primary sources and their source metadata were
used. No network or novelty clearance is claimed.

The requested comparison is exact original packing feasibility and a relative
ratio for the original **minimization** cost: nonnegative tracking and
attractive pair costs, positive activation fees, native off zero/on `[1,2]`,
one arbitrary positive rational weighted upper row, a supplied fixed-width
objective graph and bounded actual continuous quadratic condition number.
All these qualifiers matter. The inspected passages contain strong generic
approximation, Pareto and structured-QP predecessors. None of the bounded
passages below literally states that entire joint contract. That scoped
finding is not evidence of a new theorem or a priority claim.

## 1. Pareto and scaling principles are established baselines

[Mittal–Schulz 2013](../../../literature/papers/mittal2013-a-general-framework-for-designing/fulltext.md),
Theorems 2.4 and 3.3, printed pp.390/PDF p.5, gives an original-minimization
FPTAS for a fixed number of nonnegative integer additive objectives on a
finite binary feasible set X, provided the exact single-objective equality
problem has a pseudopolynomial algorithm. The combined function must be
coordinatewise nondecreasing and satisfy the stated fixed-power scaling
bound. Section 2's value-range assumption is strictly positive objective
values bounded above/below by powers with polynomial encoding exponent.
Section 5.2 item 3, printed p.392/PDF p.7, explicitly uses a knapsack
exact-profit-K oracle with `O(nK)` DP, retaining the capacity constraint.
The resource can remain exact inside X; it is wrong to dismiss this
predecessor as necessarily relaxing all capacities. Its exact oracle does
not itself provide continuous coupled quadratic discretization or the
associated original-relative error bound. This is a direct conceptual
comparator for cost scaling and Pareto-table FPTASs.

[Bokler–Chimani–Jasper 2026](../../../literature/papers/bokler2026-one-exact-approximate-pareto-sets/fulltext.md),
Definition 3 and Theorem 6, original PDF pp.4–6, supplies a more directly
relevant **one-exact** Pareto framework. Its output approximates the first
criterion exactly and the others by the displayed factors. The algorithm
calls `beta-RelaxedDualRestrict`, whose own definition requires no loss in
the first objective and controlled relaxation of the others' budgets.
It assumes fixed objective dimension, polynomially computable rational
positive objective values and a known encoding bound. The theorem does not
produce that problem-specific oracle. Thus preserving one resource exactly
while approximating another criterion is an established framework, while a
native continuous implementation still owes its oracle, zero-value cases,
bit bounds and feasible recovery. Ordinary approximate dominance in **all**
coordinates would instead permit a capacity violation.

[Capelli–Del Pia–Di Gregorio 2026](../../../literature/papers/capelli2026-a-knowledge-compilation-take-on/fulltext.md),
Theorems 4, 7–10 and original PDF pp.18–19 after Theorem 10, gives exact
optimization over compiled Boolean functions, including bounded-incidence-
treewidth constructions and extended cardinality constraints. It explicitly
extends the construction to an integer knapsack row, with complexity
polynomial in `M=|V| max_v |c_v|`. The source explicitly warns that this is
not polynomial in binary input length for arbitrary integer weights.
Hence fixed-width/compiled finite-state optimization plus a paid resource
DP is prior; a cardinality theorem is not free exact arbitrary-weight
knapsack. Converting rational weights to integers can enlarge M.

These sources are strong precedents for Pareto approximation, one-exact
dominance, scaling and finite-state knapsack machinery. A later theorem
should attribute those methods directly, specify what continuous/native
production adds, and avoid claiming that an approximate frontier is free.

## 2. Bienstock–Chen: exact thresholds, but mixed rows have tolerance

[Bienstock–Chen 2024](../../../literature/papers/bienstock2024-solving-convex-qps-with-structured/fulltext.md),
Theorem 14, original PDF pp.2–3, studies convex quadratic blocks with binary
indicators and structured **constraint-block intersection** graph. The
theorem returns a superoptimal point, exact feasibility for its
combinatorial constraints and maximum infeasibility at most
`max_r |B_r| epsilon` for the normalized mixed continuous constraints.
Its reported time also pays a family of convex QCQP subproblems.

The exact combinatorial rows have coefficients in `{0,1,-1}`; a footnote
allows integers in a fixed range. This does not classify a continuous row
`sum_i w_i x_i<=B`, with arbitrary positive rational w_i, as one of those
exact combinatorial constraints. Normalizing the mixed row scales the
tolerance; it does not make it zero. The graph in this theorem also differs
from the objective Hessian graph in the target comparison.

Page 6's paragraph **Thresholding** is consequential: it explicitly allows
positive lower bounds `x_j^+>=delta_j^+ z_j^+` and enforces them without
violation after enumerating the local indicator. Therefore it is inaccurate
to exclude this predecessor merely because the native on interval has a
positive lower bound. That exact local threshold treatment does **not**
remove the approximation tolerance on other mixed rows.

Section 2.2, PDF pp.6–7, applies the framework to an unbounded SPD banded
indicator quadratic, obtains finite bounds using an incumbent and positive
definiteness, and repairs its special factorization equalities to obtain
an actual lower/upper objective interval. The displayed interval guarantee
is additive and its repair is proved for those particular equations. It
is not a printed generic exact-packing, original-relative-minimization
guarantee. A proposed application to another row must prove its own repair
and cost/ratio control rather than cite the word FPTAS alone.

## 3. Other structural LP and resource schemes

[Bienstock–Munoz 2018](../../../literature/papers/bienstock2018-lp-formulations-for-polynomial-optimization/fulltext.md),
Theorem 4, original PDF p.2, and Theorem 15/Remark 16, pp.7–8, constructs
fixed-intersection-width LP approximations with coefficient-scaled
feasibility tolerance and additive objective tolerance. It provides a
strong general mixed polynomial optimization comparator, not a literal
exact original row or relative original cost guarantee. Example 6,
PDF p.4, explicitly distinguishes a simple underlying network from the
clique induced by a global knapsack constraint. Small **objective** graph
width cannot simply be substituted for its formulation's intersection
width. Its subsequent network reformulation result has separate degree,
width and tolerance assumptions.

[Bai–Cardonha 2023](../../../literature/papers/bai2023-cardinality-constrained-continuous-knapsack-problem/fulltext.md),
Section 3.2, original PDF pp.7–10, especially Theorem 1 on p.10, already
uses classical knapsack value scaling and a DP storing the **minimum actual
capacity** needed for a rounded utility state. The packing and cardinality
constraints are retained in its returned feasible solution. The FPTAS is
for maximizing independent concave piecewise-linear utilities on `[0,u_i]`,
with a `(1-epsilon)` utility ratio. Remark 2/Appendix D/Theorem 4 extends
to injective continuous Lipschitz utilities with paid approximate inverse
evaluation and downward resource rounding. Those are existing resource-
preserving mechanisms, not a target-model theorem: there are no attractive
pair costs or native positive on lower bands, and its ratio concerns utility
maximization rather than the target original minimization cost.

[Levi–Perakis–Romero 2014](../../../literature/papers/levi2014-a-continuous-knapsack-problem-with/fulltext.md),
original PDF pp.1–2, studies separable **convex utility maximization** under
capacity and bounds. Its approximation policies and application are a
different objective direction; the source itself distinguishes earlier
procurement minimization and general nonlinear-knapsack schemes. Those
referenced but uninspected papers are not imported as checked contracts.

[Galli et al. 2025](../../../literature/papers/galli2025-the-quadratic-knapsack-problem-with/fulltext.md),
original PDF pp.1–2, studies binary quadratic profit maximization with setup
costs/capacity reductions and provides formulations and matheuristics. Its
binary nonnegative pair **profits**, setup grammar and maximization ratio
cannot be identified with convex tracking plus pair-difference cost merely
because both models are called quadratic knapsack. It is a relevant fixed-
charge/resource predecessor, not an FPTAS for the requested class.

The [Haberl 1999 package](../../../literature/papers/haberl1999-fixed-charge-continuous-knapsack-problems/paper.md)
is explicitly metadata-only: `access: none`, `fulltext: none`, `status: unread`.
It is a close fixed-charge continuous-knapsack lead whose exact theorem
scope cannot be either imported or excluded by this audit.

## 4. What the eventual comparison must preserve

The distinction from these sources, if established by a separate complete
proof, must concern the **whole original contract**, not the invention of
cost scaling, knapsack/Pareto DP, exact local thresholds, or fixed-width
approximation. In particular:

- Count the actual resource row and exact comparisons of its arbitrary
  rational weights; do not relabel it a unit-coefficient cardinality row.
- State which graph the width belongs to and charge every added constraint,
  factorization variable and finite-state label.
- Preserve the original on band, packing capacity and actual returned
  continuous point. Near-feasible resource consumption is a different output.
- Give the ratio for the original nonnegative minimization objective.
  A relative utility/profit approximation or an additive coefficient-scaled
  error does not automatically imply it after adding/subtracting a constant.
- Handle zero optimum and numerical ranges explicitly. Strict positivity
  in Pareto-framework assumptions is not established just by naming
  positive activation fees when the all-off tracking cost may vanish.
- Retain bit costs and all inverse-accuracy, width and numerical curvature
  dependencies. No free nonlinear oracle follows from a fixed number of
  resources or from a matrix being well conditioned.

This list records source-contract distinctions, not a review checklist
applied to the unread moving proof. No endorsement, defect finding or
mathematical vote about that proof follows from this audit.

## 5. Exact receipts and scope of work

[Source receipts](source-receipts/manifest.json) bind the actual fulltexts,
PDFs/metadata and owned page extractions. The saved layout extracts record
the literal theorem/tolerance passages whose formulas are damaged in some
Markdown versions. The receipt manifest records exact commands and page
ranges, not a claim that an entire paper was reviewed. `validation.json`
records only owned-link and hash validation. No numerical mathematical
test was needed or run for this source-only assignment.

No moving weighted-resource source/scout/design was read. No earlier
artifact, shared ledger, network, old validator, project-wide verification
or CI status/log was changed or used. The report is a bounded overlap
audit. It does not establish absence of a complete prior theorem, global
novelty, practical performance or either required independent proof vote.
