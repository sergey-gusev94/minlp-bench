#!/usr/bin/env bash
# build_papilo.sh SRC_GIT SHA PREFIX
# Builds and installs PaPILO at SHA into PREFIX as a library for the SCIP
# builds. It uses only the Boost headers from the conda environment, not the
# compiled Boost components, which only PaPILO's own executable needs. TBB,
# GMP, quadmath and LUSOL are not used: SCIP runs PaPILO with one thread by
# default (presolving/milp/threads = 1), with the same results as a build with
# TBB run with one thread, and its double-precision presolving needs none of
# the others. SCIP's own Makefile build also uses PaPILO without TBB by default.
set -euo pipefail
src_git=$1 sha=$2 prefix=$3
deps=${BENCH_HOME:-$HOME/minlp-bench-data}/conda/scip-deps
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate "$deps"

mkdir -p "$prefix/src"
git --git-dir="$src_git" archive "$sha" | tar -x -C "$prefix/src"
cmake -S "$prefix/src" -B "$prefix/build" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$prefix" \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_DISABLE_FIND_PACKAGE_boost_iostreams=ON -DCMAKE_DISABLE_FIND_PACKAGE_boost_program_options=ON \
    -DCMAKE_DISABLE_FIND_PACKAGE_boost_serialization=ON \
    -DTBB=OFF -DGMP=OFF -DQUADMATH=OFF -DLUSOL=OFF -DBUILD_TESTING=OFF
cmake --build "$prefix/build" -j 16
cmake --install "$prefix/build"
