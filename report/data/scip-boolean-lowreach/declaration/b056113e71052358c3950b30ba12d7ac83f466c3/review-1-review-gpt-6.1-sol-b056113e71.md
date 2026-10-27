# Independent corrected native Boolean review

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`, independent of implementation and test authors.
Final exact commit: `b056113e71052358c3950b30ba12d7ac83f466c3`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Date: 2026-10-27.

Verdict: **approved for the protocol decision run**, with no unresolved finding in the reviewed scope. This fresh receipt covers the whole current code and mathematical argument, including all corrective changes after `be1b1b909f`. The approval of that old revision remains withdrawn; neither its remote PR nor an old queued run inherits this approval. Publication and workflow authorization remain with root.

The mathematical problem is assumed static during one solve, as confirmed by the coordinator. Ordinary equivalent or optimum-preserving SCIP transformations are supported and were challenged explicitly. Arbitrary user event callbacks that change that problem's objective or feasible set during publication are outside this contract. The unknown-event gate chosen by finite-energy-cover is not a universal requirement for this feature.

## Whole proof and current source contract

For the live ranged row `L<=p(x)+a*z<=U` and transformed objective coefficient `c`, exact unit coefficients `a,c` give `c*z>=c*a*(side-p(x))`, using `L` when `c*a>0` and `U` otherwise. The selected side must be finite and integral. Minimizing this Boolean polynomial therefore gives a valid lower bound even in the presence of additional restrictions. Reconstructing `z=c*minimum` produces an attaining point only if the complete original and current problem accept it.

I rechecked the complete integer polynomial-to-Walsh expansion, odd-character symmetry test, one/two complement gauges, exact quotient reconstruction, local Walsh tables, path-DP recurrence, and traceback described in my earlier whole mathematical review. Their formulas are unchanged. Pairing consecutive support positions creates disjoint intervals, so union masks equal the required parity masks. Every quotient assignment lifts by choosing the final anchors; none is lost. Each DP state stores the exact least prefix cost, every term is counted once, and independent original-polynomial evaluation must match the divisible final numerator. Checked arithmetic and dimension, degree, reach, operation, and storage caps still refuse before overflow or partial authority.

The source is derived afresh from the live expression, objective, sides, and variables. It does not reuse an original polynomial to prove a transformed-variable fixing. No individual Boolean fixing is installed. Only the implied carrier bound and a separately checked point are published. The original objective offset and sense continue through SCIP's ordinary objective accounting. Duplicate original polynomial extraction/equality would not be necessary for this live-row bound theorem.

The owning row now must be active, enabled, checked, enforced, nondeleted, global, nonmodifiable, and nonlinear. All active variables must form the admitted full Boolean box plus the sole carrier. Original/current variable counts must agree; fixed or aggregated extras are refused. Original holes, current global/local holes, cliques, implications, and variable lower/upper bounds are rejected, including relations involving the carrier. These are substantive source-domain restrictions: `SCIPcheckSol` alone does not validate the native tables.

Before primal submission, both the full current checker and `SCIPcheckSolOrig` must accept the point. Unknown rowless feasibility owners and active counting are exercised by tests and rejected by those point gates; they are not confused with omitted native tables. The adapter checks stopping before publication, after validation, and immediately after `SCIPtrySolFree` before tightening. Source capture and the kernel also cooperate with stopping. Refusal or cancellation never publishes a partial certificate.

## Confirmed findings and resolution

My initial approval missed two adapter boundaries. Both are resolved in this commit:

- A legal higher-priority presolver replaces explicit original coupling rows by equivalent native clique, implication, VLB, or VUB facts and removes their transformed row objects. At the old revision, the full current checker accepted the unconstrained attainer although the original checker rejected it. With a zero-node limit, feature-off had no incumbent while feature-on stored objective `-1`, even though the original optimum is zero. The implied lower bound itself remained valid; the attaining point was false. The new native-store/domain guards and original-point gate prevent publication.
- A stored row with ignored ownership flags is not a valid lower-bound source. The independent probe keeps the nonlinear row initial, makes its original checked/enforced/separated/propagated flags false, and disables its transformed counterpart. All operations are legal. With carrier bounds `[-10,10]`, the old feature changed the correct optimum from `-10` to `-1`. The final row-ownership predicate prevents this false bound; both modes now solve optimally at `-10`.

The bounded inactive-owner regression additionally eliminates a bounded original coordinate by legal multiaggregation. That residual original domain is not an independent current box; the final fixed/aggregated-extra guard refuses it. This correction addresses the separate original-variable ownership concern.

## Independent final checks

- Ran the final matching-library integration and core executables with complete output: **four core groups and eleven integration groups passed**, including the 720 exhaustive small-source comparisons. No `ERROR`, invalid-call, failure, or crash diagnostic appeared. Logs: `review-b056-booleanlowreach_core.log` and `review-b056-booleanlowreach.log`.
- Independently replayed all four legal native-table creation paths with both switch settings. Each still demonstrates `currentcheck=1 originalcheck=0`, but the corrected feature publishes no incumbent and makes no carrier-bound claim. Feature-on and off result records now agree. Logs: `native-publication-b056-{clique,implication,vlb,vub}-{0,1}.log`.
- Independently replayed the ignored-row probe against the clean final library. Both modes return original/current optimum and bound `-10`, without feature activation. Logs: `native-row-flags-b056-{0,1}.log`.
- Independently reran the exact planned `presolving/booleanlowreach/enabled=TRUE` on `autocorr_bern20-05`, `autocorr_bern25-06`, and `autocorr_bern30-08`. The clean CLI reports `b056113e71`; activation succeeds with objective/bound `-416`, `-960`, and `-2952`, respectively, at zero nodes.
- Inspected the final private qualification records and complete LP-table audit: two baseline and two candidate-off repetitions agree on status, objective, bound, nodes, and every LP calls/iteration category on all four off-check instances. These are the author's final repetitions; my earlier independent baseline/off comparison remains applicable to the unchanged disabled path. No timing claim is made.
- Verified final HEAD, clean worktree, and `git diff --check`. The author also records fresh C++11 production/core compilation. The previous high-word/120-variable and objective-offset probes support the unchanged kernel and transport formulas; I do not count them as newly rerun final checks.

The initial VLB diagnostic passed a documented nullable output counter to a frozen implementation that dereferences it. The final probes use a real counter; that earlier probe crash was not attributed to this feature. The initial noninitial-row diagnostic was likewise excluded because the nonlinear handler rejects noninitial rows; the final ignored-row fixture retains `initial=TRUE` and exits cleanly.

The prospective 55-instance structural cohort includes refusals and is not selected by gains. Full-set correctness, performance, and the final on/off outcome still require the protocol run on this exact corrected source. No old decision result or withdrawn approval substitutes for it.
