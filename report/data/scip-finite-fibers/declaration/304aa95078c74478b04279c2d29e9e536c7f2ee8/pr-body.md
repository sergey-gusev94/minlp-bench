Adds a default-off native presolver that proves a complete optimum for small finite polynomial/Laurent images and rational fibers, then fixes only the original integer coordinates. It supports exact finite-domain screening, isolated decoding, unique affine lifts, monomial-image tables and quadratic-coordinate minimization. Unsupported or incomplete work returns to ordinary SCIP.

The final producer also validates the complete numerical witness in both original and current SCIP models before fixing. A canceled original expression can contain a numerically invalid intermediate value even when its canonical exact polynomial is zero. The unmeasured predecessor admitted that case; the corrected producer refuses it. The ordinary enabled and disabled probe continuations both retain optimum zero, so this is not evidence of a wrong optimum or status. The exact optimizer and theorem are unchanged. Temporary solutions are freed on every native return-code path; live proof authority, cancellation and strong-dual permission are checked again after the native calls.

- Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
- Branch: `feat/finite-fibers`.
- Final candidate: `304aa95078c74478b04279c2d29e9e536c7f2ee8`.
- Exact decision option: `presolving/finitefibers/enabled=TRUE`; branch default FALSE.
- PR remains unmerged at the user's request. No default flip or baseline change.

Local qualification on the clean matching final build:

- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers --target scip unittest-presol-finitefibers -j 2`. Solver and library print `GitHash: 304aa95078`.
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers/tests/presol/unittest-presol-finitefibers --verbose`: all 28 committed cases pass, including the two new numerical-witness cases and 100 randomized scalar comparisons. The latter are not claimed as 100 feature activations. The same final regression bytes fail the explicitly rebuilt predecessor at the expected zero-fixings assertion; its finite control passes.
- All 28 tests also pass with the final producer object instrumented by UBSan. The linked SCIP library and C test fixture are not claimed instrumented.
- `python3 /home/sgusev/work/minlp-campaign/finite-fibers/scip/witness-validation/qualify.py`: the exact option activates on `nvs03`, `nvs04`, `nvs10`, `nvs11`, `nvs15`, `nvs16`, `gear`, `gear2`, `gear3` and `st_e40`, with the same correct scalar answers as the predecessor. `nvs12` safely declines and ordinary SCIP returns its optimum.
- Two baseline and two disabled-candidate runs for each of `nvs03`, `nvs10`, `nvs11`, `nvs15` and `gear` match status, objective, bound, nodes and all nine LP call/iteration rows. LP, search and BLAS/OMP dependencies use one thread, with 20 nodes and a nonbinding 600-second limit.
- Independent reviewers checked eight additional actual accelerated-image activations against a 191-assignment exact oracle and tested native error-path solution cleanup. These are distinct local correctness checks, not timing evidence.

Before any decision run, the affected declaration remains the same 192 pinned full-set instances with `nvars<=48`, `ncons<=32` and `nbinvars+nintvars>=1`. It is a conservative structural superset including syntax, resource and reader-carrier refusals, independent of observed timing. Every declared member belongs in the report table.

Two renewed independent whole-feature mathematical/code reviews, including GPT `gpt-6.1-sol`, approve the exact final commit. Their source/test bindings and the complete four-page compiled report draft are retained in the campaign packet. The [report campaign PR](https://github.com/sergey-gusev94/minlp-bench/pull/1) contains the implementation chapter and supporting evidence.

The first decision run remains pending root authorization: `solver=scip`, `candidate=feat/finite-fibers`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=presolving/finitefibers/enabled=TRUE`, with all other inputs at defaults (48 workers, no base options, no `fresh_base`). No decision or speed gain is inferred from local checks. Continuous rational fibers remain unfixed; their rounded full numerical witness must pass the additional SCIP checks. Features remain isolated baseline branches and interactions are untested.

