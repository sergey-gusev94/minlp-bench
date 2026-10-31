# Component-local ceilings: local antecedents and value limits

2026-10-26. Parent source audit, not either independent mathematical review.
All paths are repository-relative. No network, download, external search,
solver integration or project-wide verification was used.

## Closest inspected sources

- `paper-adaptive-obbt/sections/certificates.tex`, reference family,
  current-round filtering, protected boxes and objective ceilings: nesting,
  graph-exact inclusion and persistent primal witnesses are old.
- `research-20261026-bound-tightening/directions/objective-benefit/main.md`,
  T1/T5 and recourse limits: the full fixed-input common-witness slice and its
  optimal objective are existing results of this study, already through two
  fresh reviews. CL uses that witness class; it does not replace the proof
  of protection or claim a new T5 theorem.
- Frozen `research-20261026-bound-tightening/reviews/inputs/action-induced-forests-r1/RESULTS.md`,
  AF0--AF5: every singleton's column deletion, global cycle-rank computation,
  all-component forest requirement, exact slice minimization, and N=5/7
  examples. This is a concurrent candidate with full reviewers assigned,
  not a source whose proof status can be inherited. CL explicitly reuses
  the classical global rank algorithm and the N=5 example. The additional
  local flag subtracts unchanged cycle ranks; CL1's native-gap theorem
  permits their numerical optima to stay cached instead of being solved.
- `paper-decomposition-aware/sections/recourse-convex.tex`, Definition
  `def:cv-model`, equation `eq:cv-value` and the following private-block
  identity: independence after fixing master coordinates gives a sum of
  conditional minima and attaining blockwise lifts. The parent read this
  primary local statement directly. CL's product decomposition and summation
  of errors are standard consequences of that principle, not new general
  decomposition or error-accounting results.
- `research-20261026-decomposition/audit/prior-results.md`, opening scope
  and recourse audit: conditional recourse and reusable certificates are
  already part of the repository. The audit is source comparison, not a
  substitute for reading the named primary statements or mathematical review.

Bounded rg searches covered the named final manuscripts and top-level
decomposition results. They did not establish publication priority or
absence of every comparable local implementation. Offline connectivity,
component caching, patch outputs, primal feasibility and dual gap budgets
are old. The proposed increment is their complete fixed-input OBBT contract:
only affected components need graph recognition/repair, one native gap bounds
all lost witness optimality, and shared recognition can subtract unchanged
cycles. This is a scoped algorithmic application, potentially a supporting
corollary rather than a major standalone theorem.

## Complete N=5 facts used in CL-X1

In one unit-box block let sum x_j=1, w_j=x_j*x_(j+1) on a chordless five
cycle, adjacent w sums at most 1/4, objective minus sum w. These side rows
are valid because x_(j+1)(x_j+x_(j+2))<=x_(j+1)(1-x_(j+1))<=1/4.
At uniform xbar=1/5 every old McCormick fiber is [0,1/5]. Summing five pair
rows gives sum w<=5/8; the uniform lift w=1/8 attains it. Hence the current
global LP value is -5/8, not merely a fixed-input bound.

A selected x_i fixes two adjacent products to 1/25. The remaining three
products (u,t,z) have upper bounds 1/5 and constraints u+t<=1/4,
t+z<=1/4. The new end rows permit u,z<=1/4-1/25=21/100, so they are weaker
than 1/5. Half each pair bound plus half the two endpoint bounds proves
u+t+z<=9/20. The attaining vector is (1/5,1/20,1/5). Including the two
fixed products gives 53/100 and therefore slice value -53/100.

For the original optimum, choose a maximizer of sum x_j*x_(j+1) with minimum
positive support. If two positive coordinates are nonadjacent, fixing their
sum makes the objective affine in the transfer between them. An endpoint
does not reduce it and strictly decreases positive support, a contradiction.
Thus the support is a clique. A chordless five-cycle has maximum clique
size two, and two nonnegative masses of total one have product at most
1/4. Equal half-masses on one edge attain it and all side rows. This is the
classical simplex/clique argument already used by AF4, not a new result.
Independent copies add their LP/original optima because their variables and
all side rows are disjoint; their valid original incumbent gives U=-r/4.

## Practical caveats

The repeated-cycle example shows an actual structural scope gap: the global
literal residual stays cyclic for r>=2, whereas every affected component
becomes a forest. It also displays all H-sized per-query assembly as avoidable
work. It is not a lower bound against good native component decomposition;
such a baseline can use the same sharing. Global clique reasoning solves
the original toy blocks exactly and is stronger. No benchmark speedup is
claimed. Big connected components or many actions sharing a component can
still make total work quadratic; sparse patches do not remove the cost of
explicitly materializing all full primal vectors.

A practically useful extension would need sparse component structure at
native LP points, cheap valid bounds and useful local repairs, immutable
cache scope and small native gaps. Their prevalence and overhead remain
unmeasured. All CL claims, sharp examples, baseline comparisons and costs
require two independent mathematical reviews before promotion.
