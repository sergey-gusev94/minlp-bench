#!/usr/bin/env bash
# One-time setup of a benchmark machine; needs no administrator rights.
# Installs uv and Rust into the home directory if missing, creates the conda
# environment for SCIP, and downloads MINLPLib. Safe to run again.
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
home=${BENCH_HOME:-$HOME/minlp-bench-data}
source "$here/solvers/toolchain.env"
export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"

command -v uv >/dev/null || curl -LsSf https://astral.sh/uv/install.sh | sh
command -v rustup >/dev/null || curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs \
    | sh -s -- -y --profile minimal --no-modify-path --default-toolchain none
rustup toolchain install "$RUST_TOOLCHAIN" --profile minimal
uv python install "$PYTHON_VERSION"

deps="$home/conda/scip-deps"
if [ -d "$deps" ]; then
    conda env update --quiet -p "$deps" -f "$here/env/scip-deps.yml"
else
    conda env create --quiet -p "$deps" -f "$here/env/scip-deps.yml"
fi
conda list -p "$deps" --explicit > "$home/conda/scip-deps.lock"

python3 "$here/bench.py" fetch
