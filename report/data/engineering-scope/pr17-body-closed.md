Closed as **not planned** at the user’s request: this solver engineering development is outside the main mathematical report. Its complete method, local qualification, measurements, adverse outcomes and provenance are preserved in the separate [engineering archive PDF](https://github.com/sergey-gusev94/minlp-bench/blob/b805dce7c6311e8017d798ff6f68e77180af4be4/report/engineering.pdf) and [LaTeX source](https://github.com/sergey-gusev94/minlp-bench/blob/b805dce7c6311e8017d798ff6f68e77180af4be4/report/engineering.tex).

The original performance recommendation below remains historical evidence; scope exclusion does not change it or assert invalid mathematics or incorrect implementation. Nothing was merged and runtime defaults remain unchanged. The branch `feat/separable-refusal` and archival tag `rejected/separable-refusal` retain measured source `a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1`.

---

Historical implementation and performance description (before scope exclusion):

This adds a default-off exact guard that avoids distributing a quadratic raw term when the expanded separable-bound matcher cannot produce an accepted bound. It checks one exact four-point mixed difference and a conservative dyadic coefficient envelope. The guard publishes no bound, fixing or attaining certificate and does not change the model; the ordinary solver continues with its existing fallback.

The final recommendation is **OFF**, explicitly overriding the mechanical numerical ON result. The full comparison gains one clear finish without a lost finish, new wrong result, error or severe slowdown. That gain is MAXCSP, outside the original 313-instance footprint, and both unchanged-source 24-worker controls also finish it with the same reported status, objective, bound and node count. Finishes inside the footprint remain 148 → 148. Small timing changes, including those seen in the controls, do not establish a distinct solver-speed benefit. All three aggregate paired-limit quality means improve, and several individual results improve inside the footprint; those positive observations remain alongside the adverse cases and elapsed cost. The valid revision stays available, switched off, open and unmerged.

Candidate: `a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1`, branch `feat/separable-refusal`. Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. The sole candidate option is `DISCOPT_SEPARABLE_REFUSAL=1`; BASE options are empty. No dependencies, tuning fields, solver routes or mathematical bounds are added. The disabled path reads its switch without importing the optional capture module.

For quadratic `f` and disjointly supported vectors `a,b`, the mixed difference `f(a+b)-f(a)-f(b)+f(0)` equals `a^T H b`. The guard uses zero/one entries on even/odd registered-variable indices. A nonzero exact result proves a surviving mixed coefficient; a zero result is inconclusive. Source capture admits only owned scalar variables, finite dyadic constants, additive operations, multiplication, negation, powers zero through two and division by literal signed powers of two, with syntactic degree at most two. Children are validated before cancellation, cycles are rejected and shared nodes are memoized. Four exact signed-integer value lanes and an absolute coefficient envelope `N/2^d`, with `N < 2^53` and `d <= 900`, ensure the existing folding/distribution cannot round away the witness. Zero subexpressions retain a computational envelope.

The hook runs only after exact-univariate recognition fails and only in `expand_powers` mode. Under the admitted grammar, a surviving mixed quadratic term cannot match the affine or univariate bound routes. If the legacy traversal completes, it returns `None`; the guard can return that optional-attempt refusal earlier. Its estimated expansion must be between 4,096 and the existing distribution cap `2^20`. Above that cap the old matcher can retain an unexpanded square and validly bound it through its even-power route, so the guard must leave it alone. Earlier exact-univariate and unexpanded routes remain unchanged. Raw terms are matched separately. Capture limits are 2,048 distinct nodes, 4,096 child edges and 4,096 pending frames, checked before scheduling children; the model policy considers 32–128 registered variables. These grammar, envelope and expansion limits are part of the preservation argument.

Local qualification at this exact source passed:

- All 20 feature tests, including 60 independent exact dyadic mixed-difference checks and preservation/refusal controls; two selected existing polynomial-floor contracts passed, one was skipped and seven were deselected by repository gates. Ruff and `git diff --check` passed. The existing pytest-timeout configuration warning remains documented.
- Three constructed whole-solver cases—64 variables, 80 variables and a half-scaled 64-variable objective—each recorded three guard refusals under the exact option. The ordinary solver returned optima −4,096, −6,400 and −2,048 with original points verified. The enabled 64-variable result matched its baseline/OFF status, objective, bound and nodes. These establish the mechanism and preserved results, not official-set speed.
- Two baseline and two candidate-OFF fresh-process repetitions on each of `nvs03`, `nvs08`, `autocorr_bern20-03` and `synthetic64` matched status, objective, bound and nodes: 16 observations. All returned points passed original-model verification. Settings were deterministic mode, concurrent cross disabled, one thread, five nodes and a nonbinding 600-second limit.
- Two complete independent code/mathematical reviews, including GPT gpt-6.1-sol, accepted the final commit. They checked independent exact/legacy comparisons, accepted-bound controls, the oversized unexpanded-square route and whole-solver activation/OFF evidence. No local timing claim follows.

The original prospective footprint contains all 313 full-set models declaring 32–128 original scalar coordinates. It includes unsupported and no-refusal controls and is independent of outcomes; it is not an admission or activation list. The separate original-DAG census found zero admitted terms and six earlier additive-flattening recursion failures. Those failures remain source-recognition history, not six errors in this benchmark or repaired solves. This guard cannot repair earlier flattening or exact-univariate recursion failures. Actual callers retain the narrower grammar, coefficient and expansion checks, while all 1,609 cases remain primary for costs, quality and effects after transformations outside the original footprint. Zero original admissions do not establish runtime inactivity or zero overhead.

The completed [decision run 40796984124](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40796984124) used harness `255831890a6a446257916e8f9e2df039976a9456`, all 1,609 instances, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB and no fresh BASE. All BASE raw objects/lines and CSV/reference fields exactly match the actual BASE arm of run `40616068911`. Cached copies count as one baseline observation. Historical 48-worker self-comparison `40441271447` remains separate, not a matching-profile variation estimate. Earlier planned 48-worker prose is qualification history, not the measured profile.

Official scores use rounded CSV times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean; precise-wall auxiliary scores remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 609 → 610 | 21.998782874117 → 21.984218330807 | 0.999337938676 | 0.998468296134 over 609 |
| Original footprint, 313 | 148 → 148 | 19.991008448467 → 19.973408832081 | 0.999119623383 | 0.997898845475 over 148 |

Verified solves increase 608 → 609, plus the same one unverified `ball_mk4_15`; limits decrease 1,000 → 999. The footprint retains 148 solved and 165 limited cases in both arms. All 3,218 classifications, retained scalars and process records reconcile. There are no lost or borderline completion flips, new wrong/error classes or new kills. Both arms retain the same four return-code−9 killed limited cases: `acopf_caseactivsg70k_qcqp`, `autocorr_bern30-30`, `watercontamination0202` and `watercontamination0303`. The first retains a parsed time-limit status; the other three have no parsed status. Existing large-bound warnings and dense-LP fallback messages are not relabeled new errors. `ball_mk4_15` remains unverified infeasible: its reference primal is absent and finite reference dual `58.828859` does not confirm infeasibility. Scalar/reference agreement is not a new original-point or global solver-correctness proof.

The sole clear gained finish, `maxcsp-geo50-20-d4-75-36`, changes from a BASE limit without incumbent/bound, 61.248663177 seconds and zero nodes, to a reference-solved result at 44.773912805 seconds and one node, objective `0.0`, bound `−1.007105427357608e−12`. It lies outside the original footprint and remains in full totals. Used measurements and descriptive control context are listed chronologically:

| Role | Run | MAXCSP wall, seconds | Original-313 full/common ratios |
| --- | --- | ---: | ---: |
| First unchanged-source control CAND | [40644002760](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40644002760) | 44.670272084 | 1.000238578707 / 1.000569743259 |
| Second unchanged-source control CAND | [40771856920](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40771856920) | 44.721387898 | 0.998893639131 / 0.997359816124 |
| Separable-refusal feature CAND | [40796984124](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40796984124) | 44.773912805 | 0.999119623383 / 0.997898845475 |

Both controls reach the same reported MAXCSP optimal status, objective, bound and one node. This weakens that finish as evidence for enabling the feature without proving zero effect, nonactivation, identical execution or a timing cause. The original BASE and two fresh control CAND arms count once each; repeated cached copies add no observations, and the feature CAND is not a baseline replicate. Administrative recovery `40655812264` recovered the first control's original files after upload failure and adds zero solver measurements or control slots.

All 999 paired limits are retained, including 957 with known feasible references:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With a parsed incumbent | 564 | 563 |
| Mean final gap | 0.818454774004 | 0.817823320292 |
| Mean primal gap | 0.463066207814 | 0.462940704113 |
| Mean dual gap | 0.700763295198 | 0.699243674133 |

All three aggregate means improve. Incumbents improve on five cases and worsen on three; bounds strengthen on 41 and weaken on 40. Inside the footprint there are two better incumbents, no worse incumbent, 12 stronger bounds and nine weaker bounds. The three worse incumbents and 40 weaker bounds have no overlap, giving 43 distinct adverse cases: nine inside and 34 outside. Every paired row, original objective sense, reference, finite/missing flag, gap, node and process field remains in the full audit. Mean improvements do not erase individual losses:

| Worse incumbent, all outside 313 | BASE → CAND |
| --- | ---: |
| `kan_r3_h1_n4` | 26.75165269993721 → missing |
| `kissing2` | 106.7206492407382 → 107.84207068273729 |
| `sfacloc1_3_80` | 8.532742949476514 → 8.77202191785124 |

The only parsed-incumbent disappearance is `kan_r3_h1_n4`; none appears, explaining 564 → 563. It retains its finite lower bound; `sfacloc1_3_80` retains finite zero, while `kissing2` has no parsed bound in either arm. `gabriel09` is a **maximization** model outside the footprint: its finite **upper bound** `1211.9200000012136` becomes missing, with saved primal/dual references `116.6153329 / 134.2114367`. This is the only finite-bound disappearance. `autocorr_bern50-38`, `qap`, `rsyn0810m04m` and `waterno2_24` gain finite bounds. Missing values, finite zero and gap one remain distinct.

No precise actual-wall pair satisfies both a slowdown greater than 2× and an increase greater than five seconds. The sole increase above five seconds is `rsyn0810m04m`, outside the footprint: 60.547112626 → 66.207667676 seconds, an increase of 5.660555050 seconds. It remains a normal limited maximization result with the same incumbent `6579.902621502044`, while its missing upper bound becomes finite `13316.785157778659` and nodes fall 1,980 → 1,113. The quality improvement does not erase the elapsed cost. Selected counters do not establish identical execution or identify its cause, and the scoring cap does not hide it.

The worker has no complete activation or whole-call trace. The accepted source checks and complete scalar results expose no concrete implementation defect or supported substantial speed revision. A zero probe remains inconclusive; grammar, coefficient and expansion guards preserve existing accepted routes. No speculative grammar, expansion-cap, route change, earlier-recursion repair or repeat experiment is justified by these results. The final OFF recommendation retains the valid preservation argument, +1 finish, aggregate and within-footprint improvements, and every adverse quality/cost observation without a causal, global-inactivity, zero-overhead, statistical-independence, variability-distribution or combined-feature speed claim.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) records the method, result and temporal-control context. This PR remains open and unmerged; no default change is requested.
