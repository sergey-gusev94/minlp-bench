# Independent review: native SCIP constrained counts

Reviewer: GPT gpt-6.1-sol, independent protocol reviewer.
Date: 2026-10-27.
Verdict: **approve for the protocol decision run; no unresolved blocking findings or required code changes.**
This is mathematical and local implementation approval. It establishes neither
benchmark benefit nor a merge decision.

## Reviewed revision and scope

- Final commit: `1d1bd4258cb81e6adbca544c73f96ac8a8924f71`.
- Branch/worktree: `feat/constrained-counts`,
  `/home/sgusev/worktrees/minlp-scip-constrained-counts`.
- Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
  I verified this is the branch's merge base with the baseline.
- `git status --short` was empty at completion.
- SHA-256 of `src/scip/presol_constrainedcounts.c`:
  `767c7e4542fd32ff6728aada71bcf470d71ca1f1fa9087ecf661ec1fb34ba37c`.
- SHA-256 of `tests/src/presol/constrainedcounts.c`:
  `f4f4c410bc6301b25d64528eb53c9e9cc2084f7b9debc2917bf9a3a6601abcb1`.
- SHA-256 of `src/scip/presol_constrainedcounts.h`:
  `29933606067566cb037b077d51b7f776e6dcc773c5c45326f2d8faf49bf30eb0`.

I reviewed the complete 957-line producer, all 593 lines of committed tests,
Make/CMake registration, default-plugin inclusion, the native source/API
contracts used by the producer, the fresh derivation, local evidence, and
minlp-bench's development protocol. I did not read the other review before
forming this assessment and made no feature-worktree edits.

The initial full audit covered `67129b48e76221137d53ad8c47d5f1af6625327c`.
I subsequently reviewed the complete active/enabled-source and quota-scope
diffs through `7a7d8a9abe356ebc196992ab4a3a6d2ce62d02c8`. A subsequent
native-metadata defect required a safety hold; that earlier approval is
superseded. I reviewed the complete safety diff to the final commit and
repeated all tests and independent probes described below.

## Findings and resolution

**Resolved blocking native-source defect.** The prior producer checked explicit
original/live rows and a point, but omitted SCIP's global at-most-one clique
table. A public `SCIPaddClique` restriction can forbid the proposed attainer
without adding an ordinary row. Full point checks did not supply the missing
authority, and fixing could incorrectly cut off the problem. I independently
compiled the old `7a7d8a9a` producer outside the worktree and confirmed it fails
the new original-assignment clique oracle regression; the final producer passes.
The final code refuses every global clique, any fixed/aggregated extra column,
and any mapped column's VLB/VUB, either implication list, or original/global/local
hole store. The epigraph is included. It checks absence both before and after
full point checking, before the first fixing. This is a conservative refusal
contract, rather than an attempt to reconstruct uninspected metadata semantics.

The implication regression correctly requires refusal and no producer fixing.
Arbitrarily added inference metadata is not an independently enforced linear
row, so no row-based altered optimum is claimed for that fixture. The concrete
clique test does compare the ordinary result with exhaustive original assignments
that explicitly exclude the forbidden pair.

**Resolved declared-scope issue.** The initial producer treated any nonconstant
count row as authority to extend the existing unconstrained uniform-cost topic,
even when the row excluded no count vector. I independently reproduced this
with uniform unary rows and the redundant bound `k[0] <= N`; the initial
producer accepted and fixed an optimum. Its objective was correct, but this
violated the stated requirement for a genuine additional count constraint.
The final code computes the exact count-simplex extrema `N*min(a)` and
`N*max(a)` after removing item potentials and a common group coefficient.
A row satisfied throughout that interval no longer increments `nquotas` or
authorizes admission. The new regression and my original reproducer both
confirm that the uniform case now declines. Nonuniform unary costs still
authorize the intended extension independently of quotas.

**Resolved source hardening.** The author and I independently identified that
complete live-source admission should also require each mapped row to be
active and enabled. Disabling a row has an API precondition that it be redundant,
so I did not establish a wrong-answer counterexample from its absence. The final
conservative guards fit the declared source-identity contract. The regression
explicitly establishes that the captured source is accepted and unchanged
before disabling a redundant row, then rejects it afterwards. A separate generic
live-expression mutation regression verifies changed objective cost cannot reuse
the original proof.

No remaining correctness, source-ownership, arithmetic, or integration defect
was found within the documented admission limits.

## Mathematical assessment

For selected ordered integer positions `r[1] < ... < r[k]`, every pair obeys
`r[b]-r[a] >= b-a`. Applying a nondecreasing pair-distance profile term by term
gives `B[g,k] = sum_{d=1}^{k-1}(k-d)*p[g,d]` as a lower bound. Consecutive
positions attain equality. This remains valid with negative coefficients and
non-strict profiles; convexity of the count cost is unnecessary.

