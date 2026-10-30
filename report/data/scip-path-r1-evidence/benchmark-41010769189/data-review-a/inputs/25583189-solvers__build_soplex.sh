#!/usr/bin/env bash
# build_soplex.sh SRC_GIT SHA PREFIX
# Builds and installs SoPlex at SHA into PREFIX for the SCIP builds, without
# PaPILO, GMP, MPFR, Boost and quadmath. SCIP links PaPILO itself.
set -euo pipefail
src_git=$1 sha=$2 prefix=$3
deps=${BENCH_HOME:-$HOME/minlp-bench-data}/conda/scip-deps
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$deps"

mkdir -p "$prefix/src"
git --git-dir="$src_git" archive "$sha" | tar -x -C "$prefix/src"
cmake -S "$prefix/src" -B "$prefix/build" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$prefix" \
    -DCMAKE_INSTALL_LIBDIR=lib -DGMP=OFF -DMPFR=OFF -DBOOST=OFF -DPAPILO=OFF -DQUADMATH=OFF
cmake --build "$prefix/build" -j 16
cmake --install "$prefix/build"
