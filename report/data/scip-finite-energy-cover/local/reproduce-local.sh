#!/usr/bin/env bash
# Local reproduction only. Re-running regenerates logs, so refresh packet hashes afterward.
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1
task_worktree=/home/sgusev/worktrees/minlp-scip-low-energy-network
task_build=/home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-energy-cover
task_evidence=/home/sgusev/work/minlp-campaign/finite-energy-cover/scip
task_criterion=/home/sgusev/build-scip/round0-fixes/criterion-dl/criterion-2.4.2
task_cxx=/home/sgusev/minlp-bench-data/conda/scip-deps/bin/c++
cmake --build "$task_build" --target scip unittest-presol-finiteenergycover unittest-presol-finiteenergycover_kernel -j2 > "$task_evidence/build-clean-commit.log" 2>&1
"$task_build/tests/presol/unittest-presol-finiteenergycover" --jobs=1 --verbose > "$task_evidence/integration-tests.log" 2>&1
"$task_build/tests/presol/unittest-presol-finiteenergycover_kernel" --jobs=1 --verbose > "$task_evidence/kernel-tests.log" 2>&1
python3 "$task_evidence/run_checks.py" > "$task_evidence/checks.log" 2>&1
"$task_cxx" -std=gnu++14 -O1 -g -fsanitize=undefined -fno-sanitize-recover=all \
  -I"$task_worktree/src" -I"$task_build" -I"$task_criterion/include" \
  "$task_worktree/tests/src/presol/finiteenergycover_kernel.cpp" \
  -L"$task_build/lib" -L"$task_criterion/lib" \
  -Wl,-rpath,"$task_build/lib" -Wl,-rpath,"$task_criterion/lib" -lcriterion -lscip \
  -o "$task_evidence/ubsan-kernel-tests" > "$task_evidence/ubsan-build.log" 2>&1
"$task_evidence/ubsan-kernel-tests" --jobs=1 --verbose > "$task_evidence/ubsan-tests.log" 2>&1
# Read-only cohort census. Private50ms deadline disabled in the scratch sampler;
# native stop/time and all production deterministic source/theorem caps retained.
"$task_cxx" -std=gnu++14 -O2 -DNDEBUG -I"$task_worktree/src" -I"$task_build" \
  "$task_evidence/census.cpp" -L"$task_build/lib" -Wl,-rpath,"$task_build/lib" \
  -lscip -o "$task_evidence/census" > "$task_evidence/census-build.log" 2>&1
"$task_evidence/census" "$task_evidence/census-input.txt" "$task_evidence/census.tsv" > "$task_evidence/census.log" 2>&1
