# Independent whole-packet review A, round 1

Verdict: PASS

Reviewer: `/root/whole_review_a`. Model: `gpt-6.1-sol`.
Exact reviewed payload-manifest SHA256:
`7c9211017ba8d745290b2d7ada8831f9da229f2781612dab996978630c2657ee`.
All 541 manifested payload files and the complete payload inventory matched at review. I was not an author of this packet, did not consult another reviewer, and made no payload edit. This review file is my only write.

The PASS accepts the mathematical development, report leaf, checker evidence, source interpretation, implementation contract, improvement dispositions and the finite source/cost deferral. It does not release a native implementation. `theory_ready=false`, `ready_for_code=false` and the pending ROOT actual report gate are appropriate for the chosen deferral outcome.

## Coverage and independent derivation

I read the handoff and complete authored theory.md, report.tex, implementation-contract.md, improvements.md, README.md and verify_packet.py. I read both complete new checker sources, their outputs/receipts, all source-gate acquisition scripts, source-cost-gate.md, commands.md, runtime/source/census manifests, the three captured traces, antecedents.md, acceptance.json, the five complete live-versus-reviewed diffs and the relevant captured acceptance-ledger passages. I checked the relevant pinned owning functions and generated-row paths against the immutable copies, including the complete persistent probe method, directional sweep, root round loop, default root caller, delegated uniform builder, square and bilinear emitters, and SCIP's existing filtering/generalized-bound locations. The packet does not change production source, so no production implementation is being approved by this review.

I independently re-derived:

- Same-lift McCormick nesting on contained boxes. The signs of the four plane derivatives give monotonicity; repeated-factor occurrences give the square case. Optional fixed square zero clipping preserves nesting. Width zero introduces no division or missing case. A raw square fiber at x=0 on [-1,1] genuinely permits w=-1 without the optional nonnegative row.
- The signed-support bracket convention. A validated R0 point gives each lower support value; adding the candidate makes the diagnostic box nonempty and places it inside the exact frozen support box. Certified support bounds added during a sweep are redundant for every R0 point, so they do not change the mathematical frozen polytope. Rebuilding rows, integer rounding or other nonredundant changes are not covered by this observation.
- BT03-A. Independent signed fiber minima preserve all admitted rows. The complete candidate/cutoff check gives a witness in the inner family, hence the sandwich and v_h-L<=V-L. The same witness proves nonemptiness and agreement of cutoff and uncut minima. V is an LP witness value, not an original incumbent.
- BT03-F. A frozen feasible input is inside B(h) even when its old lift does not survive B(b). Refibering on A produces the upper witness. For the lower side, nonempty R0=R_U(B0) implies min R0 v=min R(B0) v: an uncut minimizer has objective at most a cutoff-feasible point and therefore passes the cutoff. Then R(B(b)) subset R(B0) gives L0<=v_b. Thus the simplification is valid and needs no dual-vector transport. An inherited scalar floor can be too weak to stop.
- AF2. Integrating each endpoint-plane derivative along the nested-box segment bounds the endpoint change by partner widths times endpoint movements. Max/min and zero clipping preserve the bound. Counting a square twice gives 2|q|W_i. Independent outer minimization is at most the supplied lift objective, yielding the stated delta plus weighted allowance. Direct fibers and the graph-deficit cap are correctly stronger sufficient information; no generic refinement/work theorem follows.
- The residual-corrected minimum formula. Adding lambda(Dz-r)+mu(Fz-g), with lambda nonnegative, gives a pointwise lower Lagrangian expression at every feasible z. Minimization over a genuine finite enclosing box gives the displayed lower floor. The rounding directions and exact-equality/cutoff refusal requirements are correct.
- The examples and scope restrictions. The first frozen support box, midpoint outer and inner fibers, first-round objective, second-round objective and cumulative gain have the stated exact values. The cutoff-failure and diagnostic-search-bound counterexamples are valid. Different independent copies of one monomial can exploit opposite fibers; late merging changes the frozen LP. The concrete extra product row invalidates automatic independent repair.

