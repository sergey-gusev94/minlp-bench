This adds an optional finite-image route for small scalar integer minimization models with affine constraints and an affine objective plus weighted logarithms of affine arguments. Exact image selectors remove strict-domain holes from the discrete search. Directed table costs underestimate the original objective, and an independently validated boxed-LP bound can finish a solve at the root. Unsupported sources retain the ordinary route.

The final recommendation is **OFF**, explicitly overriding the mechanical numerical ON result. The official comparison gains one clear finish without a lost finish, new wrong result, error or severe slowdown. That gain is MAXCSP, outside the original empty prospective cohort, and both unchanged-source 24-worker controls also finish it with the same reported status, objective, bound and node count. The gain remains in every full-set total. Full and common-finished timing ratios are slightly above one, so the measurement provides no aggregate timing gain or convincing evidence to enable this route. The mathematically valid method remains available, switched off, open and unmerged.

Candidate: `fb07c4b8fa65517722616e3d56b06ec6d22518a8`, branch `feat/finite-log-images`. Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. The sole candidate option is `DISCOPT_FINITE_LOG_IMAGES=1`; BASE options are empty. Disabled mode reads only the switch without importing the feature module.

Source binary64 values are interpreted exactly as rationals. Finite convolution computes each affine log argument's reachable integer-box image. Binary selectors choose one positive image value, linked exactly to the original variables. Both operands are inspected before zero multiplication or zero-power simplification, preserving hidden logarithm and divisor domains. Directed Decimal argument conversion and outward logarithm neighbors give rigorous intervals; signed weights reverse their endpoints when required. Table costs and centered differences round down, with exact power-of-two scaling restoring the common source/table constant.

