SCIP can spend many branch-and-bound nodes proving a Boolean polynomial objective whose variable interactions fit a short ordered window. This adds an exact presolver that recognizes that structure, solves a complement quotient by dynamic programming, submits a checked attaining point, and tightens the continuous objective variable's implied bound. It makes no individual Boolean fixing.

The branch is `feat/boolean-lowreach`, from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The current local main-instance-only revision is `96437b4f9dcb5e05418536c51bac909112791655`, following measured revision `b056113e71052358c3950b30ba12d7ac83f466c3`. PR #2 currently retains the measured b056 head; the author has not pushed this revision. Both fresh scope/code-delta reviews approve the new SHA, while the earlier complete kernel/source proofs remain valid. The new parameter defaults to `FALSE`; the exact repeat-decision options are:

```text
presolving/booleanlowreach/enabled=TRUE
```

With the parameter off, the callback returns before source recognition, allocation, random draws, or model mutation. Registration is independent of PaPILO. Both CMake and Make include the plugin. With the switch enabled, optimization now runs only in a main instance under SCIP's ownership APIs: a private COPY marker or positive public sub-SCIP depth returns before recognition, allocation or publication. The private marker is not a parameter, so copying the enabled setting cannot clear it. Public problem-copy depth also covers independently loaded plugins. No instance-name filter is used. External manual clones that use neither API mechanism are not identified by this policy.

The admitted live model has one global, nonmodifiable, active, enabled, checked, enforced and nondeleted nonlinear row `L <= p(x) + a*z <= U`, full-domain binary variables, and one continuous variable `z` with the sole nonzero transformed objective coefficient. Both that coefficient `c` and `a` must be exactly +1 or -1. Recognition reads current transformed variables, objective coefficients, expression, row sides and bounds. Additional current rows, active pricers, and active Benders decompositions are refused. Original and current variable counts must agree and retained fixed/aggregated owners of any origin, including transformed-only owners, are refused. Any native clique, original domain hole, or current variable implication, VLB, VUB, global hole or local hole is refused; the scan includes the continuous objective carrier. Only finite integral constants, sums, products, and integer powers from zero through four are supported. Unsupported expression children remain refusal cases under zero coefficients or zero powers. The continuous variable never receives Boolean idempotence. The solve contract is one static mathematical problem; semantics-preserving presolve transformations are supported, while arbitrary model-changing publication callbacks are outside that contract.

For `side=U` when `c*a<0`, and `side=L` otherwise, the row implies `c*z >= f(x)=c*a*(side-p(x))`. An exact minimum of `f` therefore gives an implied bound on `z`. Expanding `x_i=(1-(-1)^x_i)/2` yields integer scaled Walsh coefficients. Odd-cardinality terms must vanish. The quotient uses `y_i=x_i XOR x_(i+g)`, with `g=2` if each support is even separately on even and odd positions, and `g=1` otherwise. Pairing consecutive support positions within each residue gives an equivalent parity objective in `y`. Walsh-Hadamard transforms build exact local cost tables; a sliding-window DP minimizes them and records traceback. Reconstructing `x` with zero final anchors loses no objective values. The original integer polynomial is evaluated again at the witness, the scaled DP value must divide exactly, the auxiliary value must satisfy its bounds, and both `SCIPcheckSol` and `SCIPcheckSolOrig` must accept the point before submission. The bound derives freshly from the live imposed row, independently of original-row syntax. The original checker validates the incumbent; it supplies no bound authority. The current checker alone does not cover native clique/implication/VLB/VUB stores. The implementation therefore refuses those stores conservatively rather than claiming its point check covers them. Cancellation is polled during source and DP work and throughout publication, including immediately after `SCIPtrySolFree` and before bound tightening. SCIP owns objective offsets and conversion back to the original sense.

Admission limits include 2–120 binary variables, degree at most four, natural source reach at most 16, quotient width at most 15, source coefficient absolute sum below `2^46`, 30 million estimated DP operations and 8 MiB of DP arrays. Checked integer arithmetic refuses before overflow. Source depth, visited edges, expansion operations, cached terms and copied cached-polynomial terms are bounded. Refusal leaves the model unchanged. The first measured result below applies to b056. A single repeat is needed to measure the revised deployment policy; no performance outcome is assumed for that repeat.

The affected cohort is declared before the decision run by this filter on the pinned MINLPLib metadata:

