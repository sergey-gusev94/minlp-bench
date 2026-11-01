# BT06: authentic side forests do not qualify a native endpoint replacement

Local diagnostic complete. **Defer production implementation in both solvers.**
Independent SOURCE/math review of this new diagnostic is **PENDING**; ROOT owns
that review and any publication. This is neither DATA nor a baseline, activation,
performance, or source-release decision.

Two official models have complete affine **side systems** whose incidence graphs
are trees. Ordinary exact-b4 SCIP processing demonstrably performs OBBT work on
these models, but also retains nonlinear objective epigraph constraints and adds
auxiliary variables. Every variable of each tree is on that nonlinear boundary.
The side systems alone give no nontrivial endpoint contraction after elementary
bounds. Their endpoints cannot replace the stronger cutoff/relaxation queries.
No complete native query snapshot or compatible avoided LP is established.

## Authority and bounded acquisition

The assigned TASK SHA256 is
`884af9d72079c511ced6f95cfba8d69a6a3197401156d01459ea0a96e82549f2`.
TASK and COMMON were read first. The complete accepted BT06 development, separate
solver notes, source audit, complete raw fixtures, checker source as data, and
improved bulk contract were inspected. Related accepted BT07/BT08/BT09 source and
consumer dispositions are reused, not reopened or given new review votes.
`evidence/reference-index.json` binds the references. No saved program was run or
imported. The new programs here are this task's scoped readers/calculators and
authorized native qualification driver.

Prior BT06/BT07/BT08 packets provided synthetic forest fixtures and authenticated
solver APIs, but no admitted official forest/current-query map. The retained BT09
gas-model map explicitly has nonlinear rows and integer openings and remains
unsupported; it is not recast as an affine forest. To test a smaller favorable
class, this diagnostic fixed ten official bodies, `ex2_1_1` through `ex2_1_10`,
before decoding. These are small continuous models with affine side rows and
quadratic objectives. This selection is a diagnostic cohort, not a prevalence
sample. **10 of the allowed 80 bodies were newly decoded**; no other official
body was decoded here.

All ten copied bodies match their members of the original MINLPLib archive,
whose SHA256 matches the harness pin
`c3716f63097060b0c393a88ec09ff64f551bdf696d27abc7c8e39a393ab3b4fa`.
`evidence/model-index.json` records original paths, members, bytes and hashes.
The total selected source is 13,905 bytes. The fresh bounded ASCII NL reader
consumes every record, expands supported polynomial operations and combines
duplicate monomials exactly. It refuses common expressions, discrete domains,
unknown operators or unsupported records. Complete lexical-rational and
binary64-dyadic polynomial/row/bound maps are both retained in
`evidence/model-maps.json`. They differ for `ex2_1_4`; no decimal/native equivalence
is assumed there. The two tree candidates agree in both interpretations.

Nine complete selected source blobs are captured from immutable Git objects:
SCIP `b4a481d944097755c652877421d4d40ba043f3fa` and Discopt
`9e4d22bcdd1c648d7bb2615b84567f502d50edd0`. Commit and blob Git hashes are
recomputed, and SHA256 binds the physical evidence. `evidence/source-index.json`
lists the exact files. Discopt's accepted combined module is source context,
not an activated practical runtime; no Discopt native process ran.

## Complete original component and interface maps

For each model, the JSON map retains **all** original columns, scalar bounds,
row ordinals, nonzero coefficients, row sides, objective monomials and sense.
Bounds are variable domains, not artificially split row factors. A union-find
scan uses the full affine incidence graph after exact cancellation. The eight
non-tree graphs have cycle witnesses in the map; a selected acyclic submatrix
is never admitted as their full model.

`ex2_1_1` has original columns x0,...,x4, each continuous in [0,1], and exactly
one side row:

```
20 x0 + 12 x1 + 11 x2 + 7 x3 + 4 x4 <= 40.
```

