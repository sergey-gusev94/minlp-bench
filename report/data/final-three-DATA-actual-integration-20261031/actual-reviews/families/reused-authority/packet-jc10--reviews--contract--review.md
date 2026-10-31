# JC10 independent scoped mathematical and affected-contract review

Verdict: **PASS_QUALIFIED for the final theory packet; no native implementation, release or speed approval.** I am a nonauthor reviewer. I independently read the complete task, development, checker, family proposal, final TeX and extracted PDF text; reconstructed all new mathematical claims and affected export/ownership/source dispositions; and ran my own bounded exact checks without importing the author's checker or any archived program. I found no unresolved material error at the stated scope. This is a second independently complete scoped review, not a vote transferred from antecedent reviews.

The exact final target is `review-target.json`, SHA256 `f8a17a7aa0ca7303fe45fe0db64a2f193d01ffd136ce4820ca7242c3e17e827a`. Its ten payload files all match their stated size and SHA256. Their complete per-file bindings are reproduced in `final-payload-bindings.json` and at the end of this review. Enclosing author packaging may add custody/seal files without extending my mathematical verdict to new scientific content.

## Scope and boundaries

I checked the JC10 task checksum before reading it: `9796c8b39b45255d312d5af83a065ab44d7a342107fb56a88b946e905273d949`. My writes are solely in `reviews/contract/`. I created no child agents, read no mutable solver checkout files, changed no notes/report/defaults/baselines/tags, and ran no native solver, build, archive scientific/checker/producer/recovery code or experiment. My independent source reads are `git show` at the exact two allowed revisions; argv, stdout, stderr and return codes are retained. The applicable inherited global instructions and task limits govern this review. I did not perform a whole-report or exhaustive unchanged antecedent proof audit.

I independently recomputed size/SHA256 for all 44 captured inputs and Git blob SHA1 for each solver-file record. I also independently fetched the full immutable Discopt `convex_quad_cuts.rs` and `convex_kernel.rs`, and SCIP `nlhdlr_soc.c`, and compared complete bytes to the frozen copies. Eleven relevant retained acceptance pins match. This verifies byte identities, not provenance of all private sources or model equivalence. All source claims remain bounded to the captured files and screens. The task's assertion about 476 protected originals is inherited context, not something I independently re-audited.

## Independent mathematical assessment

**Hull projection.** I reconstructed the Gram argument in the Hilbert space of square-integrable vector random variables. Against constant coordinate vectors, the lower-right block is exactly the identity. Schur complementation leaves variance budgets `v=Q-||m||²`, `w_gamma=D-||cbar||²`, and centered covariance `r=z-m dot cbar`, with `r²<=v*w_gamma`. Expansion of the energy gives `A Q+K-2A z`; therefore the optimal coupling maximizes `D` and the optimal covariance is the positive square root. This yields equation (1), with no sign reversal.

Sufficiency is constructive. If `w_gamma>0`, regression of `S-m` on `C-cbar` with coefficient `r/w_gamma`, plus independent symmetric noise along any unit vector, realizes the required trace variance. If `w_gamma=0`, the Schur condition forces `r=0`, and independent noise suffices. This covers zero variance, singleton modes and vanishing contacts. Finite support follows with at most two separator atoms per mode pair; extreme transport plans give the sharper stated minimum-energy count. The proof preserves the trace square only; it does not preserve a prescribed full covariance or hidden cross moments. Real atoms may require irrational roots. The document retains all those limitations.

**Compression baseline.** The pair-disaggregated perspective construction has the same joint law model before projection. Its mass and conditional separator first/second moments enforce the same pure quadratic graph/epigraph data, including the usual zero-mass convention. The constructed law proves equality of the relevant projections. Thus the compressed Gram lift is not stronger than full pair disaggregation. It is also not automatically SOC2, even at scalar separator dimension. The packet explicitly avoids either misleading claim.

**Independent-local comparison.** Each local side can separately achieve its own Cauchy--Schwarz covariance maximum with the same prescribed mean and trace variance. Adding these maxima gives the displayed `H_loc`. For any coupling, Minkowski bounds the weighted centered contact norm by `alpha*sigma_a+beta*sigma_b`; maximizing over the coupling yields the nonnegative gap. With positive variances, equality requires the standardized centered contact vectors to agree almost surely, equivalent to equality of the two standardized discrete laws. If either contact variance or separator variance is zero, the gap vanishes. This comparison does not glue arbitrary given local laws or assert dominance over coupled native convex mechanisms.

