# Logarithm domains and rounding locks

Final candidate: `ec33d40bebcce693c4abaccf40acca7020d642ae`, branch `fix/log-domain-dualfix`, worktree `/home/sgusev/worktrees/minlp-scip-fix-log-domain`. The branch starts from exact frozen commit `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. No baseline tag moves, feature code, switch, server run, merge or publication is part of this author packet.

## Reproducer and exact answer

The feature-free `endpoint-domain.cip` minimizes `z` subject to `z >= log(x+y)`, with integer `x,y in [-2,2]` and continuous `z in [-200,200]`. At every feasible integer point, `x+y` is a positive integer, so `log(x+y) >= 0` and `z >= 0`. The point `(x,y,z)=(1,0,0)` attains zero. Thus the exact optimum is zero.

Both frozen debug and optimized builds instead report optimal objective and bound 200. With only the trivial heuristic disabled, both report infeasibility. These are wrong answers, independent of numerical tolerance. The fixed builds return primal and dual values within `1e-8` of zero in all four configurations, with positive original integer arguments. Ordinary SCIP feasibility tolerance explains the small negative reported values; the fix does not introduce exact-real result certification.

## Owning mechanism

The original `monotonicityLog` callback always reports `SCIP_MONOTONE_INC`. For the transformed row `log(x+y)-z <= 0`, nonlinear lock propagation consequently gives each integer variable an up-lock and no down-lock. `prop_dualfix` then treats decreasing either variable as safe and fixes it to its lower bound. A diagnostic executable changing only the debug trace setting of the unmodified `prop_dualfix.c` prints:

```text
fixing variable <t_y> with objective 0 and 1 uplocks to lower bound -2
apply fixing of variable t_y to -2
fixing variable <t_x> with objective 0 and 1 uplocks to lower bound -2
apply fixing of variable t_x to -2
```

The resulting transformed row contains `log(-4)`, so the reduction has removed every feasible point. A previously stored trivial incumbent of objective 200 is then falsely certified; without that incumbent, the model is falsely declared infeasible. The trace is in `trace/default.log`; the transformed model is in `default.cip`. Correctly setting `constraints/nonlinear/checkvarlocks = d` still reproduces the wrong result (`no-nonlinear-locks-valid-setting.log`). The original failure is therefore not attributed to `presolveSingleLockedVars`. Disabling strong dual reductions gives the correct answer, but is a diagnostic control rather than a repair.

## Minimal correction and proof

The corrected callback first evaluates the child's enclosing activity interval. It reports increasing monotonicity only if that interval's lower endpoint is strictly positive. Otherwise it returns `SCIP_MONOTONE_UNKNOWN`.

This is a conservative lock rule. For `0 < u <= v`, `log(u) <= log(v)`, so increasing monotonicity is valid throughout an argument interval proved to lie in `(0,infinity)`. If the interval contains a nonpositive argument, decreasing a feasible positive argument can leave the function's domain. Increasing monotonicity alone cannot justify that move. Returning unknown makes the existing nonlinear lock propagation supply locks in both directions; no absent down-lock can authorize the invalid fixing. It does not remove a feasible point, add a constraint, or change objective evaluation. It can suppress a reduction when the enclosing activity interval is loose. The test is strict real positivity, without a zero tolerance, applied to the evaluated enclosure. Enclosures may be relaxed, so even a very small positive declared lower bound can conservatively produce unknown.

The correction belongs to the logarithm handler, which owns its strict domain. It does not disable dual fixing globally or modify generic lock propagation. Other domain-restricted expression handlers are not covered by this patch. Existing lock caching and removal rules are unchanged.

## Committed regression tests

- `tests/src/expr/monotonicity.c`: the existing log callback test now checks an unbounded interval, a zero endpoint, a negative interval and a wholly positive interval. The full 12-test monotonicity suite passes.
- `tests/src/cons/nonlinear/locks.c`: a new affine-log row test checks both locks on each variable when its argument crosses zero, exact lock removal, and the usual one-sided locks after the complete argument interval becomes positive. The full five-test lock suite passes.
- `tests/src/cons/nonlinear/logdomain.c`: the original three-variable model is solved under ordinary default reductions. The test checks optimal status, original objective and dual bound within `1e-6` of zero, a positive integer argument, and released memory. It fails against unmodified frozen debug and optimized objects, observing the wrong objective and bound 200.
- The existing log-estimation test still passes. This confirms that the patch does not change log estimator formulas.

All **19 tests pass in each of debug and release**. Both builds also run the new solve regression linked against unmodified frozen objects; each baseline regression fails as expected. `tests.json` and the per-suite logs record these outcomes.

## Actual local commands and build scope

```sh
python3 /home/sgusev/work/minlp-campaign/baseline-issues/log-domain/build.py
python3 /home/sgusev/work/minlp-campaign/baseline-issues/log-domain/checks.py
python3 /home/sgusev/work/minlp-campaign/baseline-issues/log-domain/reproduce.py
git diff --check
```

`build.py` recompiles the changed expression handler and test translation units under the pinned debug and optimized flags, then relinks complete executables with unchanged frozen-baseline objects and dependencies. It follows the existing estimator-test convention for the test that includes `expr_log.c`. This is an incremental complete executable build, not a fresh full-source rebuild. The tests and reproductions set OMP, OpenBLAS, MKL and BLIS thread counts to one. Every reproduction uses the same original CIP and a nonbinding 30-second limit. `reproduction.json` contains the exact commands, executable paths, statuses, values and log paths. No local timing or speed claim is made.

An intermediate extra test incorrectly assumed that a tiny positive raw bound must produce a strictly positive evaluated enclosure. SCIP deliberately relaxes activity bounds, so that assumption was removed; the conservative unknown result was correct. Its failed trial is retained in `intermediate-tiny-positive-assumption-tests.json`. The final source and all final test outputs use only the committed contract above.

## Upstream and publication status

Read-only searches of all upstream `scipopt/scip` issues and PRs for `log domain`, `logarithm` and `monotonicity` found no matching report. Two unrelated issues appeared in the broad domain query; this is not proof that no duplicate exists. `duplicate-search.json` preserves the exact queries and results.

The inspected upstream master commit is `bde7ec60c23edb143eed0b3ab0270d4a57a183c6`; its `src/scip/expr_log.c` still has the unconditional increasing callback and is byte-identical to the pinned source file. `upstream-expr-log.c` preserves that read-only source snapshot. This confirms that the affected implementation remains present upstream; only the pinned frozen build was executed here. `upstream-log-domain-source.patch` applies unchanged to that public source. Current upstream tests have moved away from Criterion, so the full pinned patch's test context does not apply without test-framework adaptation. `upstream-apply-check.json` records both outcomes. The internal snapshot-repository PR and upstream issue can provide the reviewed pinned tests and minimal source patch without importing unrelated campaign changes or claiming current-master tests were executed.

Two independent mathematical and whole-code reviewers, including GPT gpt-6.1-sol, approved the exact final commit; their receipts are `review-gpt-6.1-sol.md` and `review-independent.md`. The required-model reviewer independently rebuilt and reran the 19 tests per build, all eight original CIP configurations, 48 signed affine grid-oracle solves, and seven nested or affine callback boundaries. Publication remains with the root agent. No merge or baseline movement is authorized. The finite-log feature requires an independently positive argument box and does not depend on this fix.
