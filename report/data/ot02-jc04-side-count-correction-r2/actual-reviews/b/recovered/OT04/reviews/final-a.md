# OT04 whole-final review A, fresh second round

Verdict: PASS
Unresolved material findings: 0
Payload SHA256: 213678a36f2d1431b7cfcf481587b81d7d7af33668b48f0a2ba4ff2518e138f1

I independently reviewed the whole corrected theory/source/numerical/report packet against this fixed 121-file payload. This is a fresh whole-final review, not a review only of the first-round fixes. I read the complete report body and README/state/read scopes, the exact producer and metadata/seal sources, selected raw data and numerical evidence, owning proof material, frozen source paths and historical qualification/adverse evidence. I started no children and made no payload edit. The review's new standard-library checker and receipts are under `reviews/final2-a/`.

The first failed round remains a failed review of its old bytes. The complete original 102-file payload and its original manifest are preserved in `reviews/round1-payload.tar.gz`; I independently verified every enclosed member against that original manifest and its old bound digest. Both old reviews and their receipts are now members of the new fixed payload.

## Resolution of the prior material findings

The repeated-cut statement now names a finite family of closed side-feasibility sets, a nonempty feasible intersection in a bounded initial polytope, fixed linear objective and nested relaxations retaining valid cuts and containing the feasible set. It requires either cutting every violated term or selecting one with maximum distance. The common positive depth modulus then applies to an actually required cut in the convergent-subsequence proof. The proof explicitly uses that selection step; compactness and nonempty feasibility justify the monotone-objective optimality conclusion. It correctly rejects arbitrary selection that may postpone a term. This resolves the missing selection and feasibility hypotheses.

The completion/depth development defines J, M_0 and both coordinate maxima before using them. It also distinguishes the homogeneous cone's dual from the affine slice. These definitions resolve the earlier self-containment issues without changing the completion result.

The seal requires exactly one anchored `Verdict: PASS`, exactly one anchored zero-unresolved-material-findings field and the exact payload digest from each final review. It checks complete payload membership and bytes. An explicit negative verdict containing the word PASS, or duplicate positive/negative verdict lines, fails that predicate. Final review receipts/scratch and seal files are deliberately excluded from the reviewed payload to avoid a cycle; the completed seal inventories them separately. The old substring acceptance issue is resolved. The lead should still read the actual final findings before invoking the seal.

## Independent exact corroboration

`reviews/final2-a/check.py` was written for this review and imports no packet producer, old scientific program or project module. It performs bounded parsing and Fraction arithmetic on the copied evidence. Its successful output is `reviews/final2-a/result.json` and `check.log`.

- All 121 fixed payload entries and all 65 copied input identities match their hashes and sizes. Ten retained AB5 C owners match the approved manifest at commit `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`.
- The compact companion has 1,397 distinct manifest file members, plus its separate archive self-manifest. Every member hash and byte size agrees; expanded file bytes are 81,392,053. This is metadata integrity, not scientific replay.
- A full independent parse of exactly the seven specified raw streams confirms 45,409,638 expanded bytes, 9,995 physical lines and 9,981 attempt records. All eight saved selected raw lines match their full-stream selectors exactly.
- Every one of the 371 retained per-ray entries and all 47,859 exponent scores agree. Best exponents, range refusals, four-candidate decisions and real-ratio irreducibility witnesses agree. The four first-abort ratio passes and three irreducible failures remain representation observations, not recovered rows.
- All 336 finite piece brackets independently have positive lower endpoints, exact unsquared inside/outside signs, reciprocal bounds and relative width at most 2^-120. The 12 nonexit proofs and 106 norm/interiority refusals agree. The precise spectral and orthogonality residuals agree on the exact stored binary values.
- All 338 retained finite original-quadratic endpoint values, finite coefficient-step residuals, recorded piece signs and switch signs where present agree. Missing failed-ray switches and uncomputed later native steps stay refused. The nvs14 control's raw/cleaned named coefficient maps, side and side type are exactly equal; its five unknown full-coordinate LP values remain unknown. No final native activity is fabricated.
- I independently extracted the current eleven-page PDF under `reviews/final2-a/`; it is byte-identical to `tex/readback.txt`. The extraction includes the corrected convergence coverage and nonempty-feasibility argument. The report/build logs have no overfull or undefined-reference warning. The current PDF hash is `f3dbb921b7ea30cc7c377bb2ccf200fba9f27f19a71f464714c08163052cf61d`.
- A final independent membership/hash comparison confirms that the fixed review payload did not change during these checks.

