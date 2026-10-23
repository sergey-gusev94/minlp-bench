#!/usr/bin/env bash
# build_discopt.sh SRC_GIT SHA PREFIX
# Builds discopt at SHA into PREFIX/venv. Python dependencies are pinned by
# discopt-constraints.txt so that every build uses the same versions.
set -euo pipefail
src_git=$1 sha=$2 prefix=$3
here=$(cd "$(dirname "$0")" && pwd)
source "$here/toolchain.env"
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"

mkdir -p "$prefix/src"
git --git-dir="$src_git" archive "$sha" | tar -x -C "$prefix/src"
uv venv --quiet --python "$PYTHON_VERSION" "$prefix/venv"
py="$prefix/venv/bin/python"
uv pip install --quiet --python "$py" -c "$here/discopt-constraints.txt" maturin
(cd "$prefix/src" && RUSTUP_TOOLCHAIN="$RUST_TOOLCHAIN" "$prefix/venv/bin/maturin" build --release \
    --interpreter "$py" --out "$prefix/wheels")
uv pip install --quiet --python "$py" -c "$here/discopt-constraints.txt" "$prefix"/wheels/*.whl
"$py" -c "import discopt, discopt._rust; print('discopt', discopt.__file__)"
uv pip freeze --python "$py" > "$prefix/packages.txt"
rm -rf "$prefix/src/target"