HiGHS LP multipliers are suggestions, not certificate authority. Exact rational evaluation of the boxed Lagrangian residual yields a valid global lower bound even for incomplete or inaccurate multiplier suggestions. Native MILP bounds, optimality and infeasibility claims supply no original-model certificate authority; MILP provides candidate points only. An optional fully completed enumeration of at most 256 original-box points supplies another certificate. Incumbents must satisfy exact original affine rows and strict domains. A directed original-objective interval must close the requested gap against the downward-published validated bound, and the original float64 evaluator must reproduce the value within the requested accuracy. Selector duals and KKT fields are not published as original diagnostics. The proof and limitations are in [docs/dev/finite-log-images.md](https://github.com/sergey-gusev94/discopt-dev/blob/fb07c4b8fa65517722616e3d56b06ec6d22518a8/docs/dev/finite-log-images.md).

Admission is deliberately narrow: 1–32 scalar declared integer/binary variables, finite integral box width at most 16, at most 256 normalized affine rows, 16 affine logarithms, 64 image values per logarithm and 256 total positive selectors, with at least one image crossing the strict logarithm domain. Memoized source traversal has visit, depth, rational-size and deadline caps. Native affine coefficients and links must be exactly representable, and the nonzero native objective coefficient magnitude ratio must not exceed one million. Explicit solver/backend choices, NLP-BB, callbacks, custom NLP options, warm starts, decompositions and thread counts other than one retain their ordinary routes. The complete solve deadline is shared throughout. A valid LP gap may remain open even when native MIP reports optimal; unsupported arithmetic, representation or reporting accuracy can safely refuse a result.

Local qualification at the exact source passed:

- All 32 focused tests, Ruff and `git diff --check`; the baseline environment emitted its existing unknown pytest-timeout configuration warning. Tests cover directed log intervals, finite images and hidden domains, shared DAGs, route contracts, exact original rows/publication, arbitrary or interrupted dual suggestions, complete infeasibility coverage and cancellation regressions. The final method does not trust native MIP bounds.
- Two actual exported/re-read NL targets with eight binaries and `s=sum(x)` activated one table with seven selectors and finished optimal at zero tree nodes. For `s-3*log(s-1.5)`, objective/bound were `1.241711094513896 / 1.2417110945138958`; for `s-4*log(2^-60*(s-1.5))`, both were `166.33901374728177`. Independent enumeration of the seven possible positive arguments verified the answers. These establish supported activation and correctness, not official-set timing.
- Two baseline and two candidate-OFF repetitions on each of `chance`, `nvs03` and `prob03` matched status, objective, bound and nodes within and across builds. They used deterministic mode, concurrent cross disabled, one thread, 20 nodes and a nonbinding 600-second time limit. All 12 observations remain local functional evidence, without a timing claim.
- Two independent whole-code/mathematical reviewers accepted the final commit, including GPT gpt-6.1-sol. Their checks included high-precision original-model oracles, arbitrary signed-dual residual bounds and the cancellation regressions. All confirmed proof/correctness findings were resolved at this reviewed source.

The original prospective affected file is empty. A saved census of all 1,609 full-set names skipped 1,155 by header dimensions, checked 454 original sources and found zero admissions and zero errors. These are original-source recognition results, not complete runtime telemetry or a zero-overhead theorem. The empty cohort remains unchanged; affected shifted-time, common-finished and noise ratios are N/A, not zero or one. All 1,609 cases remain the primary mandatory execution scope, not a new affected cohort or post-outcome positive subset.

The completed [decision run 40777038152](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40777038152) used harness `255831890a6a446257916e8f9e2df039976a9456`, the full set, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB and no fresh BASE. Its actual comparison BASE is the original BASE arm of run `40616068911`; all 1,609 BASE raw objects/lines and CSV/reference fields match that origin exactly. This is one baseline measurement despite repeated cached copies. Historical 48-worker self-comparison `40441271447` remains separate from the actual 24-worker BASE and is not a matching-profile variation estimate.

Scores use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 609 → 610 | 21.998782874117 → 22.011337440578 | 1.000570693685 | 1.002444014929 over 609 |
| Original prospective cohort, zero | 0 → 0 | N/A | N/A | N/A |

Verified solves increase 608 → 609, plus the same one unverified `ball_mk4_15`; limits decrease 1,000 → 999. All 3,218 recorded classifications, retained scalars and process outcomes reconcile. No finish is lost or borderline, and there is no new wrong/error class or kill. Each arm has 1,605 normal zero-return records and the same four return-code−9 killed limited cases: `acopf_caseactivsg70k_qcqp`, `autocorr_bern30-30`, `watercontamination0202` and `watercontamination0303`. The first retains a parsed time-limit status; the other three have no parsed status. Existing large-bound warnings and dense-LP cap fallback tails remain recorded without being relabeled new errors. `ball_mk4_15` reports infeasible in both arms, but its reference primal is absent and its finite reference dual is `58.828859`; those references do not confirm infeasibility. Scalar/reference checks are not a new original-point or global solver-correctness proof.

The sole clear gained finish, `maxcsp-geo50-20-d4-75-36`, changes from a BASE limit without incumbent/bound, 61.248663177 seconds and zero nodes, to a reference-solved result at 44.728398882 seconds and one node, objective `0.0`, bound `−1.007105427357608e−12`. It lies outside the empty cohort and remains in full totals. Both prospectively scheduled unchanged-source 24-worker baseline controls also finish it with the same reported optimal status, objective, bound and one node. The three used measurements are listed chronologically:

| Role | Run | MAXCSP actual wall, seconds |
| --- | --- | ---: |
| First unchanged-source control CAND | [40644002760](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40644002760) | 44.670272084 |
| Second unchanged-source control CAND | [40771856920](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40771856920) | 44.721387898 |
| Finite-log feature CAND | [40777038152](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40777038152) | 44.728398882 |

The controls weaken that finish as evidence for enabling finite-log without proving zero feature effect, nonactivation, identical execution or a timing cause. The actual BASE from `40616068911` and the two fresh control CAND arms count once each; their shared cached BASE copies do not add observations, and the feature CAND is not another baseline replicate. Administrative recovery `40655812264` recovered the first control's original files after upload failure and adds zero solver measurements or control slots. Historical 48-worker self `40441271447` remains separate.

All 999 paired limits are retained, including 957 with known feasible references:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With a parsed incumbent | 564 | 562 |
| Mean final gap | 0.818454774004 | 0.818620055111 |
| Mean primal gap | 0.463066207814 | 0.463783545016 |
| Mean dual gap | 0.700763295198 | 0.699809973217 |

Incumbents improve on eight cases and worsen on four; bounds strengthen on 52 and weaken on 35. The four worse incumbents and 35 weaker bounds have no overlap, giving 39 distinct directional adverse cases. Every paired row, reference, finite/missing flag, gap, node and process field remains in the full audit. The dual mean improves, while final and primal means worsen and two fewer cases have incumbents. Individual losses remain explicit:

| Worse incumbent | BASE → CAND |
| --- | ---: |
| `kan_r3_h1_n4` | 26.75165269993721 → missing |
| `ndcc16persp` | 135.248555584 → missing |
| `sfacloc1_3_80` | 8.532742949476514 → 8.77202191785124 |
| `sfacloc1_4_80` | 11.249390697207176 → missing |

The three lost-incumbent cases retain finite lower bounds, including zero on `sfacloc1_4_80`; `ndcc16persp` retains `43.834080298519936`. A new incumbent on `sepasequ_complex` does not erase those three disappearances. `autocorr_bern35-35fix` is the only paired finite-bound disappearance, losing `−1479592.0000000007`. `waterno2_24` instead gains a finite near-zero bound. Thirty-four weaker-bound cases have known reference primals; `mpbp_33` remains without an invented one. Missing incumbents, missing bounds, finite zero and gap one remain distinct.

No precise actual-wall pair satisfies both a slowdown greater than 2× and an increase greater than five seconds. All three increases over five seconds remain visible; each is a normal limit-to-limit return with cause unknown:

| Instance | Actual wall seconds, BASE → CAND | Increase |
| --- | ---: | ---: |
| `ndcc16persp` | 62.598561104 → 86.775456185 | 24.176895081 |
| `faclay70` | 63.798411123 → 82.076927534 | 18.278516411 |
| `mpbp_07` | 60.794509189 → 66.051709107 | 5.257199918 |

`ndcc16persp` takes about 24.18 seconds longer while losing its parsed incumbent, despite retaining three nodes and the same finite bound. Matching selected counters does not establish identical execution or explain a delay. The scoring cap does not erase these costs.

The worker records no complete finite-log recognizer, activation or whole-call trace. Existing source qualification, original recognition evidence and complete scalar results expose no concrete implementation defect or supported substantial speed revision. Widening admission or resource policy without a diagnosis would be speculative. No source variant or repeat experiment is justified by these observations. The final OFF recommendation retains the valid method, observed +1 finish and every quality/cost tradeoff without a causal, global-inactivity, zero-overhead, statistical-independence, variability-distribution or combined-feature speed claim.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) records the method, result and temporal-control context. This PR remains open and unmerged; no default change is requested.
