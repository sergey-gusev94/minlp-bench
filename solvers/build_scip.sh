#!/usr/bin/env bash
# build_scip.sh SRC_GIT SHA PREFIX SOPLEX_PREFIX PAPILO_PREFIX
# Builds the SCIP command-line binary at SHA into PREFIX/build/bin/scip, with
# SoPlex as LP solver, PaPILO for the milp presolver, and Ipopt and the Boost
# headers from the conda environment created by env/setup.sh. ZIMPL, GMP and
# readline are not used.
set -euo pipefail
src_git=$1 sha=$2 prefix=$3 soplex=$4 papilo=$5
here=$(cd "$(dirname "$0")" && pwd)
deps=${BENCH_HOME:-$HOME/minlp-bench-data}/conda/scip-deps
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$deps"

mkdir -p "$prefix/src"
git --git-dir="$src_git" archive "$sha" | tar -x -C "$prefix/src"
cmake -S "$prefix/src" -B "$prefix/build" -DCMAKE_BUILD_TYPE=Release \
    -DSOPLEX_DIR="$soplex/lib/cmake/soplex" -DIPOPT=ON -DIPOPT_DIR="$deps" \
    -DPAPILO=ON -DPAPILO_DIR="$papilo/lib/cmake/papilo" \
    -DLOWDIM_SOURCE="$here/../certified/lowdim" -DZIMPL=OFF -DGMP=OFF -DMPFR=OFF -DREADLINE=OFF -DTPI=none
cmake --build "$prefix/build" --target scip -j "${CMAKE_BUILD_PARALLEL_LEVEL:-16}"
"$prefix/build/bin/scip" -v
