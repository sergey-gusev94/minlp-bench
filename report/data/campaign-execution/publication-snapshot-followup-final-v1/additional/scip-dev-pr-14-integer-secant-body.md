Positive fractional LP reference points can make the integer logarithm estimator use the invalid pair `0,1`. Initial separation can select `0.1`, although every feasible positive integral log argument is at least one. Debug builds abort at `assert(f > 0)`; optimized builds can evaluate nonfinite log coefficients. The included original-model reproducer has exact optimum zero and exposes the debug assertion without an experimental feature.

Use `f = max(1, floor(refpoint))` to select the first valid positive consecutive integer pair when the reference lies below one. Concavity makes the extension of this chord a global overestimator at positive integer arguments. Nonpositive and infinite direct-input refusal, integral-point tangents and continuous tangents retain their existing behavior.

Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Branch: `fix/integer-log-secant`. Commit: `35bce1eabf93342e44818567f344e76ccddd9e7d`.

Validation performed:

- `python3 /home/sgusev/work/minlp-campaign/baseline-issues/integer-secant/build_checks.py` incrementally compiled the changed production unit and committed test unit, then linked complete debug and release candidate executables. This was not a fresh full-source rebuild.
- Six targeted Criterion tests passed in each build: existing continuous behavior, positive/infinite/nonpositive reference boundaries, discrete global validity, public estimate fallback, initial estimates, and the original three-variable model solve. Memory checks passed.
- `python3 /home/sgusev/work/minlp-campaign/baseline-issues/integer-secant/reproduce.py` confirmed that the frozen debug baseline aborts at `assert(f > 0)`, while both fixed builds return primal and dual bounds zero. The frozen optimized baseline also returns zero on this instance, so no optimized wrong-answer claim is made.
- All local solver and test processes used `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, `MKL_NUM_THREADS=1` and `BLIS_NUM_THREADS=1`. No local timing claim is made.
- Two independent code and mathematical reviews approved this exact commit. Their receipts are `review-independent.md` and `review-gpt-6.1-sol.md`. The GPT gpt-6.1-sol reviewer also checked 300,000 additional discrete inequalities in each build.

The same source defect remains in upstream master `bde7ec60c23edb143eed0b3ab0270d4a57a183c6`. Three read-only duplicate searches found no match; this does not prove that no duplicate exists. Source and query evidence are in `upstream-check.json`.

Complete proof, review receipts, commands and logs are in `/home/sgusev/work/minlp-campaign/baseline-issues/integer-secant/`. No baseline tag has moved. This PR must remain unmerged under the user's instruction. This patch does not fix the separately tracked endpoint/domain wrong result.

Upstream report: [SCIP issue 249](https://github.com/scipopt/scip/issues/249).
