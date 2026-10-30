# OT04 whole-final review A, first round

Verdict: FAIL
Payload SHA256: 421788ebf87cf82e335f2cf2a5768d79d48b1e7ca93c6d652f534b0ea3fb4ee8
Unresolved material findings: 2

This is a fresh independent review of the whole fixed packet: mathematics, source fidelity, exact retained-data calculations and export limits, costs, solver dispositions, adverse evidence and complete report component. No child was spawned. No payload file was edited. The findings below apply to these exact bytes; they are not a verdict on a later revision. Both material issues and the notation correction need to be resolved, then the changed whole payload needs fresh independent reviews.

## Material findings

1. **The repeated-cut convergence claim omits the term-selection condition.** In `tex/body.tex`, section “Depth, strength and later rounds,” the implication starts: “If every selected persistent violation at distance at least t produces ... depth ... every accumulation point ... feasible.” A depth condition only on whichever term happens to be selected does not ensure the algorithm ever addresses another term that stays violated. The owning paper explicitly adds a cut for every violated term per round (`evidence/paper/sections/07-repeated-cuts.tex`, loop and uniform-depth theorem), or requires the selected term to maximize distance, or uses its separately qualified maximal-residual/pointedness/step rule. Its paragraph after the selected-term corollary explicitly excludes indefinitely postponing a term. State one of those complete alternatives and use it in the subsequence argument. Arbitrary selection with the current wording is not a valid sufficient condition. This is a report theorem defect even though no native implementation is released.

2. **The sealing predicate accepts an explicitly negative review.** `checks/seal_packet.py`, `seal` branch, checks only that the review contains the payload digest and the substring `'PASS'`. A review saying `Verdict: FAIL. Not PASS. Payload <digest>` satisfies that predicate; a small independent demonstration is retained in `reviews/a/independent.py` and its result. Require exactly one unambiguous positive verdict field and exact payload field, with zero unresolved material findings, and still inspect the review content. A digest and a substring are not evidence that both reviewers approved the payload. This matters to the requested sealed complete evidence even though the final sealing action has not yet been run.

## Small self-contained notation correction

Define `J` before the completion tangency matrix (`J = [[0,1],[-1,0]]`), define `M_0(d)` as the linear part `[[d_w,d_x],[d_y,0]]`, and define the maxima denoted by tilde X and tilde Y in the depth paragraph. Their meanings can be recovered from the owning paper, but the requested standalone report body currently uses them without definitions. No different mathematical result is needed.

## Independent corroboration

Only new review-owned standard-library scripts ran. They read frozen packet bytes and wrote under `reviews/a/`; no captured program or project module was imported or executed, and no native solver/build/experiment ran.

- All 102 payload entries match the bound manifest, including the complete report and PDF/readback artifacts. The copied AB5 C files match `approved-source-manifest.json` at commit `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. The quadratic owner hash is `60a745d55e7ae4bf4fbf0af48b4957caedfc7c29b92368f6b3a090a64e24f4fa`.
- A separate full parse of exactly the seven retained gzip streams confirms 45,409,638 expanded bytes, 9,995 physical lines, 9,981 attempt records, and all eight exact selectors/raw line copies. No other model stream was expanded.
- Independent Fraction calculations verify every 129-exponent candidate ratio for all 371 retained per-ray entries, the minimax exponents and irreducible-ratio flags. The four named first-abort ratio passes and three irreducible failures agree with the report. Ratio passes remain unrelated to a native recovered-row count.
- All 336 saved finite piece brackets have the required exact endpoint signs, positive lower endpoint and reciprocal bounds. Every one meets the stated relative-width target. The 12 nonexit proofs and 106 norm/interiority refusals agree independently. The precise rational spectral and orthogonality residual maxima agree.
- Recorded-step piece signs, switches wherever present, and all reciprocal-product residuals agree. A second review script independently reconstructs all 338 signed original dumped quadratic endpoint residuals and the one exact equality of raw/cleaned named row coefficient maps, side and side type. Five unretained full LP coordinate values remain missing for the generated control. No final activity or native validity certificate follows.
- Metadata verification reads and hashes all 1,397 compact companion manifest members, with the sole extra archive self-manifest. The archive's expanded file bytes are 81,392,053. This is archive integrity, not replay of its scientific programs.
- The 11-page component PDF hash is `1f8a34a68acd6317f5a45a709f0df8691dbf5f2eea2981546e95b976bf7cced6`. The retained text readback and build log support the corrected layout/no-overfull claim; it is not actual shared-report integration.

The detailed review programs and receipts are `reviews/a/independent.py`, `independent-result.json`, `independent.log`, `endpoint_export.py`, and `endpoint-export-result.json`.

## Whole-packet assessment apart from the findings

The cone inequality proof correctly needs a convex free neighbourhood and nonnegative nonbasic coordinates; projected rank loss, nonexit and zero reduced costs are handled. The scale map and coefficient division are correct, including both Case4 pieces and switching coefficients. The real one-piece balancing formula follows from the invariant `B^2/(|AC|)`; the finite candidate rule does not claim a two-piece approximation guarantee. Conditional line/minrep covariance is kept separate from an unsupported negative-coefficient implementation; monoidal lattice semantics are explicitly excluded.

The positive-coefficient weakening and structural-coordinate rounding compensation have the correct signs. The exact checker uses sufficient norm/interiority assumptions and makes piece-level claims only. It does not promote exact arithmetic on independently rounded dump values to a true basis/free-set certificate. Missing switches, uncomputed later rays, absent full slack/basis data and unsupported final-row values are appropriately refused rather than invented. The priority `space25a` record therefore supports no complete recovered row despite its improved coefficient ratio.

The completion argument agrees with the owning proposition, including the exceptional empty slice, bounded-lowering closure, retained rank-one normals and maximality argument; its bilinear Case4 identification is an existing baseline, not a new implementation benefit. General quadratic/nonzero-kappa blocks are correctly distinguished from the old formula pitfall. The depth approximation and fixed-coordinate conditioning discussion are conditional; the convergence selection omission identified above is the exception.

The frozen default-disabled route and saved empty harness options support deferral. Old enabled/instrumented dumps are not current default authority. The source-root/interval/cleanup path has the reported cancellation, rounding-mode, finite-sentinel and consumer limitations. Proposed arithmetic, storage and deadline budgets are refusal contracts, not measured timings. Costs after avoiding an abort, later LP work, efficacy/selection losses and adverse later-round history are charged. Discopt is independently deferred because no matching frozen native basis/ray/consumer owner is authenticated; the report does not mistake missing authority for an intrinsic mathematical impossibility.

The adverse history retains the ten antiparallel corrections, candidate feasibility rechecks, nonzero-kappa pitfall, first/later-piece split, LP drift, infinity/root/bisection disagreements, floors, cleanup/selection losses, missing full-summary corners, differing loops, later-round orbit losses, post-selected efficacy, withdrawn timing comparisons and unresolved debug/reference mappings. Neither previous reviews nor archive integrity are advertised as fresh native validity/speed votes.

After the stated fixes, the bounded negative/deferred conclusions appear supported. This failed round must remain retained. The packet still requires two fresh whole-final reviews of identical revised bytes before sealing. `ready_for_code=false` and `report_integration_pending=true` remain necessary; actual shared-report integration and any separate implementation release belong to ROOT.
