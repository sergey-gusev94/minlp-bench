A small separator in a binary objective does not remove a global resource constraint. An unconstrained objective minimum may violate the count row even though a constrained optimum exists. This adds an exact presolver whose DP retains both the separator assignment and the weighted total of forgotten variables. It submits a validated attaining point and tightens the implied objective-carrier bound; it fixes no binary variable.

The branch `feat/count-frontier` starts from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The local review candidate is `cf98703939f5b3e284e123ffaeb7102f8f743319`. The parameter defaults to `FALSE`. The exact planned decision options are:

```text
presolving/countfrontier/enabled=TRUE
```

When disabled, the callback returns immediately after reading its switch. Plugin registration works independently of PaPILO; Make and CMake include the plugin. Root subsequently authorized this exact commit and the coordinator published [PR #18](https://github.com/sergey-gusev94/scip-dev/pull/18). The standard decision run remains queued; no merge or default flip is authorized. Both fresh whole-feature reviews approve this exact SHA, including GPT `gpt-6.1-sol`.

The native source contains 2–64 explicit BINARY or INTEGER variables with exact global/local domains [0,1], one continuous variable with the sole nonzero unit objective coefficient, and exactly two imposed current rows: a nonlinear polynomial objective relation `L <= p(x)+a*z <= U` and a linear integer-weight resource row. Both rows must be active, enabled, checked, enforced, global, nonmodifiable and nondeleted. Literal integer coefficients and finite sides are required. Positive-gcd normalization and exact signed ceiling/floor convert the resource row to an integer interval. Expressions support sums, products and powers zero through four, with eager rejection of unsupported children even under zero factors or powers.

For the transformed unit objective coefficient `c`, choose `side=U` if `c*a<0` and `side=L` otherwise. The live row implies `c*z >= f(x)=c*a*(side-p(x))`. The DP minimizes `f` over the resource-feasible binary assignments themselves. A deterministic min-fill elimination tree assigns each original monomial to its earliest-eliminated variable. A message `M(separator,total)` counts only its forgotten subtree variables. Adding the own weight once and completely convolving disjoint child totals proves the message invariant. Signed partial totals are retained; the selected interval is applied only at the virtual root. Traceback and independent polynomial/resource replay recover an exact attaining assignment.

The bound derives freshly from imposed live rows. It does not reuse an original-source optimum certificate or require duplicate original/live canonical polynomial extraction. The solve contract is one static mathematical problem, including valid presolve transformations. Arbitrary model-changing publication callbacks are outside that contract. Bound authority and incumbent feasibility are separate: all reconstructed coordinates must pass both current and original SCIP checks. Native cliques, implications, VLBs, VUBs and domain holes are conservatively refused, including stores on the objective carrier. Original and active variable counts must agree, with no retained fixed/aggregated owner of any origin. Active pricing and Benders are refused. NeedsCons=FALSE handlers and counting mode are covered by explicit point-check regressions. There is no individual binary fixing, cutoff, or infeasibility publication from an empty DP.

The method admits polynomial coefficient absolute sum below `2^46`, separator size at most 11, normalized resource span at most 257, at most 100,000 output cells, 200,000 predecessor entries, 1,000,000 convolution candidates, 4,000,000 metered operations and 32 MiB of explicit array reservations. Source expansion separately caps depth, visits, terms and work. Signed arithmetic is checked before overflow. Source and kernel work poll the solve stop condition; publication checks it again after solution submission before tightening a bound. Production and core source support C++11. No generic cache, node reservoir, OBBT or hull is added.

Commands actually run:

```sh
bash /home/sgusev/work/minlp-campaign/count-frontier/scip/build.sh
cmake --build /home/sgusev/work/minlp-campaign/count-frontier/scip/build \
  --target scip unittest-presol-countfrontier unittest-presol-countfrontier_core -j2
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
  ctest --test-dir /home/sgusev/work/minlp-campaign/count-frontier/scip/build \
  -R '^unittest-presol-countfrontier(_core)?$' --output-on-failure
python3 /home/sgusev/work/minlp-campaign/count-frontier/scip/qualify.py
```

All eight core and seven integration groups pass against the matching candidate library. The core suite includes 360 random small models compared against exhaustive original-assignment enumeration, signed-prefix and disconnected cases, 64-bit paths, overflow/width/resource boundaries, independent cap triggers and stopping. Integration covers both bit declaration types, exact primitive signed count rows, objective senses and row signs, native carrier/clique restrictions, disabled/unchecked/unenforced rows, continuous-variable refusal, counting, hidden handlers and bounded inactive original owners. A separate focused kernel review passed 1,050 further exhaustive cases and 100 relabeled 64-variable paths; it does not replace the whole-feature reviews.

Two fresh explicit-epigraph `.nl` targets use a 64-variable path with objective `128*sum((x_i-x_(i+1))^2)-sum(field_i*x_i)` and exactly 32 selected bits. The first uses fields `1+i mod 3`; the second uses signed fields from `[-3,-2,-1,1,2,3]`, generated by repeated `Random(711257).choice`. The exact optima are independently checked by a two-state path recurrence. With precisely the options above and ordinary default solving, the feature activates and proves both at zero nodes:

| Constructed target | Candidate objective/bound | Candidate nodes | Baseline objective | Baseline bound at one node |
| --- | ---: | ---: | ---: | ---: |
| path64-count32-epigraph | 64 / 64 | 0 | 64 | 0.500000000000966 |
| path64-signedfields-epigraph | 139 / 139 | 0 | 139 | 20.4000000000001 |

Both targets and `nvs03`, `nvs06` were each solved twice with the frozen baseline and twice with the candidate off. Status, objective, bound, node count, and calls/iterations in every LP-table row match across all four repetitions. `nvs03` is optimal at 16, and `nvs06` at 1.7703125, both at one node. All subprocesses explicitly fix OpenBLAS, OMP, MKL and BLIS thread counts to one, alongside `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, and a nonbinding `limits/time=3600`. These checks support activation, correctness and proof completion, with no local timing or speedup claim.

The affected subset is declared before the decision run by this broad predicate on pinned MINLPLib metadata:

```text
2 <= nbinvars+nintvars <= 64; nsemi=0; ncontvars<=1;
1 <= ncons <= 3; nlincons>=1.
```

It includes integer declarations because exact [0,1] integers have the same finite domain. Metadata does not expose those bounds or the other admission details, so all structural refusals remain in the cohort. The ten matches are:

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

All ten official cohort members were also run with the exact enabled option and a zero-node limit; none activates. The retained source census is `census/source-census.json`. No official positive admission is claimed from the earlier prototype's functional 55/96 count. The native implementation requires the sole objective carrier: a direct `.nl` nonlinear objective whose linear fields are stored on binary variables can refuse, whereas an explicit source epigraph activates. The Discopt counterpart uses natural-order frontiers and directly reads its complete original objective; the two admission scopes are reported separately.

Evidence is under `/home/sgusev/work/minlp-campaign/count-frontier/scip/`: `manifest.json`, `derivation.md`, `affected.txt`, `cohort.json`, `tests-final.log`, and `qualification/local-results.json`. The complete kernel proof is `../kernel-mathematics.md`. The exact-SHA approvals are recorded in `review-independent.md` and `review-gpt-6.1-sol.md`. Root authorization is recorded separately in `/home/sgusev/work/minlp-campaign/ready/scip-count-frontier.json`; the coordinator owns publication and dispatch. The decision run must use `solver=scip`, `candidate=feat/count-frontier`, `base=baseline`, `set=full`, `time_limit=60`, the exact options above, and all other inputs at their defaults, with stored baseline reuse and no `fresh_base`.

The full-set benchmark, correctness investigation, retained report data and performance recommendation remain pending. The user explicitly requires every PR to remain unmerged.
