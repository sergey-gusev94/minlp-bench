"""Solve one .nl file with discopt and write a JSON record.

Usage: discopt_worker.py MODEL.nl TIME_LIMIT OUT.json

This worker is part of how results are produced: a change to it is a harness change
and needs a new self-comparison.

The record holds what discopt's SolveResult reports. `lp_iterations` is the
"lp/iters" counter, which only the LP and MILP routes set, so it is None on spatial
branch and bound. `pdi` stays None: the result has no incumbent or bound history,
and the callbacks that could build one change the solve (a node callback moves a
MILP off HiGHS, and any callback skips the recentring and convex-kernel routes).
"""
import json
import os
import sys
import time
import traceback


def number(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def main():
    path, time_limit, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    rec = {"status": "error"}
    try:
        # Avoid extra solver concurrency: run discopt's HiGHS cross-check after the main solve.
        os.environ.setdefault("DISCOPT_MILP_CONCURRENT_CROSS", "0")
        rec["milp_concurrent_cross"] = os.environ.get("DISCOPT_MILP_CONCURRENT_CROSS")
        # Discopt prints the [feature] lines this harness reads only when this is set.
        os.environ.setdefault("DISCOPT_FEATURE_MARKERS", "1")
        import discopt
        from discopt.modeling import from_nl

        rec["discopt_version"] = getattr(discopt, "__version__", None)
        t0 = time.perf_counter()
        model = from_nl(path)
        rec["load_time"] = time.perf_counter() - t0
        t1 = time.perf_counter()
        r = model.solve(time_limit=time_limit, threads=1)
        rec["solver_time"] = time.perf_counter() - t1
        rec["status"] = str(r.status) if r.status is not None else None
        rec["objective"] = number(r.objective)
        rec["bound"] = number(getattr(r, "bound", None))
        rec["nodes"] = number(getattr(r, "node_count", None))
        rec["lp_iterations"] = number((getattr(r, "solver_stats", None) or {}).get("lp/iters"))
        rec["root_bound"] = number(getattr(r, "root_bound", None))
        rec["pdi"] = None
    except BaseException as e:  # record every failure, including import errors
        rec["status"] = "error"
        rec["error"] = repr(e)
        rec["traceback"] = traceback.format_exc()[-3000:]
    with open(out, "w") as f:
        json.dump(rec, f)


if __name__ == "__main__":
    main()