The BT03-F exposition could explicitly include the cutoff/uncut equality used above before invoking set inclusion. This is a nonblocking proof-clarity observation: the stated premises already imply it. The parent has indicated that it will make this clarification and renew final exact-payload reviews. This r1 review must not be cited as approval of different payload bytes.

## Independent checks executed

Using the system Python and standard library only, I ran checks/check_af1.py and source-gate/check_source_gate.py and parsed their complete stdout. Both passed and exactly reproduced their saved JSON results. In particular, the 9,072 nested-fiber configurations and the independent exact small-LP vertex/dual checks passed. I read the checker code; it is a finite fixture checker, not a claimed general native certifier. The limitations in its README are accurate.

I independently compared all 11 complete frozen source copies and their recorded blob IDs with `git show` / `git rev-parse` at the two pinned commits. All matched. I independently rehashed the census inputs, verified all 1609 current official NL file hashes and their byte equality with members of the pinned archive, and rehashed all 550 recorded source/configuration targets plus the existing wheel. Its native extension matched the recorded wheel and isolated runtime extension. I rehashed all 75 captured antecedent snapshots; 61 are recorded untracked, so the packet correctly uses actual content hashes rather than claiming notes HEAD authenticates them.

These were read-only checks. I did not rerun any native solver, acquisition script, build, benchmark, workflow or CI check, and did not alter a checkout or shared report. verify_packet.py cannot yet be run to final completion because packet.json and seal.json intentionally remain for the parent to create after final reviews. I reviewed its expected inventory/review/seal checks against the intended deferral fields; no blocking issue was found. The parent must run it after assembly.

For additional provenance cross-check only, I read the existing baseline-source binding at `/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/release-35233f68/baseline-source-binding.json` (SHA256 `74206f2de778c30c83d4cef7c884724c5101291dfc60d1c97973d1e8d65daba2`) and the prior book-star build receipt at `/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/final-e6e0e0e8/build-receipt.json` (SHA256 `2b7a6eb887ecc1647156e38e43d902e8e1fc55033c642a3aa1dcb8218d5fb07a`). These identify the same baseline source and existing extension. They are operational artifact provenance, not a new source-to-binary reproducible-build proof; the packet correctly disclaims an independent native rebuild.

## Source, cost and improvement assessment

The real `st_bpaf1a` reader-native source, root owner, default native-spatial route and two 20-direction sweeps are supported by captured source and trace evidence. The header screens are carefully distinguished from actual admission and activation. The square examples provide specific reasons to decline narrow-family admission. The direct bilinear captured matrices match canonical coefficient topology but have strictly outward padded RHS values; this does not prove cross-box nesting of the actual numerical family. Deferral until that comparison authority is proved is correct.

The proposed next diagnostic is finite: one admitted existing-stage frozen state, validated available primal/support/floor records, cheap BT03-F/reuse first, at most one additional objective LP if needed, full candidate/cutoff check, and complete acquisition/rebuild/validation cost against pending warm probes. This is materially simpler than BT01 transport. The cold checkpoint observation is honestly limited to a post-solve numerical timing sample; it is not used as a speed result or a certified stopping activation. The tiny-case overhead supports caution but does not establish universal failure.

The improvement table considers the meaningful simpler and stronger alternatives. Direct fibers, bounded reuse and O(n) coordinate-extrema state belong in the core. Sparse caches, generic recourse/component/movable-block machinery, integer precision and automatic SCIP parity have missing source or additional proof/cost premises. Those dispositions are justified without claiming no future improvement is possible. Existing SCIP filtering/genvbounds and prior adaptive-OBBT cost limitations are acknowledged.

## Findings, limits and disposition

No blocking or material mathematical, checker, report, source/cost or contract defect was found in this exact payload. The optional BT03-F proof-clarity sentence above is the only suggested change. The numerical row-authority gap, absent native validated witness/gap, missing whole-solver cost evidence, unadmitted SCIP consumer and pending ROOT integration/build/readback are correctly identified open conditions, not hidden successes.

I accept this payload as an honestly reviewed finite source/cost deferral with a valid narrow exact-family theorem and justified cheap simplification. The diagnostic inner box must never become search bounds. The packet supports no all-future stopping, infeasibility inference, ON/OFF solver recommendation, speed promise, production change or benchmark release.
