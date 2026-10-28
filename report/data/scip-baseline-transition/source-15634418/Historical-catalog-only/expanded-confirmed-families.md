# Six confirmed SCIP defect families

Six correctness-defect families are now confirmed in the recorded investigation. Current cumulative candidate `6ae03b445d596e866ff710a2aed2fbaf7dc2ba08` includes additional corrections, but **final baseline qualification is pending**. The product/nested-power family still has an open zero-semantics boundary. No source is declared complete or bug-free by this catalog.

The initial two-defect catalog and the separate reader-assert addendum remain byte-identical. This document updates the finite catalog as new counterexamples were isolated; it does not rewrite earlier results. All observations below come from immutable copies of existing source/reproduction/qualification receipts. No new solve or test was run for this catalog.

| Family | Confirmed failure | Correction status at this snapshot |
| --- | --- | --- |
| 1. Integer-log secant | A below-one positive reference gives a zero secant endpoint; retained Debug reproducer aborts. No Release wrong answer is established by that model. | Original fix 35bce1ea, cumulative 530a2c6f. Renewed whole-baseline qualification pending. |
| 2. Log-domain locks | A downward dual fixing can leave the strict log domain. An exact-zero model is falsely solved at 200, or declared infeasible without the trivial heuristic. | Original fix ec33d40b, cumulative d04f564e. Renewed whole-baseline qualification pending. |
| 3. NL general-power assertion | The non-value exponent branch asserts that its exponent is a value. Debug reading aborts; Release reading succeeds. | Cumulative 6e4d1b0f; standalone 9488536c has eight reader groups passing per mode. This is not a Release semantic repair. |
| 4. Power-domain and pole locks | A square-root model falsely solves at −200 in Release and asserts in Debug; feasible reciprocal models are falsely declared infeasible in both modes. | Cumulative 6061a3cb; standalone 6708eeba records 17 groups passing per mode. Final cumulative qualification pending. |
| 5. Entropy-domain locks and zero endpoint | An exact-zero affine-entropy model asserts in Debug and falsely solves at −200 in Release. Guard-only repair then exposes invalid initial estimation at the valid zero endpoint. | Cumulative c27de3ec plus 94efa6c4; standalone 0fa876ab records 16 groups passing per mode and corrected original CLI configurations. Final cumulative qualification pending. |
| 6. Product and nested-power domains | Merging fractional powers or cancelling reciprocal powers can erase implicit domains and produce false optima or false feasibility. | Standalone 6252f1d5 is integrated as 6ae03b44. Its bounded 92-groups-per-mode qualification does not close outer-zero/zero-absorption cases or approve the cumulative baseline. |

## Precise exposures and original-model evidence

The integer-log secant branch must respect SCIP's existing integrality contracts, including implied integrality where applicable. The catalog does not turn those contracts into a new exact-real certificate. The general-power reader can create a logarithm through `exp(y*log(x))`; absence of an explicit input log therefore does not exclude log-handler exposure. The original read-only variable-power fixture and the later read-and-solve regression remain distinct, as documented in the preserved reader addendum.

For the fourth family, positive noninteger powers require a nonnegative child enclosure before an increasing lock is justified. Every negative power must retain both directions when the child interval contains zero, including an endpoint. Negative noninteger powers also require the positive domain. The frozen square-root model has exact optimum zero but records a Debug assertion and Release primal/dual−200, with and without the trivial heuristic. Three reciprocal models have exact optima 1,−1 and1; all are falsely declared infeasible in both modes.

For entropy, `h(u)=−u log(u)` is defined at zero by `h(0)=0` and otherwise requires `u>=0`. The valid original model uses `u=x+y+1/8`, with `x,y` in `[−1,1/16]`. Feasibility restricts `u` to `[0,1/4]`; hence the minimum epigraph value is zero, attained at `x=y=−1/16`. The frozen valid reproduction records the Debug abort and false Release optimum−200. The earlier attempt with invalid interactive parameter commands is explicitly excluded from solver evidence.

Entropy's first guard-only candidate is also retained as failed evidence. It prevents the invalid domain fixing, but then reaches an initial secant at lower endpoint zero: Debug asserts `lb>0`, while Release encounters nonfinite-secant/LP trouble. Commit 94efa6c4 adds handling for the zero endpoint and empty/degenerate estimator output. The separately qualified entropy production blob matches the cumulative snapshot. This is scoped source equivalence and standalone evidence, not whole-baseline approval.

The sixth family includes these exact original-model counterexamples:

- `min z=sqrt(x)*sqrt(x)`, `x` in `[−1,1]`, has optimum zero because the original domain requires `x>=0`; both modes instead report −1.
- `min z=x^0.2*x^0.8` on the same interval also has optimum zero; both report −1, with an explicit original-infeasibility warning.
- `x*x^−1=1` together with `x^2=0` is infeasible; both modes report a feasible optimum zero after losing the excluded-zero domain.
- `(x^−1)^−1=0` is infeasible; both modes report a feasible optimum zero after nested cancellation loses the pole.

The bounded product/nested patch has a standalone qualification with 80 simplification, 8 existing power and 4 new domain groups per mode. Its receipt explicitly leaves outer-zero and zero-factor/zero-coefficient domain erasure open. The root's zero-semantics investigation and final cumulative integration remain pending. No closure is inferred from the standalone counts.

## Residual benchmark limitations

Five old WRONG flags retain their historical reference/feasibility-tolerance explanations: `emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc` and `sepasequ_convent`. The new domain findings do not exempt these cases from the updated impact audit; their old returned vectors were not revalidated here.

The four unsupported `tanh` inputs and `fuzzy`'s unsupported vararg expression remain recorded reader limitations. Numerical LP failures on `batchs201210m` and `wastewater12m2` remain unisolated; this catalog establishes neither a source diagnosis nor a repair for them. All six old 24-worker hard-kill cases are retained in the JSON. Their outcomes may change under corrected code and must be inspected rather than silently cleared.

The parent currently records 503 potentially exposed instances in the source-callback union. That is not 503 demonstrated failures, nor proof that every other instance is globally unaffected. The exhaustive 1609-instance matrix and the old/new benchmark comparison remain separate evidence.

## Immutable evidence and status

The JSON binds 67 frozen inputs, including all eight requested reproduction/source-binding JSONs, their original CIPs/logs, the failed entropy guard, exact Git source blobs and scoped standalone qualification receipts. Summary lines were checked against the copied logs. Copies were made before hashing so subsequent author reruns cannot replace these observed bytes.

Current cumulative source: `6ae03b445d596e866ff710a2aed2fbaf7dc2ba08`. All six families are confirmed, but final fixed-source qualification and the remaining zero-semantics boundary are **pending**. No benchmark dispatch, source edit, solver/test rerun, tag, merge, PR or remote action was performed by this catalog reviewer.

Signed: `/root/scip_instance_impact/known_bug_catalog`.
