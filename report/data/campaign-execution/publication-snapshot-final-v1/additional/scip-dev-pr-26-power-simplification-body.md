Power simplification can change an expression's domain or value. For example, `sqrt(x)*sqrt(x) -> x` admits negative bases, cancellation of negative powers can admit a forbidden zero, and `(x^2)^(-0.5) -> x^(-1)` changes the sign for negative `x`. Preserve the original domain and value when merging ordinary/signed powers and applying nonzero-exponent nested-power rewrites.

The complete change keeps a rewrite only when the resulting exponent preserves every original restriction, or when direct global variable bounds prove the missing restriction redundant. Composite bases remain conservative. Mixed ordinary/signed operands are normalized before applying their rules, and nested signed-power signs are corrected. Outer zero exponents and zero-coefficient absorption belong to the stacked retained-zero change in PR #27.

Two arithmetic conditions are also necessary:

- Test parity of finite integral exponents with `fmod(p, 2.0)`, without narrowing to `int`. In C, a negative odd remainder is negative, so the former `% 2 == 1` test misses negative odd values. Large represented exponents must also avoid narrowing casts.
- Combine exponents only when a directed interval for the sum or product is a finite, nonsaturated singleton. Otherwise retain the composition. At `x=-1`, `x*x^9007199254740992` equals `-1`; rounding the summed exponent back to the even double `9007199254740992` changes it to `1`. A product of positive exponents that underflows to zero must not erase the original zero value or fractional-power domain. Identical factors may still be collected into an outer square while retaining their inner exponent and domain.

For `(x^2)^(-0.5)` on `[-2,2]`, the defined value is `1/abs(x)` and its minimum is `0.5`. The measured small native regression reports a false optimum of `-10` on the original a767 baseline and the known-bad 820 holding, in both modes; the original-problem check rejects those solutions. The parity-repair prefix reports `0.499999998999998` in both modes. Those native observations are prefix-specific, separate from the final integrated runtime matrix. See also [upstream issue #254](https://github.com/scipopt/scip/issues/254).

The local source branch is `publication/repair407420-power-simplification`, head `570982e522bd69b076c268c8daa383fb0a83f125`, tree `a06e7b34ab22957fde34f42670a48e6e40c9f4ed`. It descends from the existing PR head `014946a1651ff861d88ffaf92b48303c4ab47320`; the complete PR comparison remains against `main` at `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The existing power-simplification repair is included once together with these additions. Production changes are in `simplifyPow`, `simplifySignpower` and `mergeProductExprlist`. Other fixes in the integrated candidate are outside this standalone comparison; its complete shared files and `simplifyPow` function are not claimed byte-identical to the integrated candidate.

Actual standalone qualification rebuilt the affected endpoint against pinned a767 production objects, with no inherited 820 or ab5 production objects. In both Debug and Release, all seven power-domain groups, 80 simplification groups and eight power groups pass: 95 groups per mode. The endpoint packet passes 123 groups per mode across four standalone endpoints; 95 is this PR's contribution. Recorded invocations used the following commands, with the same three binaries under `release`:

```sh
POWER_ENDPOINT_QUAL=/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/publication-endpoint-qualification/ab5-local-v1
"$POWER_ENDPOINT_QUAL/debug/power-simplification/expr-power_domains" --verbose -j1
"$POWER_ENDPOINT_QUAL/debug/power-simplification/expr-simplify" --verbose -j1
"$POWER_ENDPOINT_QUAL/debug/power-simplification/expr-pow-pow" --verbose -j1
```

The expression regressions compare original and simplified domains, values and idempotence. They capture reference values before simplification can mutate descendants, exercise safe global-bound and exactly representable merge controls, and check that rewrites introduce no nonfinite exponent. Extreme finite exponents above the textual parser's limit use public expression constructors. Old-source controls fail the affected bug groups while retaining the genuine controls; two obsolete structural expectations were replaced while value/domain checks remain.

The assembled candidate `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` separately passes 201 unit groups per mode, all 58 main adverse-target checks, and all 68 prior native controls. These are integrated results, not standalone-head native qualification. The supplemental four logical cases finish as three inherited numerical `SCIP_LPERROR` outcomes and one time limit; the errors remain ERROR/nonPASS, their backend cause is unresolved, and the original 62-check batch is not declared passing. Time limits establish no optimality or speed claim. Root has accepted the final author index; both canonical whole-source reviews are PASS under that numerical-residual policy. Their exact bindings and the final core handoff are recorded with this publication packet.

Upstream report: [SCIP power-parity-followup report](https://github.com/scipopt/scip/issues/254#issuecomment-6481583940).
