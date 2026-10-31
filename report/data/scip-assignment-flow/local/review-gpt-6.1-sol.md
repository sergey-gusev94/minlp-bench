# Independent whole-feature review: SCIP assignment flow

Reviewer: GPT gpt-6.1-sol, `/root/sol_grid_review`, 2026-10-27.
Candidate: `eb7d412a6ff2f3c44d185ebe5f0a9ad700a2dc5f`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Verdict: **APPROVE for the protocol decision run**. No blocking finding.
I authored neither implementation nor its mathematical derivation. This
is a whole mathematical/code review, not approval inferred from test counts.

## Mathematical proof

One variable is selected in every disjoint item row. Positive objective
pairs partition the available columns into complete uniform cliques, with
at most one column per item in each clique. A group containing `k` selected
columns contributes exactly `b*k*(k-1)/2`. Unary costs may have either sign
and choices may be missing. Isolated columns have zero pair cost and may
be represented as separate zero-curvature groups without changing the
objective or feasible assignments.

The unit-capacity source/item/group/sink network represents each assignment.
Its group-to-sink slots have costs `0,b,...,(U-1)*b`, where `U` is the
number of allowed items. Their cheapest `k` costs sum to the exact clique
cost. Conversely an integral flow of item-count value selects exactly one
allowed choice per item. Thus a minimum-cost full flow and the complete
assignment model have the same optimum. Missing choices do not introduce
an independent infeasibility issue: each recognized item row is nonempty.

The native implementation uses exact Bellman-Ford shortest augmentations.
The zero-flow forward graph is acyclic, so it initially has no negative
residual cycle. A cheapest augmenting path preserves minimum cost at each
successive integral flow value: a cheaper competitor would decompose into
an augmenting path and residual cycles, whose costs cannot be negative at
the preceding optimum. Negative unary costs are therefore safe. Bounded
path reconstruction refuses malformed/cyclic predecessors. An incomplete
flow or failed shortest-path check declines; it never proves model
infeasibility.

The publication checker uses only chosen columns, source costs and compact
group prices, not residual history. For arbitrary `p_g`, define
`alpha_i=min_allowed(c_ig+p_g)` and
`beta_g=min_{0<=k<=U_g}(b_g*k*(k-1)/2-p_g*k)`. Every assignment is bounded
below by `sum alpha_i+sum beta_g` because all introduced prices cancel.
Its chosen item costs attain the alpha minima exactly when no allowed
adjusted unary cost is lower. Discrete convexity makes count optimality
equivalent to `b_g*(k-1)<=p_g` if `k>0` and `p_g<=b_g*k` if `k<U_g`.
These conditions include boundary counts, zero curvature, signed unaries
and ties. When they hold, the selected point attains a valid lower bound.

Final Bellman-Ford distances from a zero-cost super-source supply residual
potentials. The residual inequalities with
`p_g=distance_sink-distance_group` imply the item and count conditions:
the selected choice's reverse arc bounds its adjusted cost above, unused
forward choices bound theirs below, and used/unused marginal slots bound
the group price. The separate checker directly verifies all those finite
conditions. This proves one attaining optimum, not uniqueness; native
fixing therefore correctly requires strong-dual permission.

## Native source, arithmetic and publication

Reviewed all changed files from the frozen baseline: CMake/Makefile object
registration, exported header/default plugin integration, parser, recognizer,
network, price verifier, original evaluation, native authority and tests.

Native scope is deliberately narrower than rational Discopt scope: bounded
integer coefficients, original unit linear assignment rows, one unrestricted
nominally continuous epigraph with objective one, arbitrary integer native
binary objective columns and a minimized source epigraph polynomial whose
carrier coefficient is `-1`. Explicit BINARY/INTEGER `[0,1]` columns cover
all assignment choices. The complete clique partition and every pair cost
are checked. Binary squares contribute to unary costs. Native unary columns
and polynomial unary terms are added exactly, while the published epigraph
point excludes the native unary objective part; the total certificate value
includes both. Constants are included, and SCIP retains original objective
offsets. Integral source coefficients make every assignment's minimal
epigraph integral even if an implied-integrality annotation is present;
that annotation cannot remove the constructed integer attainer.

