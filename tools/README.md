# Tools

These scripts use only the Python standard library, apart from `gh` for the ones that talk to GitHub and matplotlib
for `plots.py`, which draws the report's figures.
`tools/metrics.py` holds the metrics and the recommendation; `bench.py report` and the scripts below compute through it.

| Script | Purpose |
| --- | --- |
| `decide.py RUN_DIR... --class G\|C\|B [--affected FILE] [--noise FILE] [--reference RUN_DIR] [--solver-deterministic] [--json]` | the numbers, flags, recommended outcome and next action |
| `noise.py RUN_DIR...` | writes `report/noise/<solver>.json` from self-comparisons, with the fairness numbers of each |
| `dispatch.py add\|once\|status` | the queue of benchmark runs |
| `collect.py RUN_ID NAME [--solutions]` | copies a run's four core files to `report/data/<NAME>/<RUN_ID>/` (with `--solutions`, also archives points at tier `zero_fp` or `minlplib` that improve the reference or finish `optimal` with no reference value into `report/solutions/`) |
| `check_solutions.py build\|check\|run` | compiles and runs `tools/nl_check.c` (linked against `ampl-asl`) to externally verify primal points against `.nl` models, pack `solutions.tar.gz`, and export MINLPLib-named `.sol` files |
| `check_repo.py [--warn-only]` | checks file sizes, `report/data/` and build products |
| `check_activation.py EXECUTABLE --out SCRATCH [--solver scip\|discopt] [--workers 1..4]` | checks one activation witness for every selected solver feature whose latest ledger decision is `on`, using main defaults |
| `tables.py` | generates the report's tables, and through `plots.py` its figures, into `report/generated/` |
| `proof_index.py [--check-lean]` | builds the proof catalogue for Supplement C from chapter notes, compiled labels of A and B and Lean declarations. The optional check uses Lake to verify links against the [compiled library](../formal/README.md). |
| `recount.py` | runs the current recommendation on every feature's latest ledger row, writes `report/recount/recount.csv` with the fairness of each run, and prints the disturbed ones |

## Deciding

Before integrating solver changes, run the activation smoke check on the built main:

```sh
~/agent-tools/slot.sh python3 tools/check_activation.py /path/to/scip --out /path/to/scratch --workers 4
~/agent-tools/slot.sh python3 tools/check_activation.py /path/to/discopt/venv/bin/python --solver discopt --out /path/to/scratch --workers 4
```

It uses 10 seconds per witness, single-threaded solves through `solver.sh`, and no
feature-option overrides. SCIP also has a 100-node limit. Discopt uses the benchmark
worker and its clean environment: `DISCOPT_FEATURE_MARKERS=1`,
`DISCOPT_MILP_CONCURRENT_CROSS=0` and `threads=1`, with no node limit. Ambient
`DISCOPT_*` variables cannot change its defaults. It requires the selected feature's
complete marker line to report `acted=1`. SCIP also accepts plugin change counts;
integer-energy's explicit infeasibility certificate establishes activity there.
Witnesses must have acted in the latest decision's recorded runs; tests check this
so ledger changes cannot silently leave stale witnesses. Logs, discopt worker
records and a JSON summary stay in the supplied scratch directory. An unknown witness,
missing instance, failed solve or absent action fails the check. A feature decided `on`
but awaiting merge is still checked and will fail until it is available on main.

Discopt permits an explicit, dated pre-emption exception with a reason in
`DISCOPT_PREEMPTIONS`. Integer-quadratic is pre-empted by dual-gap-budgets on its
whole affected set. Its check requires dual-gap-budgets to remain `on`, emit
`acted=1` on the witness, and finish with status `optimal` and the objective from
integer-quadratic's latest decision runs, within the benchmark's objective
tolerance. Integer-quadratic must emit no marker: reaching its route makes the
exception stale and fails the check. Missing pre-emptor action, a changed objective
or an unfinished solve also fails. Output and `summary.json` identify this exception separately from direct
activation; it is never a skipped solve.

Give the `full` run at 60 s and every later run of the feature:

```sh
python3 tools/decide.py report/data/scip-x/<run60> report/data/scip-x/<run600> \
  --class G --noise report/noise/scip.json --reference report/data/scip-baseline/<self600>
```