**Certificate and loss.** I expanded the deterministic square identity independently. Its coefficients are `A*t` in `||s||²`, `-2A(c-h)` in the linear separator term and `A(u+v)/t` in the constant, precisely the difference between the residual and affine row (4). Nonnegative dual slack therefore proves global validity. Completing the square in `h` after subtracting the exact envelope yields all three nonnegative terms in (5): parameter mismatch, shift mismatch and transport-dual loss. Positive `v,w` admit exact real maximizing parameters; degeneracies may require limits. A finite bounded search may fail to find a row without licensing a membership conclusion. The packet says so.

**New scalar staircase.** I verified the mixed cost increment is `2 alpha beta/A² * delta_a * delta_b`, hence nonnegative for sorted scalar contacts. Every down/right step introduces one new bipartite vertex, so the complete staircase cells form a spanning tree with `k+l-1` edges, even through zero masses. Tight potentials are therefore consistent after fixing one gauge. For fixed row `r`, its dual slack changes across a horizontal step by a nonnegative constant times `a_i-a_r`; path row indices are monotone. The slack decreases toward that row's tight path interval, is zero there, and increases afterward. All cell inequalities hold, including cells absent from positive transport support. Primal-dual equality follows by summing tight costs against the masses. The zero bridges are a necessary correctness feature for certifying all original modes. The algorithm has the stated linear rational-operation/word bound after sorting; no near-linear bit-time or native timing follows. The checker independently rechecks all pairs, correctly keeping its bounded fixture cost distinct.

**Exact membership.** With `v>=0` and `w>=0`, equation (1) is equivalent to `R<=sqrt(vw)`. The disjunction `R<=0 or R²<=vw` is exact, whereas squaring alone would mishandle negative `R`. Negative separator variance is rejected. The implemented scalar query does exactly this, at the pure projection scope.

## Model, export, refusal and ownership contracts

The complete constructed source model map includes one-hot mode integrality and sum equalities, the scalar interval, `Q=s²`, the energy epigraph, and all coefficients defining `M,N`. I checked the expected cut is an affine function of precisely those observables. No missing physical `.nl` original is invented. The historical zero-residual point has joint cut violation `47/552`; the support objective's exact local and joint optima are `-3/23` and zero. The prescribed attainer lies in the stated scalar interval. Those examples are correctly credited as inherited, not a new native discovery.

I proved the binary64 correction separately: writing each stored coefficient error as `eps_i`, its worst effect over a finite interval is `max(eps_i L_i,eps_i U_i)`. The exact sum plus upward RHS rounding gives a row implied by the exact one. The code converts stored doubles back to exact rational values before proving the correction, checks overflow and uses one upward `nextafter` when necessary. Its trusted small rational fixture contract is explicit. It is not a hardened generic parser, and it does not prove safety after native scaling, aggregation, presolve transformations, tolerances or LP proof processing. These unproved native contracts remain an explicit release gate, so they are not an undisclosed implementation gap.

The refusal requirements correctly distinguish missing model identity, unsupported observables, uncertified global residual growth, mode-dependent curvature, aliasing, double-spent residual budgets and invalidated maps. Bounds used for storage correction must retain their local ownership; siblings cannot receive a row rounded using unrelated local boxes. Exact rows valid on a larger box remain valid on a subset, but box relaxation can invalidate the rounded physical representation. The suggested owner remains the existing nonlinear relaxation/cut module, with no generic new architecture or knob.

Complete decoded rational input/output bits and default Python decimal parser/renderer limits remain visible. No claim of rational law recovery, bounded-denominator exact conic solving or unlimited serialized output is made.

## Five alternatives and separate native gates

I checked the five dispositions against the retained statements/receipts at affected-description scope, without reopening full ancestor proofs. The star block's PSD order and RLT counts agree with its source; its excluded leaf-square/edge/hidden-matrix observables remain excluded. The fixed-image cardinality count is explicitly for fixed rank, with one common state mass family and legal binary preimages; the saved epigraph-versus-compact benchmark qualification survives. The ten-state pooling remedy retains only the stated eight observables and carries physical-completion, additional-row and conditional rational-lift qualifications. The private-two-hub lift retains globally shared original-degree-four data and growing PSD blocks, preserves the documented checker-routing limitation, and does not solve three-hub or general common-law cardinality closure.

