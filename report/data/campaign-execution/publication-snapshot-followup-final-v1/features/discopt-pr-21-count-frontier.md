This adds an optional exact solve for a binary polynomial with one original weighted resource total. It preserves that resource during dynamic programming, so it can prove the constrained optimum even when every unconstrained minimizer violates the row. It neither fixes an unconstrained winner nor relaxes the resource to a later witness check. The protocol recommendation is **OFF**: this full-set measurement shows no completion or aggregate timing benefit.

The branch `feat/count-frontier` starts at frozen Discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. The local candidate is `10e73b336cc44b802d879c5f1f8251b974dcb3fc`. The environment switch defaults off; the exact planned decision option is:

```text
DISCOPT_COUNT_FRONTIER=1
```

With the switch off, the added solve hook reads only that switch. With it on, the hook sees the original model before presolve/reformulation and refuses explicit backend, route, presolve, callback, start-point or NLP/tuning requests that this method would bypass. The caller's later selector validation remains reachable. The solve contract is one static mathematical problem.

Admitted columns are 1–64 explicitly BINARY or INTEGER columns with full exact `[0,1]` boxes. Explicit bounded integers support AMPL nonlinear-binary roundtrips; continuous variables with implied integrality are refused. The polynomial grammar is scalar integer literals, sums, negation, products and integer powers zero through four. Every operand is checked before cancellation, including zero multipliers and powers. Builder-only rows/objectives, Parameters, custom operators, logic and complementarities refuse. There must be a nonlinear objective and one affine signed integer resource, represented by one equality/inequality or two proportional sides. Primitive GCD normalization and exact inward integer division preserve all integral totals. An optional sole free continuous unit objective carrier is eliminated only through its unique binding equality/epigraph row. Every original row is retained in the mathematical proof and replayed before publication.

For a fixed variable order, a polynomial term is charged at its last variable. After introducing a bit, the state retains assignments to variables used by future terms and the entire introduced resource total. A variable is forgotten only after its final objective use; its resource contribution remains in the total. Both new bit values are considered, each original weight is added once, and states with the same separator and total are minimized. No future term can distinguish two forgotten prefixes, proving the recurrence by induction. Final resource bounds filter only the final empty-separator table: signed prefixes can leave that interval and return. Each finite cell stores one packed 64-bit attaining prefix, avoiding a separate traceback reservoir. The final point is independently replayed in the integer polynomial and resource and must pass complete original Discopt point/objective verification.

Limits are separator width 11, primitive signed resource span 256 (257 values), 4 million charged source/planning/table units, 4096 terms, degree four, coefficient absolute sum below `2^46`, and 24 MiB of planned live DP cost/witness arrays. Source depth, pending edges and cache storage are separately bounded. Declared/capped base layouts are checked before index arrays or vector-sum traversal. Python integer arithmetic precedes int64 storage; every path cost remains below the coefficient absolute sum, so neither overflow nor approximate objective rounding supplies authority. Deadline checks cover extraction, planning, table work, replay and publication; the optional grant is at most one second and five percent of the solve limit. A refusal or interruption publishes nothing. A completed empty constrained table also declines in this initial integration, leaving ordinary infeasibility reporting to the existing solver.

The Discopt implementation uses a natural-order frontier. The separate native SCIP implementation uses an elimination tree; their admitted graphs can differ. Neither historical functional success counts nor constructed tests are presented as official solver speed results.

The prospective affected subset is declared structurally from pinned MINLPLib metadata before any server run:

```text
2 <= nbinvars + nintvars <= 64
nsemi = 0; ncontvars <= 1
1 <= ncons <= 3; nlincons >= 1
```

All ten matches are retained, including refusals:

```text
cardqp_iqp
nvs01
nvs03
nvs07
nvs15
st_miqp1
st_miqp2
st_miqp3
st_test1
st_test2
```

Source-only census reaches no DP on this official cohort: `cardqp_iqp`, `st_miqp1` and `st_test1` have nonintegral objective literals; the other seven fail the full Boolean declared-box guard. No timing, objective, status or measured gain enters the subset definition. The full-set run must therefore measure refusal overhead as well as any unexpected coverage; this packet makes no official admission or speedup claim.

Committed tests pass at the final source: **54 cases**, including 280 signed-resource polynomial instances compared with all original assignments (`n=2..9`), 80 original model constructions with exhaustive six-bit oracles, packed bit 63/all-one witnesses, all 257 signed totals, primitive opposite row orientations, ranged resources, MIN/MAX objective carriers, eager domain/cycle refusal, work/storage/width/deadline boundaries, NL roundtrip, default-off import, complete original verification, undeclared huge-base allocation refusal, explicit caller controls and preserved invalid-selector errors.