Summing adjacent Monge inequalities proves all separated two-by-two inequalities.
At fixed group counts, removing group-label inversions minimizes the unary
assignment term. The sorted labels make every group a consecutive block, so
the same assignment simultaneously attains every independent pair bound.
Intermediate swaps need not reduce the pair objective. This simultaneous
attainment is what proves the original fixed-count optimum. Extra admitted
rows depend only on counts after item potentials are removed and preserve
feasibility under the rearrangement.

Complete nonzero pair cliques determine groups; exactly-one assignment rows
must partition every binary column and include one column from every group.
A strict distance profile supplies an endpoint and proposes an item order.
Every pair entry in every group is then checked against the common Toeplitz
order and nondecreasing profile, so a successful endpoint heuristic is never
sufficient by itself. Missing choices, zero edges, or an ambiguous absence of
an identifying group decline. Other profiles may be flat or non-strict.

The endpoint unary differences are sums of item increments. A valid Monge group
order makes these increments, and their sums, nonincreasing in the group index.
If endpoint sums tie in a valid order, all corresponding increments tie;
otherwise a nonzero nonnegative increment difference would give unequal sums.
Sorting therefore supplies a valid proposal whenever an order exists, up to
safe ties. Explicit adjacent Monge checks provide final acceptance authority.

The affine-row quotient checks `a[i,g]=u[i]+v[g]` at every original coefficient.
Its shifts of both finite row sides by item potentials and a common group
coefficient are exact because each item chooses once and `sum k=N`. A single
remaining coefficient yields an exact integer interval, with correct sign
reversal and floor/ceiling behavior for negative coefficients. Intersections
of those intervals preserve every such row.

Without coupled rows, the DP state `(group_prefix,used_items)` has optimal
substructure. Its transition adds the correct pair block cost and unary prefix
difference, including the number of preceding items. With coupled rows, the
implementation exhausts all bounded count vectors totaling `N`, evaluates every
quota, and records the best feasible complete vector. It does not substitute
independent coordinate bounds for coupled feasibility. Work, count-vector, or
stop exhaustion returns failure even if a partial search has found a candidate;
no point reconstruction or fixing follows. Empty domains also decline.

## Native source and publication assessment

All admitted coefficients and checked arithmetic are integral and bounded by
`2^40`, keeping the implementation within exact binary64 and int64 arithmetic.
Addition, multiplication, coefficient conversion, prefix/block costs, count-row
shifts, candidate objectives, and reconstruction all have refusal paths before
exceeding their arithmetic contract. The positive-denominator integer quotient
helpers implement mathematical floor and ceiling correctly for signed numerators.

The original expression reader admits only its explicit sum/monomial syntax,
with bounded depth and charged work. It reads zero-scaled children rather than
letting undefined functions disappear. Products of general sums, fractional
coefficients, domain-restricted syntax, unsupported handlers, and oversized
expressions decline. Original non-epigraph columns must be integral with exact
original bounds `[0,1]`, so folding their squares is valid. The epigraph may
occur only linearly with coefficient `-1`, has coefficient `+1` in the minimized
objective, and is free within SCIP's domain convention.

Native linear objective coefficients on binary columns are added to the cost
optimized by counts. Reconstruction subtracts their attained contribution to
recover the distinct epigraph value. The original objective offset remains in
SCIP and changes no optimizer. The reconstructed binary point is evaluated
independently against the captured polynomial, and its exact cost must equal
the completed optimum before publication proceeds.

Original row-handler, locality, modifiability, checking, and enforcement guards
exclude source semantics the theorem does not cover. Before fixing anything,
all transformed variables must remain loose with unchanged global bounds and
objective coefficients. Binary-proof columns require explicit transformed
BINARY or INTEGER types; weakly implied continuous integrality is insufficient.
The epigraph must remain continuous. Equal variable and constraint totals,
mapped row identity with uniqueness, active/enabled flags, exactly equal linear
coefficients/sides, and a freshly parsed equal nonlinear polynomial establish
complete live-source ownership. Merely retaining an original feasible point
would not justify the old lower bound for weakened live rows; these guards
correctly reject that case.

Explicit row identity alone does not cover all native SCIP semantics. The final
`nativeRestrictionsAbsent` checks also exclude the global clique table and
fixed/aggregated extras and scan all mapped columns, including the epigraph,
for variable lower/upper bounds, both binary-antecedent implication lists, and
original/global/local holes. I checked the relevant public API storage and the
fixed-variable getter's inclusion of aggregation. These guards run before the
point checks and again afterwards. Lazy bounds tighten the global box through
the existing API, which is already checked. SCIP's core does not execute this
unmarked presolver in its separate exact-solving mode.