Correctness and the outside-A metrics come from each run's own rows, and an instance of A
is judged at the longest limit it ran. Metrics stay separate by limit except for the
primal-dual integral (PDI): its single SGM ratio covers all judged A instances with known
PDI in both arms, using a shift of 1 at every limit. The progress and hidden-harm
conditions use this ratio; per-limit ratios remain in the report for information.
For hidden harm, the combined band is `max(0.01, 2*sqrt(sum(n_t*s_t^2))/N)`, where
`n_t` is the number of known PDI pairs judged at limit `t`, `s_t` is that limit's noise
standard deviation, and `N = sum(n_t)`. This combines log-ratio variances and reduces
to the existing band at a single limit. As with a single-limit band, an unknown
standard deviation contributes zero and the 0.01 floor still applies. If no PDI pair
is known, PDI blocks neither progress nor hidden harm.

A comes from the list stored in `run.json` unless `--affected` is given. Runs at
one limit that share no instance are merged. A run that shares an instance with a larger one is
a repeat: it is reported apart and counts only for correctness. The runs must have the same
solver, commits, options, feature and affected set, or `decide.py` refuses them, so queue later
runs with the same `--feature`, `--affected` and options. Only a repeat may differ in options, as
a seed repeat does.
`--reference` is the baseline's 600 s self-comparison; the 60 s output lists the instances where
the feature acted, that time out there and that the reference solves.

