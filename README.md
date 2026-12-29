# minlp-bench

This repository accompanies [Automated research on the mathematics and algorithms of MINLP solvers with agent swarms](https://sergey-gusev94.github.io/minlp-bench/)
by Sergey Gusev and David E. Bernal Neira (December 2026).

[Supplement A](report/main.tex) · [Supplement B](report/theory.tex) ·
[Supplement C](report/verification.tex) · [Build instructions](report/README.md) ·
[Blog post](https://secquoia.github.io/minlp-solver-agent-swarms/)

The [published PDFs](https://sergey-gusev94.github.io/minlp-bench/) cover the earlier edition.
Build the three supplements from these sources for the Lean proof catalogue and its cross-references.

Benchmark harness for comparing solver changes against a fixed baseline on
MINLPLib. A run builds two commits of one solver, solves every instance of a
test set with both, checks results against available reference values,
and reports the differences. Runs execute on the experiment server
through a self-hosted GitHub Actions runner attached to this repository only.

- [PROTOCOL.md](PROTOCOL.md): how features are developed, measured and decided on.
- [report/](report/README.md): the report, with one chapter per topic, and the
  decisions ledger, [report/decisions.csv](report/decisions.csv).
- [Lean proofs](formal/README.md) for all 56 measured and 27 unmeasured topics.
  [Supplement C](report/verification.tex) links each numbered result to its proofs and explains
  which hypotheses and estimates the formal argument uses. The proofs concern general
  mathematical results. Checks of individual benchmark runs are separate.
- [tools/README.md](tools/README.md): the scripts for queueing runs, collecting data and deciding.
- [AGENTS.md](AGENTS.md): working rules for agents.

## Solver repositories and baselines

Each benchmark compares a candidate commit with the `baseline` tag of its
solver repository, unless another base is given. The `official` tag is the pinned upstream commit, and
`baseline` is `official` plus one commit per fix. `baseline` moves only for the reasons and by the
steps in [PROTOCOL.md](PROTOCOL.md#3-baselines).

| Repository | `official` | `baseline` |
| --- | --- | --- |
| [scip-dev](https://github.com/sergey-gusev94/scip-dev) | `8e21ec6c8aba0fbaad6469140cf486dc58b15584` | `481940617f9fe2a9dadc3e0314748e1f591a028c` |
| [discopt-dev](https://github.com/sergey-gusev94/discopt-dev) | `a624e0f296f3314243337d429ff6e9e8b8f852d6` | `a624e0f296f3314243337d429ff6e9e8b8f852d6`, upstream `main` at the merge of [#2094](https://github.com/jkitchin/discopt/pull/2094), which fixes [#2090](https://github.com/jkitchin/discopt/issues/2090) and [#2091](https://github.com/jkitchin/discopt/issues/2091) |

The earlier discopt tags are kept as `epoch1/official`, `epoch1/baseline` and `epoch2/baseline-patched`, and the
earlier SCIP tags as `epoch1/official`, `epoch1/baseline`, `epoch2/official` and `epoch2/baseline`.

Fixes to base code collected for the next move ([PROTOCOL.md](PROTOCOL.md#fixing-merged-code)):

| Solver | Fix | State |
| --- | --- | --- |
| SCIP | The relative gap limit (`limits/gap`) stopped with a gap of 0 when large objective offsets cancel; a stop by that limit now also needs a gap whose numerator is the difference of the transformed bounds, which the offsets do not enter, and whose signs and denominator are original-unit bounds with a bound on their rounding error. The benchmark sets no gap limit for the main solve, but some default heuristics give their sub-SCIPs one. Upstream issue [scipopt/scip#314](https://github.com/scipopt/scip/issues/314). | result-neutral, on `main` since [scip-dev #145](https://github.com/sergey-gusev94/scip-dev/pull/145) |
| Discopt | Node waves keep POUNCE's tape evaluations serial (`POUNCE_NL_PARALLEL_EVAL=0` while a wave runs, unless the user has set the variable), so that a nested parallel evaluation cannot hit a shared tape that is in use. Upstream discopt's workaround, commit [4585d5e](https://github.com/jkitchin/discopt/commit/4585d5e71f770b1b733f49f4d9a593a14172bcd9); the POUNCE deadlock it also avoids is [jkitchin/pounce#1271](https://github.com/jkitchin/pounce/issues/1271). The fork also fixes a race in it: when two waves overlapped, the first to end removed the setting while the other still ran; reported upstream as [jkitchin/discopt#2382](https://github.com/jkitchin/discopt/issues/2382). | result-neutral, on `main` since [discopt-dev #157](https://github.com/sergey-gusev94/discopt-dev/pull/157) |
| Discopt | An interrupt at the start of a solve, before the solve's cleanup was armed, left the model marked as owned by a running solve. Every later solve of that model then skipped restoring the user's variable bounds, so a re-solve after a parameter change could return a wrong optimum labelled optimal. The cleanup now covers the whole entry. Reported upstream as [jkitchin/discopt#2383](https://github.com/jkitchin/discopt/issues/2383). | result-neutral, on `main` since [discopt-dev #157](https://github.com/sergey-gusev94/discopt-dev/pull/157) |
| SCIP | The Farkas proof check treats a column coefficient that is zero within the dual feasibility tolerance as zero again when the column's bound is infinite, as upstream does. A baseline fix had counted these rounding residues and so rejected valid infeasibility proofs; because of it, the CTest instance check `FastMIP-cgmipviol-bell5` fails on `baseline` and `main`. | changes results, waits off `main` on [scip-dev #148](https://github.com/sergey-gusev94/scip-dev/pull/148) |
| SCIP | Products such as `x*log(c-x)` are detected as concave again where the log's argument can reach zero, as in SCIP 10.1.0; a product whose log has another use stays with the handlers that relax it through the log's auxiliary variable. A baseline fix of the log's rounding locks had removed the detection. | result-neutral, on `main` since [scip-dev #149](https://github.com/sergey-gusev94/scip-dev/pull/149) |
| SCIP | The same for `x*(c-x)^p` with a positive fractional exponent when the base can dip below zero, for example when `x <= c` with `c` not an integer; for `p > 1` only with an affine factor, because with a nonlinear factor the domain can be disconnected. A baseline fix of the power's rounding locks had removed the detection. | result-neutral, on `main` since [scip-dev #151](https://github.com/sergey-gusev94/scip-dev/pull/151) |
| SCIP | `z*log(z)` is rewritten as `-entropy(z)` again where `z` can be zero, with a domain marker that keeps `z = 0` infeasible as the baseline fix intends; the `.nl` writer writes such terms back as `z*log(z)`. A baseline fix of the domain had stopped the rewrite. At a node limit of 1000, against the baseline with the `x*log(c-x)` fix, it is better on 13 of the 20 benchmark models it changes, equal on 3 and worse on 4, with no wrong result. | changes results, waits off `main` on [scip-dev #150](https://github.com/sergey-gusev94/scip-dev/pull/150) |
| SCIP | Stop an optional node LP retry when the same two cancelling rows again fail to prove infeasibility. Root and mandatory LP recovery stay unchanged. | Matched experiment only, [scip-dev #156](https://github.com/sergey-gusev94/scip-dev/pull/156) |
| Discopt | Use the upstream workaround for repeated CPython stack allocations during search. | Matched experiment only, [discopt-dev #162](https://github.com/sergey-gusev94/discopt-dev/pull/162) |
| Discopt | Retain an iteration-limited pump point in reserve when both models accept it and ordinary diving finds no better point. | Matched experiment only, [discopt-dev #163](https://github.com/sergey-gusev94/discopt-dev/pull/163) |
| Discopt | Keep the original deadline for spatial LPs, multilinear fallback and POUNCE batches. | Matched experiment only, [discopt-dev #169](https://github.com/sergey-gusev94/discopt-dev/pull/169) |
| Discopt | Check the original deadline before continuous NLP setup, retry and dual recovery. Retain completed tightening proofs and keep a refused starting point out of the solution. | Matched experiment only, [discopt-dev #172](https://github.com/sergey-gusev94/discopt-dev/pull/172) |

Solver bugs found in the work are reported upstream:

| Solver | Issue | Fix |
| --- | --- | --- |
| SCIP | [#242](https://github.com/scipopt/scip/issues/242)–[#245](https://github.com/scipopt/scip/issues/245) | in `baseline` |
| SCIP | [#249](https://github.com/scipopt/scip/issues/249)–[#258](https://github.com/scipopt/scip/issues/258) | in `baseline` |
| SCIP | [#267](https://github.com/scipopt/scip/issues/267)–[#277](https://github.com/scipopt/scip/issues/277) | in `baseline` |
| SCIP | [#266](https://github.com/scipopt/scip/issues/266) | in `baseline`: interval powers handle integer exponents outside the 32-bit range without a stack overflow |
| SCIP | [#278](https://github.com/scipopt/scip/issues/278) | in `baseline`: convex estimators built from points outside the variable bounds cut off feasible solutions; wrong optima on p_ball_10b_5p_4d_h and p_ball_30b_7p_2d_h at 600 s |
| SCIP | [#279](https://github.com/scipopt/scip/issues/279) | in `baseline`: dual bounds published during presolving are converted once into the objective space |
| SCIP | [#280](https://github.com/scipopt/scip/issues/280) | in `baseline`: probing no longer derives equalities from bounds that are only epsilon-close; the finite-image extension retains its aggregation protection |
| SCIP | [#281](https://github.com/scipopt/scip/issues/281) | in `baseline`: the public partial-solution count is exported from shared libraries |
| SCIP | [#282](https://github.com/scipopt/scip/issues/282) | in `baseline`: expression cache tags stay unique across freeTransform; the finite-image extension retains its identity protection |
| SCIP | [#284](https://github.com/scipopt/scip/issues/284) | in `baseline`: candidate objectives are recomputed from solution values before admission; the frustrated-cycle implementation retains its gated repricing |
| SCIP | [#285](https://github.com/scipopt/scip/issues/285) | in `baseline`: repeated variables created parallel symmetry-graph edges, causing a sassy+nauty crash or a nauty wrong optimum; multiplicities and signed squares are now preserved |
| SCIP | [#286](https://github.com/scipopt/scip/issues/286) | not fixed: `SCIPtreeBranchVar` fixes a continuous variable whose domain is small only in relative terms, yielding a suboptimal certificate; the frustrated-cycle implementation refuses the tested large-offset regime |
| SCIP | [#301](https://github.com/scipopt/scip/issues/301) | proposed in the deep-pedigree revision: initialize repair sub-SCIP depth so subproblem guards work; the baseline is unchanged |
| SCIP | [#291](https://github.com/scipopt/scip/issues/291) | in `baseline`: reverse propagation recognizes odd exponents above the range of a 32-bit integer, avoiding false infeasibility |
| SCIP | [#294](https://github.com/scipopt/scip/issues/294) | in `baseline`: equal-priority plugins retain inclusion order, including after statistics, priority changes and copying |
| SCIP | [#303](https://github.com/scipopt/scip/issues/303) | not fixed: root c-MIR and flow cover cuts after presolve probing cut off the optimum of a constructed p_ball model on upstream `master`; the baseline solves that model correctly |
| SCIP | [#308](https://github.com/scipopt/scip/issues/308) | not fixed: with `limits/primal` or `limits/dual` set, the stop check reads bounds of the transformed problem before it exists and crashes; the fork's nuclear recognizer no longer calls it that early, and the benchmark sets neither limit |
| SCIP | [#309](https://github.com/scipopt/scip/issues/309) | not fixed: in the transformed and init-presolve stages, once a solution is stored, the stop check computes the gap with a function not allowed before presolving, and debug builds abort; release builds are not affected, and the fork's features no longer call the check in those stages |
| SCIP | [#314](https://github.com/scipopt/scip/issues/314) | fixed on the fork's `main` in [scip-dev #145](https://github.com/sergey-gusev94/scip-dev/pull/145), for the next baseline move: the relative gap limit stops with a reported gap of 0 when a large objective constant cancels against a fixed variable's objective term; the benchmark sets no gap limit |
| SCIP | [#246](https://github.com/scipopt/scip/issues/246) | none: performance only |
| SCIP | [#247](https://github.com/scipopt/scip/issues/247) | performance only; fixed upstream on its `v101-bugfix` branch, not in `baseline` |
| SCIP | [#310](https://github.com/scipopt/scip/issues/310) | not fixed: with `constraints/knapsack/maxsepacutsroot` or `maxsepacuts` set to 0, knapsack constraints outside the LP are not enforced and an infeasible solution is reported as optimal; the benchmark sets neither parameter |
| SCIP | [#317](https://github.com/scipopt/scip/issues/317) | not fixed: a power with a fractional exponent above 1 of a nonlinear base that can be negative, such as `(x^2-1.31)^1.5` on `[-2,2]`, is classified convex although its domain has a hole; Benders' decomposition then trusts a local NLP solve and reports a wrong optimum. Branch and bound stays correct, because the cuts remain valid, but may need many nodes. `baseline` and the fork's `main` classify the plain power the same way, and the benchmark does not use Benders; [scip-dev #151](https://github.com/sergey-gusev94/scip-dev/pull/151) applies the condition to products such as `x^2*(x^2-1.31)^1.5` |
| SCIP | [#311](https://github.com/scipopt/scip/issues/311) | not fixed: wall-clock timers read the time of day, so a backward clock step aborts debug builds and any step moves the time limit; the benchmark uses release builds, and no published time-limit row ended early |
| POUNCE | [#1271](https://github.com/jkitchin/pounce/issues/1271) | fixed upstream ([POUNCE #1272](https://github.com/jkitchin/pounce/pull/1272)) after the version the benchmark uses: `solve_nlp_batch` deadlocks when its callbacks evaluate a tape large enough for the parallel Hessian walk, because the walk holds the GIL while it waits for the Rayon pool; Discopt's node waves avoid that walk since upstream commit [4585d5e](https://github.com/jkitchin/discopt/commit/4585d5e71f770b1b733f49f4d9a593a14172bcd9), on the fork's `main` since [discopt-dev #157](https://github.com/sergey-gusev94/discopt-dev/pull/157); the harness also sets `RAYON_NUM_THREADS=1` |
| SoPlex | [#62](https://github.com/scipopt/soplex/issues/62) | not fixed: the wall-clock timer reads the time of day, so a wall-clock time limit follows clock steps; no published SCIP result is known to be affected |
| Discopt | [#1952](https://github.com/jkitchin/discopt/issues/1952)–[#1956](https://github.com/jkitchin/discopt/issues/1956), [#1958](https://github.com/jkitchin/discopt/issues/1958) | upstream [#1967](https://github.com/jkitchin/discopt/pull/1967), in `baseline` |
| Discopt | [#1964](https://github.com/jkitchin/discopt/issues/1964)–[#1966](https://github.com/jkitchin/discopt/issues/1966) | upstream [#1971](https://github.com/jkitchin/discopt/pull/1971), in `baseline` |
| Discopt | [#2090](https://github.com/jkitchin/discopt/issues/2090), [#2091](https://github.com/jkitchin/discopt/issues/2091) | upstream [#2094](https://github.com/jkitchin/discopt/pull/2094), in `baseline` |
| Discopt | [#2097](https://github.com/jkitchin/discopt/issues/2097)–[#2100](https://github.com/jkitchin/discopt/issues/2100) | fixed upstream, after the baseline: wrong results on constructed rows, and a time-limit overrun on shared sums |
| Discopt | [#2107](https://github.com/jkitchin/discopt/issues/2107) | fixed upstream after the baseline ([#2116](https://github.com/jkitchin/discopt/pull/2116), [#2128](https://github.com/jkitchin/discopt/pull/2128)), not in `baseline` or the fork's `main`: without `pyscipopt`, the independent confirmation of convex solves falls back to a simplex solver that cannot close their master problems, so `m6`, `syn20m03m`, `clay0204hfsg` and `rsyn0820m` lose their certificate and run to the limit |
| Discopt | [#2190](https://github.com/jkitchin/discopt/issues/2190) | fixed upstream after the baseline ([#2193](https://github.com/jkitchin/discopt/pull/2193)), not in `baseline` or the fork's `main`; for the next baseline move: interval sine and cosine miss the true value after argument reduction; wrong optimum on a constructed model, none on the benchmark |
| Discopt | [#2191](https://github.com/jkitchin/discopt/issues/2191), [#2192](https://github.com/jkitchin/discopt/issues/2192) | fixed upstream after the baseline ([#2194](https://github.com/jkitchin/discopt/pull/2194)), not in `baseline` or the fork's `main`: the interval-Hessian convexity certificate treats exponents near an integer as exact, and drops a denominator Hessian below 1e-300; wrong optima on constructed models, neither fires on the benchmark |
| Discopt | [#2198](https://github.com/jkitchin/discopt/issues/2198) | fixed upstream after the baseline ([#2199](https://github.com/jkitchin/discopt/pull/2199)), not in `baseline` or the fork's `main`: the odd-power hull uses the secant as a facet when its tangency search misses a root near zero; wrong optimum on a constructed model, not reached on the benchmark |
| Discopt | [#2245](https://github.com/jkitchin/discopt/issues/2245) | fixed upstream after the baseline ([#2248](https://github.com/jkitchin/discopt/pull/2248)) and ported to the fork in [#138](https://github.com/sergey-gusev94/discopt-dev/pull/138). The matrix feasibility check had accepted overflowing row violations. The full 60 s comparison found no wrong results, errors, lost completions or measurable timing change. |
| Discopt | [#2252](https://github.com/jkitchin/discopt/issues/2252) | fixed upstream after the baseline ([#2255](https://github.com/jkitchin/discopt/pull/2255)): routes round an integer bound just off an integer differently, so a constructed model certifies an optimum that a point accepted by `verify_point` beats |
| Discopt | [#2253](https://github.com/jkitchin/discopt/issues/2253) | fixed upstream after the baseline ([#2254](https://github.com/jkitchin/discopt/pull/2254)): `verify_point` applies its relative bound tolerance to integer columns and accepts integers up to 1e-4·\|bound\| outside the declared bounds |
| Discopt | [#2258](https://github.com/jkitchin/discopt/issues/2258) | fixed upstream after the baseline ([#2260](https://github.com/jkitchin/discopt/pull/2260)), not in `baseline` or the fork's `main`: duplicate entries in a matrix passed to `add_linear_constraints` are summed in binary64, differently on each path; a constructed row that is exactly `x <= 1` lets the solve report x = 10 as optimal, a point `verify_point` rejects |
| Discopt | [#2312](https://github.com/jkitchin/discopt/issues/2312) | fixed upstream after the baseline ([#2320](https://github.com/jkitchin/discopt/pull/2320)), not in `baseline` or the fork's `main`: the feasibility checks pass any row violated by at most 1e-12 without a distance check, so on rows with derivatives below 1e-8 they accept points far from feasible; wrong certified optimum on a constructed model, none on the benchmark |
| Discopt | [#2313](https://github.com/jkitchin/discopt/issues/2313) | fixed upstream after the baseline ([#2320](https://github.com/jkitchin/discopt/pull/2320)), not in `baseline` or the fork's `main`: two bound helpers round an exact 0 down to a negative subnormal; the bound stays valid, and nine published instances carry one with no class changed |
| Discopt | [#2314](https://github.com/jkitchin/discopt/issues/2314) | fixed upstream after the baseline ([#2320](https://github.com/jkitchin/discopt/pull/2320)), not in `baseline` or the fork's `main`: the nonlinear exit gate returns NaN or −inf, and passes a violated point, when a Jacobian entry is infinite; not observed on the benchmark |
| Discopt | [#2382](https://github.com/jkitchin/discopt/issues/2382) | fixed on the fork's `main` in [discopt-dev #157](https://github.com/sergey-gusev94/discopt-dev/pull/157), for the next baseline move: when two node waves overlap, the first to end removes `POUNCE_NL_PARALLEL_EVAL=0` while the other still runs; the benchmark runs one solve per process; also fixed upstream in [#2386](https://github.com/jkitchin/discopt/pull/2386) |
| Discopt | [#2383](https://github.com/jkitchin/discopt/issues/2383) | fixed on the fork's `main` in [discopt-dev #157](https://github.com/sergey-gusev94/discopt-dev/pull/157), for the next baseline move: an interrupt at the start of a solve leaves the model marked as owned, so later solves keep tightened bounds and a re-solve after a parameter change can return a wrong optimum labelled optimal; the benchmark never interrupts a solve; also fixed upstream in [#2386](https://github.com/jkitchin/discopt/pull/2386) |
| Discopt | [#2384](https://github.com/jkitchin/discopt/issues/2384) | test suite only: three ipopt-backend tests fail instead of skipping without cyipopt; the fork skips them since [discopt-dev #157](https://github.com/sergey-gusev94/discopt-dev/pull/157); fixed upstream in [#2386](https://github.com/jkitchin/discopt/pull/2386) |
| Discopt | [#2315](https://github.com/jkitchin/discopt/issues/2315) | fixed upstream after the baseline ([#2320](https://github.com/jkitchin/discopt/pull/2320)), not in `baseline` or the fork's `main`: the matrix gate loses its term-scaled tolerance when a row's term sum overflows; needs magnitudes above 1e308, which no benchmark model has |
| Discopt | [#2316](https://github.com/jkitchin/discopt/issues/2316) | [Upstream fixed](https://github.com/jkitchin/discopt/pull/2320) missing time limits in spatial dive, pump and cut-round LPs after the baseline. The original runs overran on `sonet24v2` at 600 s and `crossdock_15x8` at 60 s without changing a class or decision. Only the matched experiment limits these LPs to the time left. |
| Discopt | [#2317](https://github.com/jkitchin/discopt/issues/2317) | fixed upstream ([#2320](https://github.com/jkitchin/discopt/pull/2320)); it occurred only on upstream `main` after the baseline, not in `baseline`: the root-cut stage raises `ValueError` on a constraint with an infinite slope at a fixed variable; no published result is affected |
| Discopt | [#2394](https://github.com/jkitchin/discopt/issues/2394) | Closed upstream. In the benchmark baseline the native model loses the deadline. The multilinear fallback can then rebuild the McCormick relaxation seven times and overrun by minutes. Both original comparisons lost the result on `autocorr_bern55-41`. The matched experiment carries the deadline into the fallback. |
| Discopt | [#2401](https://github.com/jkitchin/discopt/issues/2401) | Performance only. The matched experiment backports [the upstream workaround](https://github.com/jkitchin/discopt/pull/2403). On the benchmark baseline, `solve_model`'s large frame (~9 KiB, over 1,000 locals) and stacked solve decorators consume over 80% of CPython's 16 KiB frame-stack chunk before branch and bound begins, so hot per-node LP and B&B helpers repeatedly straddle the boundary and trigger `mmap`/`munmap` page-fault thrashing on Python 3.12 (and Python 3.13 before 3.13.18; fixed in CPython `gh-142183` for 3.13.18+ and 3.14.4+); reproduced on upstream `main` on `ex8_1_6` |
| Discopt | [#2956](https://github.com/jkitchin/discopt/issues/2956) | Open upstream on 2026-12-28. Node preparation can shift the POUNCE batch deadline. The matched experiment caps it at the original deadline. |
| Discopt | [#2957](https://github.com/jkitchin/discopt/issues/2957) | Open upstream on 2026-12-28. The matched experiment tests the proposed fallback for a feasible last iterate. |
| Discopt | [#2958](https://github.com/jkitchin/discopt/issues/2958) | Open upstream on 2026-12-28. Repeated pump projections can duplicate work. Skipping a round can change the subsequent heuristic search. These comparisons include no fix for this issue. |
| Discopt | [#2959](https://github.com/jkitchin/discopt/issues/2959) | Open upstream on 2026-12-28. A stalled numerical repair can withdraw a valid bound. The small reproducer does not identify the cause of a lost benchmark finish. These comparisons include no fix for this issue. |
| SCIP | [#347](https://github.com/scipopt/scip/issues/347) | Open upstream on 2026-12-28. Symmetry component handling can start after expiry. The reproducer isolates that work on a separate model. These comparisons include no change to symmetry handling. |
| SoPlex | [#65](https://github.com/scipopt/soplex/issues/65) | Open upstream on 2026-12-28. A warm start can yield an invalid infeasibility certificate. SCIP rejects it. The matched experiment limits repeated recovery work in one verified case. |

Reflection-rescue silently refused on main from 2026-11-08 until the integration fix on 2026-11-14 in [scip-dev #68](https://github.com/sergey-gusev94/scip-dev/pull/68): its closed event-handler allowlist rejected the new fractional-root handler and later registrations. Main run 42711682294 therefore lost its five autocorrelation gains. The fix admits compatible handlers, admits potentially interfering handlers only while their switches are off, and checks retained callbacks after a switch is disabled. The main activation smoke check now covers every feature decided `on`.

GitHub Actions are disabled in both solver repositories so that pushes do not run the upstream
CI. The SCIP repository omits upstream history because an old upstream commit
contains a file larger than GitHub's 100 MB limit. The local clone keeps the
official repository as the `upstream` remote.

## Running a benchmark

Push the candidate branch to the solver repository, then queue the run with
[tools/dispatch.py](tools/README.md), which submits the **Benchmark** workflow when the
runner is free:

```sh
python3 tools/dispatch.py add --name scip-my-feature --solver scip --candidate feat/my-feature \
  --set full --time-limit 60 --feature my-feature --affected scip-my-feature \
  --cand-opts "misc/my-feature=TRUE"
```

Workflow inputs:

| Input | Meaning |
| --- | --- |
| `solver` | `discopt` or `scip` |
| `candidate`, `base` | branch, tag or commit of the solver repository; `base` defaults to `baseline` |
| `set` | a list in `sets/`, or `affected/<name>` for `sets/affected/<name>.txt` |
| `time_limit` | seconds per solve |
| `base_opts`, `cand_opts` | per-arm options, as space-separated `key=value` pairs |
| `feature` | optional: the name in the feature's marker lines or of its SCIP plugin, which can differ from the feature's own name |
| `affected` | optional: the name of a list `sets/affected/<name>.txt` |
| `token` | set by the dispatcher; it only labels the run so the dispatcher can find it |

Options are environment variables for discopt (for example
`DISCOPT_NATIVE_LP=highs`) and SCIP parameters for SCIP (for example
`constraints/nonlinear/checkvarlocks=d`). With equal base and candidate
commits, options compare settings of one build.

The workflow and all lists come from the checked-out `main` of this repository.
A feature's affected list must therefore be committed here, on `main`, before its
run is queued, even though the feature's pull request is in a solver repository.

### Fixed profile

Every run solves **both arms side by side**: each instance is solved by both builds
in one job, with the two solves next to each other in a random order. Base results
are never reused, because drift between runs is larger than the effects measured.
An unfinished output directory resumes with its finished solves and its original
metadata kept. It stops unless the solver, set, instances, time limit, memory limit,
workers, commits, options, feature, affected set, build recipe and harness commit all match.
A truncated last line in `results.jsonl` is dropped, and an exception while starting a
solve is recorded as an error result for that solve.

The workflow always uses 24 workers, with automatic CPU placement and no pinning.
Solves are single-threaded. SCIP has a 16000 MB memory limit per solve; discopt has
no memory limit. `bench.py run --workers N` exists for local use only. Other users'
jobs can run on the server and affect the wall-clock times of both arms.

The server has one runner, so benchmarks run one at a time. GitHub cancels a run that
has waited more than 24 hours for the runner, so planned runs go through the
[queue](tools/README.md#queue).

### Results

The job summary shows the report, ending with a collapsed table of every
instance. With an `affected` list, the report has an "Affected set A" and an "Outside A"
section. The run's artifact holds the full data:

- `instances.csv`: one row per requested instance with both arms' class, status, time,
  objective, bound, final gap, nodes, LP iterations, root bound, primal-dual integral,
  the activity of the run's feature, and (when primal checking ran) each arm's primal check
  tier, winning vector (`raw` or `polished`), raw maximum unscaled/scaled/integrality
  violations and objective difference;
- `results.jsonl`: every solve record, the raw data. A plugin's last
  `[<name>] refused: <reason>` line is kept under `refusals`, for diagnosis only;
- `primal_check.jsonl`: per-solve external primal feasibility check results (raw and
  MINLPLib-polished residuals, `raw_tier`, `polished_tier`, `tier_vector` and graduated flags);
- `notable_solutions/`: MINLPLib-named `.sol` + `.meta.json` files exported (via `.col`
  column maps, using the exact vector that earned the tier) for passing solves that improve
  on MINLPLib's `primalbound`, finish `optimal` with no reference `primalbound`, or are
  `fail` or `marginal`;
- `report.md`, `summary.json`;
- `run.json`: settings, commits, the requested instances, the affected list and the
  package files of the resolved conda environment (`deps`).

Full compressed primal vectors for every solve in a run are stored as `solutions.tar.gz`
on the server and uploaded as a separate `solutions-<run-id>` artifact. Copy the core files
with `tools/collect.py <run-id> <solver>-<feature>` (add `--solutions` to copy points at
tier `zero_fp` or `minlplib` that improve the reference or finish `optimal` with no
reference value permanently into `report/solutions/`); artifacts expire. The
server also keeps every solver's full output under
`~/minlp-bench-data/runs/<run>/work/<instance>.<base|cand>/`.

A requested instance without a record in both arms is listed as unpaired in the report and
in `summary.json`, marked `missing` in `instances.csv` and left out of every comparison. A
wrong result or error on the arm it does have still counts.

### Per-solve data

| Field | SCIP | discopt |
| --- | --- | --- |
| `lp_iterations` | sum of the disjoint rows of the LP statistics table, including strong branching and conflict analysis | the `lp/iters` counter of the LP and MILP routes; none on spatial branch and bound |
| `root_bound` | "Final Dual Bound" of the "Root Node" statistics | `SolveResult.root_bound` |
| `pdi` | "primal-dual" integral of the statistics, divided by 100: gap fraction × seconds | none: the result has no bound history, and the callbacks that could build one change the solve |
| `plugins` | `{name: {time, calls, changes}}` from the presolver and separator tables | none |
| `features` | marker lines | marker lines |
| `user_time`, `system_time`, `minor_faults` | the kernel's resource usage of the solver process and of child processes it waited for: CPU seconds in the solver's own code, CPU seconds in the kernel on its behalf, and minor page faults | the same |

A solve that is killed has no statistics, so its fields are empty, except the three resource fields, which the kernel reports for any process. A feature reports its
activity by printing lines to the solver's output:

```
[feature] name=<name> applicable=<0|1> acted=<0|1> seconds=<float>
```

Discopt's `main` prints these lines only when `DISCOPT_FEATURE_MARKERS=1`, and
`solvers/discopt_worker.py` sets that. The variable moves output only, so it needs no new self-comparison.

Per solve and name, `applicable` and `acted` combine as OR and `seconds` as a sum. For
SCIP, a feature with no marker line whose name matches a plugin uses that plugin's statistics:
seconds are its time and applicable means calls > 0. Acted means changes > 0; with zero changes it
is unknown, because the tables don't count a proof of infeasibility or optimality. SCIP's tables cut
names to 17 characters, and the match does too.

`solvers/discopt_worker.py` and the parsers in `bench.py` are part of how results are
produced. Changing them or how solves run is a harness change, which needs a new
self-comparison.

## Test sets

| Set | Instances | Selection |
| --- | ---: | --- |
| `smoke` | 50 | at most 100 variables, one per family |
| `dev` | 200 | at most 1000 variables, at most two per family |
| `full` | 1609 | every MINLPLib instance available as `.nl` |
| [`holdout`](holdout/README.md) | 1609 | first numerical draw, one variant of each model in `full` |
| [`confirmation`](holdout/README.md) | 1609 | second draw with a fresh seed, the same models and the same transformations |

Both draws measure sensitivity to new data on familiar models. The original
reference bounds do not apply. Fix the solver versions, settings and reporting
rule before examining a draw. See the [generation and validation instructions](holdout/README.md),
[study design](holdout/study.md) and [instructions for replaying the audit](holdout/replay.md).

`smoke` and `dev` contain only instances with a known feasible value and
bound, chosen with a fixed seed by [sets/make_sets.py](sets/make_sets.py)
from three equally weighted groups: integer convex, integer nonconvex and
continuous nonconvex. Both sets are development sets: results on them guide
work but are not a held-out evaluation.

The standard time limit is 60 s for every set, so that results are
comparable. As a reference, a SCIP run of `full` at 60 s with 24 workers took about
75 minutes. Competing server load can change that.

To run another selection, add a list of instance names as `sets/<name>.txt`
and pass `<name>` as the set. Lists of affected instances are in `sets/affected/`
and are passed as `affected/<name>`.

## How results are judged

Each solve is classified before timing is compared, using the MINLPLib best
known feasible value and best known bound:

- **wrong**: claims infeasibility although a feasible point is known, reports
  a bound that cuts off a known feasible value, reports a solution better than
  the proven bound, or claims optimality with a worse value than the known
  one (tolerance 1e-6 absolute plus 1e-4 relative);
- **solved**: claims optimality or infeasibility, consistent with the reference;
- **unverified**: claims optimality or infeasibility, but MINLPLib has no
  reference to check it;
- **limit**: stopped by a time, memory or node limit, or killed;
- **error**: crashed or produced no result.

A solve killed before it prints its final statistics has no final results.
For SCIP, the objective and bound of a solve without final statistics are the
primal and dual bound of the last complete line of its progress table. A
killed solve's values are checked like any other values: a bound that cuts
off a known feasible value makes it wrong. A crashed solve stays an error.
These values are printed with seven significant digits, so their rounding
error is far below the check tolerance, and they are the last ones SCIP
printed, which can be older than the kill. They are read when the solve
finishes, so only SCIP solves run with a `bench.py` that reads them have them. discopt reports
its result only at the end, so a killed discopt solve has no objective or
bound.

On runs with solution capture enabled (the default in `bench.py run`; pass
`--no-save-solutions` for the legacy no-export path), both solvers write their final primal
vector in `.nl` column order at 17 significant digits (`SCIP` via `-AMPL` mode; `discopt`
via `solvers/discopt_worker.py` after `result.json` is written). Because measured run time
is process wall-clock time, it includes writing the `.sol` file, and enabling solution
capture is a harness change that requires a new 60 s self-comparison for both solvers before
decision runs. Strictly after all timed solves finish, `tools/check_solutions.py` runs a
standalone C evaluator (`tools/nl_check.c`) linked against classic AMPL Solver Library
(`ampl-asl=1.0.0`, listed in `env/scip-deps.yml` and shared with neither solver's parser) on
the exact `.nl` files. Each point is evaluated both raw and after MINLPLib-style polishing
(discrete variables rounded and variables clamped to finite bounds). Constraint residuals are
measured unscaled, relative to `max(1, |rhs|)`, and on the term scale
`max(1, |rhs|, max_j |g_j x_j|)`. Polishing is admissible when the raw point has finite bound
violation at most 1e-6 relative, integrality at most 1e-5 and SOS violation at most 1e-6. One
tier ladder is applied to the raw vector and, when admissible, to the polished vector, taking
the better tier (preferring polished on a tie unless polishing passes only on the term scale):
`zero_fp` (binary64 zero unscaled violation), `minlplib` (the benchmark's MINLPLib bar:
unscaled violation at most 1e-8), `solver` (the benchmark tolerance: term-scaled row,
relative bound and SOS violation at most 1e-6 and integrality at most 1e-5, matching
Discopt's verifier scale and looser than SCIP's default test on rows with cancellation),
`marginal` (up to 1e-4, with 1e-4 + 1e-6 bound allowance), and `fail` (above the marginal
bar, domain error, or objective mismatch beyond `tol()`). Optimal solves require two-sided
objective agreement; unfinished solves still fail optimistic claims (`obj_eval` worse than
reported) while accepting conservative epigraph slack (`obj_eval` strictly better than
reported, as with SCIP's nonlinear-objective epigraph inequality), flagging it in `report.md`
and still marking the solve **wrong** if `obj_eval` contradicts the dual bound. Missing or malformed `.sol` files
(`missing`), solves without an objective (`no_incumbent`), unsupported `.nl` constructs
(`unsupported`) and checker errors or resource limits (`check_error`) are reported separately
without promoting the solve to **wrong**. A `fail` tier promotes the solve to **wrong**
(including on unfinished solves with an incumbent); raw hard failures rescued by admissible
polishing and passing points with `max_cons_rel > 1e-4` ("passes on the term scale only") are
flagged in `report.md`. Earlier archived runs predating solution capture checked objective
values and bounds only and are reported unchanged.

A claimed optimum better than the known value but within the known bound counts as solved. Known limits of the
MINLPLib reference data (from the September 2026 bound audit in
`minlp-notes/research-20260929`):

- The OSIL models of kan_r3_h1_n4/n5/n9 and kan_r5_h1_n3/n5/n8 have no exactly
  feasible point, although MINLPLib lists feasible values within tolerance. A
  correct claim of infeasibility on them is classified wrong. They are only in
  `full`.
- Some listed values come from points that are feasible only within
  tolerances, so they can lie slightly beyond the exact optimum; such
  differences are usually far below the check tolerance. An exception is
  sepasequ_convent: MINLPLib lists a point with value 481.12 that violates
  its constraints by only 1.6e-8, while other solvers prove bounds of about
  482.50. A solver that accepts that point is classified wrong. It is in
  `dev` and `full`.
- The SCIP baseline has wrong flags on emfl050_5_5, ex7_3_5, hybriddynamic_fixedcc and
  hybriddynamic_varcc in each arm of its self-comparison. The audit attributed emfl050_5_5 to a
  listed feasible value below the exact optimum, and the other three to points accepted within
  SCIP's feasibility tolerance. Before the baseline included the fix for a SCIP bug
  ([#278](https://github.com/scipopt/scip/issues/278)), p_ball_10b_5p_4d_h and p_ball_30b_7p_2d_h
  were also wrong at 600 s in each arm; with the current baseline neither is wrong.
- The Discopt baseline is wrong on radar-2000-10-a-6_lat_7 in each arm of its 600 s
  self-comparison: its incumbent is feasible only within a tolerance of 1e-6 and lies 1.02 below
  the proven optimum.
- The audit found invalid bounds reported by individual solvers on 15
  instances, but the best known bounds used here are valid within the check
  tolerance.

Times are wall-clock times per solve, including model loading. Shifted
geometric means use a 1 s shift at time limits up to 60 s and a 10 s shift above,
as recorded in `run.json`, and count unfinished solves at the time limit. A ratio
is taken between the shifted means, before the shift is subtracted. Solves are
killed at 1.5 × the time limit + 30 s.

Instances that both arms stop at a limit are compared by gaps, in a section
after the times. The gap between values a and b is |a − b| / max(|a|, |b|):
0 when they agree within the check tolerance, and 1 when either is missing or
their signs differ. For each arm the report gives the number of solves with
an incumbent and three mean gaps: the final gap between the incumbent and the
bound, and the primal and dual gaps, the distances of the incumbent and the
bound to the MINLPLib best known feasible value. The last two use only
instances with a known feasible value. They are distances, not shortfalls: an
incumbent better than a non-optimal best known value also has a positive
primal gap. Improvement is measured by paired counts: the report counts the
instances where the candidate's incumbent and bound are better than, worse
than or the same as (equal within the check tolerance) the base's, and the instances
where both arms lack the value. In minimization a lower incumbent and a
higher bound are better, in maximization the reverse; a missing value is
worse than any value. The gaps do not change the class counts or the times.
The report computes them from the stored results, so `bench.py report` adds
the section to earlier runs too, from the values those runs recorded; it does
not recover objectives or bounds of killed SCIP solves that an earlier
version did not read. In `instances.csv`, `base_gap` and `cand_gap` are the
final gaps of limit solves.

Two arms that both finish with objectives differing beyond the check tolerance cannot
both be right. The report flags this as a correctness problem even when both pass the
checks above or MINLPLib has no reference.

[tools/decide.py](tools/README.md#deciding) computes the recommended outcome and next action from these results.

Each solve runs with one solver thread in a minimal environment, so ambient solver variables on the server
cannot change a configuration. The two arms of an instance are queued next
to each other in a random order. To avoid extra solver concurrency, the
discopt worker sets `DISCOPT_MILP_CONCURRENT_CROSS=0` (only `0` turns it off), overriding
upstream's default for both arms. discopt then runs its presolve-free HiGHS
cross-check after the main MILP solve, and only when that solve proves
optimality or infeasibility, instead of in a thread beside it; a solve stopped
at a limit reports the main solve's bound alone, as discopt did before #1920.
Set `DISCOPT_MILP_CONCURRENT_CROSS=1` in `base_opts` or `cand_opts` to run it
concurrently. Each discopt record stores the effective value as
`milp_concurrent_cross`.

## Pinned versions

- MINLPLib files: checksums in [data/minlplib.sha256](data/minlplib.sha256).
- discopt: Python and Rust versions in
  [solvers/toolchain.env](solvers/toolchain.env); Python packages in
  [solvers/discopt-constraints.txt](solvers/discopt-constraints.txt). The
  native build tools come from conda-forge
  ([env/discopt-deps.yml](env/discopt-deps.yml)): gcc and g++ 15.3.0, which
  also link the extension, CMake 4.4.4 and make 4.4.1 for crates that build
  C++ sources (highs-sys builds HiGHS), and libclang 21.1.8 for bindgen.
  [solvers/build_discopt.sh](solvers/build_discopt.sh) uses them without
  activating the environment, points bindgen at the compiler's sysroot headers
  rather than the host's, and links libstdc++ statically, so the extension
  needs only the C library and libgcc_s of the system, not a recent
  libstdc++. Setup records the resolved environment in
  `~/minlp-bench-data/conda/discopt-deps.lock`.
  Every discopt build, in both benchmark arms, also installs Clarabel 0.10.0
  as an optional conic solver for features that opt in, such as
  `DISCOPT_CHORDAL_SHOR`. The baseline does not import Clarabel and is
  unaffected by its presence. This version needs only the pinned NumPy and
  SciPy packages.
- SCIP: SoPlex `v8.1.0` and PaPILO `v3.0.2`, the versions of the SCIP
  Optimization Suite 10.1.0; Ipopt 3.14.20 and Boost 1.92.0 from conda-forge
  ([env/scip-deps.yml](env/scip-deps.yml)). Compilers and CMake come from
  conda-forge without pinned versions; Setup records the resolved environment
  in `~/minlp-bench-data/conda/scip-deps.lock`. SCIP uses PaPILO in its milp
  presolver, which runs only when all remaining constraints are linear.
  PaPILO is built as a library with the Boost headers only, without TBB, GMP
  and quadmath. SCIP runs it with one thread by default
  (`presolving/milp/threads = 1`), which gives the same results as a build
  with TBB run with one thread; SCIP's own Makefile build also uses PaPILO
  without TBB by default. ZIMPL, GMP and readline are not used.

Every build is cached under
`~/minlp-bench-data/builds/<solver>/<commit>-<recipe>`, where `<recipe>` is a
short hash of the build scripts and pinned versions, of the lock file of the
conda environment the build uses and, for SCIP, of the pinned SoPlex and
PaPILO versions.
A change to any of them rebuilds the solver.

## Server setup

Needs no administrator rights.

1. Install a self-hosted runner for this repository with the label
   `minlp-bench` (Settings → Actions → Runners → New self-hosted runner), and
   start it with `./run.sh` inside `tmux` from a shell where `conda` works.
2. Run the **Setup** workflow once. It runs [env/setup.sh](env/setup.sh), which
   installs uv and Rust into the home directory, creates the conda environments
   for SCIP and for the native build tools of discopt, and downloads MINLPLib.
   Run it again after changing [env/scip-deps.yml](env/scip-deps.yml),
   [env/discopt-deps.yml](env/discopt-deps.yml) or
   [solvers/toolchain.env](solvers/toolchain.env), so that the server has the
   new packages and toolchain. A discopt build stops with a message naming
   `discopt-deps.lock` until Setup has created that environment.

The runner reads the private solver repositories with the GitHub access of
the server account. If that account has none, add a fine-grained token with
read access to their contents as the `SOLVER_REPO_TOKEN` repository secret.

Runs can also be started directly on the server from a clone of this
repository:

```sh
python3 bench.py run --solver scip --base baseline --cand my-feature --set smoke --time-limit 30
python3 bench.py report ~/minlp-bench-data/runs/<run>
```

Checks run locally; this repository has no CI job for them. Before opening or merging a pull
request, run `python3 -m pytest tests -q` and `python3 tools/check_repo.py`.
