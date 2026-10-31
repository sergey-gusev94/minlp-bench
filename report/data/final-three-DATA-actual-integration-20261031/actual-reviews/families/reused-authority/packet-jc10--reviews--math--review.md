# Independent JC10 scoped mathematical and affected-contract review

**Verdict: PASS WITH THE PACKET'S EXPLICIT RELEASE AND EVIDENCE LIMITATIONS.** This is one independent nonauthor review of the final new JC10 packet. It approves the new derivation, scalar algorithm, bounded checker and conservative source/consumer/payoff dispositions. It does not approve production code, experiments, a new cone backend, report integration, a native speed claim, external novelty or general three-hub/cardinality closure. `ready_for_code=false`, `report_integration_pending=true` and both prospective feature holds must remain.

Reviewer identity: `/root/jc10_review_math`. I authored none of the target payloads and used no child agents. I independently checked the task SHA256 before reading its complete contents; it matches `9796c8b39b45255d312d5af83a065ab44d7a342107fb56a88b946e905273d949`. All reviewer writes are confined to `reviews/math/`. No native solver, build, experiment, network, archived scientific/checker/recovery execution or mutable solver checkout read occurred. I imported only the newly authored checker after saving independent reasoning and completing independent arithmetic constructions.

## Scope and evidence read

I read the entire new `development.md`, `checks/exact_checker.py`, family replacement proposal, final review target, complete PDF extracted text, and all seven final page images. I regenerated the TeX from the full Markdown with ordinary Pandoc; `tex-transcription.diff` shows only the four intentional long-hex formatting changes from `texttt` to `nolinkurl`. The rendering-only v2 also suppresses redundant automatic heading numbers. Equations (1)–(8), signs, indices, variance degeneracies, release flags and source limitations match. The initial clipped PDF was not accepted; it is retained in the author's `prep/candidate-v1/`. All seven v2 pages are legible, including wrapped hashes and the page transitions within the five alternatives and improvement list.

I authenticated all **44** indexed retained inputs by size and SHA256 and checked every indexed Git-blob field. Independently, all **24** captured Git payloads, including seven report-context files, match their entries in the retained immutable revision trees; the retained commit-object contents recompute to the stated full commit IDs. This establishes byte identity for the selected captures. It does not establish the absence of other native features, complete production-source/corpus validity or current author-branch equivalence. The source/consumer screens are bounded, and their negative implications are correspondingly bounded.

The affected source reads included Discopt's full captured convex-quadratic module's definitions and separation/detection contracts, its composite perspective definitions and quadratic-over-linear fixture, and SCIP's SOC expression representation, disaggregation, detection entry points, row addition and global cut-pool localness cleanup. I also checked the retained five-class definitions/counts against the scoped source descriptions/qualified receipts, including the signed-star projection, fixed-W cardinality states, ten-path native pool and two-hub original-degree-four moment restrictions. This is not a full re-review of those antecedent proofs or the accumulated report.

## Independent mathematical reconstruction

For a fixed coupling, let C=c_IJ. Expanding the original energy gives `AQ+K-2A E(S.C)`. The block matrix is the Gram matrix of the vector expression `uS+tC+h`; Schur complementation against the identity leaves the two scalar variances and their covariance. Thus the largest cross moment is `m.cbar+sqrt(v*w_gamma)`. Maximizing the second contact moment over the compact finite transport polytope gives equation (1).

The proposed sufficiency construction realizes every permitted cross moment: take the centered contact vector times `r/w_gamma`, then add independent centered two-point noise in one fixed unit direction with variance `v-r^2/w_gamma`. Its mean, trace square and cross moment are exactly the retained coordinates. If `w_gamma=0`, PSD forces the cross covariance to zero, and independent noise supplies the separator variance. This proves ordinary finite-law attainment and justifies the support count. It does not recover a prescribed covariance or arbitrary local products. The epigraph coordinate supplies any larger energy. Bounded-domain equality requires an attainer inside that domain, as stated.

The independent-local bound follows by maximizing each side's covariance separately. The difference is nonnegative by the norm triangle inequality for centered contact vectors. Equality in the positive-variance case requires standardized contact vectors to agree under an optimal coupling, hence identical standardized finite laws. If either contact variance or the separator variance vanishes, the displayed difference vanishes. This comparison does not certify gluing of arbitrary local measures.