Commands run locally, using the existing frozen-baseline Python environment and matching unchanged Rust extension:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
PYTHONPATH=python \
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_count_frontier.py
ruff check python/discopt/solvers/count_frontier.py python/tests/test_count_frontier.py
ruff format --check python/discopt/solvers/count_frontier.py python/tests/test_count_frontier.py
PYTHONPATH=python \
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  /home/sgusev/work/minlp-campaign/count-frontier/discopt/local_checks.py
```

The qualification script explicitly sets `DISCOPT_DETERMINISTIC=1`, `DISCOPT_MILP_CONCURRENT_CROSS=0` and all four numerical thread variables to one. It uses deterministic `Model.solve`, one thread and a nonbinding 600-second limit. The ordinary controls use 10 nodes; the constructed path cases use zero nodes. Each case is solved twice with isolated baseline imports and twice with candidate imports with the switch off. Status, objective, bound and node count match exactly across all four repetitions:

| Case | Status | Objective | Bound | Nodes |
| --- | --- | ---: | ---: | ---: |
| nvs03 | optimal | 16 | 16 | 3 |
| nvs06 | optimal | 1.7703124999998692 | 1.7703124999998692 | 5 |
| path64-count32-epigraph | node_limit | none | -63.5000000000645 | 0 |
| path64-signedfields-epigraph | node_limit | none | 15.999999999983 | 0 |

Both real `.nl` epigraph files activate under the exact switch and return independently verified optimal points at zero nodes: objective/bound 64 and 139 respectively. The 64-variable path has a count of 32 and disagreement cost 128; its two end blocks give an independent optimum proof because any two-boundary assignment costs at least `256-96=160`. The signed-field target uses fixed seed 711257 and end-block field sums -21 and -11. The direct-objective positive-field control is also retained: its baseline already proves 64 at zero nodes through its existing verified MILP route. The explicit epigraph qualification demonstrates the finite proof route and source integration, not a timing improvement.

Repository-required broader checks are recorded separately. The adversarial suite reports 16 passes and three `MissingJaxError` failures; the same three failures reproduce against isolated frozen-baseline imports. The first smoke attempt could not collect four tests because optional test dependencies were absent. A task-private YAML/Hypothesis/pytest-timeout directory resolved those collection dependencies without changing the shared benchmark environment. The completed smoke batch reports 3,779 passes, four failures and 215 skips. It spanned review edits and is superseded: three tests using `inspect` or `linecache` failed with stale loaded source positions, then all three passed in fresh final-candidate and isolated-baseline replays. The fourth failure was the local package-directory guard because Python source imports deliberately reused the unchanged frozen Rust extension from the installed baseline package. Copying that same pinned binary into the ignored local extension path preserves its SHA-256 and makes both fresh artifact-layout tests pass. A redundant broad repeat was stopped after the required reviewer accepted these focused classifications; no complete passing-suite claim is made. Rust source was untouched and its binary was reused, so no Rust rebuild or Rust test claim is made. No existing assertion or tolerance was changed to make a check pass.

Both independent whole-code/math reviews approve this exact SHA. The required `gpt-6.1-sol` receipt is `review-gpt-6.1-sol.md`; the separate `/root/grid_counts` receipt is `review-independent.md`. The latter explicitly supersedes its earlier 2802 review and covers both allocation guard corrections. The reviewers independently reran the final 54 tests and separate exhaustive source-model oracles; those separate oracle counts are not added together. Root authorized publication and the completed protocol run reported below. The local qualification above remains separate from server performance.

Evidence is under `/home/sgusev/work/minlp-campaign/count-frontier/discopt/`: `manifest.json`, `derivation.md`, `local-results.json`, `affected.txt`, `affected-structure.json`, actual constructed `.nl` files, source generators and retained logs. These local checks support no timing claim. The user explicitly requires the pull request to remain unmerged.

## Protocol decision: OFF

The accepted recommendation is **OFF**, agreeing with the numerical default. The [full-set run 40616068911](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40616068911) measured exact `10e73b336cc44b802d879c5f1f8251b974dcb3fc` with `solver=discopt`, `candidate=feat/count-frontier`, `base=baseline`, `set=full`, `time_limit=60`, `workers=24`, blank `cpus`, 16000 MB by default, and `cand_opts=DISCOPT_COUNT_FRONTIER=1`. No base options or `fresh_base` were supplied. Actual metadata confirms harness `255831890a6a446257916e8f9e2df039976a9456`, automatic placement and a newly measured own BASE arm with no reuse. Original 48-worker reference 40441271447 remains historical context, not this comparison base or a matching-profile variation estimate. Raw `cpu:null` does not identify particular cores.

Both arms finish the same 609 cases: 608 verified and one externally unverified. Full/common-finished shifted-geometric-mean ratios are 1.000046/1.000149. All ten prospective cohort names remain, with nine finished and `cardqp_iqp` limited; every cohort class, objective, bound and node count is unchanged. The cohort timing ratio is 1.001250. Membership remains a prospective structural screen, not admission or server activation evidence. Constructed path certificates establish the supported exact class, not official-set speed.

All 3218 raw classifications, scalar fields and process records reconcile, with no wrong/error result, class flip or strict actual-wall slowdown above both 2× and five seconds. The same four hard kills and externally unverified `ball_mk4_15` remain. Three shared tiny primal-dual inversions remain within the existing tolerance.

Four actual wall increases exceed five seconds while staying below twice baseline: `faclay70` +17.7217 s, `deb9` +6.4612 s, `rsyn0810m03hfsg` +6.2079 s and `mpbp_07` +5.4131 s. The first, second and fourth remain limited; the third retains optimal status, objective, bound and 51 nodes. Their causes are unknown. Limited-time censoring does not erase these actual costs.

Quality is mixed. All three paired-limit mean gaps improve slightly and incumbent availability rises 564→566, but five incumbent outcomes worsen and 34 bounds weaken; `oil` loses its recorded incumbent. The report retains every adverse value and reference. Neither source refusals nor scalar agreement establishes whole-solve inactivity, zero optional cost or a unique feature cause.

The saved records establish no useful original-source activation or simple significant safe implementation fix. No speculative source-policy relaxation, new probe/test or repeated feature experiment is justified. Root independently verified the metadata, frozen metrics, all-row actual-wall scan and independent raw/source/quality audit. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) preserves the exact method, all ten cohort rows, local examples, classified broad-check limitations and adverse observations. Keep this PR **open and unmerged**, with the switch disabled by default. Separately requested temporal baseline controls retain this actual 24-worker comparison base and do not move the frozen solver source or revise this measurement.
