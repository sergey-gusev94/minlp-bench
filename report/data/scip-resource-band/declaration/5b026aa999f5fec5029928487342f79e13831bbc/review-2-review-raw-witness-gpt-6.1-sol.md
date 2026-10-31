# Independent review: native SCIP dense resource band

Reviewer: GPT gpt-6.1-sol, `/root/sol_counts_review`.
Date: 2026-10-27.
Verdict: **approve exact corrected final SHA; no unresolved blocking findings or required changes.**

This renewed whole-source review supersedes my withdrawn approval of the
prior revision. The historical primary receipt remains explicitly withdrawn;
this uniquely named receipt qualifies only the corrected commit below.
Local mathematical/code approval establishes no performance benefit or
permission to publish, run a server comparison or merge.

## Exact reviewed revision

- Commit: `5b026aa999f5fec5029928487342f79e13831bbc`.
- Branch/worktree: `feat/resource-band`,
  `/home/sgusev/worktrees/minlp-scip-resource-band`.
- Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
  I independently verified this is the branch's merge base with the baseline.
- The feature worktree was clean. I made no feature-source edits.
- `src/scip/presol_resourceband.c` SHA-256:
  `d3ac40daa0853910d08ff2fe058db9b82a3d61d17a1cabeefa2d4b441454d36c`.
- `tests/src/presol/resourceband.c` SHA-256:
  `f69a6627cbd7d710439fcf3ccb0030b8140bd69d9cc6b313cfa22ede9c10c530`.
- `src/scip/presol_resourceband.h` SHA-256:
  `9d9c85ec7b4a84343f9481b72010ae9bc4764438ed2ea5f41f01ef4742f3c899`.

I reviewed the complete 741-line producer, all 804 lines of committed tests,
Make/CMake integration, default-plugin registration, header, fresh derivation,
local activation/off evidence, census, REPORT.md, manifest, and PROTOCOL.md.
I inspected the relevant SCIP domain-store, checked-handler, strong-dual and
presolver-execution contracts. This assessment was formed independently of the
other reviewers. I reread the complete final producer and reviewed all final
raw-witness test changes, as well as the unchanged integration and theorem.

## Resolved finding: erased raw arithmetic

The old `842a7f9f` polynomial collector could accept a numerically invalid raw
child hidden by a zero coefficient. The resource author retained a concrete
counterexample under `raw-witness/`: 30 nested SUM factors 2^40 evaluate to
`SCIP_INVALID` while the collected polynomial and relaxed optimizer remain
unchanged. The old public producer fixed 11 variables. I inspected that
counterexample and withdrawal history; I independently reproduced the same
parser mechanism in the native constrained-count counterpart. This is an
attainment/resource-contract defect. The resource example's reported optimum
remains -40000, so it is not presented as a demonstrated wrong optimum.

The final 60-line producer delta evaluates both original and live raw
objective trees at the reconstructed binary/carrier point. Its own exact
integer walker supports only admitted var/val/SUM/PROD/powers one or two,
evaluates every child even under zero, and bounds every value, product and
partial sum by 2^40. Unknown or foreign operands decline. Both root values
must equal zero. Work and depth use the existing shared caps; no expression
handler evaluation or solution-check callback supplies authority. Existing
whole-source identity, owner closure, native stores and final-stop guards
remain. The original public regression and detached transformed-variable
witness regression are valid. No initialized live-owner cache mutation
fixture is used. My fresh boundary probes additionally exercise erased SUM
and PROD operands, partial-sum overflow, safe cancellation and powers.

## Mathematics

The finite relaxation has objective
`D + sum_i p[i]*z[i] + A*(sum_i w[i]*z[i])^2`, nonnegative integer weights,
and positive integral `A`. The proof assumes neither convexity nor unimodality
of the cheapest fee sequence. Native binary linear objective terms belong to
this full objective before optimization.

For any count within an equal-weight group, its sorted fee prefix is cheapest.
Sorting fee ties by original column index gives the smallest numeric mask among
tied prefixes. Zero-weight choices are independent: select exactly negative
fees and omit zero-fee choices to resolve mask ties.

The checked density identity `v[k]=v[0]+sum_{j<k}m[j]*v[j]` gives unique
mixed-radix digits and every consecutive resource ordinal. Inductively, adding
the next count digit forms adjacent disjoint copies of the complete lower
resource interval. The capacity truncates this complete image. Other affine
rows remain original constraints to be checked at the exact attainer; dropping
them during optimization produces a containing relaxation.

An edge `q -> q+1` increments one group's count to `c` and resets all lower
counts. Its fee difference is that group's next selected fee minus all lower
group fees. The first such increment occurs at resource `c*v[k]`; it occurs in
the capacity prefix exactly when that resource fits, for `1<=c<=m[k]`. Thus the
computed global extrema cover every actual carry edge exactly.

