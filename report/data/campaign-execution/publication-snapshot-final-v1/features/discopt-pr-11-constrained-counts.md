This adds an optional exact solver for complete ordered binary assignments with signed monotone Toeplitz pair profiles, Monge item costs and count-only affine quotas. Sorted consecutive item blocks attain the proved pair and unary lower costs at fixed counts, so complete count optimization gives an original-model optimum. Independent count bounds use ordinary dynamic programming; overlapping interval quotas use a bounded prefix-state DP that retains at most two open starting prefixes. Other coupled count rows keep complete bounded enumeration. No LP dependency is added.

The final recommendation is **OFF**, explicitly overriding the mechanical numerical ON result. The official comparison gains one clear finish without a lost finish, new wrong result, error or severe slowdown. That gain is MAXCSP, outside the original empty prospective cohort, and the prior unchanged-source baseline control already attains the same reported status, objective, bound and node count. The gain remains in full-set totals, but the small full/common-finished time differences do not provide convincing evidence to enable this method. The mathematically valid revision stays available, switched off, open and unmerged.

Candidate: `62ac2b239f6f87a777f9c692ee2725b371fd8377`, branch `feat/constrained-counts`. Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. The sole candidate option is `DISCOPT_CONSTRAINED_COUNTS=1`; BASE options are empty. Earlier `c43cedcc` qualification and declaration bytes remain historical evidence, separate from this final R204 source and its renewed reviews.

The source must be full scalar binary assignment partitions with complete nonzero group cliques, an exactly verified common monotone Toeplitz item order, Monge unary costs modulo item potentials, and a nontrivial count restriction or unary variation beyond removable item potentials. Ordinary unconstrained uniform cases retain their separate producer. Limits are 3–48 items, 2–8 groups, 512 columns, 96 rows, 16,384 terms/fanout, 100,000 audited nodes/pending frames, 400,000 cached polynomial records and six million charged work units. Parsed coefficients and stored costs are limited to 512 bits. Interval DP admits two remembered nonzero starts, 100,000 states per frontier and five million transitions; general enumeration admits 20,000 candidates. Exhaustion or an empty count set declines without publishing a partial optimum or infeasibility result.