Its full minimization objective is
`42 x0 + 44 x1 + 45 x2 + 47 x3 + (95/2) x4 - 50 sum_i xi^2`, with zero
constant. The six-node, five-edge affine graph is one complete side component.
All five coordinates also occur nonlinearly in the objective: there is no
private affine interior to optimize independently. Both endpoints 0 and 1 of
every coordinate extend to a side-feasible full vector (zero or a unit vector).
Thus exact side projection returns the original box, with **no tightening**.
BT06's affine-objective minimum does not minimize this nonlinear objective.

`ex2_1_9` has ten continuous nonnegative original columns, exactly the equality
`sum_i xi = 1`, and objective `-sum_(i,j in E) xi*xj` over the 22 pairs retained
in the full map. All ten coordinates are nonlinear objective boundary inputs.
The original upper bounds are absent. Nonnegativity plus this **one original
equality** proves xi<=1 for each i; this justified preliminary projection supplies
finite bounds without changing the side feasible set. The eleven-node,
ten-edge side graph is a tree, not two inequality factors. Its exact projections
are all [0,1]. A coordinate lower endpoint is attained by another unit vector;
its upper endpoint is attained by its own unit vector.

The full original objective is 0 at every unit vector. The side-feasible point
`x0=x1=1/2`, all other xi=0, has objective -1/4. Therefore at the valid economic
cutoff -1/4, **no coordinate can attain 1**, even though each side-only projection
has upper endpoint 1. This is an exact counterexample to substituting side-tree
endpoints for full cutoff endpoints. The checker evaluates the complete objective
and all witness rows exactly. It claims neither the nonlinear optimum nor a
native incumbent certificate.

`ex2_1_3` also contains one fully isolated original column x12, domain [0,1],
cost -x12, no side row and no nonlinear objective use. It is a valid independent
affine component of the full objective and contributes minimum -1 at x12=1.
Direct endpoint selection already solves it. Its 12-variable companion component
has cycles and missing explicit finite bounds. No native repeated demand for
the isolated coordinate was observed, and it supplies no optimizer use case.

The remaining eight full side graphs are cyclic (including the companion graph
above). Some also have unbounded declared columns. These are exact scoped
refusals, not infeasibility findings or corpus-wide absence claims.

## Observed native authority and work

`evidence/runtime-binding.json` rechecks the existing qualified b4 executable
SHA256 `79fecef4c781c43deed741dd5ed6e4a89b7da9cb113d418b51775510c3f0627d`
and every library in the prior diagnostic binding. The retained qualification
binds b4 and its configuration, with no AB5 objects reused. This task neither
rebuilt the binary nor independently attested dependency compilation.

Four of the allowed eight top-level native invocations were used. The first two
failed setup: `set lp threads 1` entered an interactive menu where `threads` was
unavailable, so subsequent commands did not load or solve a model. Exit zero
was not treated as success. Both full logs, original driver and ledger survive.
The two corrected runs use a settings file with `lp/threads=1`,
`parallel/maxnthreads=1`, `limits/time=10`, `limits/nodes=1`; external watchdog 20s
and single-thread library controls. No feature is enabled and OBBT is not forced.
Each corrected invocation loaded its original model, presolved, wrote a private
transformed CIP, processed one root node, printed full statistics and wrote a
second CIP. Both stopped at the node limit; neither watchdog fired.

For `ex2_1_1`, the after-presolve CIP has six continuous columns: the five
original transformed columns and `t_nlobjvar`. It retains the original linear
row plus the full nonlinear epigraph. After root processing it has 12 columns,
including five square auxiliaries and one sum auxiliary. The printed x0 lower
bound changes from approximately .85174 after presolve to .96823 after root.
The OBBT statistics report three propagation calls and one domain reduction.
The aggregate diving/probing LP statistic reports six calls and 15 iterations.

