# Independent review: SCIP grid-counts

Reviewer: GPT gpt-6.1-sol, task `/root/sol_grid_review`, 2026-10-27.
Candidate: `fd6257cc8352f7ed0f103590f9a24d74f1de5227`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Verdict: **approve for the protocol decision run**. No blocking finding remains.
This corrected SHA supersedes the withdrawn `83b6f2aa` approval. The withdrawn
receipt is preserved as `review-gpt-6.1-sol-withdrawn-83b6f2aa.md`; the concrete
wrong answer and its correction are recorded below.
I authored neither implementation nor its mathematical derivation. This is a
whole-derivation and code review, not approval inferred from passing tests.

## Mathematical review

For selected ordered grid positions `p_1 < ... < p_k`, integer distinctness
gives `p_j-p_i >= j-i`. Summing gives
`sum_{i<j}(j-i) = sum_{t=1}^{k-1} t(k-t) = (k^3-k)/6`.
For group `g`, nonnegative `a_g,b_g` and arbitrary uniform signed `c_g`
therefore give lower bound
`c_g k + a_g(k^3-k)/6 + b_g k(k-1)/2`.
Consecutive disjoint blocks in the common row order attain all group bounds
simultaneously for every integral count vector summing to the row count.
Thus minimizing counts is an exact optimization, with an attaining full
assignment, rather than an unattained relaxation.

The next marginal is `c_g + a_g k(k+1)/2 + b_g k`; its next difference is
`a_g(k+1)+b_g >= 0`. Repeatedly choosing the cheapest next marginal chooses
the cheapest required number of elements from nondecreasing marginal lists,
with a prefix in each group. This is globally optimal, including negative
linear costs, ties, zero slopes and two-position models. Ties give multiple
possible optima; fixing the constructed point is an optimality-preserving
strong dual reduction, not an assertion of unique values in every optimum.

## Code review

Reviewed all changes from the frozen baseline: default-plugin and build
integration, public header, parser, full-model recognizer, exact integer
allocation, original/live feasibility checks, presolver lifecycle and tests.

The native contract is deliberately narrower than discopt's: original
linear unit exactly-one rows partition full scalar Boolean domains; the
only other constraint is `polynomial - epigraph <= 0`, with an unrestricted
continuous epigraph that has objective coefficient one and no other
objective variables. Only explicit BINARY/INTEGER types are accepted;
implied integrality is insufficient. Minimization is required. Extra rows, unsupported
handlers, local/modifiable/unchecked/unenforced source constraints and
fractional coefficients decline. Every group must be a positive complete
clique containing one variable from each row. Every inferred group/order
coefficient is checked exactly, including all cross-group zeros and every
common-grid distance. Uniform signed linear costs include binary squares.

Parsing visits every original operand before dropping a zero coefficient or
exponent. It accepts only everywhere-defined polynomial monomials and sums;
hidden logarithms, negative powers and other restricted domains decline.
Intermediate integer additions/products stay within absolute `2^40`, so
accepted arithmetic and all published epigraph values are exact binary64
integers. Unsupported overflow declines before model mutation. Fixed model
dimensions, recursion depth and work visits bound recognition; unlike the
discopt implementation this is a work cap, not a one-second deadline.

The reconstructed point is independently checked against the exact parsed
source polynomial and complete assignment partition. Before fixing anything,
the presolver checks original and live transformed feasibility through SCIP.
The mapping requires loose transformed variables with unchanged full bounds.
The strong-dual permission guard also excludes reoptimization in this SCIP
baseline. Original objective offsets are left to SCIP's ordinary objective
conversion, so they are preserved; the logged value names the epigraph.
The off path reads only the Boolean parameter and returns before source
inspection or allocation.

## Findings and resolutions

1. The first candidate omitted an active-pricer guard. Whole-original-model
   optimization does not establish completeness of columns owned by an active
   pricer, and `SCIPallowStrongDualReds` does not imply no active pricers.
   The author added an explicit guard and focused refusal regression.
