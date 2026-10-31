SCIP can spend many branch-and-bound nodes proving a Boolean polynomial objective whose variable interactions fit a short ordered window. This adds an exact presolver that recognizes that structure, solves a complement quotient by dynamic programming, submits a checked attaining point, and tightens the continuous objective variable's implied bound. It makes no individual Boolean fixing.

The branch is `feat/boolean-lowreach`, created from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The current local corrective candidate is `b056113e71052358c3950b30ba12d7ac83f466c3`; both fresh independent whole-feature reviews approve it locally. PR #2 still has old remote head `be1b1b909f59308ec032199cd3b8ae4cdf15c1ca`, whose approvals were withdrawn. This draft does not authorize a push or decision run. The new parameter `presolving/booleanlowreach/enabled` defaults to `FALSE`; the exact planned decision-run options are:

```text
presolving/booleanlowreach/enabled=TRUE
```

With the parameter off, the callback returns before source recognition, allocation, random draws, or model mutation. Registration is independent of PaPILO. Both CMake and Make include the plugin.

The admitted live model has one global, nonmodifiable, active, enabled, checked, enforced and nondeleted nonlinear row `L <= p(x) + a*z <= U`, full-domain binary variables, and one continuous variable `z` with the sole nonzero transformed objective coefficient. Both that coefficient `c` and `a` must be exactly +1 or -1. Recognition reads current transformed variables, objective coefficients, expression, row sides and bounds. Additional current rows, active pricers, and active Benders decompositions are refused. Original and current variable counts must agree and retained fixed/aggregated owners of any origin, including transformed-only owners, are refused. Any native clique, original domain hole, or current variable implication, VLB, VUB, global hole or local hole is refused; the scan includes the continuous objective carrier. Only finite integral constants, sums, products, and integer powers from zero through four are supported. Unsupported expression children remain refusal cases under zero coefficients or zero powers. The continuous variable never receives Boolean idempotence. The solve contract is one static mathematical problem; semantics-preserving presolve transformations are supported, while arbitrary model-changing publication callbacks are outside that contract.

For `side=U` when `c*a<0`, and `side=L` otherwise, the row implies `c*z >= f(x)=c*a*(side-p(x))`. An exact minimum of `f` therefore gives an implied bound on `z`. Expanding `x_i=(1-(-1)^x_i)/2` yields integer scaled Walsh coefficients. Odd-cardinality terms must vanish. The quotient uses `y_i=x_i XOR x_(i+g)`, with `g=2` if each support is even separately on even and odd positions, and `g=1` otherwise. Pairing consecutive support positions within each residue gives an equivalent parity objective in `y`. Walsh-Hadamard transforms build exact local cost tables; a sliding-window DP minimizes them and records traceback. Reconstructing `x` with zero final anchors loses no objective values. The original integer polynomial is evaluated again at the witness, the scaled DP value must divide exactly, the auxiliary value must satisfy its bounds, and both `SCIPcheckSol` and `SCIPcheckSolOrig` must accept the point before submission. The bound derives freshly from the live imposed row, independently of original-row syntax. The original checker validates the incumbent; it supplies no bound authority. The current checker alone does not cover native clique/implication/VLB/VUB stores. The implementation therefore refuses those stores conservatively rather than claiming its point check covers them. Cancellation is polled during source and DP work and throughout publication, including immediately after `SCIPtrySolFree` and before bound tightening. SCIP owns objective offsets and conversion back to the original sense.

Admission limits include 2–120 binary variables, degree at most four, natural source reach at most 16, quotient width at most 15, source coefficient absolute sum below `2^46`, 30 million estimated DP operations and 8 MiB of DP arrays. Checked integer arithmetic refuses before overflow. Source depth, visited edges, expansion operations, cached terms and copied cached-polynomial terms are bounded. Refusal leaves the model unchanged. No server performance result is claimed by this PR description before its decision run.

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

