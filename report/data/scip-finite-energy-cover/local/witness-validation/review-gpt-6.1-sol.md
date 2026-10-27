# Independent whole-feature review

Approved: `ca411b9e6de604987a26d475722998e64a11ca29`, against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Reviewer: GPT gpt-6.1-sol, `/root/cover_validation/whole_sol_review`. No production or test source edits were made by this reviewer.

Verified clean worktree and exact hashes:
- Production `src/scip/presol_finiteenergycover.cpp`: `874919cb10ab2bbb53900ce769b389115701efdcfdf14ac425abc7e8d80a52dc`.
- Integration `tests/src/presol/finiteenergycover.c`: `95b824302282adb8a178c1a3acaa7244bdb9652a3c1853e79c56c93d3ab08ef3`.

I independently read the complete production implementation, integration and kernel coverage, Make/CMake/default-plugin wiring, PROTOCOL.md, the four mathematical proofs and the prior packet. I rechecked the complete feature, not only the correction.

The singleton proof is sound; implementation minimization over all integers is a conservative relaxation of bounded domains. The simple bipartite support argument proves the strict min(E6,4E4) threshold, including missing-edge infinity cases. Exact balance potentials remove the resource linear displacement term. All signed unit rectangles are covered; implicit separable minimization establishes a valid lower bound, and an infeasible minimizer forces complete filtering or feasible lower-bound attainment. Binary chord enumeration covers every chord assignment and uniquely recovers tree flows with exact signed edge amounts, including disconnected components. The pressure-compatible endpoint rule handles objective sense and coefficient signs correctly and preserves the independent objective remainder. Exact nonnegative resource midpoints preserve necessity, retain all original rows for filtering, and stop after 32 deterministic pair attempts without recursive aggregation.

Source/current polynomial matching, active variable ownership, hidden-domain restrictions, objective orientation and the pinned unmodified default-handler/event contract are consistent with optimum-preserving publication. Reoptimization is refused transitively: SCIPallowStrongDualReds in src/scip/scip_var.c returns !reopt_enable && misc_allowstrongdualreds. Checked bounded fractions avoid signed overflow; unsupported syntax is read before zero cancellation; bit/term/source/point/chord/work caps and shared deadline/solver-stop checks conservatively decline. The switch remains default-off and its disabled callback only reads the switch.

The correction performs SCIPcheckSolOrig before the existing full current native check, submission and fixings. That API is legal during presolving and checks retained original bounds, integrality and constraints. Failure frees the solution and returns without fixings. The exact cover kernel is unchanged. The final regression uses owner-preserving public sum scaling, with finite control and invalid original numerical evaluation, and separately asserts live feasibility. The old producer interposition evidence and old-a86d-stable-receipt.json show the original/live numerical gap; they are accurately identified as old producer source linked with the reusable current library, not a full old solver rebuild. Both ON/OFF full solves retain objective -1 and optimal status, so this evidence does not demonstrate a wrong optimum or status.

I independently reran the normal executables after freeze, with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 and --jobs=1:
- /home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-energy-cover/tests/presol/unittest-presol-finiteenergycover: 24/24 pass, zero failures/crashes.
- /home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-energy-cover/tests/presol/unittest-presol-finiteenergycover_kernel: 16/16 pass, zero failures/crashes.

No blocking correctness, mathematical, integration or portability finding remains within the documented closed static model and pinned default-plugin scope. This approval covers the exact source commit above; it is not a benchmark result, timing claim, server authorization, or approval of future packet changes. Final clean-marker activation/off-check/UBSan qualification remains the parent author’s responsibility.
