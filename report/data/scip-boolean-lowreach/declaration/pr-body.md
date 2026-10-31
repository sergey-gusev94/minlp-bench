SCIP can spend many branch-and-bound nodes proving a Boolean polynomial objective whose variable interactions fit a short ordered window. This adds an exact presolver that recognizes that structure, solves a complement quotient by dynamic programming, submits a checked attaining point, and tightens the continuous objective variable's implied bound. It makes no individual Boolean fixing.

The branch is `feat/boolean-lowreach`, created from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The candidate reviewed and qualified locally is `be1b1b909f59308ec032199cd3b8ae4cdf15c1ca`. The new parameter `presolving/booleanlowreach/enabled` defaults to `FALSE`; the exact planned decision-run options are:

```text
presolving/booleanlowreach/enabled=TRUE
```

With the parameter off, the callback returns before source recognition, allocation, random draws, or model mutation. Registration is independent of PaPILO. Both CMake and Make include the plugin.

The admitted live model has one global nonmodifiable nonlinear row `L <= p(x) + a*z <= U`, full-domain binary variables, and one continuous variable `z` with the sole nonzero transformed objective coefficient. Both that coefficient `c` and `a` must be exactly +1 or -1. Recognition reads current transformed variables, objective coefficients, expression, row sides and bounds. Additional original or transformed rows, active pricers, and active Benders decompositions are refused. Only finite integral constants, sums, products, and integer powers from zero through four are supported. Unsupported expression children remain refusal cases under zero coefficients or zero powers. The continuous variable never receives Boolean idempotence.

For `side=U` when `c*a<0`, and `side=L` otherwise, the row implies `c*z >= f(x)=c*a*(side-p(x))`. An exact minimum of `f` therefore gives an implied bound on `z`. Expanding `x_i=(1-(-1)^x_i)/2` yields integer scaled Walsh coefficients. Odd-cardinality terms must vanish. The quotient uses `y_i=x_i XOR x_(i+g)`, with `g=2` if each support is even separately on even and odd positions, and `g=1` otherwise. Pairing consecutive support positions within each residue gives an equivalent parity objective in `y`. Walsh-Hadamard transforms build exact local cost tables; a sliding-window DP minimizes them and records traceback. Reconstructing `x` with zero final anchors loses no objective values. The original integer polynomial is evaluated again at the witness, the scaled DP value must divide exactly, the auxiliary value must satisfy its bounds, and `SCIPcheckSol` checks the complete current point before submission and bound publication. SCIP owns objective offsets and conversion back to the original sense.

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

The candidate was built with the harness's existing SoPlex, PaPILO and Ipopt dependencies in a separate build directory. The reused baseline binary is `/home/sgusev/build-scip/fix-244-245/release/build/bin/scip`; although it reports `NoGitInfo`, the required-model reviewer verified that all 1,411 tracked `src/` files in its configured snapshot match the frozen baseline commit. The candidate binary reports `GitHash: be1b1b909f`.

Commands actually run for the native build and committed tests:

```sh
bash /home/sgusev/work/minlp-campaign/scip-boolean/build.sh
cmake --build /home/sgusev/work/minlp-campaign/scip-boolean/build \
  --target scip unittest-presol-booleanlowreach unittest-presol-booleanlowreach_core -j2
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
  ctest --test-dir /home/sgusev/work/minlp-campaign/scip-boolean/build \
  -R '^unittest-presol-booleanlowreach(_core)?$' --output-on-failure
```

Both test targets pass: three core tests and six integration tests. The core suite includes 720 exact comparisons against exhaustive source enumeration. Integration tests cover objective senses and row signs, true activation, disabled mode, asymmetric and fractional sources, logarithm and nonlinear auxiliary refusal, finite auxiliary boxes, additional original and transformed rows, and nonzero ranged sides. A targeted default-plugin translation unit compiled with `SCIP_WITH_PAPILO` undefined also passes the six integration tests; this checks registration, rather than claiming a full solver rebuild without PaPILO.

The real targets and repeated off-checks were run with:

```sh
python3 /home/sgusev/work/minlp-campaign/scip-boolean/local-checks.py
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

These local checks support activation, correctness and disabled-mode equivalence. They support no timing or speedup claim.

Two independent whole-feature reviews pass at the final candidate commit:

- `/root/sol_protocol_review`, model `gpt-6.1-sol`: `/home/sgusev/work/minlp-campaign/scip-boolean/review-gpt-6.1-sol.md`.
- `/root/singleton_repair`, inherited session model without an explicit override or exposed exact model identifier: `/home/sgusev/work/minlp-campaign/scip-boolean/review-independent.md`.

The reviews cover the complete mathematical derivation, live-source authority, arithmetic, resource limits, native registration, tests and local evidence. Independent high-word and 120-variable probes pass 81 exact value/witness checks; separate objective-offset probes also pass. Counts from these separate suites are not summed. Review findings about cached-work accounting, PaPILO-independent registration and portable bit counting were fixed and re-reviewed.

Evidence and the exact affected-list declaration are in `/home/sgusev/work/minlp-campaign/scip-boolean/`: `manifest.json`, `affected.txt`, `math-design.md`, `local-results.json`, `ctest.log`, `nopapilo-tests.log`, and the two review receipts. The protocol decision run must use `solver=scip`, `candidate=feat/boolean-lowreach`, `base=baseline`, `set=full`, `time_limit=60`, the exact options above, and all other inputs at their defaults; stored baseline results must not be replaced with `fresh_base`. Its retained data, correctness investigation, gains and losses, and final default recommendation belong in the campaign report.

The user explicitly requires this pull request to remain unmerged. Opening it and completing the benchmark, report and decision do not authorize merging it.

