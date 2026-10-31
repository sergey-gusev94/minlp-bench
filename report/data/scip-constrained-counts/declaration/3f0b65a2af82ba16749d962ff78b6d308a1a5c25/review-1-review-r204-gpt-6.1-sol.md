# Independent whole-feature review: native constrained counts and interval quotas

Reviewer: GPT gpt-6.1-sol, `/root/sol_counts_review`.
Date: 2026-10-27.
Verdict: **approve the exact final revision for the protocol decision run; no unresolved blocking findings or required changes.**

Final commit: `3f0b65a2af82ba16749d962ff78b6d308a1a5c25`.
Worktree: `/home/sgusev/worktrees/minlp-scip-constrained-counts`,
branch `feat/constrained-counts`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
The worktree is clean. I made no feature-source edits.

SHA-256 bindings:

- `src/scip/presol_constrainedcounts.c`:
  `346916c7312fc68e4cc8e27cd2a43376bec5e9f93eb447329f6b3225a541345c`.
- `src/scip/presol_constrainedcounts.h`:
  `29933606067566cb037b077d51b7f776e6dcc773c5c45326f2d8faf49bf30eb0`.
- `tests/src/presol/constrainedcounts.c`:
  `0870662d25728ddb0194c6301f93d700f777bc8dd74048059f125aac5db16077`.

This is a renewed whole-feature mathematical and code review, covering the
complete final 1,305-line producer, 1,249-line tests, header, Make/CMake and
default-plugin integration, derivation, source/publication contract and local
protocol evidence. It includes the full R204 interval extension from the
previous `1d1bd425` review, the complete `6b638881` candidate, and the callback
and raw-witness repairs through this final SHA. Earlier approvals do not
qualify the superseded candidates. I inspected PROTOCOL.md and the updated
full theory and report; local approval establishes no speed benefit or
permission to publish, run a server comparison or merge.

## Findings and their resolution

**A blocking callback-authority defect was reproduced on `6b638881`.**
My external `r204/reviewer_sol_callback.c` installs an unknown row-free
checker which returns FEASIBLE while weakening live exactly-one sides from
one to zero during presolving. The old producer called this checker after
source validation, then fixed its obsolete optimizer at cost 9. The weakened
live model admits cost -11. Merely checking that the old point remains
feasible cannot preserve the old lower bound under this mutation.

The final producer calls neither `SCIPcheckSolOrig` nor `SCIPcheckSol` during
publication. It proves attainment directly from the complete captured source,
requires checked-owner closure and only pinned stock row-free handlers,
refuses active countsols, and explicitly checks local/global domain equality.
I reviewed the full repair. The committed regression and my final external
full-solve probe pass: the unknown checker is not used by the producer,
ordinary optimum remains 9, and this presolver fixes no variables.

**The author identified a second raw-arithmetic scope gap; I independently
reproduced it on `cc181ed1`.** Adding zero times 30 nested single-child SUMs
with factors 2^40 leaves the collected polynomial unchanged. The old abstract
certificate accepts cost 9 although the hidden child evaluates to
`SCIP_INVALID` (1e99). The concrete source, preserved binary and failing log
are `r204/reviewer_sol_zerooverflow.c`, `reviewer_sol_zerooverflow` and
`reviewer_sol_zerooverflow-cc181.log`. This example establishes a raw-tree
attainment/resource-contract defect; I do not claim it independently proves
a wrong optimum.

The final `evaluateWitness` walks the original and live raw objective ASTs
at the exact attaining point. Every operand is evaluated, including children
under zero; constants, sums and their partial sums, products and powers one
or two use checked integer operations within 2^40. Both raw roots must equal
zero at the reconstructed epigraph. The walk shares source work/depth caps
and invokes no expression-evaluation or solution-check callbacks. I reviewed
this complete delta and independently tested its numerical boundaries. The
committed public regression rejects the old admission before fixing. Its
fixture modifies the original tree before transformation; I did not use the
abandoned invalid live-cache mutation fixture as evidence.

No unresolved error was found in the final theorem, interval recurrence,
complete fallback, exact source transport or publication logic.

## Mathematical review

For a group containing ordered integer positions r[1]<...<r[k], every pair
satisfies r[j]-r[i]>=j-i. A nondecreasing signed distance profile therefore
bounds its pair sum below by `B_g(k)=sum_d (k-d)*p_g(d)`. Consecutive positions
attain every term. This needs no sign or convexity assumption.

At fixed counts, Monge uncrossing removes inversions without increasing unary
cost. The sorted consecutive group blocks attain the minimum unary cost and
all pair lower bounds simultaneously. Extra rows are exactly item potentials
plus group weights, so rearrangement preserves them. The minimum over all
feasible count vectors is consequently an original global optimum. The
implementation verifies the full Toeplitz profiles and adjacent Monge
rectangles; the latter imply all rectangles by summation. Ordering heuristics
propose orders and confer no authority without those checks.

Single-count restrictions use the retained complete `(group,used)` DP.
General weighted or noninterval coupled rows use complete bounded enumeration,
not a relaxation. Every final count vector must satisfy every retained row.
No partial enumeration or interrupted frontier supplies an optimum or an
infeasibility claim.

