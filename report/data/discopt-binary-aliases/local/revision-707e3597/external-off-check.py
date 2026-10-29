"""Fresh-process deterministic OFF comparison; no solver source is changed."""

from __future__ import annotations

import concurrent.futures
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
PYTHON = "/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python"
SOURCES = {
    "baseline": "/home/sgusev/repo/discopt-dev/python",
    "branch": "/home/sgusev/worktrees/minlp-discopt-binary-aliases/python",
}
CASES = ("endpoint", "strict_max", "linear", "nvs04", "nvs06")
OPTIONS = {"deterministic": True, "max_nodes": 10, "time_limit": 120, "threads": 1}
ENVIRONMENT = {
    "DISCOPT_BINARY_ALIASES": "0",
    "DISCOPT_DETERMINISTIC": "1",
    "DISCOPT_MILP_CONCURRENT_CROSS": "0",
    "JAX_PLATFORMS": "cpu",
    "JAX_ENABLE_X64": "1",
    "OMP_NUM_THREADS": "1",
    "OPENBLAS_NUM_THREADS": "1",
    "MKL_NUM_THREADS": "1",
    "PYTHONHASHSEED": "0",
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def jsonable(value):
    if isinstance(value, dict):
        return {str(key): jsonable(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, (list, tuple)):
        return [jsonable(item) for item in value]
    if hasattr(value, "tolist"):
        return jsonable(value.tolist())
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    return repr(value)


def timing_key(key):
    key = key.lower()
    # SolveResult.solver_stats documents these exact namespaces as cumulative
    # wall-clock seconds (baseline core.py:5014-5017), not solver counters.
    return key.startswith(("reduce/", "separate/")) or any(word in key for word in ("time", "wall", "elapsed", "duration", "seconds", "timestamp")) or key.endswith(("_ms", "/ms", "_ns", "/ns"))


def one_case(case, destination):
    import discopt.modeling as dm
    import discopt.solver as solver

    if case.startswith("nvs"):
        problem = f"/home/sgusev/minlp-bench-data/minlplib/nl/{case}.nl"
        model = dm.from_nl(problem)
    else:
        problem = None
        model = dm.Model()
        x, y = model.binary("x"), model.binary("y")
        if case == "endpoint":
            model.subject_to(x == y)
            model.minimize(-(x - y) ** 2)
        elif case == "strict_max":
            model.maximize((x - y) ** 2 + 5)
        elif case == "linear":
            model.minimize(x + 2 * y)
        else:
            raise ValueError(case)
    started = time.perf_counter()
    result = model.solve(**OPTIONS)
    elapsed = time.perf_counter() - started
    stats = result.solver_stats or {}
    stable_stats = {key: value for key, value in stats.items() if not timing_key(str(key))}
    output = {
        "case": case,
        "options": OPTIONS,
        "environment": {key: os.environ.get(key) for key in ENVIRONMENT},
        "source": {"modeling": dm.__file__, "solver": solver.__file__, "solver_sha256": digest(solver.__file__)},
        "problem": problem,
        "problem_sha256": digest(problem) if problem else None,
        "extensions": {name: getattr(module, "__file__", None) for name, module in sys.modules.copy().items() if name.startswith(("discopt", "pounce")) and str(getattr(module, "__file__", "")).endswith((".so", ".pyd"))},
        "optional_proof_module_imported": "discopt.solvers.binary_aliases" in sys.modules,
        "elapsed": elapsed,
        "time_budget_bound": result.status == "time_limit" or elapsed >= OPTIONS["time_limit"],
        "result": {name: jsonable(getattr(result, name)) for name in ("status", "objective", "bound", "gap", "gap_certified", "bound_valid", "bound_source", "node_count", "mip_count", "nlp_bb", "x")},
        "stable_stats": jsonable(stable_stats),
        "excluded_timing_stats": jsonable({key: value for key, value in stats.items() if timing_key(str(key))}),
    }
    Path(destination).write_text(json.dumps(output, indent=2, sort_keys=True, allow_nan=False) + "\n")


def run(source, repeat, case):
    stem = HERE / f"external-off-{source}-r{repeat}-{case}"
    command = [PYTHON, str(Path(__file__).resolve()), "case", case, str(stem.with_suffix(".json"))]
    environment = dict(os.environ, **ENVIRONMENT, PYTHONPATH=SOURCES[source])
    start = time.time()
    try:
        proc = subprocess.run(command, env=environment, capture_output=True, text=True, timeout=150)
        stem.with_suffix(".stdout.log").write_text(proc.stdout)
        stem.with_suffix(".stderr.log").write_text(proc.stderr)
        return {"source": source, "repeat": repeat, "case": case, "command": command, "environment": dict(ENVIRONMENT, PYTHONPATH=SOURCES[source]), "exit_code": proc.returncode, "elapsed": time.time() - start, "result_file": str(stem.with_suffix(".json"))}
    except subprocess.TimeoutExpired as exc:
        stem.with_suffix(".stdout.log").write_text((exc.stdout or b"").decode() if isinstance(exc.stdout, bytes) else (exc.stdout or ""))
        stem.with_suffix(".stderr.log").write_text((exc.stderr or b"").decode() if isinstance(exc.stderr, bytes) else (exc.stderr or ""))
        return {"source": source, "repeat": repeat, "case": case, "command": command, "exit_code": "timeout", "elapsed": time.time() - start}


def comparable(output):
    # Also permits reclassifying the preserved raw v1 result files after the
    # documented timing namespaces were identified. No result field is dropped.
    statistics = {**output["stable_stats"], **output["excluded_timing_stats"]}
    stable = {key: value for key, value in statistics.items() if not timing_key(key)}
    return {"result": output["result"], "stable_stats": stable, "extensions": output["extensions"]}


def reclassify():
    original = json.loads((HERE / "external-off-receipt-v1.json").read_text())
    receipt = {
        "script_sha256": digest(__file__),
        "raw_receipt": str(HERE / "external-off-receipt-v1.json"),
        "raw_receipt_sha256": digest(HERE / "external-off-receipt-v1.json"),
        "classification_authority": "/home/sgusev/repo/discopt-dev/python/discopt/modeling/core.py:5014-5017: reduce/* and separate/* are cumulative seconds",
        "excluded_timing_categories": {
            "reduce/* and separate/*": "/home/sgusev/repo/discopt-dev/python/discopt/modeling/core.py:5014-5017 documents cumulative seconds, pure instrumentation",
            "milp/fixprop_time": "/home/sgusev/repo/discopt-dev/python/discopt/solvers/lp_milp_highs.py:2166 stores time.monotonic()-t0",
            "milp/presolve_cross_check_time": "/home/sgusev/repo/discopt-dev/python/discopt/solvers/lp_milp_highs.py:2804 and :3213 copy cross.wall_time",
        },
        "comparison_schema": "Exact result(status, objective, bound, gap, gap_certified, bound_valid, bound_source, node_count, mip_count, nlp_bb, x), all non-timing solver_stats, native extension paths",
        "commands": original["commands"],
        "source_sha256_before": original["source_sha256_before"],
        "source_sha256_after": original["source_sha256_after"],
        "baseline_git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd="/home/sgusev/repo/discopt-dev", text=True).strip(),
        "baseline_git_diff": subprocess.check_output(["git", "diff", "--name-only"], cwd="/home/sgusev/repo/discopt-dev", text=True).strip(),
        "same_build_repeats": {},
        "cross_source": {},
        "excluded_timing_keys": [],
    }
    outputs, excluded = {}, set()
    for source in SOURCES:
        for case in CASES:
            pair = []
            for repeat in (1, 2):
                path = HERE / f"external-off-{source}-r{repeat}-{case}.json"
                output = json.loads(path.read_text())
                outputs[source, repeat, case] = output
                pair.append(output)
                excluded.update(key for key in output["stable_stats"] if timing_key(key))
                excluded.update(output["excluded_timing_stats"])
            receipt["same_build_repeats"][f"{source}/{case}"] = {
                "equal": comparable(pair[0]) == comparable(pair[1]),
                "time_budget_bound": [entry["time_budget_bound"] for entry in pair],
                "optional_proof_module_imported": [entry["optional_proof_module_imported"] for entry in pair],
                "elapsed": [entry["elapsed"] for entry in pair],
                "node_limit_status": [entry["result"]["status"] == "node_limit" for entry in pair],
                "result": pair[0]["result"],
            }
    for case in CASES:
        stable = all(receipt["same_build_repeats"][f"{source}/{case}"]["equal"] for source in SOURCES)
        receipt["cross_source"][case] = {
            "same_build_repeats_stable": stable,
            "equal": stable and comparable(outputs["baseline", 1, case]) == comparable(outputs["branch", 1, case]),
        }
    receipt["excluded_timing_keys"] = sorted(excluded)
    receipt["pass"] = all(item["equal"] and not any(item["time_budget_bound"]) and not any(item["optional_proof_module_imported"]) for item in receipt["same_build_repeats"].values()) and all(item["equal"] for item in receipt["cross_source"].values())
    (HERE / "external-off-receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"pass": receipt["pass"], "cross_source": receipt["cross_source"], "excluded_timing_keys": receipt["excluded_timing_keys"]}, sort_keys=True))
    return 0 if receipt["pass"] else 1


def main():
    tracked = [str(Path(path) / "discopt" / "solver.py") for path in SOURCES.values()]
    tracked.append(str(Path(SOURCES["branch"]) / "discopt" / "solvers" / "binary_aliases.py"))
    receipt = {"script_sha256": digest(__file__), "source_sha256_before": {path: digest(path) for path in tracked}, "commands": [], "same_build_repeats": {}, "cross_source": {}}
    outputs = {}
    for source in SOURCES:
        # A small fixed concurrency is only for independent fresh processes;
        # native solvers remain at one thread each.
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(run, source, repeat, case) for repeat in (1, 2) for case in CASES]
            for future in concurrent.futures.as_completed(futures):
                item = future.result()
                receipt["commands"].append(item)
                if item["exit_code"] == 0:
                    output = json.loads(Path(item["result_file"]).read_text())
                    outputs[source, item["repeat"], item["case"]] = output
                print(json.dumps({key: item[key] for key in ("source", "repeat", "case", "exit_code", "elapsed")}), flush=True)
        for case in CASES:
            pair = [outputs.get((source, repeat, case)) for repeat in (1, 2)]
            receipt["same_build_repeats"][f"{source}/{case}"] = {
                "equal": all(pair) and comparable(pair[0]) == comparable(pair[1]),
                "time_budget_bound": [entry["time_budget_bound"] if entry else None for entry in pair],
                "optional_proof_module_imported": [entry["optional_proof_module_imported"] if entry else None for entry in pair],
            }
    for case in CASES:
        a, b = outputs.get(("baseline", 1, case)), outputs.get(("branch", 1, case))
        receipt["cross_source"][case] = {
            "same_build_repeats_stable": all(receipt["same_build_repeats"][f"{source}/{case}"]["equal"] for source in SOURCES),
            "equal": bool(a and b) and comparable(a) == comparable(b),
        }
    receipt["source_sha256_after"] = {path: digest(path) for path in tracked}
    receipt["pass"] = all(item["equal"] and not any(item["time_budget_bound"]) and not any(item["optional_proof_module_imported"]) for item in receipt["same_build_repeats"].values()) and all(item["equal"] and item["same_build_repeats_stable"] for item in receipt["cross_source"].values())
    (HERE / "external-off-receipt.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"pass": receipt["pass"], "same_build_repeats": receipt["same_build_repeats"], "cross_source": receipt["cross_source"]}, sort_keys=True), flush=True)
    return 0 if receipt["pass"] else 1


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "case":
        one_case(sys.argv[2], sys.argv[3])
    elif len(sys.argv) > 1 and sys.argv[1] == "reclassify":
        raise SystemExit(reclassify())
    else:
        raise SystemExit(main())
