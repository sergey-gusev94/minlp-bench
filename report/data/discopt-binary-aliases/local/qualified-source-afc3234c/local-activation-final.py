"""Bounded native activation on original sources; no timing comparison."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

import discopt.modeling as dm
from discopt import _rust
from discopt.solvers import binary_aliases

ROOT = Path(__file__).resolve().parent
head = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
assert not subprocess.check_output(["git", "status", "--porcelain"], text=True).strip()
assert os.environ["DISCOPT_BINARY_ALIASES"] == "1"
records = []
for name in ("ising2_5-300_5555", "sonet22v5"):
    source = Path("/home/sgusev/minlp-bench-data/minlplib/nl") / (name + ".nl")
    model = dm.from_nl(str(source))
    objective = model._objective
    rows = tuple(model._constraints)
    variables = tuple(model._variables)
    bounds = [(np.array(v.lb), np.array(v.ub)) for v in variables]
    result = model.solve(time_limit=60.0, max_nodes=1, deterministic=True, threads=1)
    stats = result.solver_stats or {}
    assert stats.get("binary_aliases/activated") == 1
    assert "binary_aliases/rejected" not in stats and "binary_aliases/fallback" not in stats
    assert model._objective is objective
    assert len(model._constraints) == len(rows)
    assert all(a is b for a, b in zip(model._constraints, rows))
    assert all(a is b for a, b in zip(model._variables, variables))
    assert all(np.array_equal(v.lb, lo) and np.array_equal(v.ub, hi)
               for v, (lo, hi) in zip(variables, bounds))
    records.append({
        "instance": name,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "status": result.status,
        "objective": result.objective,
        "bound": result.bound,
        "bound_valid": result.bound_valid,
        "gap_certified": result.gap_certified,
        "node_count": result.node_count,
        "algorithm_route": result.algorithm_route,
        "source_unchanged": True,
        "original_point_guard_passed": True,
        "solver_stats": stats,
    })
    print(json.dumps(records[-1], default=str), flush=True)

artifact = {
    "role": "Final exact-source local native activation; no speed or decision claim",
    "candidate": head,
    "baseline": "8740242d1688072bd9b444cc106a5b2370ccad86",
    "cand_opts": "DISCOPT_BINARY_ALIASES=1",
    "python": sys.executable,
    "helper_sha256": hashlib.sha256(Path(binary_aliases.__file__).read_bytes()).hexdigest(),
    "native_sha256": hashlib.sha256(Path(_rust.__file__).read_bytes()).hexdigest(),
    "solve_options": {"time_limit": 60, "max_nodes": 1, "deterministic": True, "threads": 1},
    "environment": {key: os.environ.get(key) for key in (
        "DISCOPT_BINARY_ALIASES", "DISCOPT_MILP_CONCURRENT_CROSS", "DISCOPT_DETERMINISTIC",
        "PYTHONPATH", "PYTHONHASHSEED", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS",
        "MKL_NUM_THREADS", "JAX_ENABLE_X64", "JAX_PLATFORMS")},
    "records": records,
}
ROOT.joinpath("activation-final.json").write_text(json.dumps(artifact, indent=2, default=str) + "\n")