The affine certificate has the right orientation. Expanding its proposed nonnegative square plus finite dual slack recovers the deterministic energy minus the row. Averaging and completing the square gives the full loss identity, including the potential slack term. At positive variances the indicated parameters remove all loss; at zero variance the limiting/supremum caveat is necessary. Rational parameters give valid rows with rational input coefficients, without requiring a radical in the emitted row.

For the new scalar construction, the adjacent cross difference has sign `Delta a * Delta b` with the positive factor `2 alpha beta/A^2`. The zero-inclusive staircase visits every row and column vertex and is a bipartite spanning tree, even when positive support disconnects. Tight equalities therefore assign potentials consistently. Fixing a row r, the slack change across column j to j+1 is proportional to `(b[j+1]-b[j])*(a[i]-a[r])`, where i is the row crossed by that horizontal path edge. These crossing rows are nondecreasing. Slack decreases to its tight path interval and increases afterward; therefore it is nonnegative at every cell. Ties and repeated contacts yield zero increments and do not break the proof. Summing tight positive-mass cells proves primal-dual equality. The operation count is linear after sorting; the checker intentionally still verifies all pairs.

The exact membership rule correctly reduces `R <= sqrt(v*w)` to `R<=0 or R^2<=v*w` once nonnegative variances are established. The scalar prerequisite matters; arbitrary vector ordering is not inferred. For binary64 storage conversion, `epsilon.x <= sum max(epsilon*L,epsilon*U)`, so outward RHS correction has exactly the stated sign. This proves coefficient-storage containment only, not native cleanup/scaling/LP correctness. Unknown bounds, overflow or loss of efficacy require refusal or skipping.

## Distinct bounded verification

Before running the author's new checker, I saved `independent-analysis-before-checks.md` and wrote `independent_checks.py`. Its successful results are retained with stderr:

- All 495 nonnegative integer 3-by-3 tables of total mass four were enumerated, producing 225 distinct margin pairs. An independently computed interval-overlap quantile coupling has the same exact maximum cost for each pair, with unequal curvatures, translated contacts and repeated contact values. The author's staircase/duals subsequently agreed for all these cases.
- An independently constructed two-dimensional, two-by-two example with unequal curvatures and translated mean verifies the finite-law completion, exact energy value and complete affine loss identity with nonoptimal feasible potentials, entirely in rational arithmetic.
- The input and revision-tree authentication checks described above passed. Only after those distinct checks did I import and run the new checker. Its result equals the saved 1152-case result JSON exactly, including six expected refusal records.

These are bounded corroboration, not a substitute for the universal reasoning above and not a runtime measurement. There were no unexpected failures in my new scientific/static check. One broad source-navigation display was truncated; all underlying source originals are fully retained and the relevant definitions were subsequently read in bounded ranges. My first locally saved target snapshot already contained v2; it is explicitly not evidence of an independent v1 byte capture. The v1/v2 comparison uses the author's preserved v1 target, and `transcription-verification.json` records this limitation.

## Five dispositions and solver contracts

The selected contact hull is a meaningful finite-mode projection, with complete small mathematical original-model maps and a genuine gap over independent local hulls. Pair-disaggregated quadratic perspectives already give the same hull, so compression is not stronger than that baseline. The new LP-free scalar dual path improves certificate construction, not native solver speed.

The other four dispositions preserve their material assumptions. Signed-star Shor/RLT exactness needs the declared signed-square rays and absence of retained leaf-leaf products. Fixed-W group/cardinality cones share the same states and require fixed rank; they do not retain arbitrary full-coordinate data, and the `out:u=65/112` saved assignment is correctly called epigraph rather than compact equality data. The pooling result retains exactly eight native observables, with ten capped scalar states and nine shared links; omitted physical coordinates/hidden moments may change and added network rows are not free. Private-two-hub degree-four data require original degree before Boolean reduction, globally shared quartic moments and growing PSD order; the known fixed-fixture checker defect and rational recovery limitations remain explicit. Neither general three-hub nor common-law cardinality closure follows.

