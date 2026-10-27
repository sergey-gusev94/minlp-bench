# Independent code and mathematics review: integer-log secant

Reviewer: GPT gpt-6.1-sol, independent of the implementation author and the other reviewer. No production source or committed tests edited.

Verdict: APPROVED at `35bce1eabf93342e44818567f344e76ccddd9e7d`, against frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. No blocking finding. This is code/math review, not authorization to publish, merge, move the baseline or dispatch a benchmark.

Read the complete baseline-to-candidate diff, the helper and its owning estimation/initial-estimation paths, all six committed tests, proof, original CIP and reproduction/build records. The only production change clamps the consecutive-integer secant's lower endpoint to at least one. Nonpositive/infinite direct references retain refusal, continuous and near-integral reference tangents retain their prior paths, and reference points at least one retain the same discrete line. There is no added model, API, resource or result-publication mechanism.

For a strictly positive integral argument, every feasible value `n` is an integer at least one. With integer `f >= 1`, the chord through `log(f)` and `log(f+1)` is above `log(n)` outside the open interval `(f, f+1)`, by the decreasing derivative `1/x`. There is no integer inside that interval. Therefore this line is a global overestimator on the discrete domain even when an LP reference lies below one; selecting `f = 1` preserves validity. Tangents are globally valid on the positive continuous domain. The proof matches the code. This retains the existing floating log/coefficient precision contract; it does not introduce directed certificates or repair unrelated numerical boundaries.

Independently reran the incremental debug/release build and all six tests in each build. Reproduced the feature-free CIP in all four configurations: frozen debug aborts with return code `-6` at `f > 0`; frozen release solves with primal and dual bounds zero; both fixed executables solve primal = dual = 0. The model's exact optimum is zero because `x + y` is a positive integer and `z = log(x + y)`, attained by `x = 1, y = 0, z = 0`. The evidence supports a debug assertion/invalid-estimator bug. It does not demonstrate a release wrong answer, and the report states that limitation correctly.

Authored a separate external Criterion test calling the actual helper for 300 reference points (100 strictly below one and 200 larger points) and checking each resulting line at all 1,000 positive integers. All 300,000 extra inequalities passed in each of debug and release; all seven tests per build passed, including the committed original-model solve and memory checks. These are independent checks, not a floating proof of global validity. Build objects/dependencies are the pinned baseline with the changed translation unit incrementally relinked, not a clean full rebuild.

Working tree remained clean at the reviewed SHA; diff whitespace checks passed. No performance or other baseline-fix approval is inferred.

## Evidence hashes

- `proof-and-tests.md` before the prose cleanup: `6c827effe5348d369ed36c70b343c664b7383896e8a3483d737c3c848c313839`.
- `integer-secant.cip`: `8075dee174e5b2297a01693310007dc6a76cb15f9b8d9a4edf3463fd0efc9988`.
- `review-sol/check.py`: `5c81c729d125e8b126a1f1bd55de0877f1fcd6825da0d864481ff33cd5080bd0`.
- `review-sol/debug.log`: `07610ca786c973ae71092432edfa24e1f05fbf39714d31608826c14053ca1756`.
- `review-sol/release.log`: `f362452207d3d8910c5e62826836d7582e731fa95eff33a6492e28e748dfa796`.

Packaging note by the implementation author: the proof packet was subsequently cleaned up for prose and inline-formula spacing, with no changes to the mathematics, recorded results or source. The current `proof-and-tests.md` SHA-256 is `7571bfa9bbe821b07b11c0ff9c14028dc6e424048ba3edc116866f20ebe380f9`; the hash above identifies the version inspected during this review. The approved source commit remains unchanged.

Packaging addendum: the proof hash recorded above identifies the pre-cleanup version reviewed initially. I read the complete prose cleanup at SHA-256 `7571bfa9bbe821b07b11c0ff9c14028dc6e424048ba3edc116866f20ebe380f9`; the mathematics, scope and results are unchanged. The source approval remains bound to 35bce1e. No retest was needed for this wording change.
