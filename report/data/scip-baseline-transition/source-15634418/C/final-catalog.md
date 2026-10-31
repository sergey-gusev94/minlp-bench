# Corrected SCIP source catalog: 15634418

Exact source `15634418c7c877fdf94502beed302c31db68bbfe` implements the six previously cataloged defect families and the seventh, cross-cutting domain-only-zero family. The source is clean. Author qualification, both independent whole-source reviews—including GPT gpt-6.1-sol—and fresh-source-derived builds pass, and a separate root receipt records source approval. **This catalog does not authorize baseline promotion, merging or benchmark dispatch, and does not claim that all SCIP code is bug-free.**

All earlier catalogs remain byte-identical. Their source-specific pending states are retained as history; this separate document records the final source and the later approval receipts.

## Seven implemented families

| Family | Corrected source contract |
| --- | --- |
| Integer-log secant | A positive reference below one uses the first positive consecutive-integer secant pair under the existing integrality contract. |
| Log-domain locks | Increasing monotonicity requires a strictly positive enclosing interval; otherwise both rounding directions remain protected. |
| General-power NL reader | The branch reached after the literal-exponent case correctly asserts a nonliteral exponent. This repairs the Debug assertion without changing Release rewrite semantics. |
| Power-domain and pole locks | Fractional powers respect nonnegative or strictly positive domains as applicable; negative powers do not permit rounding into a zero pole, including an endpoint. |
| Entropy domain and endpoints | Locks respect `u>=0`, initial estimates use `h(0)=0`, and invalid negative constant arguments remain available to domain propagation. |
| Product and nested-power domains | Exponent merging, cancellation and nested signed/ordinary powers preserve the original domain intersection and value/sign. |
| Domain-only zeros and consumers | Constant-valued rewrites retain descendant domains; callbacks, cleanup, export and product-identity consumers handle that representation consistently. |

The old baseline already contains issue fixes 242–245. They are not newly attributed to this source. Exact necessary conditions for all seven families are copied from the author's source-bound `path-trigger-contracts.json`; they are conservative path conditions, not claims that every exposed instance executes a bug.

## The seventh family and its implementation support

Write `D(E)` for the real-domain obligations of an expression and its descendants. `E^0` is one on `D(E)`, and `0*E` is zero on `D(E)`; neither identity removes `D(E)`. Exact cancellation and zero-weighted sum terms have the same requirement. Original a767 native parse/point-evaluation evidence confirms that undefined descendants invalidate the expression even beneath coefficient or exponent zero. This differs from the valid native convention `0^0=1` when the child itself is defined.

The correction represents a domain-only zero as a coefficient-zero product retaining its children. A zero power becomes one plus such a carrier. A shared conservative global-domain query protects row deletion and upgrades: a numerically redundant row or an interval image of defined values does not prove its input domain redundant. `SCIPexprHasUnprovenDomain` returns TRUE when a restriction may remain; FALSE concerns supported real-domain obligations, not row feasibility or every floating-point range error. Its bound margins are rounded outward. Unknown handlers and composite argument proofs remain conservative.

The implementation also preserves strictness when rewriting `u*log(u)` to `-entropy(u)`, retains invalid constant arguments for evaluation/domain propagation, and supports domain carriers in estimators, propagation and nonlinear detection. NL serialization retains the actual product coefficient and child domains. An unscaled quadratic, bilinear or minor identity requires coefficient one; flower scanning excludes coefficient zero before normalization.

These roles must be distinguished. Domain-erasing simplification and cleanup are original-baseline defects. Intermediate power-distribution, marker-export and product-identity failures were integration defects exposed by the new representation. They are necessary repairs to the implementation, not additional claims that the original baseline generated those new markers or accepted wrong default cuts. The flower scanning regression explicitly enables an option disabled by default; no default-configuration benchmark effect or accepted wrong cut is inferred.

## Recorded qualification and approval

The exact-head author packet records 152 regression groups per mode, 66 primary native runs and two marker-composition native checks, all passing. Six existing separator groups also pass in the separately recorded Debug/Release evidence. Independent whole review `a919558f…` and required-model review `70264dd1…` pass with no unresolved expression findings in the reviewed scope. Consolidated qualification is bound by `a8eaed43…`; root source approval is `596e1531…`.

Fresh-source build evidence `8dc49e18…` records an initial entire-solver build from clean source at 67d9, followed by the normal final dependency rebuild at 156. Both final tracked source copies are clean, with 435 fresh-origin objects per mode and no old-baseline SCIP object reuse. It is not described as recompiling every source file anew after 156.

The reviewed scope covers native/default campaign construction, root/global lock setup, ordinary restarts and copied solvers under the inspected framework. Arbitrary custom plugins first introducing globally valid nonlinear rows at a local node remain outside that guarantee. Exact declared-model algebra and stricter tolerance-aware cleanup sign proofs have different numerical contracts; no universal floating-range or accepted-interval enclosure guarantee is added.

## Residual observations remain visible

The five historical WRONG flags (`emfl050_5_5`, `ex7_3_5`, `hybriddynamic_fixedcc`, `hybriddynamic_varcc`, `sepasequ_convent`) retain their recorded reference/feasibility-tolerance explanations. They are not exempt from the new impact and benchmark checks. The four unsupported `tanh` inputs and `fuzzy`'s unsupported vararg expression remain capability limitations. LP numerical failures on `batchs201210m` and `wastewater12m2` remain unisolated; this catalog neither diagnoses nor presumes a repair for them. The six old 24-worker hard-kill cases also remain in the JSON. None of these old classifications is presented as a new 156 result.

Earlier 67d9 parallel-startup tests recorded negative-time clock assertions; the same binaries passed serial and parallel retries. Their cause remains unclassified. Final 156 checks pass, with no clock source change, NTP attribution or timing claim.

Thirty-one immutable input copies and exact Git source blobs are bound in the JSON. Original catalogs and the six-family source history are preserved. No source edit, test/solve rerun, merge, tag, PR, server run or other remote action was performed by this catalog reviewer.

Signed: `/root/scip_instance_impact/known_bug_catalog`.
