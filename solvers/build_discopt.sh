#!/usr/bin/env bash
# build_discopt.sh SRC_GIT SHA PREFIX
# Builds discopt at SHA into PREFIX/venv. Python dependencies are pinned by
# discopt-constraints.txt so that every build uses the same versions. The C and
# C++ compilers, the linker, CMake, make and libclang (for bindgen) come from the
# conda environment discopt-deps created by env/setup.sh, used without
# activation. libstdc++ is linked statically, so the extension does not need the
# system's libstdc++ to be as new as the conda compiler.
set -euo pipefail
src_git=$1 sha=$2 prefix=$3
here=$(cd "$(dirname "$0")" && pwd)
source "$here/toolchain.env"
deps=${BENCH_HOME:-$HOME/minlp-bench-data}/conda/discopt-deps
tc="$deps/bin/x86_64-conda-linux-gnu"
export PATH="$deps/bin:$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
export CC="$tc-cc" CXX="$tc-c++" LIBCLANG_PATH="$deps/lib"
export CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_LINKER="$tc-cc"
# bindgen's libclang does not know the conda compiler's sysroot and would parse
# the host's C headers; point it at the sysroot the compiler uses.
sysroot=$("$CC" -print-sysroot)
[[ -n $sysroot && -d $sysroot/usr/include ]] || { echo "build_discopt.sh: no sysroot for $CC" >&2; exit 1; }
export BINDGEN_EXTRA_CLANG_ARGS="--sysroot=$sysroot"
# A search directory that holds only libstdc++.a makes `-lstdc++` link it
# statically. -print-file-name prints the bare name when it finds nothing, and
# the link would then quietly use the shared library, so check the file.
libstdcxx=$("$CXX" -print-file-name=libstdc++.a)
[[ -f $libstdcxx ]] || { echo "build_discopt.sh: $CXX has no libstdc++.a" >&2; exit 1; }
mkdir -p "$prefix/src" "$prefix/static-libs"
ln -sf "$libstdcxx" "$prefix/static-libs/"
# RUSTFLAGS replaces any rustflags in the source's .cargo/config.toml. Today
# discopt's sets rustflags only for macOS targets, so nothing is lost here.
export RUSTFLAGS="-L native=$prefix/static-libs"

git --git-dir="$src_git" archive "$sha" | tar -x -C "$prefix/src"
# Compile exactly the same proof source as SCIP. Boost is header-only; the
# setup script installs both dependency environments on the benchmark machine.
proof="$here/../certified/lowdim"
boost=${LOWDIM_BOOST_INCLUDE:-${BENCH_HOME:-$HOME/minlp-bench-data}/conda/scip-deps/include}
if [[ -f "$prefix/src/python/discopt/solvers/lowdim.py" ]]; then
    "$CXX" -std=c++17 -O2 -ffp-contract=off -fno-fast-math -fPIC -shared \
        -static-libstdc++ -static-libgcc -I"$boost" "$proof/lowdim.cpp" \
        -o "$prefix/src/python/discopt/solvers/_lowdim_native.so"
fi
uv venv --quiet --python "$PYTHON_VERSION" "$prefix/venv"
py="$prefix/venv/bin/python"
uv pip install --quiet --python "$py" -c "$here/discopt-constraints.txt" maturin
(cd "$prefix/src" && RUSTUP_TOOLCHAIN="$RUST_TOOLCHAIN" "$prefix/venv/bin/maturin" build --release \
    --interpreter "$py" --out "$prefix/wheels")
# Compile bytecode now: otherwise the first solves after a build compile it
# concurrently and run seconds slower than later ones.
uv pip install --quiet --compile-bytecode --python "$py" -c "$here/discopt-constraints.txt" "$prefix"/wheels/*.whl clarabel
"$py" -c "import discopt, discopt._rust; print('discopt', discopt.__file__)"
uv pip freeze --python "$py" > "$prefix/packages.txt"
rm -rf "$prefix/src/target"