For `ex2_1_9`, the after-presolve CIP has eleven continuous columns and the
original equality plus the nonlinear epigraph. Linear presolve reports ten
bound changes and the CIP already has xi<=1. After root processing it has 34
columns, with 22 product auxiliaries and a sum auxiliary; several printed
original upper bounds are below 1. OBBT reports four propagation calls and five
domain reductions. Aggregate diving/probing LP work is 42 calls and 586
iterations. Native returned primal/bound tuples and all statistics remain raw;
this diagnostic does not endorse numerical optimality or exact native bound
validity from these displays.

These counters establish actual bounded OBBT activity. They do **not** identify
each endpoint request, attribute all diving/probing calls to OBBT, authenticate
an intermediate LP's complete rows, or show one immutable epoch was reused.
The CIPs serialize transformed constraints and rounded display bounds; they do
not contain every LP cut or exact internal floating bound byte. No current-LP
acyclicity or number of safely skippable LPs is inferred from them. Four calls
remain unused because another uninstrumented rerun would not close that gap.

## Current consumers and cheaper baselines

In the captured SCIP b4 `prop_obbt.c`, `propExecObbt` (3224 onward) requires the
solving stage, NLP/indicator context, all columns in the LP, interesting bounds
and an eligible LP solution. `applyObbt` (2043 onward) filters the existing LP
point, enters probing, installs an objective cutoff, changes objectives and
calls `findNewBounds`. Bound and node continuation state can change during the
call. `createGenVBound` (523 onward) consumes reduced costs and cutoff-row dual
information. The bilinear path (2448 onward) adds a new equality and reads primal
values/row duals. A scalar endpoint is not all those outputs. The ordinary runs
demonstrate the nonlinear activation context without proving a compatible
affine forest at any probing boundary.

SCIP `cons_linear.c:tightenBounds` (6980 onward) already handles row-activity bound
propagation, refuses modifiable/incomplete rows and applies fixings before
propagation. `propagateCons` (7621 onward), singleton stuffing, aggregation and
`cons_components.c` are existing owning mechanisms. The observed simplex upper
bounds are already present after presolve. This does not prove the baseline
solves every forest in linear time; it rules out counting these elementary
side bounds as novel native gains.

Discopt 9e4 `obbt_sweep.rs:obbt_probe_sweep` (54 onward) receives standard form,
candidate structural columns and a warm basis, performs at most two unit-cost
solves per candidate and carries the basis between them. It returns bounds and
a solve count, not profiles. Python `obbt.py:_PersistentProbeLP` (279 onward)
assembles the matrix once and changes objective, basis and possibly bounds.
`run_obbt_on_relaxation` (1071 onward; probe loop 1295 onward) installs successful
bound updates during the sweep and uses dual-based safe-bound handling.
`run_obbt` (811 onward) is a separate linear-constraint route; its extractor
(430 onward) deliberately skips nonlinear rows, and a nonlinear economic
objective does not become an affine cutoff there. Source presence is not a
trace proving which path an official model uses.

Discopt `lp/simplex/presolve.rs` already implements row-interval propagation,
including a CSC version and an extra-cutoff-row entry. The inspected dense pass
has an eight-round cap; that is not a proof of full tree projection, and no
claim of a missed difficult instance is made. Native float/sentinel/slack
conventions, row dual mapping and exact coefficient reconstruction remain
separate obligations. Historical speed claims in source comments are not used
as evidence. Discopt practical recovery remains held and untouched.

## Supported simplification: all coordinate endpoints need no cost profiles

This is a scoped batching consequence of accepted BT06 T5, using standard exact
tree interval messages. It is not a new convex-profile theorem or a priority
claim. It applies to a **complete bounded rational continuous affine forest
without a separate economic cutoff or omitted coupling row**. An external
cutoff is allowed only if a separately checked implication makes it redundant.

For an edge i--r, let D(i->r) be the interval of xi extendible in the component
on i's side after removing that edge. It is its original bound intersected
with all incoming row intervals except r. At row r, let the other cavities'
signed contribution intervals be [aj,bj]. Their sum is [A,B]. The row-to-i
projection is

```
equality:  ari*xi in [hr-B, hr-A]
upper row: ari*xi <= hr-A
```