2. The second independent reviewer identified active Benders semantics and
   ambiguous logging with an original objective offset. SCIP's Benders
   feasibility checker may be inactive while a Benders plugin is active.
   The author added an active-Benders refusal and changed the log to say
   "epigraph optimum".
3. I requested explicit transformed-source existence, enabled/deleted checks
   and current-objective ownership, in addition to the existing whole live
   point check. The second reviewer supplied a concrete live assignment
   weakening case, where the old optimum remains feasible but no longer
   minimizes the live problem. The final helper checks every mapped live
   unit assignment's sides, coefficients and variable set, independently
   parses the live epigraph polynomial and compares every exact coefficient
   with the source. It requires all mapped live constraints active, enabled,
   checked, enforced, global, nonmodifiable and nondeleted. Live variables
   retain full bounds and integrality; the live objective has only a finite
   positive epigraph coefficient. Thus the proof applies to the actual live
   model, including any positive objective scaling and constant offset.
4. The author found that release `SCIP_CALL_ABORT` did not turn API failures
   into Criterion failures. Tests now use the assertions in `scip_test.h`;
   a malformed dummy Benders lifecycle test was removed; its refusal guard
   remains and was inspected.
5. The changed-live-objective fixture originally called `SCIPchgVarObj` during
   the documented invalid TRANSFORMED stage. Release builds did not detect
   the bad call. I reported it; the author moved that change into a
   higher-priority presolver callback at legal PRESOLVING stage. I inspected
   and reran the corrected final fixture.

## Validation

On the earlier `83b6f2aa` candidate, independently reran the standard CTest entry:

```sh
ctest --test-dir /home/sgusev/build-scip/minlp-campaign-20261027/scip-grid-counts \
  -R '^unittest-presol-gridcounts$' --output-on-failure
```

Result: **passed**, with all 11 Criterion cases passing. Also recompiled and
ran `independent-review-cases.c` in this directory against that native
library. It includes all 11 committed cases and three independent integration
controls: nonzero original
objective offset `13.5`, strong dual reductions disabled, and maximization.
All **14 passed**, including primal and dual offset result `16.5` and zero
feature fixings for unsupported modes. The final output is archived in
`independent-review-cases.log`. All API calls use `scip_test.h` assertions.
The author's debug-linked UBSan log also reports all 11 passing; no timing
claim follows from these checks.

On corrected exact SHA `fd6257cc8352f7ed0f103590f9a24d74f1de5227`, independently
reran the same standard CTest entry: **13 committed cases passed**. Also
recompiled `hidden-owner-review.c` against the corrected source/library and
ran **16 cases**, comprising the 13 committed cases and three independent
hidden-owner/counting/clique probes. All passed. The formerly failing clique
model now returns **optimal**, primal and dual **3**, with **zero feature
fixings**. Raw final output is `hidden-owner-review-fixed.log`; the executable
is `hidden-owner-review-fixed`. The author also reports 13 passing debug-linked
UBSan cases, all six activations and the repeated five-instance off-check.

The common theorem was also independently checked through 52 exhaustive
subset identities and 48 complete-model exhaustive rational optimum
comparisons in `../grid-counts/independent_math_check.py`. These support the
inspected theorem and do not substitute for the native transport review.

Inspected author's six real clique activations and five off-check instances,
each solved twice per baseline/candidate arm under one node, one LP thread,
one parallel thread and nonbinding time. Status, objective, bound, nodes and
LP iteration fields match in all four off runs per instance. These local
checks make no timing or server decision claim.

## Limits

This review covers only the exact candidate named above and the
conservative complete-model contract. The protocol's server correctness
gate, full-set side effects and performance decision remain required.

## Follow-up: hidden owners and counting

Reassessed exact SHA `83b6f2aa85ab797dfd35946b4027fc33418195d7` after the
campaign's NeedsConsFALSE-handler finding. **Approval remains valid for
this issue; no candidate source change is required.**