Every original source operand is visited before zero coefficients or powers
can erase a partial domain. The accepted syntax is an everywhere-defined
integer polynomial. Original and current expression captures are independent,
so a generic live expression setter cannot retain stale proof authority.
All proof additions/products/path costs/distances/objective evaluations
stay within absolute `2^45` or conservatively decline. This bound is below
binary64's exact integer range and far below int64 overflow; native points
and epigraph values are exactly representable. Degree, expression visits,
dimensions and shared flow-work caps bound optional work. Entry/final stop
checks and polling every 1024 expression/flow visits respect cancellation
cooperatively, without claiming hard preemption.

Original rows must be checked, enforced, global and nonmodifiable. Every
mapped live row must additionally exist, be active/enabled/nondeleted and
have the same handler, exact assignment sides/coefficient/variable set,
or exact recaptured epigraph polynomial. Variables map directly to LOOSE
live variables with full bounds, preserved discrete types and exact live
objective coefficients; local bounds must equal global bounds. Pricing,
active Benders, native cliques and inactive fixed/aggregated owners decline.
Every mapped variable, including the epigraph, must have empty VLB/VUB,
implication and original/global/local hole stores. These guards cover native
restrictions that `SCIPcheckSol` does not itself test. `SCIPgetNFixedVars`
includes AGGREGATED/MULTAGGR owners as well as literal fixed variables.

The exact reconstructed source value and assignment are checked before
native original/full live point checks. Those full checks dispatch genuine
NeedsConsFALSE feasibility owners and active countsols; a rejected attainer
publishes nothing. Active Benders is separately excluded. After external
checking callbacks, the final implementation rebinds and compares the
original source, then repeats current source, metadata and objective
correspondence before fixing. Original variable pointers are snapshotted
rather than aliasing a mutable SCIP array. Thus simultaneous original/live
source edits cannot make a stale certificate match only the changed live
model. The committed mutating-checker regression exercises that boundary.

The environment-independent native switch defaults off; the disabled
callback reads only it and returns before source inspection/allocation.
Strong-dual permission excludes reoptimization in this baseline. There is
no partial-bound or source-infeasibility publication on recognition failure.
SCIP owns the successful fixing, retained rows and reconstruction.

## Independent checks on the exact final candidate

Independently reran:

```sh
ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-assignment-flow \
 -R '^unittest-presol-assignmentflow$' --output-on-failure
```

Result: **12 committed cases passed**, including 48 exhaustive finite models,
price corruption, hidden clique and implication, generic expression mutation,
weakened live row, changed objective, post-checker mutation and resource
refusals. All API failures are Criterion assertions via `scip_test.h`.

Also wrote `independent-sol-cases.c` outside the solver tree and compiled it
against the exact final source and candidate library. It adds **120 complete
assignment comparisons** with independently randomized signed polynomial
and native unary costs, varying missing choices, zero/positive curvature,
and ten complete native solves with a nonzero `13.5` original objective
offset checked in both primal and dual results. Another public-API probe
leaves an unchecked/unenforced nonlinear objective row in both tables while
disabling its live counterpart and verifies zero optional fixings.
All **14 cases passed**. Recompiled that same final source and test suite
against the full assertion-enabled Debug SCIP library with UBSan and reran
all **14**: all passed, no sanitizer or API-stage failure. Logs:
`independent-sol-cases.log` and `independent-sol-debug.log`.

The common rational flow/price theorem was independently checked through
240 additional kernel optima and 233 accepted complete-model exhaustive
optima in `../independent-sol-check.py`; these support the inspected theorem
and do not replace native transport checks. Inspected the separate math
review's 242 exact-price cases as additional evidence.

Inspected all three exact-option constructed NL activations: objective/bound
`-15`, `-11`, `-55`, zero nodes/LP iterations, and the feature marker. Five
off-check instances each repeat baseline/candidate twice with identical
status, objective, bound, nodes and printed LP iterations under one-thread,
one-node/nonbinding-time settings. These establish local activation and
off equivalence, not timing gains. No official source admission or benefit
claim follows from the constructed cases.

Worktree clean at the candidate SHA. Production source SHA-256:
`da4bfce1bddee1857aeb56dbc9928a5a208dc040cbfcb617bd886692d0c29acb`.
No feature source was edited by this reviewer. The protocol's server gate,
full-set side effects and performance decision remain required.