For Discopt, the captured convex quadratic module already recognizes/reconstructs lifted forms and exports `FixedRow` outer-approximation cuts with source rounding/box provisions. Composite perspectives already exist, with a strictly-positive scale precondition supplied by a producer outside this complete-file audit. That precondition prevents interpreting the capture as a complete admission of closed zero-mass pair perspectives. The packet does not make that inference: it says coupled convex/perspective treatment may dominate and leaves the entire model bridge unestablished. Deferring native implementation is correct.

For SCIP, the captured SOC module provides native detection, disaggregation and row generation, with localness/cleanup handling visible in the affected path. This is not a generic PSD backend; a growing Gram block does not become a cheap SOC plugin. Existing SOC/quadratic/RLT mechanisms remain baselines, and the cardinality handler's filename supplies no common-law hull map. The per-solver complete model consumer and total-payoff gates remain unresolved. Deferring a native port is correct.

JC02/JC03/JC04 and IM02 are not counted again. In particular, a full selected four-leaf hull can imply the book rows, common-scalar graph separation already owns the square/reciprocal object, and pair costs without the continuous residual/square contract belong to IM02. No measured dominance is inferred from the constructed examples.

## Objections and material improvement dispositions

There is no unresolved mathematical or affected-contract blocker within the withheld-release scope. The author-reported v1 clipped hash rendering was a real presentation objection; v2 fixes it without changing mathematical/checker/proposal/input-index bytes, and the full final transcription was rechecked.

Retaining zero-mass bridge cells, using exact radical-free queries and making binary64 coefficient correction explicit are justified and implemented. Replacing the general scalar transport LP by the proved staircase potentials is justified and implemented. Automatic stable sorting/mode-map discovery and automatic parameter search are not implemented in the trusted-fixture checker; this is acceptable because sorted inputs and supplied certificate parameters are explicit preconditions, there is no native consumer admission, and introducing a generic source detector or API would exceed the demonstrated need. A finite parameter search cannot override an unresolved boundary classification. Unlimited serialization, arbitrary-vector Monge ordering, generic cone infrastructure, rational optimal-law recovery and simultaneous five-class ports are concretely declined for missing proof or consumer/payoff support. These are appropriate dispositions rather than unfinished authorized production work.

Cache ownership and invalidation cover mode identities, aliases/substitutions, column layout, residual allocations, growth-proof domains and box relaxation. Node-local rounded rows remain local; sibling reuse requires a global proof. Refusal preserves the existing path and must not produce an infeasibility or bound claim. No new public knob or speculative conic service is proposed.

## Final byte bindings

Final review-target SHA256: `f8a17a7aa0ca7303fe45fe0db64a2f193d01ffd136ce4820ca7242c3e17e827a`.

- `development.md`: `9fc3d477ed87ad017b2330c3aedbeb05a98409e76671bdf2754eaf1559c21952` (29409 bytes).
- `report-ready.tex`: `846dd563daa7de00906612c2b768d39de7bfd77b92a607dbe404f1fe10021d49` (31817 bytes).
- `standalone.tex`: `2f824563ec973946c68b83ec377c68e07a6de36c5da05914464b973bcd55ee84` (454 bytes).
- `render/standalone.pdf`: `a6fd2faccacf1da357fb8ba45b33ebaa87ef8c43c06ac3cb47dacb2604eff474` (233562 bytes).
- `render/complete-readback.txt`: `87d3f5764d086f15057db5843dd19aff0549ef0cf37af1769634fdcae7033478` (34186 bytes).
- `checks/exact_checker.py`: `bb0fe2ba198511a2e9bfeb3913519e4e322509ffa5d44af41b175db85d528a90` (7455 bytes).
- `checks/results.json`: `cfded67d5cad0af64b74af91f985c89261d68dd5d8418876afc12edf704617c8` (833 bytes).
- `checks/stderr.txt`: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (0 bytes).
- `family-entry-proposal.json`: `018e47bdb5b32fe8d0a8dc0bfbea0f5b19375f63232ea90d2892ea327559a347` (1351 bytes).
- `originals/index.json`: `79bbe52c8bdba7be0624b17ac4e00e9aa58c67b6b08b7feb575e9f3413bf48ee` (15771 bytes).

The enclosing author manifest/seal may subsequently index this review and its complete preparation/log bytes without changing any target payload. That packaging step does not constitute production or report release.