The output starts with the recommended outcome and the next action, and names the instances of
each suggested step. An agent reads them and makes the decision: [PROTOCOL.md](../PROTOCOL.md#5-measuring-and-deciding) has the questions to answer and
the investigation steps. A next action of "decide with reconsider note" means the 600 s runs are done
and the data stay mixed, so the ledger note says `reconsider: <what could change it>`.

## Run fairness

`decide.py` and `bench.py report` print a **Run fairness** section. For each run it gives the time
ratio candidate over base on the instances where both arms ran the same search (median, 10th and 90th
percentiles), whether the run passes, is disturbed or is unknown, and the server load. In a decision
run only controls count: instances where the feature did not act, and those outside A with unknown
activity and no gate seconds. A disturbed run makes the next action "repeat the run: disturbed (...)",
ahead of everything except correctness ([PROTOCOL.md](../PROTOCOL.md#run-fairness)). Queue the repeat
with the same set and options and give `decide.py` both runs: a repeat that passes replaces the
disturbed run, and if both are disturbed the next action is "decide with reconsider note (both runs
disturbed)".

During a run, `bench.py` samples `/proc/loadavg` every 30 s and stores the 1-minute load average and
the number of runnable processes, as min, median and max, in `run.json["load"]`. A resumed run records
the load of its latest session that solved anything.

## Frame-layout check (Discopt)

The three tests of [PROTOCOL.md](../PROTOCOL.md#frame-layout-losses-discopt) use local solves of one
instance, both arms, with the run's builds, options and time limit. Run them from a checkout of `main`,
single-threaded, with a memory limit. Set the variables once per arm and run both commands; the output
files carry the arm's name, so the two arms can share a folder.

```sh
ARM=base                                   # or cand
BUILD=~/agent-work/minlp/builds/discopt/SHA  # the arm's build folder
OPTS=""                                    # the arm's options, as KEY=VALUE words
MODEL=~/minlp-bench-data/minlplib/nl/NAME.nl
TL=600                                     # the run's time limit
ENV="env -i HOME=$HOME PATH=/usr/bin:/bin OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  RAYON_NUM_THREADS=1 DISCOPT_MILP_CONCURRENT_CROSS=0 DISCOPT_FEATURE_MARKERS=1 $OPTS"
# Tests 1 and 3: the default layout, through the unchanged worker.
/usr/bin/time -f "%e %U %S %R" -o $ARM-default.time $ENV $BUILD/venv/bin/python solvers/discopt_worker.py \
  $MODEL $TL $ARM-default.json > $ARM-default.log 2>&1
# Test 2: the solve on Discopt's worker thread, which starts it on a fresh thread without the caller's frames.
/usr/bin/time -f "%e %U %S %R" -o $ARM-thread.time $ENV $BUILD/venv/bin/python -c 'import runpy, sys, discopt.solver as s
s._DEEP_SOLVE_DEPTH_GATE = -1; sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name="__main__")' \
  solvers/discopt_worker.py $MODEL $TL $ARM-thread.json > $ARM-thread.log 2>&1
```

The `.time` files hold elapsed, user and system seconds and minor page faults of the whole process; the
`.json` files hold the status and node count; the `[feature]` lines in the `.log` files show which
features acted. The environment sets the two variables the worker would otherwise set after
`discopt.solver` is imported. For a run that records system time, test 1 reads `time` and
`system_time` from `instances.csv` instead; both cover the whole process.

## Discopt test environment

Discopt's full suite runs in `~/agent-work/minlp/builds/discopt-test/venv`, which is separate from the
benchmark build. It holds the baseline's build plus the optional packages upstream's CI installs, except
`cyipopt`, which needs the system Ipopt library. Build it from this repository's root:

```sh
P=~/agent-work/minlp/builds/discopt-test
BENCH_HOME=~/work/reset-20261102/discopt solvers/build_discopt.sh ~/repo/discopt-dev/.git baseline "$P"
uv pip install --python "$P/venv/bin/python" -c solvers/discopt-constraints.txt pytest pytest-timeout \
  pytest-xdist hypothesis jsonschema jax jaxlib openpyxl scikit-learn pyyaml sympy pyscipopt mpmath
```

`mpmath` supplies the high-precision reference for
`python/tests/test_chordal_shor.py::test_native_trig_premise`; it is a test dependency,
not a benchmark solver dependency. `build_discopt.sh` also installs `clarabel`, pinned in
`solvers/discopt-constraints.txt`, which some chordal Shor tests need and otherwise skip. A venv built before
2026-11-12 lacks it; add it with `uv pip install --python "$P/venv/bin/python" -c solvers/discopt-constraints.txt clarabel`.

Run the suite from a worktree of the commit under test, after installing that commit's wheel in a venv
built the same way, and save the log:

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 ~/agent-tools/slot.sh systemd-run --user --scope -q -p MemoryMax=16G \
  -p MemorySwapMax=0 timeout 3000 "$P/venv/bin/python" -m pytest -n 4 -p no:cacheprovider -q -rfE --tb=line \
  python/tests > suite.log 2>&1
```

The venv imports the discopt wheel it was built with, not the worktree, unless the worktree comes first on
the path. To test a commit without building its wheel, such as a pull request's head, copy a compiled
extension into the worktree (the `_rust.abi3.so` of a build under `~/agent-work/minlp/builds/discopt/` whose
Rust sources match the commit's, as `python/discopt/_rust.abi3.so`; a symbolic link fails
`test_rust_extension_not_shadowed.py`, which resolves the path) and export `PYTHONPATH` as the
worktree's absolute `python/` directory before running pytest. It must be absolute and exported, because
subprocess tests inherit it and may run from another directory. Check first: run from outside the worktree,
with the same environment, `"$P/venv/bin/python" -c 'import discopt, discopt._rust as r; print(discopt.__file__, r.__file__)'`
must print two paths in the worktree. If the commit changes Rust code, build its wheel instead.

Then list the failures that are not in the saved list. Any output is a new failure:

```sh
comm -13 <(grep -Ev '^(#|$)' solvers/known-test-failures/discopt.txt | LC_ALL=C sort) \
  <(sed -nE '/^(FAILED|ERROR) /{s/^[A-Z]+ //;s/ - .*//;p}' suite.log | LC_ALL=C sort -u)
```

Empty output counts only if `suite.log` ends with pytest's summary line, because a killed run lists no failures.
Rerun a new failure once to see whether it is flaky. A listed test that passes is not a problem.

## Affected lists

A feature's pull request lives in a solver repository, but its affected list lives here, as
`sets/affected/<solver>-<feature>.txt`. Benchmark runs check out `main` of this repository,
so **commit the list to `main` here before queueing the run**. A list on a solver branch or on
a pull request of this repository is not seen. `dispatch.py add` refuses a set or list that is
not on `main`, and `bench.py run` stops before any build if the list is missing. Adding a
list changes nothing about how solves run, so it needs no new self-comparison.

- `affected=<solver>-<feature>` gives a `full` run its A and outside-A report sections.
- `set=affected/<solver>-<feature>` runs on A alone, as the 600 s run does.

The list is copied into `run.json`, so a run stays readable after the list changes.

## Queue

For a [numerical draw](../holdout/README.md), use `--set holdout` or
`--set confirmation` after its list and generator are on `main`. The runner
generates the inputs for both arms. Any affected list for that run must use
the names in the selected draw, including the `_h` or `_c` suffix.

```sh
python3 tools/dispatch.py add --name scip-quadratic-path-cuts --solver scip --candidate feat/quadratic-path-cuts \
  --set full --time-limit 60 --feature pathcuts --affected scip-quadratic-path-cuts \
  --cand-opts "separating/pathcuts/enabled=TRUE"
python3 tools/dispatch.py status
python3 tools/dispatch.py once
```

`--feature` is **the name in the feature's marker lines or of its SCIP plugin**, not the
feature's own name: here the feature is `quadratic-path-cuts` and its plugin is `pathcuts`.
If no solve matches the name, the report says so and class G fails Safe, since activity and
gate seconds are then unmeasured. `--base-opts` and `--cand-opts` are space-separated `key=value` pairs.

The queue file is `~/minlp-queue/queue.jsonl` (env `MINLP_QUEUE`). `once` closes finished entries
and submits the next pending one only when no Benchmark run is queued or in progress, because
GitHub cancels a job that waits more than 24 hours for the runner. Entries go in queue order,
except that a 600 s self-comparison (candidate equal to base) waits until no other entry is
pending, so it fills idle time. It does not collect data, so
run `collect.py` when an entry is done. Overlapping invocations are harmless: a lock file makes a
second tick exit, and the queue file is replaced in one step.

Each submission carries a unique token in the `token` workflow input, which only labels the run
through its `run-name`. The dispatcher attaches an entry only to a run with its token, so a
dispatch by someone else is never claimed.

An entry whose submission GitHub rejects (HTTP 400, 404 or 422) becomes `failed`, with the error in
the entry. After any other failure, such as a timeout, GitHub may have the run anyway: the entry stays
`submitted`, the queue waits, and later ticks look for the run. If none appears within 30 minutes the
entry goes back to `pending`. If GitHub accepted a submission and no run appears within 30 minutes,
the entry becomes `failed`; check the Actions page before queueing it again. An entry whose run was
deleted becomes `failed`.

A dispatch made while Actions is disabled can leave an empty GitHub run named
`Benchmark`. If GitHub refuses cancellation because the run never entered the
queue, verify the run ID, dispatch time and absence of jobs before retiring the
submission. Under the queue lock, mark that entry `cancelled` and record the
GitHub ID in `unstarted_run_id`. This records a local cancellation only. The
dispatcher skips that specific record while it still has the generic title,
is queued and has zero jobs across all attempts. Other queued runs still block
submissions. Use `add` for the replacement.

### Installing the tick

Use cron on this machine. Both cron and systemd user timers were tested here (WSL with
`systemd=true`), and from cron `gh` finds its login, since that is stored in
`~/.config/gh/hosts.yml`. Cron is running as a system service, while a user timer also needs
`loginctl enable-linger $USER` to run with no session open. Neither runs while the WSL
virtual machine is shut down: queued entries wait until it is back.

Install it only after the workflow with the `feature` and `affected` inputs is on `main`.
From a checkout of `main` at `~/repo/minlp-bench`, this adds the tick and keeps other cron lines:

```sh
mkdir -p ~/minlp-queue
( crontab -l 2>/dev/null; echo '*/5 * * * * cd "$HOME/repo/minlp-bench" && /usr/bin/python3 tools/dispatch.py once >> "$HOME/minlp-queue/dispatch.log" 2>&1' ) | crontab -
```

Remove that line with `crontab -e` to stop it. With systemd instead, write
`~/.config/systemd/user/minlp-queue.service`:

```ini
[Service]
Type=oneshot
WorkingDirectory=%h/repo/minlp-bench
ExecStart=/usr/bin/python3 tools/dispatch.py once
```

and `~/.config/systemd/user/minlp-queue.timer`:

```ini
[Timer]
OnCalendar=*:0/5
Persistent=true

[Install]
WantedBy=timers.target
```

then run `loginctl enable-linger $USER` and `systemctl --user enable --now minlp-queue.timer`.
