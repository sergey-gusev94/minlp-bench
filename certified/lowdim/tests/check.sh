#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
: "${LOWDIM_TEST_BUILD:?Set LOWDIM_TEST_BUILD to a scratch output directory}"
mkdir -p "$LOWDIM_TEST_BUILD"
boost=${LOWDIM_BOOST_INCLUDE:-${BENCH_HOME:-$HOME/minlp-bench-data}/conda/scip-deps/include}
"${CXX:-c++}" -std=c++17 -O2 -ffp-contract=off -fno-fast-math -I"$boost" "$here/check.cpp" -o "$LOWDIM_TEST_BUILD/check"
"$LOWDIM_TEST_BUILD/check"