```text
2 <= nbinvars <= 120; nintvars = 0; nsemi = 0;
and either
  ncontvars = 1, ncons = 1, nobjnz = 1, nobjnlnz = 0
or
  ncontvars = 0, ncons = 0, nobjnlnz > 0.
```

These are binary objectives with a sole explicit or reader-generated continuous objective epigraph. All 55 matches remain in the cohort: 44 `autocorr_bern`, six `hadamard`, and five `sporttournament` instances. The list includes refusals due to coefficients, grammar, symmetry, reach, auxiliary bounds or work limits. Timing, solved status and measured benefit are not selection criteria. The full-set view covers effects outside this cohort. The complete prospective list is:

```text
autocorr_bern20-03
autocorr_bern20-05
autocorr_bern20-10
autocorr_bern20-15
autocorr_bern25-03
autocorr_bern25-06
autocorr_bern25-13
autocorr_bern25-19
autocorr_bern25-25
autocorr_bern30-04
autocorr_bern30-08
autocorr_bern30-15
autocorr_bern30-23
autocorr_bern30-30
autocorr_bern35-04
autocorr_bern35-09
autocorr_bern35-18
autocorr_bern35-26
autocorr_bern35-35fix
autocorr_bern40-05
autocorr_bern40-10
autocorr_bern40-20
autocorr_bern40-30
autocorr_bern40-40
autocorr_bern45-05
autocorr_bern45-11
autocorr_bern45-23
autocorr_bern45-34
autocorr_bern45-45
autocorr_bern50-06
autocorr_bern50-13
autocorr_bern50-25
autocorr_bern50-38
autocorr_bern50-50
autocorr_bern55-06
autocorr_bern55-14
autocorr_bern55-28
autocorr_bern55-41
autocorr_bern55-55
autocorr_bern60-08
autocorr_bern60-15
autocorr_bern60-30
autocorr_bern60-45
autocorr_bern60-60
hadamard_4
hadamard_5
hadamard_6
hadamard_7
hadamard_8
hadamard_9
sporttournament06
sporttournament08
sporttournament10
sporttournament12
sporttournament16
```

The candidate was built with the harness's existing SoPlex, PaPILO and Ipopt dependencies in a separate build directory. The reused baseline binary is `/home/sgusev/build-scip/fix-244-245/release/build/bin/scip`; although it reports `NoGitInfo`, the required-model reviewer verified that all 1,411 tracked `src/` files in its configured snapshot match the frozen baseline commit. The candidate binary reports `GitHash: 96437b4f9d`.

Commands actually run for the native build and committed tests:

```sh
bash /home/sgusev/work/minlp-campaign/scip-boolean/build.sh
cmake --build /home/sgusev/work/minlp-campaign/scip-boolean/build \
  --target scip unittest-presol-booleanlowreach unittest-presol-booleanlowreach_core -j2
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
  ctest --test-dir /home/sgusev/work/minlp-campaign/scip-boolean/build \
  -R '^unittest-presol-booleanlowreach(_core)?$' --output-on-failure
```

Both test targets pass at the corrected matching commit: four core tests and twelve integration tests. The core suite includes 720 exact comparisons against exhaustive source enumeration and cooperative cancellation before/during DP. Integration tests cover objective senses and row signs, true activation, disabled mode, asymmetric and fractional sources, logarithm and nonlinear auxiliary refusal, finite auxiliary boxes, additional original and transformed rows, and nonzero ranged sides. Corrective regressions also cover all four native coupling creation paths, a NeedsCons=FALSE owner, counting mode, an inactive bounded multiaggregated original owner, unchecked-only and unenforced-only rows, and the concrete disabled-row counterexample. The older six-test targeted no-PaPILO registration result remains historical evidence, rather than a new full solver rebuild without PaPILO. The new integration fixture keeps an otherwise eligible copied model enabled through standard parameter copying and covers three routes: full original-problem copying, plugin-only copying at depth zero, and problem copying into independently loaded plugins at depth one. Copies publish no point or bound; the main source still activates at -3. Production supports C++11, and all twelve integration groups also pass with the revised C++11 plugin linked to the frozen baseline Debug library. This adapted registration check is not a fresh Debug solver rebuild.

The real targets and repeated off-checks were run with:

```sh
python3 /home/sgusev/work/minlp-campaign/scip-boolean/main-only/qualify.py
```