The complete objective difference is `T*q+O+delta(q)`, where
`T=2*A*v[0]^2>0` and `O=A*v[0]^2`. The lower threshold
`-floor((O+delta_max)/T)` removes only a strictly decreasing left tail. The upper
threshold `floor((-O-delta_min)/T)+1` removes only a strictly increasing right
tail. Both vertices of a zero edge remain. Independently clipping each endpoint
to the domain preserves a boundary optimum even when the preferred unconstrained
region lies beyond that domain.

For the local pass, write a carry as `q+1=P*t`, with `P=v[k]/v[0]` and radix
`R=m[k]+1`. Its incremented count is the nonzero residue `t mod R`. The nested
floor/ceiling test is exactly existence of this residue within the internal
edge interval. It checks at most one residue per binary coordinate, without
enumerating resources. The local extrema are exact for that interval; applying
the same strict-sign argument and clipping to the old window retains every
minimizer. The implementation performs only one local pass and declines if
more than three vertices remain.

At each retained ordinal, greedy mixed-radix decoding recovers unique group
counts, and cheapest fee prefixes attain the best cost at that resource. The
complete captured polynomial is evaluated at each resulting binary point.
Comparing exact cost and numeric mask therefore finds a full relaxation optimum.
If that point satisfies every original affine row, it attains a valid original
lower bound and is an original global optimum. A failed row or tied candidate
can conservatively cause refusal; it cannot invalidate an accepted proof.
Wide windows, interrupted work and arithmetic exhaustion yield no fixing,
bound or infeasibility claim.

## Source admission and publication

Full explicit binary/integer `[0,1]` domains are verified before square folding.
The reader admits only the documented integral, everywhere-defined sum/monomial
quadratic syntax. It inspects zero-scaled operands. Unsupported functions,
general products of sums, fractional coefficients, higher degree and unsupported
powers decline. Depth, fanout/work, variable, row and handler limits bound the
reader without symbolic expansion. Checked integer operations and coefficients
stay within absolute value `2^40`, hence exact int64 and binary64 arithmetic.
The direct ordinal/index operations are bounded by the small capacity and
dimension caps. Signed floor/ceiling helpers have positive divisors at their
call sites and implement the mathematical operations correctly.

Capacity recognition checks a consistently signed affine direction, exact gcd
normalization and the correct finite side for a negative direction. Rounding
the capacity down is exact. Curvature is inferred from one positive pair, then
every pair must equal `2*A*w[i]*w[j]`. Every unary removes `A*w[i]^2` to recover
its fee; no residual objective term is ignored.

The sole continuous carrier is free, has objective coefficient one and appears
linearly with coefficient minus one in the unique nonlinear epigraph row.
Other carrier occurrences decline. Native binary objective terms enter the
optimized cost and are subtracted at the attainer to reconstruct the distinct
carrier value. The original objective offset remains with SCIP. Exact complete
polynomial evaluation establishes epigraph equality. Independently evaluating
both raw original/live ASTs establishes bounded exact raw-tree attainment,
including erased children; neither SCIP expression-evaluation callbacks nor
SCIPcheckSol callbacks supply proof authority.

Every mapped live variable must be loose with unchanged bounds and objective,
the same explicit finite domain or continuous carrier type, and equal local
and global bounds. INTEGER `[0,1]` becoming BINARY preserves this domain;
weak implied continuous integrality does not suffice. Every mapped row must
remain global, active, enabled, checked, enforced, nonmodifiable and nondeleted.
Equal totals, membership and uniqueness establish a live row bijection. A
complete live reparse must equal the original captured rows and effective
objective, and exact attainment is rechecked.

All handler checked-row lists are scanned: every checked owner must belong to
the captured row set. This covers checked constraints outside the ordinary
active problem array. Unknown row-free handlers decline; accepted row-free
names denote pinned stock semantics, not an extension mechanism. Active
countsols, pricing and Benders decline. Replacement of pinned handlers and
arbitrary event/callback mutation during publication are outside the explicitly
documented static-model contract. This review does not claim arbitrary plugin
or callback safety.

Native cliques and fixed/aggregated/multiaggregated extra coordinates decline.
Every mapped column, including the carrier, is scanned for VLB/VUB, both
implication lists and original/global/local holes. These guards exclude hidden
restrictions that row-only identity and a feasible point cannot certify, and
run again before fixing. Strong dual reductions must be allowed because the
operation preserves one optimum while discarding alternatives; the same API
also protects reoptimization. SCIP's core skips this unmarked presolver in its
separate exact-solving mode.

Only complete exact attainment and source/native guards authorize whole-model
fixing. Ordinary SCIP owns the final result and offset. The default-off callback
returns after reading its switch, before allocation or source inspection.
Make and CMake register the producer and public header consistently, and default
plugins expose the default-off switch.

The explicit caps remain 32 binary columns plus one carrier, 64 source rows,
the first four affine directions, normalized capacity 257..8190, depth 64,
200,000 shared work checkpoints, 256 handlers and integer arithmetic 2^40.
Unsupported scope and interrupted work produce no point, bound or
infeasibility authority.

## Independent checks actually performed on the corrected final SHA

