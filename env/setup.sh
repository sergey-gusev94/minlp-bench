#!/usr/bin/env bash
# One-time setup of a benchmark machine; needs no administrator rights.
# Installs uv and Rust into the home directory if missing, creates the conda
# environments for SCIP and for the native parts of discopt, and downloads
# MINLPLib. Safe to run again.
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

for env in scip-deps discopt-deps; do
    deps="$home/conda/$env"
    if [ -d "$deps" ]; then
        conda env update --quiet -p "$deps" -f "$here/env/$env.yml"
    else
        conda env create --quiet -p "$deps" -f "$here/env/$env.yml"
    fi
    conda list -p "$deps" --explicit > "$home/conda/$env.lock"
done

python3 "$here/bench.py" fetch
python3 "$here/tools/check_solutions.py" build --bin-dir "$home/bin" --scip-deps "$home/conda/scip-deps"
