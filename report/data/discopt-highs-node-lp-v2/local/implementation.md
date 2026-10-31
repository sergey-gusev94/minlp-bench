# Native HiGHS spatial node LP proposals

Baseline: discopt `8740242d1688072bd9b444cc106a5b2370ccad86`.
Branch: `feat/highs-node-lp-v2`.
Implementation commit: `1e36857b` (full SHA in manifest.json).
Decision-run switch: `DISCOPT_NATIVE_LP=highs`.
Default: `simplex`; unset or empty leaves existing behavior.
Worktree: `/home/sgusev/worktrees/minlp-discopt-highs`.

The feature is reimplemented from scratch. Older native HiGHS work was inspected
as idea evidence. The new implementation sends the existing original equality
LP `[A|I]z=b` directly to HiGHS, retaining explicit bounded slacks. It avoids the
older row-activity conversion. One single-threaded dual-simplex engine is reused
per tree; compatible parent bases are reused. Presolve is off.

The current baseline owns LP assembly, primal tolerance/audit, safe dual bound,
OBBT sweep, nonlinear feasibility checks, objective publication, and all tree
rules. The feature replaces only the LP proposal algorithm. It introduces no
parent-dual repair/reuse certificate mechanism and changes no OBBT policy.

## Derivation and safeguards

For any multiplier y and any feasible z, Az=b implies

    c'z = b'y + (c-A'y)'z
        >= b'y + sum_j min_{l_j<=t<=u_j} (c-A'y)_j t.

The baseline NS evaluator uses the original stored arrays and current directed
arithmetic to evaluate this bound. It may decline. Raw HiGHS objective values
never supply a bound. The returned point passes the exact existing baseline
primal audit before acceptance. Nonoptimal HiGHS outcomes, rejected points or
bases, and unsupported data fall back to the existing simplex with the same live
deadline. In particular, HiGHS infeasibility alone never closes a region.

For a returned basis, a basic implicit equality-row column -e_r can be replaced
by its explicit unit slack +e_r. Replacing the column's sign preserves rank.
Both cannot be basic in a nonsingular basis. The original explicit point still
satisfies the original equations with unchanged remaining nonbasic coordinates,
so uniqueness of the translated basis solution preserves that point. Degenerate
at-bound basic slacks are valid. The existing warm and OBBT paths recompute and
validate their own basis quantities. Unsupported basis statuses are refused.

The mathematical audit agent independently checked that proof, the arbitrary-y
bound contract, and cut-slack deletion. Its completed review reported 20,922
exact rational basis/reduction cases with no failure; the code/report reviewers
must inspect the final source independently. The mathematical reviewer found no
baseline bug requiring a baseline move.

Unsupported data guards: row-free LPs, nonfinite matrix/cost/RHS data, nonzero
matrix magnitudes <=1e-12 or >=1e15, and cost/RHS magnitude >=1e20 use the owning
simplex. The small-matrix HiGHS threshold is set to 1e-12. Integer lengths are
checked before FFI conversion. Explicit point/dual buffers are finite-checked.
Live deadlines and max_iter reach every Highs_run; cumulative clocks are reset.
Basis import is skipped below twice the slowest earlier import in that tree,
with a 1ms initial floor. C API setup/import itself cannot be interrupted.

## Local evidence

The first local wheel used the dev Rust profile with the bundled HiGHS C++
release library. It was installed into a separate venv; baseline sources and
packages were not changed. The exact unchanged harness release build also succeeded; all 15 Python feature
and existing regression checks and all final off/activation solves were repeated
on that optimized release build (release-pytest.log, release-check-run.log,
release-activation.log). The final off-check reproduced exactly on all three
instances.
Local durations are not speed evidence.

- `cargo check -p discopt-core`: passed (cargo-check.log).
- `cargo test -p discopt-core bnb::highs_node_lp::tests --lib`: 3 passed,
  922 filtered. Existing unrelated unused_mut warning in fbbt.rs.
- `python -m pytest -q python/tests/test_highs_spatial_node_lp.py`: 10 passed.
- `python -m pytest -q python/tests/test_1935_native_warm_start.py
  python/tests/test_1962_kernel_convex_cuts.py`: 5 passed, 2 slow tests deselected.
- `cargo check -p discopt-core --no-default-features` and
  `cargo check -p discopt-python --no-default-features --features parallel`:
  both passed (check-no-highs.log).
- `ruff check python/tests/test_highs_spatial_node_lp.py`, `cargo fmt --check`,
  and `git diff --check`: passed.

Off-check: `run_checks.py nvs13 tspn05 gkocis` runs each instance in separate
processes with baseline twice and feature branch twice (switch unset). Every
solve uses deterministic=True, max_nodes=5, time_limit=300, threads=1,
DISCOPT_MILP_CONCURRENT_CROSS=0 and one native dependency thread. Each instance
reproduced exactly in status, objective, bound, and reported node count in all
four arms. The reported count can include work before the limited tree, as it
does in the unchanged baseline. Results are in local-results.json and solves/.

Activation: nvs13 through public Model.solve with exact switch reports 57 actual
HiGHS solves, zero fallback; objective/bound are both -585.2. Other off-check
instances did not take the native route and are controls. Direct existing native
producer calls on original nvs23 and nvs24, with native_lp read from the same env
helper, max_nodes=10, no propagation, time_limit_s=300, produced ten actual HiGHS
calls each, no fallbacks, and node_limit. Their valid internal lower bounds are
-449052.16346202686 and -625259.7000006682, below known minima -1125.2 and -1033.2;
no incumbent or optimum is claimed. Native target script is activate_native.py.
An exploratory public nvs23 call with the dev wheel was stopped by its owner
before completing (not used for a result or timing claim); native-entry checks
avoid charging unrelated outer-route work to the target activation evidence.

## Declared affected subset

A conservative metadata superset includes every original model with nnlfunc>0.
Source reformulations can expose supported native polynomial/sqrt structure even
when the original expression contains a general operation, so a polynomial-only
original-source filter would miss possible targets. All 1609 full-set entries
meet this predicate. `affected_subset.py` reads only frozen metadata and the full
list; `affected_instances.txt` was generated before any decision run. The subset
therefore equals full. It is a structural superset, not an activation census.
Route/source/finite-box/data guards may decline. No mechanism activation is
inferred from membership. No historical timing is carried into this report.

The optimized release artifact was built from the exact committed git archive,
using the unchanged harness build script and pinned environment. No performance
claim follows from any local elapsed time. Two independent whole-code and mathematical reviews now pass at the exact
implementation commit: GPT gpt-6.1-sol and /root/potts_elimination. Their final
reports and independent oracle checks are stored next to this note. Performance
and the default decision still require the protocol server run.