1. Ran the proper CMake executable
   `/home/sgusev/build-scip/minlp-campaign-20261027/scip-resource-band/tests/presol/unittest-presol-resourceband --verbose`.
   **31 tests passed**, including its 60 original-mask oracle models, window
   contraction, grouped ties, zero weights, changed sources, countsols, native
   metadata, bounded inactive owner, work/arithmetic refusal and carrier split.
   Both new raw-witness regressions pass. The active-countsols fixture emits
   its expected stock warning.
2. Wrote external `reviewer_sol_probes.c` and compiled the included producer
   and probes with UBSan. Its independent oracle generated **1,200 varied
   grouped models** and exhaustively evaluated **12,019,712 original masks**.
   It checked every minimizing resource survives both windows and independently
   enumerated every fee edge to compare global/local carry extrema.
   **744 cases accepted with the exact original optimum and smallest numeric
   mask; 456 declined the wide final window; 565 exercised a local pass.**
   Cases varied multiplicities, permutations, signed fees, zero-weight bits,
   positive curvature, constants, capacities and boundary/interior minima.
   No producer routine supplied the original-mask objective oracle.
3. That external UBSan binary passed **seven more distinct checks**: actual
   SCIP activation with a negative scaled left capacity; actual activation at
   the full 32-bit plus carrier cap with one weight group and optimum `-256`;
   checked-owner-list closure; public false-antecedent upper carrier implication
   refusal; public carrier VLB/VUB refusal; and isolated original/global/local
   hole-store refusal. Hole fixtures temporarily set internal stores and restore
   them before teardown; these are not exported hole-insertion API tests.
   I recompiled this binary against the exact final producer and ran it with
   all 31 committed tests: **39/39 passed** with no UBSan diagnostic, including
   all eight external checks and the two new committed raw regressions.
   The preserved binary is `reviewer_sol_probes_final`. Instrumentation covers
   the included producer/probes, not every dependency in the shared library.
4. Wrote and ran `reviewer_sol_public.py`. It independently enumerated all
   **2,560 original masks** across the three NL specifications and verified
   objective/mask oracles. Then it ran the final native executable using exact
   option `presolving/resourceband/enabled=TRUE`. All activated with matching
   primal/dual values: **local-contraction -40000, native-linear -18788,
   grouped-ties -14387**. Separate reviewer logs are retained.
5. Wrote and ran `raw-witness/reviewer_sol_raw.c` under UBSan. It checks the
   2^40 boundary, a final-cancelling partial sum exceeding that bound,
   overflowing child arithmetic erased by SUM and PROD zero coefficients,
   safe/overflowing squares, and safe reordered cancellation. All pass.
6. Independently checked all **16 stored baseline/off observations**. The four
   observations per model match status, objective, bound, nodes and every
   recorded LP iteration category, without activation. I inspected the script's
   single-thread settings, node limit one, nonbinding 1000-second time limit,
   and exact option parsing. These are the author's repeated processes; I do
   not claim fresh baseline runs of my own.

No project-wide test, server run, timing improvement, push, PR or merge is
implied. The census records 448 gated headers, 447 successful parses, two
supported full-source captures and no accepted proof; the unsupported tanh
reader error is separate. Constructed activations establish correctness and
class applicability, not official coverage or benchmark benefit. The empty
affected list must remain qualified by that recognition-only scope. Protocol decision and
integration checks remain pending. The packet remains `ready:false` with
publication reserved for root.

## Documentation-only chapter check

I reviewed the complete final `chapter-draft.tex`, SHA-256
`e9a8fb4aef41a01bd2bb2dfaa4543433972ee362f4b29fd3e21a95b0622378dd`,
against the reviewed `5b026aa999f5fec5029928487342f79e13831bbc` source,
derivation and evidence. Its mixed-radix identity, carry existence,
inclusive global thresholds, local residue contraction, attainment argument,
source/native ownership and raw original/live witness correction are accurate.
It correctly distinguishes the old 842 raw-scope defect from a demonstrated
wrong optimum or status, and retains the pinned stock-handler assumption.

The final 31-test/39-UBSan counts, my 1,200-model and 12,019,712-mask results,
seven additional safety/integration probes, exact three NL values, repeated
16-record off-check and the separately attributed second-review statistics
match the receipts/evidence. The current census binds this source and reports
448 gated headers, 447 parses, two full captures and zero proof admissions,
with the unsupported-tanh reader error separate. The chapter makes no timing
or official-family benefit claim and keeps the decision and `ready:false`
reservation pending. Its PR #16/open/remote-head-842 statements match the
retained timestamped `raw-witness/pr-metadata-before-update.json`; I did not
perform a fresh remote query. It explicitly requires updating that remote
head before dispatch.

Two small wording corrections were incorporated before this binding: the
seven checks are described as safety/integration probes rather than all
metadata tests, and accepted handler names explicitly assume pinned stock
semantics. No remaining chapter correction is required. This was a prose
review only: I did not edit feature source, tests or the shared report, rerun
checks, compile the chapter, or perform remote actions. Source approval and
its exact SHA are unchanged.
