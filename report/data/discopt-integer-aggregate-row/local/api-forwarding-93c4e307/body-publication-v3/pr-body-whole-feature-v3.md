Add default-off affine cuts for a quadratic constraint that depends on one weighted integer aggregate. Exact rational recognition identifies a rank-one quadratic form with an aligned linear term, writes its supported side as `a*t^2 + b*t + c <= 0` with `a > 0` and integer `t = w^T*x`, and derives necessary integer endpoints using an exact integer square root. For example, `(x + 2*y - 3)^2 <= 2` implies `2 <= x + 2*y <= 4` for integer `x,y`. The solver adds that affine interval and retains the original nonlinear row, every other constraint, all variables and the objective. It publishes no independent incumbent or objective bound.

Current source is `93c4e3070c02f75ccd2cb9a5f4b3563e9b8629b5` on `feat/integer-aggregate-row`, based on frozen Discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Enable it with `DISCOPT_INTEGER_AGGREGATE_ROW=1`; the default remains off. **The accepted recommendation remains OFF.** This PR remains open and unmerged. The measured feature result belongs to predecessor `32625d85c40617f7976871ee53bfb7a08f90db8b`; the current API correction is locally qualified and has an independently accepted experiment-impact exemption, described below.

## Implementation and scope

Public `Model.solve` and direct `solve_model` apply the pass within the existing model-ownership scope, which restores source state on return or exception. Enabled preprocessing is charged to the time limit; diagnostics lacking original-row attribution are withheld when cuts are added. Explicit `presolve=False`, warm-start/sensitivity requests and nested calls on the same active model keep the ordinary path. Unsupported syntax, forms without exact rank-one/linear alignment, excessive work/size/depth/arithmetic bits or endpoints that cannot be exported exactly decline. Recognition uses declared integer coordinates, at most 128 participating variables and bounded exact rational arithmetic. Other model structure is unrestricted because each added interval is an implication of its retained source row.

The current source also preserves a caller's named custom `highs_options` on a direct full-prefix call. Previously, canonical argument binding could turn that keyword into a positional argument before the existing HiGHS scope read it, bypassing validation and option application even when no cut was found. The correction only handles an original non-None keyword that binding would hide: it copies the binding and forwards the option explicitly by keyword. It leaves the original request/binding intact, keeps the previous forwarding expression for all other calls, and changes no mathematical rule, ownership, budget or cut export.

