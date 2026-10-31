This adds an optional exact solver for a complete Boolean cardinality model whose canonical minimized objective is a linear term minus a positive multiple of one squared linear form. It first checks whether an affine chord lower bound is attained. Otherwise a complete exact kinetic line-order sweep finds an optimal binary witness. Every source row and the source objective are checked exactly before returning a certified result.

The final recommendation is **OFF**, explicitly overriding the mechanical numerical ON result. The official comparison gains one clear finish without a lost finish, new wrong result, error or severe slowdown. That gain, MAXCSP, belongs to the original all-1,609 coverage superset and remains in every total. The prior unchanged-source baseline control already finishes it with the same reported status, objective, bound and node count. Together with the small full/common-finished time differences and the recorded source-recognition limits, this is insufficient evidence to enable the method. The method remains mathematically valid; this PR stays open and unmerged, with the default off.

Candidate: `efc711c59354eaa56cc56eb9a3890396a82bd999`, branch `feat/concave-cardinality`. Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. The sole candidate option is `DISCOPT_CONCAVE_CARDINALITY=1`; BASE options are empty. No native code or dependency changes are included.

The recognized source has at most 70 scalar full-domain Boolean variables and eight full, unweighted linear cardinality rows defining an allowed count interval. Its entire normalized objective must reconstruct exactly as `constant + a'x - A*(t'x)^2`, with `A > 0`. Signed weights, identical lines, simultaneous crossings, count endpoints and sign-normalized maximization are supported. Extra rows, builder payloads, foreign variables, unsupported or hidden domains and exhausted work, arithmetic or time limits decline without changing the model. Alternative engines, callbacks, explicit engine options, warm starts and disabled presolve retain ordinary dispatch; the disabled feature path only reads its switch.

