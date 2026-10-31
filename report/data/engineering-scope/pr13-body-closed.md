Closed as **not planned** at the user’s request: this solver engineering development is outside the main mathematical report. Its complete method, local qualification, measurements, adverse outcomes and provenance are preserved in the separate [engineering archive PDF](https://github.com/sergey-gusev94/minlp-bench/blob/b805dce7c6311e8017d798ff6f68e77180af4be4/report/engineering.pdf) and [LaTeX source](https://github.com/sergey-gusev94/minlp-bench/blob/b805dce7c6311e8017d798ff6f68e77180af4be4/report/engineering.tex).

The original performance recommendation below remains historical evidence; scope exclusion does not change it or assert invalid mathematics or incorrect implementation. Nothing was merged and runtime defaults remain unchanged. The branch `feat/lp-unused-prework` and archival tag `rejected/lp-unused-prework` retain measured source `d5fb5860f7352f14b4188de854523091c83e4589`.

---

Historical implementation and performance description (before scope exclusion):

This skips unused primal-seed preparation before the default HiGHS LP return. On the admitted route, the generic QUBO and trivial-primal blocks only construct a local `initial_point` that the LP consumer never reads. Omitting them leaves the extracted LP, HiGHS options, original-model verification and certificate checks unchanged.

The final recommendation is **OFF**, explicitly overriding the mechanical numerical ON result. The full comparison gains one clear finish without a lost finish, new wrong result, error or severe slowdown. That gain is MAXCSP, within the original all-1,609 conservative coverage, and both unchanged-source 24-worker controls also finish it with the same reported status, objective, bound and node count. The gain remains in full and coverage totals. The small full/common-finished timing changes do not establish a convincing solver-speed benefit. This valid revision stays available, switched off, open and unmerged.

Candidate: `d5fb5860f7352f14b4188de854523091c83e4589`, branch `feat/lp-unused-prework`. Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. The sole candidate option is `DISCOPT_LP_UNUSED_PREWORK=1`; BASE options are empty. An explicit `SolverTuning(lp_unused_prework=...)` takes precedence over the environment switch. The new field is keyword-only, preserving existing positional constructor parameters. This PR changes no native code.

The guard applies at the existing post-normalization/presolve dispatch point: default solver selection, resolved HiGHS backend, a pure continuous model currently classified as LP, and no lazy-constraint or incumbent-feasibility callback. Explicit solver routes, native LPs, QPs, MILPs and feasibility-callback solves retain their preparation. Existing route validation and callback warnings remain in place. With the switch off, the predicate short-circuits after reading it.

The dependency argument is narrow: `_solve_lp_highs(model, t_start, time_limit)` does not read `initial_point`, and the omitted blocks write only that local variable and temporary values. Removing them therefore preserves LP data and numerical proof checks under nonbinding budgets. Saved preparation time can leave more time for the LP solve; it does not imply identical time-limited outcomes. No objective, bound or domain formula is introduced. Baseline #1712 already caches variable offsets and skips LP convexity work, so those earlier improvements and archived speed gains are not part of this candidate. Trivial-primal preparation is already off under the measured defaults; the remaining eligible saving is mainly QUBO gate/import work. Tests that enable trivial-primal work exercise the full elimination contract, not additional default-run savings.

Local qualification at the exact source passed:

- Eight focused tests passed and one existing optional-JAX module was skipped. Expected warnings concerned the callback route and unavailable pytest-timeout configuration plugin. Tests cover switch/tuning precedence, positional compatibility, actual omitted work, bitwise-identical complete CSC LP standard forms, verified results, and preserved native/QP/feasibility-callback routes. `git diff --check` passed.
- A constructed exported/re-read NL LP has analytic optimum `(2,4,0)` and objective −14. With the exact option it returns verified HiGHS LP optimal, objective `−14.0`, bound `−14.000000000015`, zero nodes and zero entries to either seed gate. With the feature off, both gates are entered once. This confirms supported activation and the dependency contract, not official-library activation or timing.
- Two baseline and two candidate-OFF repetitions on each of `lp-target`, `nvs01`, `nvs02` and `ex4_1_1` matched status, objective, bound, nodes, route and seed-gate counts: 16 observations in total. They used deterministic mode, concurrent cross disabled, one thread, 20 nodes and a nonbinding 600-second limit. Existing node batching reports 31 nodes on `nvs02` in every arm. No local timing claim follows.
- Two independent whole-code reviews, including GPT gpt-6.1-sol, accepted this exact commit and the keyword-only compatibility correction. Existing source qualification is retained; the performance assessment does not reopen source review or introduce a new experiment.

The original `affected.txt` contains all 1,609 full-set names, fixed before outcomes as a conservative superset of possible post-presolve LP dispatch. It is coverage, not admission or activation. Its metrics equal the full-set metrics by construction and provide no independent second observation. The separate original-source LP list is empty. That zero count does not exclude LP dispatch after normalization, objective lowering or presolve, and it does not establish global inactivity or zero overhead. No official runtime activation is confirmed by the available worker trace.

The completed [decision run 40788712132](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40788712132) used harness `255831890a6a446257916e8f9e2df039976a9456`, all 1,609 instances, 60 seconds, 24 workers, automatic placement (`cpus:null`), 16,000 MB and no fresh BASE. All BASE raw objects/lines and CSV/reference fields match the actual BASE arm of run `40616068911` exactly. Cached copies count as one baseline observation. Historical 48-worker self-comparison `40441271447` remains separate from this actual 24-worker BASE and is not a matching-profile variation estimate. Earlier planned 48-worker prose is qualification history, not the measured profile.

Official scores use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean; precise-wall auxiliary scores remain separate.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full set / original coverage, 1,609 | 609 → 610 | 21.998782874117 → 21.993897923887 | 0.999777944523 | 0.999885807256 over 609 |

Verified solves increase 608 → 609, plus the same one unverified `ball_mk4_15`; limits decrease 1,000 → 999. All 3,218 recorded classifications, retained scalars and process outcomes reconcile. There are no lost or borderline completion flips, new wrong/error classes or new kills. Both arms retain the same four return-code−9 killed limited cases: `acopf_caseactivsg70k_qcqp`, `autocorr_bern30-30`, `watercontamination0202` and `watercontamination0303`. The first retains a parsed time-limit status; the other three have no parsed status. Existing large-bound warnings and dense-LP fallback messages are not relabeled new errors. `ball_mk4_15` reports infeasible in both arms, but its reference primal is absent and its finite reference dual `58.828859` does not confirm infeasibility. Scalar/reference consistency is not a new original-point or global solver-correctness proof.

The sole clear gained finish, `maxcsp-geo50-20-d4-75-36`, changes from a BASE limit without incumbent/bound, 61.248663177 seconds and zero nodes, to a reference-solved result at 44.773625102 seconds and one node, objective `0.0`, bound `−1.007105427357608e−12`. It remains within full coverage. Both prospectively scheduled unchanged-source controls reach the same reported optimal status, objective, bound and one node. Used measurements are listed chronologically:

| Role | Run | MAXCSP actual wall, seconds |
| --- | --- | ---: |
| First unchanged-source control CAND | [40644002760](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40644002760) | 44.670272084 |
| Second unchanged-source control CAND | [40771856920](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40771856920) | 44.721387898 |
| LP-unused-prework feature CAND | [40788712132](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40788712132) | 44.773625102 |

This control context weakens that finish as evidence for enabling the feature without proving zero effect, nonactivation, identical execution or a timing cause. The actual BASE and two fresh control CAND arms count once each; repeated cached BASE copies do not add observations, and the feature CAND is not another baseline replicate. Administrative recovery `40655812264` recovered the first control's original files after upload failure and adds zero solver measurements or control slots.

All 999 paired limits are retained, including 957 with known feasible references:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With a parsed incumbent | 564 | 560 |
| Mean final gap | 0.818454774004 | 0.818793315082 |
| Mean primal gap | 0.463066207814 | 0.465510424110 |
| Mean dual gap | 0.700763295198 | 0.699951059868 |

Incumbents improve on four cases and worsen on five; bounds strengthen on 40 and weaken on 31. The five worse incumbents and 31 weaker bounds overlap on `oil`, giving 35 distinct directional adverse cases. Every paired row, reference, finite/missing flag, gap, node and process field remains in the full audit. The dual mean improves, while final and primal means worsen. Four parsed incumbents disappear and none appears, explaining 564 → 560:

| Worse incumbent | BASE → CAND |
| --- | ---: |
| `kan_r3_h1_n4` | 26.75165269993721 → missing |
| `oil` | −0.8513762064704307 → missing |
| `p_ball_30b_10p_2d_m` | 56.185778425830684 → missing |
| `sfacloc1_3_80` | 8.532742949476514 → 8.77202191785124 |
| `sfacloc1_4_80` | 11.249390697207176 → missing |

The lost-incumbent cases retain finite lower bounds, including zero on `sfacloc1_4_80`; `oil` also has a weaker finite bound. No paired finite bound disappears. `autocorr_bern50-38` gains a finite bound `−8708688.000000006` from a missing bound. Missing incumbents, missing bounds, finite zero and gap one remain distinct, including rows without known reference primals. Mean improvement is not uniform quality improvement.

No precise actual-wall pair satisfies both a slowdown greater than 2× and an increase greater than five seconds. Both increases over five seconds remain visible; each is a normal limit-to-limit return with unchanged parsed bound and node count:

| Instance | Actual wall seconds, BASE → CAND | Increase |
| --- | ---: | ---: |
| `edgecross24-057` | 60.794270274 → 75.861642962 | 15.067372688 |
| `mpbp_07` | 60.794509189 → 65.951308794 | 5.156799605 |

Similar elapsed costs occur in the unchanged-source second control, without explaining their cause or proving absent feature overhead. Matching selected counters does not establish identical execution, and the scoring cap does not erase these costs.

The worker has no complete LP-route reachability, guard-activation or whole-call trace. Existing qualification and new scalar results expose no concrete implementation defect or supported substantial speed revision; individual timing and quality causes remain unknown. No speculative source variant, widened route policy or repeat experiment is justified. The final OFF recommendation retains the valid dependency argument, observed +1 finish and every quality/cost tradeoff without a causal, global-inactivity, zero-overhead, statistical-independence, variability-distribution or combined-feature speed claim.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) records the method, result and temporal-control context. This PR remains open and unmerged; no default change is requested.
