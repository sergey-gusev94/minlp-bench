Adds an optional native presolver for small exact finite images and polynomial fibers. It removes search by proving a global optimum and fixing only its original integer coordinates; rational continuous fibers remain with their owning constraint handlers. The default is off.

The presolver uses exact rational polynomial/Laurent capture, finite-domain row screening, unique affine lifts, quadratic monomial-image tables, and conditional quadratic minimization. It conservatively refuses unsupported or unfinished proofs. Before publishing any result, it checks the complete live source mapping, objective, bounds, types and rows; native hidden restrictions, pricing, Benders, reoptimization and exact-solving mode refuse.

- Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
- Branch: `feat/finite-fibers`.
- Candidate commit: `7b85e870a714c2a0243f7cb63b8a83368339598a`.
- Switch / planned `cand_opts`: `presolving/finitefibers/enabled=TRUE`; default FALSE.

Local validation passed:

- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers --target scip unittest-presol-finitefibers -j 2`.
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers/tests/presol/unittest-presol-finitefibers --verbose`: 26 cases passed, including one case with 100 exact randomized constrained min/max comparisons and explicit live-model mutation/restriction regressions.
- `python3 /home/sgusev/work/minlp-campaign/finite-fibers/scip/local_checks.py`: two baseline and two feature-off solves of each of `nvs03`, `nvs10`, `nvs11`, `nvs15`, and `gear`, with `lp/threads=1`, `parallel/maxnthreads=1`, node limit 20 and nonbinding time limit 300 s. Status, objective, bound, nodes and every displayed LP iteration category were identical in all four solves. BLAS/OMP libraries were restricted to one thread.
- The exact planned option activates native proofs on `nvs03/04/10/11/15/16`, `gear/gear2/gear3`, and `st_e40`, with correct answers. `nvs12` safely declines and retains the ordinary solver path. These runs support correctness and activation only.

The affected subset is declared before the decision run: all 192 pinned MINLPLib full-set instances with metadata `nvars <= 48`, `ncons <= 32` and `nbinvars + nintvars >= 1`, listed in the campaign's `finite-fibers/scip/affected.txt`. This conservative structural superset includes source/resource and reader-added-carrier boundary refusals and recognition overhead. It is independent of observed speed and solve outcomes. The eleven anticipated development targets, including the safe local `nvs12` refusal, remain included; they are not claimed to be an exhaustive admission census. The full-set comparison still measures side effects outside the subset.

Two independent whole-feature reviewers, including GPT gpt-6.1-sol, approved exact final commit `7b85e870a714c2a0243f7cb63b8a83368339598a`. Their receipts bind this same commit. The decision run and report remain pending; this pull request must remain unmerged as requested by the user.

