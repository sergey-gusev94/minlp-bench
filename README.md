# minlp-bench

Benchmark harness for comparing solver changes against a fixed baseline on
MINLPLib. A run builds two commits of one solver, solves every instance of a
test set with both, checks each result against the MINLPLib reference
values, and reports the differences. Runs execute on the experiment server
through a self-hosted GitHub Actions runner attached to this repository only.

[PROTOCOL.md](PROTOCOL.md) describes how features are developed, measured
and decided on with this harness; [report/](report/) holds the resulting
report and the decisions ledger.


## Solver repositories and baselines

Each benchmark compares a candidate commit with the `baseline` tag of its
solver repository, unless another base is given.

| Repository | Baseline (`baseline` tag) |
| --- | --- |
| [discopt-dev](https://github.com/sergey-gusev94/discopt-dev) | Official `jkitchin/discopt` `main` at `8740242d1688072bd9b444cc106a5b2370ccad86` (2026-10-26, the merge of [#1998](https://github.com/jkitchin/discopt/pull/1998)), whose full CI passed; includes the fixes for [#1952](https://github.com/jkitchin/discopt/issues/1952)–[#1956](https://github.com/jkitchin/discopt/issues/1956) and [#1958](https://github.com/jkitchin/discopt/issues/1958) ([#1967](https://github.com/jkitchin/discopt/pull/1967)) and for [#1964](https://github.com/jkitchin/discopt/issues/1964)–[#1966](https://github.com/jkitchin/discopt/issues/1966) ([#1971](https://github.com/jkitchin/discopt/pull/1971)). The `official` tag stays at `c974c4ac0511ef088040b65756f99c33996f1aa6` (2026-10-23), the commit the work started from |
| [scip-dev](https://github.com/sergey-gusev94/scip-dev) | Corrected source `b4a481d944097755c652877421d4d40ba043f3fa`, through annotated tag `94246651ae80fcfcb631fc4b68049caf3f1d30c7` and new holding branch `baseline/corrected-20261031`. The tag moved after reviewed source correction and full comparison `41167673425`. **Frozen:** fresh [self-comparison `41243606306`](https://github.com/sergey-gusev94/minlp-bench/actions/runs/41243606306), its own BASE and descriptive source/profile-specific noise have two complete official DATA PASS receipts and ROOT acceptance. The [actual freeze receipt and six queued comparisons](report/data/scip-b4-actual-freeze-20261031/README.md) record the release; new feature performance remains UNMEASURED. Old AB5, its annotated object, holding branch and self `40779254550` remain preserved for historical measurements. Solver `main` remains at historical `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`; all PRs remain unmerged. The [baseline chapter](report/chapters/baselines.tex) retains the exact fixes, source history, qualification and limitations. |

Discopt's existing tag remains a historical measurement reference, not a renewed
correctness endorsement. Its known affine-source defect and practical recovery
work keep future feature comparisons held; the tested PR30 correction was not
promoted after its loss of solving coverage.

In both repositories, the `official` tag marks the official commit the work starts
from and never moves. The `baseline` tag moves only for the reasons and by
the steps in [PROTOCOL.md](PROTOCOL.md#2-baselines). GitHub Actions are
disabled in both solver repositories so that pushes do not run the upstream
CI.

The SCIP repository omits upstream history because an old upstream commit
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
  objective, bound, final gap, nodes, LP iterations, root bound, primal-dual integral
  and the activity of the run's feature;
- `results.jsonl`: every solve record, the raw data;
- `report.md`, `summary.json`;
- `run.json`: settings, commits, the requested instances and the affected list.

Copy the data with `tools/collect.py <run-id> <solver>-<feature>`; artifacts expire. The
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

A solve that is killed has no statistics, so its fields are empty. A feature reports its
activity by printing lines to the solver's output:

```
[feature] name=<name> applicable=<0|1> acted=<0|1> seconds=<float>
```

Per solve and name, `applicable` and `acted` combine as OR and `seconds` as a sum. For
SCIP, a feature with no marker line whose name matches a plugin uses that plugin's statistics:
seconds are its time, applicable means calls > 0 and acted means changes > 0. SCIP's tables cut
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

The check uses only objective values and bounds; it does not test the
returned solution against the model. A claimed optimum better than the known
value but within the known bound counts as solved. Known limits of the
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
- The historical frozen AB5 SCIP baseline's accepted self-comparison
  `40779254550` retains four wrong-class flags in each arm:
  emfl050_5_5, ex7_3_5, hybriddynamic_fixedcc and hybriddynamic_varcc.
  These remain flagged; the source freeze neither waives them nor establishes
  global solver correctness. The
  [accepted AB5 self evidence](report/data/scip-baseline-transition/frozen-ab5-self/results.tex)
  retains the individual flags, inherited limitations, errors and costs.
  The earlier reference audit attributed emfl050_5_5 to a listed feasible
  value below the exact optimum and the other three to points accepted within
  SCIP's feasibility tolerance. The historical a767 epoch had five wrong
  results including sepasequ_convent; its source-specific results remain in
  the [baseline history](report/baselines/frozen-references.tex).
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

[tools/decide.py](tools/README.md#deciding) computes the default outcome from these results.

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

The harness is tested with `python3 -m pytest tests -q`, which the Check workflow also runs,
along with `tools/check_repo.py`, on pull requests and on pushes to `main`. That workflow runs on
GitHub's own machines, never on the benchmark runner, and it does not start a benchmark.

## Numerical restoration theory checkpoint (31 October 2026)

The [engineering document](report/engineering.pdf) now includes the complete
reviewed Discopt numerical-restoration derivation and completion refinement.
The plan distinguishes numerical primals from exact-witness interval
certificates and includes directed objective and projection exports.
[Integration evidence](report/data/discopt-numerical-restoration-plan-20261031/root-integration.json)
records the reused mathematical reviews and affected-report check. Native
implementation, source coverage and speed benefit remain unqualified; both
feature-comparison holds remain. No baseline, default or benchmark finishing
rule changes.

The [source-reach audit](report/data/discopt-affine-source-reach-20261031/root-integration.json)
records complete decoding of twelve official models and a full identity/header
screen. None of those twelve original models is wholly affine; the other
1,597 bodies remain semantically unexamined. A binary-square reduction is
a narrow research seed, with useful native reach and payoff still unqualified.

The [bounded binary-square extension](report/data/discopt-binary-square-reach-20261031/root-integration.json)
records 64 additional selected sources: 35 complete decodes and 29 partial
refusals. Four additional source-only qualifiers broaden fixtures, but do not
establish consequential speed potential. Production and further broad scanning
are deferred; native activation and payoff remain unqualified.

The [minimal-correction assessment](report/data/discopt-minimal-correction-assessment-20261031/root-integration.json)
explains why correcting final coefficient summation alone does not close the
consumer, fallback, lifetime and result contracts. Production restoration remains
deferred. One bounded convex-MIQP route trace and a complementary independent
separable-certificate study are the next research steps; neither is a code release.

The engineering report also preserves the complete reviewed `st_miqp3` ownership
trace and exact separable quadratic certificate study. The trace identifies
conditional primal/dual role errors and enclosing-deadline obligations; it does
not establish a new final false-optimal solve. Separate upstream repairs should
keep the Model MIQP route suspended. The certificate proposal stays deferred:
known examples offer weak or already available bounds, and native payoff remains
unestablished. Accepted scientific reviews are reused; report review covers the
changed sections and affected contracts. No new speed result, measured decision,
main-report/count change, baseline/default transition or merge follows.

The engineering report records the qualified MIQP result-authority repair in
Discopt PR31 (`f0fc221337af632b80a356d902f724e136b92527`), stacked on the
unchanged PR30 source. Checked primal values and valid dual floors are separate;
lazy veto/failure transitions withdraw stale primal evidence. Thirty focused
Python tests, 342 Rust B&B tests and both independent complete source reviews
pass. Broader failures, local-only binary custody and a missing compiler-failure
source preimage remain explicit. Model MIQP is still suspended; no combined
deadline, restored finish, DATA or speed qualification follows. Report review
covers changed and affected sections, with unchanged scientific coverage reused.

The engineering report also records the separately qualified enclosing-deadline
repair in Discopt PR32 (`b8c685459b693ee67a720fa1a120145a91cde758`). The final
focused suite passes 145 tests with two skips, including 27 new deadline cases;
both independent complete SOURCE reviews pass. Six legacy Model-route failures
reproduce at base. Soft-deadline/nonpreemption limits, explicit no-limit policy,
private-environment custody and incomplete transient-history retention remain
visible. Model MIQP stays suspended. PR31/PR32 composition, activation, DATA and
speed remain unqualified; no baseline/default/count/decision change or merge
follows. Report review covers only changed and affected content.