The script writes SCIP settings files using the exact `cand_opts` above for enabled solves. All solves use `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=50`, and the nonbinding `limits/time=3600`. Every subprocess explicitly sets `OPENBLAS_NUM_THREADS=1`, `OMP_NUM_THREADS=1`, `MKL_NUM_THREADS=1` and `BLIS_NUM_THREADS=1`. Enabled targets show the presolver's exact activation message and optimal status:

| Target | Objective | Bound | Nodes | LP iterations |
| --- | ---: | ---: | ---: | ---: |
| autocorr_bern20-05 | -416 | -416 | 0 | 0 |
| autocorr_bern25-06 | -960 | -960 | 0 | 0 |
| autocorr_bern30-08 | -2952 | -2952 | 0 | 0 |

Each off-check instance was solved twice with the baseline and twice with the candidate's switch off. All four repetitions have identical status, objective, bound, node count and LP iterations; none activates the feature:

| Off-check instance | Status | Objective | Bound | Nodes | LP iterations |
| --- | --- | ---: | ---: | ---: | ---: |
| nvs03 | optimal | 16 | 16 | 1 | 13 |
| nvs06 | optimal | 1.7703125 | 1.7703125 | 1 | 172 |
| autocorr_bern20-03 | optimal | -72 | -72 | 1 | 29 |
| autocorr_bern25-06 | node limit | -960 | -3482.16718229765 | 50 | 15064 |

The LP-iteration column sums the primal, dual, lex dual, barrier and diving/probing rows. A separate comparison of every LP-table row also matches calls and iterations, including strong branching, its root subset and conflict analysis; see `main-only/qualification/lp-counts-check.json`.

These local checks support activation, correctness and disabled-mode equivalence. They support no timing or speedup claim.

The first full-set decision run, `40526279754`, remains retained and used as the initial measurement of b056. It measured 796 to 809 solved instances overall and 14 to 29 in the predeclared 55-member cohort. All fifteen clear cohort gains remain recorded, alongside three borderline non-cohort losses (`crudeoil_lee2_09`, `crudeoil_lee3_05`, `wastepaper4`) and the borderline extra gain `p_ball_30b_5p_3d_m`. The full and cohort shifted-mean ratios were 0.95209385 and 0.23946885. Five wrong classifications and seven errors are unchanged. No on judgement is made before the repeat, and this first run is not marked superseded before a new decision exists.

The investigation records unchanged incumbents and material crude-oil node differences. A main first-callback census proves immediate shape refusal for those four main problems, but does not observe later copied heuristic sub-SCIPs. Their work and the precise cutoff-loss causes are unresolved in the retained summaries. This revision bounds the optional method to main presolve whether or not copied work contributed to the measured differences. It is a deployment-policy change, not a demonstrated wrong-answer correction or a claim to have fixed the losses. The original 55-member structural declaration is unchanged and now explicitly describes main-instance behavior.

Two fresh reviews approve exact `96437b4f9dcb5e05418536c51bac909112791655` for its deployment scope and complete code delta, retaining the prior exact core/source proofs:

- `/root/sol_protocol_review`, model `gpt-6.1-sol`: `main-only/review-gpt-6.1-sol.md`.
- `/root/singleton_repair`, inherited session model without an explicit override or exposed exact model identifier: `main-only/review-independent.md`.

Earlier b056 approvals and measurement remain valid historical evidence. The earlier premeasurement native-metadata defects and canceled run `40459304534` remain documented separately; they are not attributed to this main-only policy or relabeled as a b056 wrong answer.

The current author packet is `manifest.json` and `main-only/manifest.json`, explicitly `ready:false` pending root's exact-SHA publication/repeat authorization. `main-only/policy.md`, `math-design.md`, `initial-measurement.json`, tests, qualification records and review receipts bind the change. This PR update advances the reviewed candidate for the authorized repeat; the earlier b056 measurement remains valid retained evidence. The author performs no push, readiness-record mutation, workflow dispatch, merge or default flip.

Root has authorized one repeat using `solver=scip`, `candidate=feat/boolean-lowreach`, `base=baseline`, `set=full`, `time_limit=60`, the exact options above, and all other inputs at defaults. Stored baseline results must be reused without `fresh_base`. The report must retain both measurements, all initial gains/losses and the deployment-policy reason, then state its judgement from the repeat. No repeat result or default recommendation is claimed in advance.

The user explicitly requires this pull request to remain unmerged. Opening it and completing the benchmark, report and decision do not authorize merging it.