The prospective affected declaration remains the fixed **848-instance nonlinear/integer NL-header exposure screen**, including recognition refusals and overhead. It is an outcome-independent conservative superset, not an activation list. The source-only census read all 848 original models without solving and found zero recognized rows and zero parser errors. That does not exclude recognition on later distinct internal models, import/recognition costs or other enabled overhead. The canonical `affected.txt`/`affected.json`, census and complete affected-instance tables remain in the [campaign report and provenance](https://github.com/sergey-gusev94/minlp-bench/pull/1); no case was removed because of its outcome.

## Current local qualification

- All **33 committed tests pass**, including 120 exact row-oracle models over 121 integer points each, retained equality/side constraints, public/direct entry, ownership and refusal boundaries. Six new cases check actual HiGHS route output for full-prefix, sparse direct and `Model.solve` calls; reserved-option rejection with the feature on/off; actual option scope, trailing arguments and caller-state preservation. Those cases reproduced three failures and three passing controls on the retained predecessor source.
- Three constructed NL targets with the exact feature switch each add one interval and solve to independently computed objectives **8, 17 and -18**.
- Baseline and feature-off are each repeated twice on `nvs04`, `gear`, `autocorr_bern20-03` and `nvs09`: all **16 records** match status, objective, bound and nodes. Settings use deterministic mode, one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, `max_nodes=1` and a nonbinding 1000-second time limit. Local runs make no timing claim.
- Targeted Ruff checks, formatting and `git diff --check` pass. Two fresh independent whole-feature reviews, including GPT `gpt-6.1-sol`, approve exact current source `93c4e307` and independently accept the source-bound exemption. The source, tests, commands, logs and receipts are preserved in the portable qualification packet.

Commands run from `/home/sgusev/worktrees/minlp-discopt-integer-aggregate-row` (the runner performs both activation and repeated OFF checks):

```sh
PYTHONPATH=python OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_integer_aggregate_row.py
python3 /home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-callshape-impact/pr20-fix/run_local.py
```

## Measurement and accepted OFF decision

[Feature run 40623523333](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40623523333) measured **32625d85**, not the current corrected head: full 1,609 instances, 60 seconds, 24 workers, automatic CPU placement, 16,000 MB, harness `255831890a6a446257916e8f9e2df039976a9456`, empty base options and only `DISCOPT_INTEGER_AGGREGATE_ROW=1` for the candidate. All 1,609 actual BASE records match the matching-profile cached BASE from `40616068911`. The 48-worker pinned self-comparison `40441271447` remains historical context, not this comparison's BASE or a matching-profile noise estimate.

Ratios use one-second shifted geometric means of CSV-rounded times, with unfinished cases charged at 60 seconds. Actual wall overruns are retained separately.

| Scope | Finished, BASE → feature | All-instance time ratio | Common-finished time ratio |
| --- | ---: | ---: | ---: |
| Full 1,609 | 609 → 612 | 1.008879 | 1.029517 over 609 |
| Fixed 848 exposure screen | 268 → 270 | 1.002401 | 1.009084 over 268 |

Verified solves rise 608→611 on full and 267→269 in the screen. Both finish totals include the same unverified `ball_mk4_15`: both arms report infeasibility, while its reference has no primal and a finite dual, so it is not upgraded to verified. All 3,218 raw classifications match the measured checker. There are no lost finishes, wrong/error classes, new hard kills or actual-wall slowdowns exceeding both 2× and five seconds. The same four hard kills occur in each arm: `autocorr_bern30-30`, `watercontamination0303`, `acopf_caseactivsg70k_qcqp` and `watercontamination0202`.

| Gained instance | In screen | Actual seconds, BASE → feature | Nodes, BASE → feature | Interpretation |
| --- | --- | ---: | ---: | --- |
| `maxcsp-geo50-20-d4-75-36` | no | 61.248663 → 44.873690 | 0 → 1 | sole clear gain |
| `ortez` | yes | 60.494437 → 56.937089 | 117 → 113 | borderline finish |
| `util` | yes | 61.657767 → 60.392367 | 239 → 505 | borderline finish, beyond the soft limit |

All three gains remain recorded. MAXCSP reports objective 0 and a near-zero bound. Ortez keeps incumbent -9532.039052964714 while closing its gap; util improves its incumbent to 999.5787503299025. The two borderline cases are not presented as identical search shifted in time.

[Temporal control 40644002760](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40644002760) compares unchanged baseline **8740242d with itself**, using empty options, the same 24-worker/full60 profile and the same cached BASE origin. It finishes 609→610 with full/common ratios 0.999074/0.997624; the 848 screen remains 268→268. MAXCSP also finishes there in 44.670272 seconds with the feature run's reported objective, bound and nodes. Ortez and util remain limited, so this control does not erase their observations. The control is descriptive temporal context, not simultaneous arms, a universal noise estimate, a causal explanation or proof of global feature inactivity. Copies of the shared cached BASE count as one observation.

The control's benchmark step succeeded but artifact upload failed. [Administrative recovery 40655812264](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40655812264) recovered and hashed the original five files without executing benchmark, solver, build or cache code. It adds no measurement; the used control remains 40644002760.

Quality is mixed across 997 paired limits, 955 with a reference feasible value. Incumbents are available on 562→561 cases: seven improve and five worsen, including loss of the `st_e35` incumbent. The other worse-incumbent cases are `kan_r3_h1_n4`, `kissing2`, `sfacloc1_2_80` and `sfacloc1_3_80`. Bounds improve on 88 and weaken on 46; the union contains 50 adverse cases. Mean final gap improves 0.820092→0.819544 and dual gap 0.702227→0.700889, while primal gap worsens 0.464035→0.464336. `netmod_dol2` loses its finite lower bound; `ex1252` weakens to finite zero, and `autocorr_bern35-26`/`autocorr_bern35-35fix` lose bounds. A gap of one is not treated as proof of absence. The control's separate 38 adverse cases are retained and are not pooled with the feature's 50.

Costs remain despite the absence of a slowdown meeting both severe thresholds. Actual elapsed time rises on `gastrans582_cold17_95` from 60.643671 to 90.592149 seconds, `ghg_3veh` 63.798731→80.976322, `elec200` 61.400754→77.467873, `acopf_case13659pegase_qcqp` 74.465246→84.228276, `watertreatnd_flow` 61.841850→68.612139 and `portfol_robust100_09` 66.656656→72.869111. Among common finishes, `ex5_3_2` rises 7.223090→12.931589 seconds with the same reported objective, bound and 117 nodes; `gastrans040` improves 57.789703→31.505648 seconds. No unique cause is established for these changes.

The numerical rule recommends ON from three additional finishes and a full ratio below 1.01. The accepted engineering judgment explicitly overrides that result to **OFF**: the sole clear gain also appears in the unchanged-baseline control, the other gains are borderline, common finishes cost about 2.95% more, and primal availability/quality deteriorates. The inspected gain sources have no eligible original row, while distinct internal models and recognition/import/bookkeeping costs remain possible. No cut/call/phase telemetry, global inactivity, zero marginal cost or timing cause is inferred from the original-source census.

## API-correction exemption and provenance

The corrected 93c4e307 head is **not newly measured**. Both independent reviewers accepted that the saved benchmark setting cannot enter its new branch: the worker calls `Model.solve(time_limit=..., threads=1)` without custom HiGHS options, and internally generated default calls preserve or omit `highs_options=None`. The correction only changes an explicit non-None custom-option call that canonical binding would hide. This source-bound impact conclusion supports no repeat solely for this API correction; it is not a timing-equivalence, zero-overhead or speed-cure claim. Mathematical admission, canonical declaration and the old measurements remain unchanged.

The accepted OFF judgment is retained in `decision-root-independent-final-control1-20261028.json`, SHA256 `e900db39a047e351915261916a8d42c2306c36516af30b82d36d728e9b003a46`. The original PR body remains verbatim in the portable qualification packet as `report/data/discopt-integer-aggregate-row/local/api-forwarding-93c4e307/pr-before-publication.json`; the packet also retains the current qualification/exemption. The [campaign report provenance](https://github.com/sergey-gusev94/minlp-bench/pull/1) records the source and measurement history. Feature run 40623523333 remains bound to 32625d85; control 40644002760 remains bound to baseline 8740242d. The current API fix does not replace either observation or their reviews.

The development corpus has been seen, each arm was measured once, and the cached BASE predates the candidate. Between-run variation is not quantified by the historical self-comparison, and interactions with other features are unmeasured. Keep this feature off by default and unmerged.