The grid proof gives a lower bound from the recognized explicit model.
Additional hidden feasibility restrictions can only raise that minimum.
An attaining point remains a certificate if it satisfies those restrictions;
if it does not, the feature must publish no fixing. This differs from
publishing individual persistent aliases under a presumed full-cube model.

Checked the actual dispatch: `SCIPcheckSol` calls transformed `SCIPsolCheck`
in `src/scip/sol.c`, whose handler loop calls `SCIPconshdlrCheck` for all
constraint handlers. In `src/scip/cons.c`, a registered `conscheck` runs when
`!needscons || ncheckconss > 0`. It does not require explicit constraint
objects for a NeedsConsFALSE checker. Stopping after a rejection is safe:
the feature declines and performs no fixing. A model-owning handler must
implement its fundamental feasibility check correctly; a handler that lies
about primal feasibility would also invalidate SCIP's ordinary certificates.

The active countsols checker in `src/scip/cons_countsols.c` explicitly returns
`SCIP_INFEASIBLE` for these nonempty checked points. The grid feature therefore
declines before fixing variables even if strong dual reductions were otherwise
allowed. The standard Benders exception remains separately excluded by the
feature's existing active-Benders guard.

Compiled and independently ran the local-only probe
`hidden-owner-review.c` against the exact candidate library. The first case
registers a legal NeedsConsFALSE global infeasibility owner, with no explicit
constraint objects, and asserts its checker was invoked and grid-count
fixings remained zero. The second activates countsols and asserts zero grid
fixings. Both passed; raw output is `hidden-owner-review.log`. No source or
publication changes were made. This receipt is scoped to those owner and
counting cases; it does not claim a generic audit of every possible external
plugin's correctness.

## Resolved blocking follow-up: native clique metadata

On exact candidate `83b6f2aa85ab797dfd35946b4027fc33418195d7`, a legal
transformed `SCIPaddClique` can restrict two selected binary coordinates
without adding explicit constraint objects or tightening their scalar
bounds. Unlike a NeedsConsFALSE feasibility checker, native clique metadata
is not checked by `SCIPcheckSol`'s constraint-handler loop. The constructed
attainer passes that check, then fixing it contradicts the clique and the
feature returns a false infeasibility conclusion.

The local probe creates the ordinary five-position/two-group unit-grid model,
then adds a clique on two coordinates selected by its count attainer. A
reverse-block assignment is independently checked to satisfy the assignments
and clique and attain exact objective **3**. With the feature off, SCIP returns
**optimal**, primal and dual **3**, with zero feature fixings. With it on,
SCIP returns **infeasible**, primal/dual `1e20`, after **11 feature fixings**.
This is a new feature-attributed wrong answer, not merely conservative
recognition or an uncertainty in a performance check.

Evidence: `hidden-owner-review.c`, test `reviewer_probe_hidden_clique`, and
`hidden-clique-off.log` / `hidden-clique-on.log`. The author and benchmark
coordinator were notified immediately to stop the queued decision run and
add explicit native hidden-store feasibility validation or conservative
refusals before any fixing. VLB/VUB, implication and global-hole stores must
also be covered because the full point checker does not replace checking
those stores.

The corrected SHA adds conservative refusal before any fixing for a nonempty
native clique table or additional fixed variables. For every mapped live
variable, including the continuous epigraph, it requires no variable lower or
upper bounds, no implications for either binary value, and no original,
global or local domain holes. These restrictions are independent of the
existing exact source/live polynomial and row-identity checks; both sets of
checks remain required. The two committed regressions cover the exact clique
false-infeasibility case (now solves to 3 with zero feature fixings) and a
conditional bound on the epigraph that leaves its global scalar bounds free.

I reviewed the complete corrective diff and public API preconditions, then
reran the final tests and independent failing probe as reported above.
The worktree was clean at the corrected SHA. Approval is restored only for
`fd6257cc8352f7ed0f103590f9a24d74f1de5227`; it is not restored for `83b6f2aa`.