The complete original-source DAG is audited before algebra. Topological additive-scale accumulation avoids storing every growing NL sum while retaining checks on all operands, including cancelled or zero-scaled children. Before publication, every raw DAG witness value and partial sum is checked with bounded exact rational arithmetic within the 512-bit witness cap; its row/objective roots must match polynomial replay. Original ownership, domains, every row, objective, source signatures, exact representability and the public sentinel range are rechecked. Named route/backend/search options, callbacks, decomposition, supplied starts and disabled presolve retain ordinary dispatch. The feature-off path reads only its switch and does no producer import or source work. The proof and limits are in [docs/dev/constrained-counts.md](https://github.com/sergey-gusev94/discopt-dev/blob/62ac2b239f6f87a777f9c692ee2725b371fd8377/docs/dev/constrained-counts.md).

Local qualification at the final source passed:

- All 71 feature tests, Ruff checks/formatting and `git diff --check`. Tests cover signed/maximization original-assignment oracles, overlapping interval starts, budget refusal, general fallback, long additive chains/shared DAGs, source mutation, raw-witness arithmetic, unsupported opcodes and named public/direct controls.
- Independent test-author checks of 119,260 original assignments and 74,206 count compositions. Four ordinary `Model.to_nl` targets through the actual benchmark worker, using the exact option, 60 seconds and one thread, returned exact objective equal to bound with zero nodes: 12×4 at −8, 24×4 at −303,645, 40×8 at −1,907, and signed 30×6 maximization at 389,329. The larger source exceeded the predecessor's dimensions. Three retained legacy targets also passed at final `62ac2b23`, with optima −44, −364 and −38. These establish correctness and supported activation, not official-set speed.
- Two baseline and two candidate-OFF repetitions on each of the 12×4 target, `nvs01`, `nvs02` and `ex4_1_1` matched all 16 records in status, objective, bound, nodes, route and feature statistics. Settings were deterministic mode, concurrent cross disabled, one thread, one node and a nonbinding 600-second limit. An interrupted larger off-check remains prefix evidence only, with no clean-check or timing credit.
- The feature-off smoke suite passed 4,051 tests with 50 skips, and all 19 adversarial cases passed. Those runs began at `76f47aa6`; the successor's optional raw-witness producer correction, tests and documentation leave the executed ordinary `solver.py`/hook bytes unchanged. Final 71-test, source/raw-DAG oracle and actual-worker evidence covers exact `62ac2b23`. This is not a claim that one full broad suite ran at the final Git SHA.
- Both fresh whole-code/mathematical reviewers, including GPT gpt-6.1-sol, approved exact `62ac2b23`. Their independent checks include complete original-assignment/count-composition oracles and raw-DAG comparisons; predecessor approvals are not substituted for these final receipts.

The original prospective affected file is deliberately empty. It remains empty after measurement: affected geometric means, common-finished ratios and subgroup noise are N/A, not zero or one. The mandatory full 1,609-instance comparison is the execution scope, not a replacement prospective cohort. The existing R204 census parsed 484 sources, skipped 1,125 headers and admitted none, with no reader errors. That recognition evidence does not prove global runtime inactivity or zero overhead.

The completed [decision run 40757300992](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40757300992) used harness `255831890a6a446257916e8f9e2df039976a9456`, all 1,609 instances, 60 seconds, 24 workers, automatic placement (`cpus:null`) and 16,000 MB. Its actual comparison BASE is the original BASE arm of run `40616068911`; all 1,609 BASE raw objects and CSV/reference fields match that origin exactly. Cached copies count as one observation. The old 48-worker self-comparison `40441271447` remains historical context, separate from this actual 24-worker BASE and not a matching-profile noise estimate.

Scores use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 609 → 610 | 21.998782874117 → 21.985887186434 | 0.999413799947 | 0.998714905009 over 609 |
| Original prospective cohort, zero | 0 → 0 | N/A | N/A | N/A |

Verified solves increase 608 → 609, plus the same one unverified `ball_mk4_15`; external references do not confirm its reported infeasibility. Limits decrease 1,000 → 999. All 3,218 raw classifications, retained scalars and process records reconcile. There are no lost or borderline completion flips, new wrong/error classes or new kills. Each arm retains the same four hard-killed limited cases: `acopf_caseactivsg70k_qcqp`, `autocorr_bern30-30`, `watercontamination0202` and `watercontamination0303`.

The sole clear gained finish, `maxcsp-geo50-20-d4-75-36`, changes from a BASE limit without incumbent/bound, 61.248663177 seconds and zero nodes, to a reference-solved result at 44.724266921 seconds and one node, objective `0.0`, bound `−1.007105427357608e−12`. It lies outside the empty cohort and remains in full-set totals. Earlier prospectively scheduled [unchanged-source control 40644002760](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40644002760), using baseline874 with empty options, the same nominal 24-worker/automatic profile and the same cached BASE, already finishes it at 44.670272084 seconds with the same reported status, objective, bound and nodes. This is descriptive control context, not a unique activation signal, proof of zero effect or a timing-cause claim. Administrative recovery `40655812264` recovered the original control files after an upload failure and adds zero solver measurements or control slots.

All 999 paired limits are retained, including 957 with a known feasible reference:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With a parsed incumbent | 564 | 563 |
| Mean final gap | 0.818454774004 | 0.818472219079 |
| Mean primal gap | 0.463066207814 | 0.462363177728 |
| Mean dual gap | 0.700763295198 | 0.701664542444 |

Incumbents improve on seven cases and worsen on four; bounds strengthen on 46 and weaken on 44. The four worse incumbents and 44 weaker bounds overlap on `oil`, giving 47 distinct directional adverse cases. The full audit retains every paired row, reference, finite/missing flag, gap, node and process field. The primal mean improves, while final and dual means worsen and one fewer case has an incumbent. Individual losses remain explicit:

| Worse incumbent | BASE → CAND |
| --- | ---: |
| `kan_r3_h1_n4` | 26.75165269993721 → missing |
| `oil` | −0.8513762064704307 → missing |
| `sfacloc1_3_80` | 8.532742949476514 → 8.77202191785124 |
| `sfacloc1_4_80` | 11.249390697207176 → missing |

`kan_r3_h1_n4` retains finite bound `−638.7879923966082`; `sfacloc1_4_80` retains a finite zero bound. `oil` also weakens its finite lower bound from `−2.5893423947313665` to `−3.087863889466069`. New incumbents on `autocorr_bern40-20` and `watertreatnd_flow` do not erase the three disappearances. `autocorr_bern35-35fix` loses finite bound `−1479592.0000000007`; `netmod_dol2` loses finite bound `−0.6437334645568985` while improving its incumbent from `−0.3625069741631678` to `−0.5325888140587974`. Forty-three weaker-bound cases have known reference primals; `mpbp_33` is retained without inventing one. Missing values, finite zero and gap one remain distinct.

No precise actual-wall pair satisfies both a slowdown greater than 2× and an increase greater than five seconds. All three increases over five seconds remain visible; each is a normal limit-to-limit return with cause unknown:

| Instance | Actual wall seconds, BASE → CAND | Increase |
| --- | ---: | ---: |
| `faclay70` | 63.798411123 → 80.224089726 | 16.425678603 |
| `crudeoil_li06` | 60.600055967 → 66.851601379 | 6.251545412 |
| `mpbp_07` | 60.794509189 → 66.102002063 | 5.307492874 |

A separate bounded literal-only diagnosis examined the three original census records first refused by the source-node allowance. Each also fails a necessary structural condition: `color_lab2_4x0` has no permitted rectangular dimensions; `color_lab6b_4x20` has a 235-column quadratic component where a group may have at most 48; and `qap` has no original item-assignment row with at most eight choices. Raising the node allowance alone cannot admit these original sources. Their recorded first refusals remain unchanged. This does not exclude other reformulations, copied/internal runtime routes or all possible improvements, and it does not justify a speculative cap change.

The raw schema has no complete feature scan, activation or route trace. No concrete implementation defect or justified material speed revision was found, so no source variant or additional measurement is warranted. The final OFF recommendation preserves the valid method, observed +1 finish and every adverse quality/cost observation without a causal, global-inactivity, zero-overhead, statistical-independence or combined-feature performance claim.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) records the method, measured result and control context. This PR remains open and unmerged; no default change is requested.
