Closed as **not planned** at the user’s request: this solver engineering development is outside the main mathematical report. Its complete method, local qualification, measurements, adverse outcomes and provenance are preserved in the separate [engineering archive PDF](https://github.com/sergey-gusev94/minlp-bench/blob/b805dce7c6311e8017d798ff6f68e77180af4be4/report/engineering.pdf) and [LaTeX source](https://github.com/sergey-gusev94/minlp-bench/blob/b805dce7c6311e8017d798ff6f68e77180af4be4/report/engineering.tex).

The original performance recommendation below remains historical evidence; scope exclusion does not change it or assert invalid mathematics or incorrect implementation. Nothing was merged and runtime defaults remain unchanged. The branch `feat/highs-node-lp-v2` and archival tag `rejected/highs-node-lp-v2` retain measured source `1e36857ba96807ac8d025385532cb2fb89ee3278`.

---

Historical implementation and performance description (before scope exclusion):

Protocol decision: recommend **ON** after [run 40526250898](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40526250898). Two additional instances finish: `ex1244` in 18.79 seconds and `tln6` in 22.36 seconds; neither gain is borderline. No instance is lost and no wrong result or error occurs. The full-set shifted geometric mean ratio is 0.999818. These results do not establish a uniform speedup: common-finished SGM is about 0.37% worse.

The judgment accepts the explained `nous1` slowdown from 20.30 to 47.75 seconds (2.3522 times, +27.45 seconds) in exchange for those two completions. Repeated local fixed-work traces establish a changed LP/search trajectory and additional fallback effort: 986 actual HiGHS runs plus 179 owning-simplex fallbacks, versus 1003 simplex solves. Those totals do not identify a pre-run/post-run refusal split or apportion the server timing. Local elapsed times are not performance evidence.

The complete data, noise comparison, loss/slowdown investigation, paired-limit diagnostics and independent reviews are in [the campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1). The recommendation is separate from the implementation default: `simplex` remains the default, and this PR remains unmerged at the user's request. Feature interactions have not been measured.

---

The native spatial tree can now use single-threaded HiGHS dual simplex for its node LPs. `DISCOPT_NATIVE_LP=highs` enables it; the branch default remains `simplex`. One HiGHS instance is reused per tree, with compatible parent bases. The original assembled equality LP, explicit bounded slacks, primal audit, safe dual bound, OBBT implementation and tree rules retain their current owners.

HiGHS proposes points, multipliers and bases. The original-array primal audit checks every accepted point, and the unchanged Neumaier–Shcherbina evaluator computes the bound. For any equality multipliers `y`, weak duality gives `b'y + sum_j inf_{l_j<=t<=u_j} (c-A'y)_j*t <= min{c'z: Az=b, l<=z<=u}`. A raw HiGHS objective or infeasibility status supplies no certificate. Every nonoptimal or refused proposal falls back to the existing simplex on the same LP and live deadline. The new code was written from scratch after inspecting the older research as idea evidence.

Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86` (frozen baseline tag). Branch: `feat/highs-node-lp-v2`, created from that baseline. Reviewed and locally built candidate: `1e36857ba96807ac8d025385532cb2fb89ee3278`. Exact planned candidate options: `DISCOPT_NATIVE_LP=highs`.

The declared affected subset is the conservative structural superset `int(MINLPLib nnlfunc) > 0`, intersected with the harness full set. It contains all **1609** instances in [the frozen full list](https://github.com/sergey-gusev94/minlp-bench/blob/e8843128c3c362e74ff9658ec190a2cfb4e2a9da/sets/full.txt); that list's SHA-256 is `db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a`. Source reformulations can expose supported native polynomial/square-root structure even when the original model contains a general operation, so a polynomial-only original-source filter could omit targets. Existing route, source, finite-box and new data guards can decline; this superset is not an activation census. This declaration is made before the decision run.

The unchanged harness build script completed the optimized release build at the exact candidate commit, using Python 3.12.13, Rust 1.99.0, conda GCC 15.3 and the pinned Python dependencies. All final Python checks and off/activation solves were repeated on that release artifact. Commands run from the feature worktree:

```sh
BENCH_HOME=/home/sgusev/build-scip/highs-node-lp/bench-home \
CARGO_TARGET_DIR=/home/sgusev/build-scip/minlp-campaign-20261027/target-highs-release \
CARGO_BUILD_JOBS=4 UV_LINK_MODE=copy \
bash /home/sgusev/repo/minlp-bench/solvers/build_discopt.sh \
  /home/sgusev/repo/discopt-dev/.git \
  1e36857ba96807ac8d025385532cb2fb89ee3278 \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-highs-release

/home/sgusev/build-scip/minlp-campaign-20261027/discopt-highs-release/venv/bin/python \
  -m pytest -q python/tests/test_highs_spatial_node_lp.py \
  python/tests/test_1935_native_warm_start.py \
  python/tests/test_1962_kernel_convex_cuts.py
# 15 passed; 2 existing slow tests deselected.

LIBCLANG_PATH=/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps/lib \
CARGO_TARGET_DIR=/home/sgusev/build-scip/minlp-campaign-20261027/target-highs \
cargo test -p discopt-core bnb::highs_node_lp::tests --lib
# 3 passed; 922 unrelated tests filtered.

CARGO_TARGET_DIR=/home/sgusev/build-scip/minlp-campaign-20261027/target-highs \
cargo check -p discopt-core --no-default-features
CARGO_TARGET_DIR=/home/sgusev/build-scip/minlp-campaign-20261027/target-highs \
cargo check -p discopt-python --no-default-features --features parallel
# Both passed. A build without native HiGHS explicitly rejects its selection.
```

The deterministic off-check used two fresh baseline processes and two fresh candidate processes per instance, with the feature unset, `deterministic=True`, `max_nodes=5`, `time_limit=300`, `threads=1`, and `DISCOPT_MILP_CONCURRENT_CROSS=0`. Native dependency thread counts were one. Each same-build repeat and every baseline/candidate-off comparison matched exactly in status, objective, bound and reported node count:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | ---: | ---: | ---: |
| nvs13 | feasible | -585.2 | -585.2 | 526 |
| tspn05 | feasible | 191.2552078083451 | 173.5341397051446 | 7 |
| gkocis | feasible | -1.9230987359495517 | -3.577710306506549 | 5 |

The reported count includes owning solver work before its limited tree, as in the baseline. Reproduction and activation commands:

```sh
FEATURE_PYTHON=/home/sgusev/build-scip/minlp-campaign-20261027/discopt-highs-release/venv/bin/python \
python3 /home/sgusev/work/minlp-campaign/discopt-highs/run_checks.py nvs13 tspn05 gkocis
# The helper runs baseline twice, candidate-off twice and candidate-on once.

DISCOPT_NATIVE_LP=highs DISCOPT_MILP_CONCURRENT_CROSS=0 \
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-highs-release/venv/bin/python -I \
  /home/sgusev/work/minlp-campaign/discopt-highs/activate_native.py
```

With that exact switch, public `Model.solve` on `nvs13` made 57 actual HiGHS calls with zero refusals and retained objective/bound -585.2. The existing direct native producer on original `nvs23` and `nvs24`, limited to ten nodes without propagation, made ten HiGHS calls each with zero refusals. Their outcomes were `node_limit`, with no incumbent; lower bounds -449052.16346202686 and -625259.7000006682 are below the known minima -1125.2 and -1033.2. The other off-check instances are route controls. These local checks establish correctness and activation; they support no timing claim.

Two independent whole-code and mathematical reviews pass at the exact candidate commit:

- **GPT gpt-6.1-sol** (`/root/sol_engineering_review`): approved for the protocol decision run. Independently repeated the release tests, Rust tests and no-HiGHS build check; checked 400 LPs against an exact-rational vertex oracle (217 feasible and 183 infeasible), the tiny-coefficient refusal, and a warm-start/OBBT cross-engine case.
- **`/root/potts_elimination`**: approved for the protocol decision run. Independently repeated the release and Rust tests; checked 72 additional exact-rational LPs, four material coefficient boundaries and six deadline cases. Both reviewers traced original-data bound authority, basis translation and cut-slack deletion.

Full commands, logs, source hashes, frozen subset list and agent review reports are under `/home/sgusev/work/minlp-campaign/discopt-highs/`, including `manifest.json`, `review-gpt-6.1-sol.md` and `review-independent.md`. No source changed after the reviewed commit.

The completed decision run used `solver=discopt`, `candidate=feat/highs-node-lp-v2`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_NATIVE_LP=highs`, and all other default inputs, including 48 workers and no `fresh_base`. Frozen baseline results were reused from run `40441271447`. **Do not merge this PR.**

Remaining limitations: HiGHS setup and basis import cannot be interrupted inside their C API calls; import admission uses the live deadline and observed import cost. Unsupported tiny/large/nonfinite input and unsupported basis states fall back. Existing numerical primal and gap tolerances remain in force. Feature interactions have not been measured.