with sign-correct division, intersected with xi's original domain. A lower row
is negated exactly; genuine ranged factors are refused by this checker. A false
constant row or crossed bound proves infeasibility; unsupported domains or
cycles cause refusal. Exact duplicate aggregation precedes topology.

Root each component once. Compute child-to-parent intervals upward, then
parent-to-child intervals downward. Row contribution totals with one term
removed give each outgoing projection in constant arithmetic; prefix/suffix
maxima and minima give each variable's excluded-neighbor intersection in
constant arithmetic after one degree-linear pass. No degree-squared rescan is
needed. Each edge sends exactly two messages. Intersecting all incident row
messages and the original box gives both exact extrema of every coordinate.

Proof: after cutting an edge, the neighboring subtrees share only the scalar
boundary coordinate. Their projections are intervals. Every value in each
incoming interval has an extension in its own disjoint subtree, and affine sums
of intervals fill the whole sum interval. The displayed row formula is
therefore necessary and sufficient, not merely an interval relaxation. Induct
on subtree size in either direction. At a variable, independently extend the
common value into each incident subtree. This proves the final projection is
exact. Compactness gives attained endpoints. An empty subtree cannot extend to
a full feasible assignment, justifying early infeasibility.

For a requested full witness, root at the requested coordinate/value and choose
child row contributions successively inside their cavity intervals, with
remaining-sum bounds. An equality assigns exactly the target; an upper row may
choose the sum of child lower contributions. Reverse the coefficient maps and
recurse with an explicit stack. Every chosen value has a subtree extension,
so this constructs and then checks a full original-side vector. Other
components can use any of their feasible root values.

For H=1+n+m+E including raw entries, normalization/recognition plus both message
passes use O(H) rational/index operations and O(H) records. Any subsequent scalar
endpoint lookup is O(1), plus request parsing/export. Each full witness uses
O(H) arithmetic and at least Omega(n) output; Q dense witnesses therefore pay
O(QH), not O(Q). Raw acquisition, encoding, source-map replay and proof/export
are extra. No dynamic update algorithm is claimed. A directed-message path
uses sums and fixed coefficient ratios, never products of two generated
endpoints: expanding its expression yields products along at most H edges and
at most exponentially many terms, hence polynomial bit length in the full
input encoding. Rational/gcd costs remain separate from the O(H) arithmetic
count, as in accepted T5. This is no linear-time byte or native-runtime claim.

The fresh `check_endpoints.py` reads all 108 old fixtures strictly as JSON data.
Its independently implemented rational active-hyperplane enumeration agrees
with the two-pass projection on 100 feasible and eight infeasible models
(at most four variables). It checks 238 endpoint pairs, every raw normalized
row/bound for 476 full witnesses, and exactly two directed messages per edge.
Three extra cycle/integer/range inputs are refused. The two official side
systems add 15 endpoint pairs and 30 full witnesses. Their setup sends ten
and twenty messages respectively. The exact cutoff counterexample above is
also checked. This is finite author qualification, not independent review,
asymptotic implementation validation, native integration or official DATA.

## Paid reuse and implementation disposition

For these side-only candidates, per-coordinate BT06 optimization and BT07/BT08
profiles would solve a harder task than needed. A complete snapshot can return
all no-cutoff coordinate projections in one interval batch; for the one-row
examples, direct row activities are even simpler. BT07's fixed affine objective
profiles have a separate acquisition cost and do not cover these nonlinear
objectives. OBBT callback existence alone supplies neither a fixed economic
objective nor stable reusable profile demand.

For an eligible immutable epoch, let A include actual source reading, exact
conversion, cancellation, complete recognition/maps and endpoint construction;
let s be scalar query/check/export cost, T dense-witness cost and W the number
of dense witnesses. A necessary payoff comparison is

```
A + Q*s + W*T + reacquisition + lost warm-state work
    < sum(cost of the native LP calls actually avoided).
```

