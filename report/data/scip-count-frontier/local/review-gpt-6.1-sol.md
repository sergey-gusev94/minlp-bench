# Independent whole native count-frontier review

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`, independent of implementation and committed-test authors.
Date: 2026-10-27.
Final commit: `cf98703939f5b3e284e123ffaeb7102f8f743319`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Verdict: **APPROVED for protocol benchmarking**, with no unresolved finding in the reviewed scope. This is a complete mathematics/source/code/test review, not merely acceptance of the prior focused kernel review. No production source or committed test was edited by this reviewer. Publication, dispatch, performance and default-setting decisions remain with root.

I read the complete 566-line internal kernel, 409-line native wrapper, header, all integration/build changes, both complete committed test files, kernel proof, native derivation, qualification driver and prospective cohort. The worktree is clean and `git diff --check` passes. Source SHA-256 bindings:

- `src/scip/presol_countfrontier.cpp`: `e6b9d3c25f004b5ca7cc3d4ae36dada8cd0991471378f30e0a19906b36779ef7`.
- `src/scip/countfrontier_internal.hpp`: `201fadd1f3e18cb4ae3b42e843e1850215b69f436c6043c8b3a1b1ccf99c6985`.

## Complete recurrence and exactness

The filled primal graph makes every monomial a clique. Its earliest-eliminated variable owns that monomial exactly once, with all remaining members in its separator. The earliest future separator member is a valid parent: fill makes the entire child separator part of that parent's bag. Child interiors are disjoint, so their resource contributions and owned objective terms can be combined without overlap.

The invariant `M_v(separator,total)` is the minimum cost of the owned subtree terms at its exact forgotten-variable total. For a fixed bag assignment, initialization charges the own bit's weight and local terms once; child profiles combine by complete min-plus convolution using the correct projected separator. Minimizing over the own bit yields the parent message. The virtual root combines every disconnected component, adds constants once and filters the selected resource interval only after complete combination. Signed partial totals retain the full enclosing interval; an initially negative component may later return to the selected range. Zero weights, disconnected objectives and resource coupling between components are handled by this invariant.

The stored own bit and per-child convolution predecessor totals recover a complete original assignment. Traceback checks variable ownership, total splitting and complete coverage, then separately replays the full input polynomial and resource. Ties may choose any attainer; this is not a uniqueness proof and no individual binary fixing follows.

Source and kernel accept literal integers, not arbitrary rational coefficients. The native resource coefficients are summed exactly, divided by their positive gcd and finite sides rounded inward using signed integer floor/ceiling division. No LCM normalization or rational admission is claimed. The normalized absolute weight sum is at most 256, giving at most 257 values in every enclosing interval. Raw literals, checked source operations and the kernel's absolute coefficient sum stay below 2^46. Every finite message is a sum of disjoint source terms, so it fits exactly in signed 64-bit arithmetic and binary64; `INT64_MAX` is a distinct unreachable sentinel. Carrier powers/products are not falsely reduced by binary idempotence, and the full 64-bit case never shifts by 64.

## Live source and publication authority

Both proof-owning current rows must be imposed: active, enabled, checked, enforced, nondeleted, global and nonmodifiable. The objective row is parsed afresh as `L<=p(x)+a*z<=U`; the live transformed minimization cost is `c*z` with `a,c` exactly ±1. Selecting U if `c*a<0` and L otherwise gives the pointwise implication `c*z >= c*a*(side-p(x))`. The imposed resource row narrows the binary domain over which that polynomial is minimized. The returned exact minimum is therefore a valid carrier bound at every feasible point of the current model.

This is a fresh live-row implication, not reuse of an original-source certificate. It needs no original/current polynomial equality under the supported static optimization problem and valid equivalent or optimum-preserving prior transformations. Arbitrary callbacks changing that problem during publication are outside the coordinator-confirmed contract. Extra restrictions can only strengthen the carrier lower-bound implication; they cannot make a minimum over this necessary relaxation too high.

An incumbent candidate is a separate obligation. The complete assignment and reconstructed carrier must fit live global/local bounds and pass both `SCIPcheckSol` and `SCIPcheckSolOrig` before submission. Since those checkers omit some native stores, current cliques, implications, VLBs, VUBs and global/local holes are explicitly refused, including on the carrier; original holes also refuse. Equal original/current active counts and zero `SCIPgetNFixedVars` close retained fixed/aggregated owners, including transformed-only owners. Active pricing/Benders refuse. Row-free custom checkers and counting are exercised by complete point checks rather than being silently assumed absent. No checked attaining point means no incumbent or carrier-bound publication. The integration suite confirms rejection of a hidden checker and inactive bounded owner.

Finite carrier bounds do not invalidate the relaxation bound; a minimizing endpoint outside them causes conservative refusal. Objective offsets and external sense transport remain owned by SCIP because the plugin tightens the carrier variable rather than installing a hand-translated global objective bound. Positive c gives a carrier lower bound; negative c gives an upper bound. Empty selected totals, source/DP refusal and failed witness checks grant no infeasibility authority.

## Work, allocation, stopping and integration

Source extraction visits every child, including beneath zero multipliers/powers, and has bounded depth, visits, terms and expansion work. Its bounded eager traversal does not need a cross-call proof cache. Kernel width 11, total output/predecessor/candidate limits, four-million work cap and 32 MiB explicit-array reservations are checked before relevant allocations/work. Scratch arrays, traces and metadata are accounted for; this is not a hard process-RSS promise. Source/kernel poll solver stop requests, and successful return, point checks and submission are bracketed by stop checks. A stop during submission can retain an already checked incumbent but produces no later bound tightening. No individual API call is forcibly preempted.

Default-off execution reads its stored switch and returns before recognition/allocation. Registration is outside the PaPILO conditional. Make and CMake integration, copied-plugin state/free handling, C linkage and C++11 use are coherent. Ordinary exact-rational mode does not invoke this unmarked ordinary presolver, so separate exact-mode metadata is outside its admission claim.

## Independent checks and qualification

- Independently reran **8 core groups and 7 native integration groups**, all passing. Logs: `review-sol-core-tests.log`, `review-sol-native-tests.log`. The counting test's explicit warning that nontrivial solutions are ignored is expected from that refusal fixture; no ERROR, invalid-stage, failure or crash occurs.
- Independently authored `../review-sol-oracle.py`, generating **96 complete original models** with signed primitive resources, gcd scales, ranged resource bounds, constants, degree-four terms, both senses and both carrier/row coefficient signs. Exhaustive evaluation covers **12,240 assignments**. Every native case activates the actual source route, and every published objective matches the independent exact optimum. Original CIP inputs, exact commands/logs and aggregate results are under `../review-sol-oracle/`. The same original-model panel independently checks the different Discopt recurrence; it is not a replacement for the native kernel review. An initial test-driver CIP linear-coefficient spelling parsed as zero and did not activate; that driver error was corrected to SCIP's signed linear syntax before these final 96 records were generated. No solver defect is attributed to that scratch attempt.
- Independently reran both clean-marker exact-option 64-variable NL targets. They activate and return matching primal/dual values 64 and 139 at zero nodes. Logs: `review-sol-path64-count32-epigraph.log` and `review-sol-path64-signedfields-epigraph.log`.
- Checked all four baseline/candidate-off repetitions for each of four qualification inputs. Status, objective, bound, nodes and every LP-table call/iteration row match exactly; feature activation is absent. Threads are one, node/time settings are deterministic and time does not bind.

The ten-member cohort is a broad prospective metadata predicate, including integer columns, linear objectives and structural refusals. It is not selected by improvement and makes no official admission claim. `cardqp_iqp` does not activate. Native and Python orderings/source grammars can admit different problems. Constructed path proof completion is not a local timing or general speed claim.

Evidence SHA-256 bindings:

- `qualification/local-results.json`: `3368425c81d86c2e61a751b42ccf8c34e0253ddde137e0406381d782cdd634f9`.
- `derivation.md`: `06dd945dc6d1148c1cd35443d318621235cb3a44477c83b5e255d6147ae5bbcb`.
- `cohort.json`: `0d7e4f39ff2e6e4474623b7c5a5a78c79e591234ceee285fe24a29e7c6681cf7`.

No remaining correctness, mathematical, source-authority or qualification finding blocks this exact revision. Benchmark correctness investigations remain required for any later candidate-specific result change.

Evidence-only addendum: after signing the unchanged `cf98703939` source, the author ran every one of the ten prospective official cohort members with the exact switch and default presolving at zero nodes. I checked all ten records and final-marker logs: no read/solve error and zero feature activations. This makes the absence of an official positive admission explicit rather than inferring it from metadata. `census/source-census.json` SHA-256 is `b5be29c9ef5ad022eed4feae012e13d01e681fe01fa321546bcc7bbe273d9006`. The updated derivation adds that evidence without changing its proof or source scope; its current SHA-256 is `6a78e50025b319a1e9907cb394396a85648a379eacd277bfb7cd1b58be1670e0`, superseding the earlier derivation binding above. Approval remains exact to the same source commit.
