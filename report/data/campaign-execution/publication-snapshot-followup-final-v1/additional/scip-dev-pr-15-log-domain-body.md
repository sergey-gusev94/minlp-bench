Prevent a downward rounding move from leaving a logarithm's strict domain. `monotonicityLog` now reports increasing monotonicity only when the evaluated child interval has a strictly positive lower endpoint; otherwise it reports unknown, so existing nonlinear lock propagation supplies both locks.

Before this change, minimizing `z` with integer `x,y in [-2,2]` and `z >= log(x+y)` lets `prop_dualfix` fix both variables to -2. SCIP then incorrectly certifies the trivial incumbent 200 as optimal, although the true optimum is zero at `(1,0,0)`. With the trivial heuristic disabled, it instead incorrectly reports infeasibility. A diagnostic trace confirms the owning reduction and the invalid transformed `log(-4)` argument.

The change is confined to the log handler. Ordinary increasing behavior remains available on a certified positive child interval. The conservative unknown result can inhibit a reduction when the interval enclosure is loose; it cannot remove feasible points. No estimator formula, objective or general dual-reduction policy changes.

Regression coverage includes the callback on domain-crossing, zero-endpoint, negative and positive intervals; variable lock addition/removal and positive-interval recovery; and the original complete solve. The full monotonicity, nonlinear lock, new solve and existing log-estimation suites total 19 passing tests in each of debug and release. The new solve test fails as expected when linked against either unmodified frozen build. Both fixed executables also solve the original CIP with and without the trivial heuristic to zero within the existing numerical tolerance.

Local commands:

```sh
python3 /home/sgusev/work/minlp-campaign/baseline-issues/log-domain/build.py
python3 /home/sgusev/work/minlp-campaign/baseline-issues/log-domain/checks.py
python3 /home/sgusev/work/minlp-campaign/baseline-issues/log-domain/reproduce.py
git diff --check
```

The builds recompile changed units and relink complete debug/release executables using pinned unchanged dependencies and frozen objects. They are incremental builds, without a fresh full-source rebuild or local timing claim. Evidence, reproducer, mechanism trace, proof and upstream duplicate checks are in `/home/sgusev/work/minlp-campaign/baseline-issues/log-domain/`.

Branch `fix/log-domain-dualfix` starts from `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`; reviewed candidate is `ec33d40bebcce693c4abaccf40acca7020d642ae`. The upstream master inspected at `bde7ec60c23edb143eed0b3ab0270d4a57a183c6` still has the byte-identical affected source file; the minimal production patch applies unchanged. Its current test framework differs from the frozen Criterion tests, so a canonical upstream-master PR would also need test-framework adaptation and review. Two independent whole-code and mathematical reviews, including GPT gpt-6.1-sol, approved the exact candidate. Receipts are `review-gpt-6.1-sol.md` and `review-independent.md`; no blocker remains. Publication remains with the root agent. No baseline tag moves. The finite-log feature avoids this domain class and does not require the fix. This PR must remain unmerged at the user's request.

Upstream report: [SCIP issue 250](https://github.com/scipopt/scip/issues/250).
