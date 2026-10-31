#!/usr/bin/env bash
set -euo pipefail
src=/home/sgusev/worktrees/minlp-scip-cardinality-core
out=/home/sgusev/work/minlp-campaign/cardinality-core/scip
deps=/home/sgusev/minlp-bench-data/conda/scip-deps
"$deps/bin/cc" -std=c99 -I "$src/src" -I "$out/build" "$out/review-implied-carrier.c" -L "$out/build/lib" -lscip -lm -o "$out/review-implied-carrier"
LD_LIBRARY_PATH="$out/build/lib:$deps/lib" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 "$out/review-implied-carrier"