For the new route, two coefficient levels reduce a row exactly to an interval
count after subtracting `base*N` and applying signed integer ceiling/floor
division. Both level choices are considered, including the complement; a
prefix uses the known S_0=0. At boundary j, the frontier stores S_j and each
distinct past nonzero start prefix still needed by an unclosed row. At most
two are admitted. A transition chooses the next group count, adds its exact
block cost, checks closing rows, saves newly opened starts and drops finished
starts. Equal keys have equal future costs and exactly the same feasible
continuations. Keeping their cheapest prefix is therefore valid even for
signed profiles and nonconvex count costs. Last-layer histories reconstruct
one attaining full count vector; full quota and polynomial checks remain.

The base-(N+1) state key is injective and below 65^3. Seven bits per group
store all eight counts within 56 bits. Hash collisions affect bounded work,
not key equality. Applicability is decided before optimization: noninterval
rows or more than two remembered starts select complete enumeration then;
allocation/state/work exhaustion after interval work begins grants no result
and does not restart an incomplete search as proof.

## Source, ownership and resource review

The bounded native source requires a full explicit binary/integer assignment,
complete nonzero pair cliques, a common verified order, exact count rows and
one free continuous objective epigraph. A genuine count row or unary
nonuniformity modulo removable item potentials is required; the old uniform
unconstrained grid topic is excluded. Individually tautological rows do not
authorize admission. Native binary linear objective contributions enter the
full cost; subtracting them reconstructs the epigraph. SCIP retains its
separate objective offset.

All original rows are global, enforced, checked and nonmodifiable. Live rows
must additionally be active, enabled and nondeleted, with complete bijective
ownership, equal sides and mapped exact coefficients, and an independently
reparsed equal nonlinear polynomial. Every original/current column is covered;
status, explicit type, objective and original/global/local domains must match.
Weakly implied continuous choices decline. This prevents both hidden extra
rows and weakened live sources from reusing the original proof.

Native cliques, fixed/aggregated extra owners, VLB/VUB, both implication lists
and original/global/local holes decline on all mapped columns, including the
carrier. Active pricing and Benders decline. Every checked handler row must
belong to the captured active inventory. Unknown row-free checkers and active
countsols decline; at most 256 installed handlers are inspected. This assumes
the documented static model and pinned stock plugin semantics. Arbitrary
callbacks mutating source while variables are fixed, and custom plugins
impersonating stock handlers, remain outside that contract.

The caps are explicit: 64 items, eight groups, 513 columns, 96 rows, 32 retained
quotas, 2^40 integer magnitudes/intermediates and depth 64. Source and retained
ordinary search share 500,000 checkpoints. Interval work separately allows
5,000,000 transition/hash checkpoints, at most 100,000 states per frontier
and 262,144 hash slots. Arrays are bounded and freed on every exit. Additional
collision probes are charged. Periodic and final stop checks prevent stopped
work from publishing. The default-off path returns after reading its switch.
Make, CMake, public header and default-plugin registration are coherent.

## Independent checks performed on the final SHA

1. The actual CMake executable passed **38/38 tests**. My separately compiled
   producer/test translation unit under UBSan passed those 38 tests plus my
   interval oracle, **39/39**. The shared SCIP library was not instrumented.
2. `r204/reviewer_sol_interval.c` independently enumerates **283,080 original
   assignments in 24 tiny models**, plus **124,210 complete bounded
   compositions in four 36/40-item eight-group models**. All 28 interval
   optima match. The large models each have over 20,000 feasible count vectors.
   Cases include group permutations, signed/positive monotone profiles,
   Monge costs, overlapping starts, prefix quotas and signed row weights.
3. Regenerated and reran the earlier independent source/public-solve oracle:
   **100 native models, 138,432 original assignments**, with 57 ordinary-DP
   and 43 general coupled-enumeration activations. Full native solves match
   exact original optima plus offsets and actually fix variables. The driver
   also exercises exact arithmetic boundaries and signed floor/ceiling.
4. Recompiled nine metadata probes under UBSan: false-antecedent and upper
   epigraph implications, VLB, VUB, all three hole stores, bounded inactive
   multiaggregated extra ownership, and distinct local bounds on both a binary
   and the carrier. All pass. The extra-owner case uses a public aggregation;
   isolated hole/local-domain guard tests directly construct those stores.
5. My raw witness test checks the 2^40 boundary, a final-cancelling partial
   sum that exceeds the bound, overflowing children erased by SUM and PROD
   zero coefficients, safe and overflowing squares, and safe reordered
   cancellation. All pass under UBSan. My callback full-solve probe also passes.
6. `r204/reviewer_sol_public_r204.py` freshly runs all four actual NL inputs
   with exact `presolving/constrainedcounts/enabled=TRUE`. Independent complete
   bounded compositions (455, 2,925, 38,165 and 88,913) reproduce **-829,
   -5031, -12144 and -7456**. Each ordinary solve activates interval DP and
   proves matching primal/dual values. Exported binary points independently
   satisfy assignments, count bounds/intervals and the full original quadratic
   objective. No diagnostic alternate representation is substituted.
7. Inspected all **16 final recorded baseline/off observations** over four
   cases/two repetitions: status, objective, bound, nodes and all eight LP
   iteration categories are identical within each case. These recorded runs
   were made by the author; my fresh activations above are separate evidence.

The source-only official census is recognition evidence, not a runtime or
speed result. Constructed activation establishes no official-family benefit.
No project-wide test, timing gain, server run, remote publication or merge is
claimed here. Root retains the protocol decision and publication reservation.
