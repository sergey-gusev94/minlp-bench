# Current paired-review disposition

Both full r1 tasks are terminal with no pending child runs:
[A](../../reviews/component-local-ceilings-a-r1.md) and
[B](../../reviews/component-local-ceilings-b-r1.md). They independently
approve CL1--CL4, CL-X1/CL-X2 and all helper, source/cost, output and bit
claims within their stated premises. Later live wording only makes
relaxation-sound updates, certified infeasibility and full-coordinate
write volume explicit. Checker unchanged. Exact scope and versions are in
../../reviews/ACCEPTED.md. The original author record below is historical,
not current zero-review status. Net usefulness and publication novelty
remain unestablished; this can be a supporting operational corollary.

# Verification and review status

2026-10-26. All CL1--CL4, CL-X1/CL-X2, helper proofs and costs are parent
candidates with **0/2 independent mathematical reviews**. Source comparison
is additional. No solver integration, external research, project-wide check
or CI inspection was performed.

Actual parent command, repository root:

```
python3 -B research-20261026-bound-tightening/directions/component-local-ceilings/check_exact.py
```

Exit 0. Output:

```
PASS: 2400 local-rank/independent-cycle comparisons; 3848 native-gap/local-bracket queries; 1272 empty-slice combinations; 3688 disjoint compositions; 30 repeated-cycle identities, N=5 path and sharp-gap boundaries
```

The graph checks use 400 seeded bipartite patterns and six possible labels
per pattern. Base/global cycle ranks come from adjacency-component counts;
the local forest decision is independently checked with union detection on
affected edges. The checker does not implement the segment-tree rollback
algorithm; its full cost and correctness proof need independent review.

The numeric checks use 160 five-component rational LP fixtures, half with
optimal native points and half with feasible nonoptimal convex mixtures.
Each component has a product w and recourse z, unit outer bounds and two
side rows g<=w+z<=h. Its current global LP projects exactly to the tested
two-dimensional polytope: for any w in [0,1], choose original unit-box
inputs x1=x2=w; its McCormick fiber contains w. Objective/rows depend only
on w,z. Thus exhaustive rational vertex enumeration supplies each current
component optimum and a valid total current lower bound. The chosen native
points lift by that same construction. At their fixed inputs the product
fiber is [max(0,2*wbar-1),wbar], and graph forcing uses wbar^2. Direct exact
two-dimensional enumeration gives each old conditional minimum; a direct
one-dimensional interval calculation gives each touched optimum or emptiness.
All 32 subsets are tested per fixture, with feasible midpoint local proposals
and exact local lower bounds. Tests check the native-gap inequality, exact
optimal-native case, local bracket costs, cutoff decisions and composition.
These are finite examples, not a general LP or MINLP algorithm.

The 30 repeated-cycle checks are arithmetic/rank identities and the displayed
N=5 path attainer. They do not enumerate every r-block LP or solve a general
nonconvex original model; its analytical proof is in LOCAL-AUDIT.md. The
CL-X2 assertions are exact scalar objective/row identities, with full model
and sharpness proof obligations in RESULTS.md. They are not empirical lower
bounds on other algorithms. All such supporting claims need the same pair.

The prototype is self-contained standard-library Python and only prints.
It imports no live or unreviewed producer. The mathematical CL proposal can
use FC or conditionally FM for eligible local solves, but this checker does
not implement or certify either oracle's asymptotic cost.