The conjugate identity reduces each fixed-count linearized problem to its smallest affine scores. Rational pair crossings and simultaneous tied-score blocks are handled exactly, updating only affected prefixes. The sweep uses `O(n^2 log n)` arithmetic work plus rational bit cost. A partial sweep cannot certify optimality. The fixed caps include 5,000 terms, one million work units, 256-bit rationals, factor depth 16 and a one-second optional budget. Equal primal/dual endpoints require exact source attainment, binary64-representable output and objective magnitude below the public certificate threshold `1e29`, with bound provenance `exact_search`. The retained source diagonal convention can refuse equivalent Boolean representations. The full proof, source contract, chord-attainment condition and tie argument are in [docs/dev/concave-cardinality.md](https://github.com/sergey-gusev94/discopt-dev/blob/efc711c59354eaa56cc56eb9a3890396a82bd999/docs/dev/concave-cardinality.md).

Local qualification at this exact source passed:

- All 45 focused feature/provenance tests, with 63 deselected, including complete-model exhaustive checks and a separate interval-sorting oracle; new-file lint and `git diff --check` passed. The environment's missing pytest-timeout plugin produced its existing configuration warning.
- Six constructed NL targets through `Model.solve` certified exact optima at zero nodes, covering minimization, maximization, count intervals, chord attainment and kinetic fallback. The 70-variable chord and kinetic objectives are −41,427 and −35,000,483; the latter has an independent strict-dominance witness proof. These are local correctness and activation evidence, not official-set timing evidence.
- Two baseline and two candidate-OFF repetitions on each of `rank4-min`, `nvs01`, `nvs02` and `ex4_1_1` matched status, objective, bound, nodes and route. They used deterministic mode, concurrent cross disabled, one thread, a 20-node limit and nonbinding 600-second time limit. Existing node batching reported 31 nodes on `nvs02` in every arm. Activations and all 16 off-checks were repeated at the final reviewed source after the certificate-range correction; they support no timing claim.
- Two independent complete mathematics/code reviews accepted this exact commit, including GPT gpt-6.1-sol. GPT's separate checks covered 420 exact kernel cases, 218 complete source models and eight larger 35–70-coordinate interval-oracle cases. The second review independently checked 400 kernel models and 180 complete source models, then replayed the six NL activations and 16 off-checks.

The pre-run `affected.txt` and coverage-superset list contain all 1,609 full-set names, fixed before outcomes. This is an outcome-independent coverage superset for recognition costs and potentially reachable normalized structure, not an admission or activation list. The separate source census screened all 1,609 actual NL headers without a type filter, loaded the 290 files meeting the 1–70-column and 1–8-row dimensions, and recognized zero original models without exhausting a census budget. Its empty `source-affected.txt` is separate evidence; it does not make the prospective cohort empty or prove global runtime inactivity.

The completed [decision run 40750817118](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40750817118) used harness `255831890a6a446257916e8f9e2df039976a9456`, all 1,609 instances, 60 seconds, 24 workers, automatic CPU placement (`cpus:null`) and 16,000 MB. Its actual cached BASE is the original BASE arm of run `40616068911`; all 1,609 BASE raw objects and CSV/reference fields match that origin exactly. Reusing it does not add independent baseline observations. Historical 48-worker self-comparison `40441271447` is separate from this actual 24-worker BASE and is not matching-profile noise evidence.

Scores use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean. Full-set and prospective-coverage metrics are identical by construction and describe the same observations:

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full set / original coverage, 1,609 | 609 → 610 | 21.998782874117 → 21.985951207912 | 0.999416710175 | 0.998726567101 over 609 |

Verified solves increase 608 → 609, plus the same one unverified `ball_mk4_15`; its infeasibility is not confirmed by the external reference. Limits decrease 1,000 → 999. All 3,218 raw classifications, retained scalars and process records reconcile. There are no lost or borderline completion flips, new wrong/error classes or new kills. Each arm retains the same four hard-killed limited cases: `acopf_caseactivsg70k_qcqp`, `autocorr_bern30-30`, `watercontamination0202` and `watercontamination0303`.

The sole clear gained finish, `maxcsp-geo50-20-d4-75-36`, changes from a BASE limit with no incumbent/bound, 61.248663177 seconds and zero nodes, to a reference-solved result at 44.673016232 seconds and one node, objective `0.0`, bound `−1.007105427357608e−12`. It remains within the declared coverage. The earlier prospectively scheduled [unchanged-source control 40644002760](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40644002760), using baseline874 with empty options and the same nominal 24-worker/automatic profile and cached BASE, also finishes it at 44.670272084 seconds with the same reported status, objective, bound and nodes. This weakens the finish as evidence for enabling concave-cardinality without proving zero feature effect, identical whole execution or a timing cause. Administrative recovery run `40655812264` recovered the original control files after an upload failure; it adds zero solver measurements or control slots.

All 999 paired limits are retained, including 957 with a known feasible reference:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With an incumbent | 564 | 564 |
| Mean final gap | 0.818454774004 | 0.817998094517 |
| Mean primal gap | 0.463066207814 | 0.462250426958 |
| Mean dual gap | 0.700763295198 | 0.700333222985 |

Incumbents improve on eight cases and worsen on four; bounds strengthen on 48 and weaken on 33. The four worse incumbents and 33 weaker bounds overlap on `oil`, giving 36 distinct directional adverse cases. The full audit retains every row, reference, finite/missing flag, gap, node and process field. Mean gaps improve slightly, while these individual losses remain:

| Worse incumbent | BASE → CAND |
| --- | ---: |
| `oil` | −0.8513762064704307 → missing |
| `sfacloc1_2_80` | 12.752063087923302 → 13.088425403349941 |
| `sfacloc1_3_80` | 8.532742949476514 → 8.77202191785124 |
| `sfacloc1_4_80` | 11.249390697207176 → missing |

`oil` also weakens its finite lower bound from `−2.5893423947313665` to `−3.087863889466069`. `sfacloc1_4_80` retains its finite zero bound while losing its incumbent. `netmod_dol2` loses lower bound `−0.6437334645568985`, and `autocorr_bern35-35fix` also loses a finite lower bound. In contrast, `netmod_dol1` weakens a finite bound from `−0.7806734883745805` to `−0.8333333333350539`. All 33 worse-bound cases have known reference primals. Missing values, finite zero and reference gap one remain distinct; no mean implies uniform quality improvement.

No precise actual-wall pair satisfies both a slowdown greater than 2× and an increase greater than five seconds. All five increases over five seconds remain visible; each is a normal limit-to-limit return with cause unknown:

| Instance | Actual wall seconds, BASE → CAND | Increase |
| --- | ---: | ---: |
| `squfl030-150` | 60.892963888 → 83.933728188 | 23.040764300 |
| `faclay70` | 63.798411123 → 82.369922571 | 18.571511448 |
| `edgecross24-057` | 60.794270274 → 75.911358345 | 15.117088071 |
| `crudeoil_li06` | 60.600055967 → 67.158370093 | 6.558314126 |
| `mpbp_07` | 60.794509189 → 66.152373779 | 5.357864590 |

The bounded source follow-up examines the only recorded quadratic Boolean count candidate, `cardqp_iqp`. Three strictly positive offdiagonal coefficients violate the necessary triangle-sign identity for a negative rank-one square. Moving or adding Boolean diagonal terms with compensating linear changes leaves those coefficients unchanged, so changing the diagonal convention alone cannot remove this recognition barrier. Independent readers checked that limited conclusion. It does not exclude other fixed-count-slice reformulations or all later normalized/copied/internal representations.

The raw schema contains no concave-cardinality scan, activation or complete route counters. Zero original admissions do not prove absence of import, recognition or internal-model work, nor zero overhead. No concrete implementation defect or justified material speed revision was exposed, so no speculative guard change, source variant or extra experiment is warranted. The final OFF recommendation preserves the valid method, observed +1 finish, all quality changes and elapsed costs without a causal, universal-inactivity, statistical-independence or combined-feature performance claim.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) records the method, measured result and control context. This PR remains open and unmerged; no default change is requested.