Active column pricers and Benders decompositions decline before source work.
`SCIPallowStrongDualReds()` is required because fixing retains one optimal
solution while discarding alternatives; I checked that this API also refuses
the operation under SCIP reoptimization. Full original and transformed solution
checks are additional guards. Only then does optimum-preserving fixing occur.
The normal SCIP solve reports its ordinary result; the feature does not invent
a formal exact-arithmetic certification mode for the rest of SCIP.

The default-off callback sets its result and reads its switch before returning,
without source inspection, allocation, or count work. Make and CMake both
include the producer, its header is installed with existing plugin headers,
and default-plugin inclusion exposes the default-off parameter consistently.

## Independent checks actually run

1. Newly wrote `reviewer_sol_generate.py` and `reviewer_sol_driver.c` in this
   evidence directory. The generator enumerates **138,432 original assignments**
   across **100 randomized models**, checks the best original assignment at
   every count vector against simultaneous block attainment, and supplies the
   feasible original optimum to the native driver. The driver builds actual
   SCIP sources and checks recognition, complete count optimization, enabled
   presolver fixing, and the final ordinary SCIP primal/dual values. **100/100
   passed, with 57 DP and 43 enumeration activations.** Cases include positive
   and negative/non-strict profiles, random declaration order, signed count
   weights and item potentials, lower/upper/equality/two-sided rows, unary costs
   in either the epigraph or native objective, and positive/negative offsets.
2. Recompiled that driver against the final producer with
   `-fsanitize=undefined -fno-sanitize-recover=undefined`, reran all 100 cases,
   and observed the same matches with no UBSan diagnostic. This instruments
   the included producer and probe, not every dependency in the SCIP build.
   The driver also directly checks arithmetic-cap refusals and all 369 signed
   numerator/positive-denominator combinations in its floor/ceiling probe.
3. Independently reran the original redundant-quota reproducer against the
   final producer with `--expect-refusal`: **passed**. Input is retained as
   `reviewer_sol_redundant_scope.txt`.
4. Independently ran the final proper CMake Criterion binary:
   `/home/sgusev/build-scip/minlp-campaign-20261027/scip-constrained-counts/tests/presol/unittest-presol-constrainedcounts --verbose`.
   **25 tests passed**, including original-assignment oracles, incomplete
   enumeration, invalid syntax under zero scaling, changed live rows and
   objectives, generic live-expression mutation, weak implied continuous
   domains, active pricing/Benders, objective offsets, disabled live rows, and
   the ownership-scope regression, native clique conflict, and epigraph
   implication refusal. Earlier 20-, 22-, and 23-test revisions also
   passed when independently run during this audit.
5. Newly wrote and ran `reviewer_sol_public.py` against the final native
   executable using exact `cand_opts`
   `presolving/constrainedcounts/enabled=TRUE`. All three actual NL targets
   activated and matched my independently recomputed complete original
   assignment optima: **bounded 66, budget 241, signed -377**. The script also
   confirmed no activation with `misc/allowstrongdualreds=FALSE`.
6. Independently checked the stored four-instance, two-repetition baseline/off
   observations: all four observations per instance match status, objective,
   bound, nodes, and every recorded LP iteration category, with no activation.
   I inspected the script's single-thread, node-limit and nonbinding-time-limit
   settings; I did not present the author's repeated baseline processes as my
   own fresh reruns.
7. Newly wrote `reviewer_sol_metadata.c` outside the worktree and compiled its
   included producer and probes with UBSan. **Eight additional checks passed**:
   public false-antecedent and upper epigraph implications, public epigraph
   VLB/VUB injection with no producer fixing, and isolated presence/refusal
   checks for each original/global/local hole store. The hole checks use
   temporary internal store fixtures restored before teardown; they do not
   claim to exercise an exported hole-insertion API or a new hole-enforcement
   algorithm. The eighth check legally introduces a nonoriginal bounded
   auxiliary `z=x[a]+x[b]` in an earlier presolver, multiaggregates it and deletes
   its link. It explicitly establishes unchanged mapped algebra and active
   variable/constraint totals, then confirms the fixed/aggregated-extra guard
   refuses and the producer fixes zero variables. Thus the inactive bounded
   owner is covered even when every active-column and row-only check passes.
   No UBSan diagnostic occurred. The final run is retained in
   `reviewer-sol-metadata.log`.
8. Extracted the old `7a7d8a9a` producer into external
   `reviewer_sol_old_producer.c`, compiled it with the new clique regression,
   and ran only that test. It **failed as expected**. The final proper CMake
   test passes, establishing that this regression distinguishes the concrete
   old defect from the corrected refusal behavior.

No server run, timing claim, push, PR, merge, or project-wide test claim is
implied. The source census reports zero accepted official instances among 713
successful selected parses, with two native reader errors separately recorded.
Constructed activations therefore establish correctness and applicability to
the stated class; they do not establish benchmark usefulness. Fixed source,
syntax, arithmetic and work limits remain deliberate applicability restrictions.
Performance and interactions with other features remain for the protocol's
decision and integration checks.
