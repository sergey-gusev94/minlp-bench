This adds a default-off exact solver for a quadratic objective on one complete binary cardinality slice. It subtracts an exact weak-sum term, finds a bounded residual vertex cover, enumerates the core and selects the remaining coordinates by exact top-k sorting. It checks the full original model and attainer before returning an exact-search result. Unsupported syntax, additional model semantics and exhausted budgets retain the ordinary solver.

The final recommendation is **OFF**, explicitly overriding the mechanical numerical ON result. The full comparison gains one clear finish without a lost finish, new wrong result, error or severe slowdown. That gain is MAXCSP outside the original one-case cohort, and the prior unchanged-source baseline control also finishes it with the same reported status, objective, bound and node count. The gain remains in every full-set total, but it does not provide convincing evidence to enable this method. The declared `cardqp_iqp` remains unfinished with the same incumbent and lower bound. The method remains mathematically valid; this PR stays open and unmerged, with the default off.

Candidate: `3971fe7e6cdda65d3edc451833fb1c47df9b0fba`, branch `feat/cardinality-core`. Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`. The sole candidate option is `DISCOPT_CARDINALITY_CORE=1`; BASE options are empty. This is a Python-only change with no native extension change.

The exact source scope is a full binary box with one complete uniform cardinality equality and either a quadratic objective or one supported unit objective-carrier row. The implementation allows up to 120 binary columns and a residual cover of size at most ten, subject to finite proposal, work, arithmetic, size and deadline limits. Recognition visits every operand before cancellation, checks complete original domains and rows, recaptures source identity and exact polynomials after optimization, and requires exactly representable output. It refuses callbacks, explicit warm starts/tuning, alternate routes and unsupported model semantics. No model state is changed. The proof, source contract and limits are documented in [docs/dev/cardinality-core.md](https://github.com/sergey-gusev94/discopt-dev/blob/3971fe7e6cdda65d3edc451833fb1c47df9b0fba/docs/dev/cardinality-core.md).

Local qualification at this exact source passed:

- All 26 focused tests, including 260 exhaustive original quadratic/count checks; Ruff checks, formatting checks and `git diff --check`.
- Three constructed NL targets, `core20`, `core32` and `core50`, activated with exact original objective equal to bound at −23, −55 and 115, respectively, with zero nodes. These establish supported activation and correctness, not official-set speed.
- Baseline and feature-off comparisons twice each on `nvs03`, `nvs06` and `cardqp_iqp`: all 12 solves matched status, objective, bound and nodes. These used deterministic single-thread settings, concurrent cross disabled, `max_nodes=3` and a nonbinding 3600-second limit; they are not timing evidence.
- Two independent complete mathematics/code reviews accepted this exact commit, including GPT gpt-6.1-sol. The first independently checked 48 brute-force comparisons and eight carrier/sign/source cases; GPT gpt-6.1-sol checked 64 complete original-source models against an exhaustive oracle.

The completed [decision run 40749185458](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40749185458) used harness `255831890a6a446257916e8f9e2df039976a9456`, all 1,609 instances, 60 seconds, 24 workers, automatic CPU placement (`cpus:null`) and 16,000 MB. Its actual cached BASE is the original BASE arm of run `40616068911`; all 1,609 BASE raw objects and CSV/reference fields match that origin exactly. Reusing that BASE does not create another independent observation. The old 48-worker self-comparison `40441271447` is historical context, not this run's comparison BASE or matching-profile noise reference.

Scores below use rounded CSV wall times, a one-second shift and a 60-second charge for unfinished cases. Ratios are candidate/base after subtracting the shift from each geometric mean.

| Scope | Finishes, BASE → CAND | Shifted geometric means, seconds | Ratio | Common-finished ratio |
| --- | ---: | ---: | ---: | ---: |
| Full 1,609 | 609 → 610 | 21.998782874117 → 21.996935218420 | 0.999916011003 | 1.000328057028 over 609 |
| Original cohort: `cardqp_iqp` | 0 → 0 | 60 → 60 | 1.0 | N/A: no common finish |

The full totals comprise verified solves 608 → 609 plus the same one unverified `ball_mk4_15`; its infeasibility is not confirmed by the external reference. Limits decrease 1,000 → 999. All 3,218 raw classifications, retained scalars and process records reconcile. There are no lost or borderline completion flips, new wrong/error classes or new kills. Both arms retain the same four hard-killed limited cases: `acopf_caseactivsg70k_qcqp`, `autocorr_bern30-30`, `watercontamination0202` and `watercontamination0303`.

The original prospective affected file contains exactly `cardqp_iqp`: the complete metadata cohort with 2–120 declared binaries, no continuous variables, one full linear cardinality equality and a quadratic objective. It remains in the table despite source refusal. Its actual walls are 39.667299594 → 39.666323369 seconds, incumbent `3905.35567039` and lower bound `458.54113001250016` match exactly, and nodes change 2,148 → 2,104. It returns feasible but unfinished, so scoring charges 60 seconds. Existing source qualification captures its 50 binaries and count ten, then finds no admitted bounded residual cover under the fixed proposals and resource guards. This is neither a global no-small-cover theorem nor proof of runtime nonactivation.

The sole clear gained finish, `maxcsp-geo50-20-d4-75-36`, lies outside that cohort. It changes from a BASE limit with no incumbent/bound, 61.248663177 seconds and zero nodes, to a reference-solved result at 44.825741852 seconds and one node, objective `0.0`, bound `−1.007105427357608e−12`. The earlier prospectively scheduled [unchanged-source control 40644002760](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40644002760) also finishes it at 44.670272084 seconds with the same reported status, objective, bound and nodes. This demonstrates that this finish can occur without cardinality-core enabled; it does not establish zero feature effect, identical work or a timing cause. The control is descriptive context, not an additional member selected into the prospective cohort. Administrative recovery run `40655812264` copied the original control files after an upload failure and added zero solver measurements or control slots.

Paired-limit quality remains mixed, with all 999 paired limits retained and 957 having a known feasible reference:

| Quantity | BASE | CAND |
| --- | ---: | ---: |
| With an incumbent | 564 | 562 |
| Mean final gap | 0.818454774004 | 0.818723274527 |
| Mean primal gap | 0.463066207814 | 0.464681978853 |
| Mean dual gap | 0.700763295198 | 0.699452957663 |

Incumbents improve on six cases and worsen on four; bounds strengthen on 56 and weaken on 40. The four worse incumbents and 40 weaker bounds have no overlap, giving 44 distinct adverse cases; the full audit retains all rows, references, finite/missing flags, gaps, nodes and process fields. `pooling_sppa0pq` loses incumbent `−33041.6983356482` and `sfacloc1_4_80` loses `11.249390697207176`, while their finite bounds remain. `ringpack_20_3` weakens from `−0.8622108191340749` to `−0.57480721275605`; `sfacloc1_3_80` weakens from `8.532742949476514` to `8.77202191785124`. `autocorr_bern35-35fix` loses its finite lower bound. In contrast, `waterno2_04` weakens from `19.01381025292579` to finite `−1e−12`; its gap becoming one does not mean the bound is missing. Thirty-nine weaker-bound cases have a known reference primal; `mpbp_33` remains without an invented reference.

No precise actual-wall pair satisfies both a slowdown greater than 2× and an increase greater than five seconds. All six increases over five seconds remain visible; each is a normal limit-to-limit return with cause unknown:

| Instance | Actual wall seconds, BASE → CAND | Increase |
| --- | ---: | ---: |
| `faclay70` | 63.798411123 → 81.223438779 | 17.425027656 |
| `edgecross24-057` | 60.794270274 → 75.767613167 | 14.973342893 |
| `portfol_robust100_09` | 66.656655790 → 74.470285217 | 7.813629427 |
| `mpbp_07` | 60.794509189 → 66.701453885 | 5.906944696 |
| `crudeoil_li06` | 60.600055967 → 66.304209613 | 5.704153646 |
| `rsyn0810m04m` | 60.547112626 → 66.102698368 | 5.555585742 |

The raw schema has no cardinality-core scan or activation counters. Original-source refusal does not establish absence of hook, import, capture or copied/internal-model work throughout the run. The comparison exposes no concrete implementation defect or material justified improvement, so it does not justify speculative proposal search, guard relaxation, another source variant or an additional experiment. The final OFF recommendation retains the valid method, observed +1 finish, quality tradeoffs and elapsed costs without a causal, universal-inactivity, zero-overhead, statistical-independence or combined-feature performance claim.

The [campaign report PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) records the method, measured result and control context. This PR remains open and unmerged; no default change is requested.