The candidate was built with the harness's existing SoPlex, PaPILO and Ipopt dependencies in a separate build directory. The reused baseline binary is `/home/sgusev/build-scip/fix-244-245/release/build/bin/scip`; although it reports `NoGitInfo`, the required-model reviewer verified that all 1,411 tracked `src/` files in its configured snapshot match the frozen baseline commit. The candidate binary reports `GitHash: b056113e71`.

Commands actually run for the native build and committed tests:

```sh
bash /home/sgusev/work/minlp-campaign/scip-boolean/build.sh
cmake --build /home/sgusev/work/minlp-campaign/scip-boolean/build \
  --target scip unittest-presol-booleanlowreach unittest-presol-booleanlowreach_core -j2
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
  ctest --test-dir /home/sgusev/work/minlp-campaign/scip-boolean/build \
  -R '^unittest-presol-booleanlowreach(_core)?$' --output-on-failure
```

Both test targets pass at the corrected matching commit: four core tests and eleven integration tests. The core suite includes 720 exact comparisons against exhaustive source enumeration and cooperative cancellation before/during DP. Integration tests cover objective senses and row signs, true activation, disabled mode, asymmetric and fractional sources, logarithm and nonlinear auxiliary refusal, finite auxiliary boxes, additional original and transformed rows, and nonzero ranged sides. Corrective regressions also cover all four native coupling creation paths, a NeedsCons=FALSE owner, counting mode, an inactive bounded multiaggregated original owner, unchecked-only and unenforced-only rows, and the concrete disabled-row counterexample. The older six-test targeted no-PaPILO registration result remains historical evidence, rather than a new full solver rebuild without PaPILO. Production and core source also pass direct C++11 syntax compilation.

The real targets and repeated off-checks were run with:

```sh
python3 /home/sgusev/work/minlp-campaign/scip-boolean/ownership-review/qualify_fixed.py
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

The LP-iteration column sums the primal, dual, lex dual, barrier and diving/probing rows. A separate comparison of every LP-table row also matches calls and iterations, including strong branching, its root subset and conflict analysis; see `ownership-review/qualification/lp-counts-check.json`.

These local checks support activation, correctness and disabled-mode equivalence. They support no timing or speedup claim.

The old `be1b1b90` approvals were withdrawn after independent public-API probes found invalid incumbent publication when original rows were replaced by equivalent native metadata. Those stores are omitted by `SCIPcheckSol`. Corrective review also found that a disabled/optional row could still supply a stale bound; the current row flags now prevent that. The mathematical quotient/DP remained unchanged. The old receipts and manifest/body are preserved under `superseded/be1b1b909f/` and the explicitly named withdrawn review files. Workflow `40459304534` was canceled before server steps; it produced no solves or retained benchmark data.

Two fresh whole-feature reviews approve `b056113e71052358c3950b30ba12d7ac83f466c3`:

- `/root/sol_protocol_review`, model `gpt-6.1-sol`: `review-gpt-6.1-sol-b056113e71.md` (APPROVED at the corrected SHA).
- `/root/singleton_repair`, inherited session model without an explicit override or exposed exact model identifier: `review-independent.md` (ACCEPTED at the corrected SHA).

The owned packet is `manifest.json` and `ownership-review/correction-packet.json`, both explicitly `ready:false` despite local approval. Corrected math, build, tests and exact-option qualification are under `ownership-review/`. The same predeclared 55-member `affected.txt` remains unchanged. The packet has no timing claims. Root authorization, a corrected remote PR head and body, and the protocol decision run remain outstanding.

Once explicitly authorized, the protocol decision run must use `solver=scip`, `candidate=feat/boolean-lowreach`, `base=baseline`, `set=full`, `time_limit=60`, the exact options above, and all other inputs at their defaults; stored baseline results must not be replaced with `fresh_base`. Its retained data, correctness investigation, gains and losses, and final default recommendation belong in the campaign report.

The user explicitly requires this pull request to remain unmerged. Opening it and completing the benchmark, report and decision do not authorize merging it.