The right side excludes LPs still needed for cuts, duals, bases, filtering or
other outputs. Every zero-use scan is paid. With repeated objective/bound/row
changes, count each new epoch separately. The original side systems have at
most ten/twenty distinct scalar endpoint answers, all elementary; **zero
compatible avoided native LPs have been qualified**, which is not a claim that
their actual native count is zero. No break-even frequency or positive runtime
payoff can be computed from rounded native clocks or aggregate LP counters.

A prospective endpoint owner would copy immutable exact rows/domains and
original IDs, objective/cutoff semantics if relevant, scope, reconstruction
and row provenance. Its lifetime is one complete version. Any changed bound,
cut, row, coefficient, column, fixing/aggregation, source map or node scope
invalidates it; probes changing only the coordinate objective need not
invalidate a no-economic-objective projection. Rebuilding is the simple
contract. Answers use lower endpoints rounded downward and upper endpoints
upward, only in their valid scope. Unsupported/incomplete maps, time/storage
limits, integer domains and unverified exports cause clean refusal. A side
relaxation endpoint is not a full-model optimum, an incumbent, a generalized
bound, a simplex basis or a dual certificate.

**No production source/consumer implementation is qualified.** The useful next
diagnostic is one scoped pre-probe capture at the existing bound owner, rather
than another broad model scan or a profile engine: record every current LP row,
column, local bound as exact stored bytes, original/auxiliary map, economic
cutoff, pending coordinate side, intended dual/basis outputs, filtered sides,
and an epoch ID before each actual solve. Group only identical snapshots and
count queries whose full mapped model is a forest; retain row/domain-change
events and actual remaining pivots. Test the narrow capture on the two sources
here, including their nonlinear epigraph and auxiliaries; expect a refusal
unless a complete affine current relaxation and compatible bound-only use
are demonstrated. An observer/capture change needs ROOT's assigned workspace
and independent SOURCE review, and is **not authorized implementation here**.

If a later capture qualifies, the smallest implementation belongs at that
specific endpoint owner, using O(H) interval projection before profiles. Its
tests must include complete-row refusal, raw cancellations, signed/equality
factors, a high-degree tree, existing-point filtering, source/bound invalidation,
outward export, and a differential against the same warm LP. Do not add a
generic LP replacement, configuration framework or public feature option now.

## Custody and handoff limits

All writes are inside this assigned private directory. No child was launched.
There was no compiler job, install, runtime/link edit, checkout/worktree/clone,
source or shared-report edit, ref/default/baseline change, PR mutation, merge,
server action, feature experiment or repeated whole-report review. No PR belongs
to this research-only task; a code PR URL/private head would be fabricated.

Initial broad filename/source-display attempts were truncated and are discarded
as evidence; no absence or admission conclusion depends on unseen output.
Selected final full files and machine-readable maps replace those screens.
The two native setup failures remain adverse, not counted as model solves.
The original result records and usage ledger also label the two corrected root diagnostics `FAILED_OR_INCOMPLETE`: the driver tested for the substring `Error`, which matches only the `#NumError #EvalError` statistics headings in those logs. ROOT's hash-bound `native-status-reconciliation.json` preserves those original labels and adjudicates these two calls as completed one-node diagnostics. Both acknowledged their settings and model, printed the node-limit result, wrote both CIPs, returned zero, and had empty stderr with no watchdog. This correction changes no raw record, invocation count, mathematical conclusion or production deferral.
The initial administrative finalizer also failed because it expected settings
values echoed in stdout instead of checking the acknowledged parameter file;
its original source and the correction record are retained in `history`.
An explanatory-string quoting failure in an inline administrative command made
no writes and is recorded there as well.
The cleanup receipt removes only the eight empty private HOME/cache directories
from completed invocations; all source/input/raw/failure/checker data and final
runtime dependencies remain. Entry and final preservation receipts verify all
476 protected originals exact and unstaged. The final manifest and seal bind
this locally qualified handoff. **Independent SOURCE/math review remains PENDING.**