No captured scientific code, solver, native build or experiment ran. No live checkout, shared source/report, dependency, remote, workflow or PR was touched.

## Whole mathematical and source assessment

The cone-cut validity proof correctly uses a closed convex free neighborhood with interior apex, nonnegative nonbasic coordinates and recession directions for nonexit rays. The distinctions between projected/dumped cones, authentic node-local rows and globally valid rows remain explicit. Signed sides, affine constants, degenerate/projected rays, exact zeros and zero objective rates are not merged into unsupported positive-cost claims.

The positive-ray coefficient map, inverse exit-step map, coordinate substitution and coefficient division on return are correct. The same substitution applies to both Case4 pieces and to the switch's linear ray term. The line/minrep covariance is conditional on the exact source apex identities and is kept separate from a qualified negative-coefficient implementation. Integral monoidal and negative-edge paths are explicitly refused rather than covered by the continuous positive-gauge theorem.

The single-piece balancing formula is correct: the invariant B^2/(|AC|) bounds the ratio below, and balancing the outer terms attains that bound. Exact-zero cases and irreducible-ratio tests have the stated scope. The four-candidate rule has a one-piece unclipped bound, makes no shared-piece approximation claim, and is distinguished from the 129-exponent diagnostic.

The stored-data root checker uses sufficient global norm/interiority conditions and exact unsquared signs. The numerical contract correctly treats incoming rounding modes, exponent-shift range/subnormal semantics, finite infinity sentinels, both branches, cancellation, bisection, cutoff conversion and reciprocal/export signs. The positive-coefficient weakening and structural coefficient-rounding compensation have the correct containment direction. Exact arithmetic on dumped eigen/basis floats is not promoted to a native free-set or full-basis certificate.

The mandatory upward completion baseline agrees with the owning retained-normal decomposition, bounded-lowering closure, exceptional empty slice and maximality proof. Its bilinear retained-cap identification is already the applicable Case4 construction; no duplicate completion benefit is claimed. General quadratic and nonzero-kappa scaling contracts remain distinct. Scaled depth, fixed-coordinate conditioning and the now complete convergence rule are conditional results, not evidence that an approximate native selection implementation meets those conditions.

Frozen source reading supports the reported route and consumer distinctions: AB5 defaults to cuts off; saved BASE arm options are empty and the harness only adds the documented limits/thread settings. Historical settings explicitly enable the instrumented 10.0.3 route. The sparse-ray suppression, separate piece rejection, root/switch/bisection behavior, local row construction, cleanup/rounding and post-generation efficacy/selection boundaries agree with the stated limits. The documented source-read boundary is not represented as a complete native basis reconstruction or an external numerical-library validity proof.

## Cost, improvement and report disposition

The report keeps the source/acquisition, arithmetic, root, conversion, row cleanup, selection, LP and subsequent-search costs separate. The small candidate set and refusal budgets avoid unneeded orbit/conic/basis infrastructure. Proposed time, memory and bit caps are explicitly future refusal limits, not measured native timings. More ratio passes or stronger corner values do not become a solver-speed conclusion.

The adverse history remains material: antiparallel infeasible corner corrections, feasibility rechecks, the nonzero-kappa pitfall, first/second-piece split, LP drift, infinity/root/bisection discrepancies, flooring conventions, cleanup/efficacy losses, omitted raw-summary corners, distinct loop implementations, later-round orbit losses, post-selection caveats, withdrawn timing contrasts and unresolved debug/reference mappings. Old reviews and metadata successes are not new clean native validity/speed votes.

SCIP is properly deferred because the current default route supplies no authenticated normalization demand and full native row authority is absent. Discopt is independently deferred because this packet authenticates no matching frozen basis/ray/native-row owner. That is missing authority and payoff evidence, not a claim of an intrinsic mathematical barrier. The minimal next acquisition contract is concrete and bounded and is not executed here.

I find no unresolved material defect in the complete corrected packet within its explicitly bounded theory/source/stored-data scope. This PASS does not certify a native row or speed benefit, satisfy ROOT's actual shared-report gate, or release code. `ready_for_code=false` and `report_integration_pending=true` remain required. ROOT must separately integrate/build/read back the actual shared report, obtain its two new whole-actual-report reviews and authorize any implementation or experiment.