JC02 path rows, JC03 book rows, JC04 common-scalar graph separation, IM02 one-hot transport/Monge and default convex mechanisms are genuine possible dominators in the text, not new JC10 plugins. In particular, pure pair-cost models remain IM02 territory; JC10's additional contract is a continuous residual with retained separator square. Four further ports are conditional, not guaranteed PRs or additional first slots.

For **Discopt**, the captured source confirms existing convex lifted-column OA and convex perspective handling. A `FixedRow` provides an affine insertion shape, not an authenticated contact detector or complete useful native model. For **SCIP**, the captured handler confirms SOC shape recognition, some disaggregation, gradient cuts and native row-cleanup/addition. This does not authenticate a generic PSD backend or a useful common-law consumer. In both solvers, complete-file identity passes at the recorded scope while whole-model/source equivalence and current useful consumer admission remain unestablished. Total payoff remains unknown. The decision to withhold both native ports and any new cone backend is justified; mathematics alone cannot pass those gates.

## Checks, objections and dispositions

I saved `analytic-before-checks.md` before executing any mathematical checker. My new independent stdlib script imports neither the author checker nor archived code. It checks the quantile coupling against all 15 integer transport tables of six small marginal fixtures, including zero modes and duplicate contacts; verifies 16 polynomial coefficient identities for translated contacts and unequal curvatures; and verifies an exact rational two-dimensional covariance completion. It passed with empty stderr. These bounded checks supplement the analytic proof and make no performance claim. I also read the complete author checker and its final PASS results; I did not substitute a rerun for independent reasoning.

I raised no material mathematical or affected-contract objection. Potential improvements were disposed as follows: retaining all zero-mass modes is already implemented; radical-free comparison and outward conversion are already implemented; generic vector ordering, backend creation and automatic curvature/contact discovery are correctly declined; native hardening is withheld with release, rather than silently claimed. The unestablished useful native consumer is a retained qualification, not a repaired absence or implicit success.

The author reported and preserved a v1 rendering defect involving clipped long hashes. I did not accept that earlier PDF. I narrowly rechecked final v2 TeX/text and visually inspected pages 1, 3 and 4: identities wrap fully, new equations and staircase proof are legible, and transcription is consistent. I read all final extracted text. The author's separate full all-page visual readback remains required by the task; my visual check is not mislabeled as that full readback. Routine source excerpt displays in this review were UI-truncated, but complete source bytes, all own prep and exact check outputs remain retained. Earlier author console-only discovery streams are explicitly not recoverable originals; the packet retains that evidence limitation. I require no fabrication or archive recovery.

No corrected substantial theory was needed, so no fresh replacement mathematical round is required. My pass applies to the exact v2 bytes below and the explicit theory-only qualifications. `ready_for_code=false`, `report_integration_pending=true`, both feature holds, no native speed claim and ROOT-owned later integration/release remain mandatory.

## Exact final payload bindings

- `development.md`: `9fc3d477ed87ad017b2330c3aedbeb05a98409e76671bdf2754eaf1559c21952`, 29409 bytes.

- `report-ready.tex`: `846dd563daa7de00906612c2b768d39de7bfd77b92a607dbe404f1fe10021d49`, 31817 bytes.

- `standalone.tex`: `2f824563ec973946c68b83ec377c68e07a6de36c5da05914464b973bcd55ee84`, 454 bytes.

- `render/standalone.pdf`: `a6fd2faccacf1da357fb8ba45b33ebaa87ef8c43c06ac3cb47dacb2604eff474`, 233562 bytes.

- `render/complete-readback.txt`: `87d3f5764d086f15057db5843dd19aff0549ef0cf37af1769634fdcae7033478`, 34186 bytes.

- `checks/exact_checker.py`: `bb0fe2ba198511a2e9bfeb3913519e4e322509ffa5d44af41b175db85d528a90`, 7455 bytes.

- `checks/results.json`: `cfded67d5cad0af64b74af91f985c89261d68dd5d8418876afc12edf704617c8`, 833 bytes.

- `checks/stderr.txt`: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`, 0 bytes.

- `family-entry-proposal.json`: `018e47bdb5b32fe8d0a8dc0bfbea0f5b19375f63232ea90d2892ea327559a347`, 1351 bytes.

- `originals/index.json`: `79bbe52c8bdba7be0624b17ac4e00e9aa58c67b6b08b7feb575e9f3413bf48ee`, 15771 bytes.
