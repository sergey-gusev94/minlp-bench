"""Solve one .nl file with discopt and write a JSON record.

Usage: discopt_worker.py MODEL.nl TIME_LIMIT OUT.json
"""
import json
import math
import os
import sys
import time
import traceback


def number(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def diagnostics(result):
    """Copy only bounded, passive result metadata; never affect legacy fields."""
    def scalar(value):
        if type(value) is str:
            return value[:2000]
        if value is None or type(value) is bool:
            return value
        if type(value) in (int, float) and -1e100 <= value <= 1e100 and math.isfinite(value):
            return value
        return None

    rec = {}
    for field in ("error", "algorithm_route", "termination", "bound_source",
                  "gap_certified", "bound_valid", "incumbent_verification_failed"):
        try:
            value = scalar(getattr(result, field, None))
        except Exception:  # optional metadata must not invalidate a completed solve
            continue
        rec["returned_error" if field == "error" else field] = value
    try:
        stats = getattr(result, "solver_stats", None)
    except Exception:
        stats = None
    if type(stats) is dict:
        rec["solver_stats"] = {
            field: scalar(stats[field]) for field in (
                "source_refusal", "exact_source", "source_sha256", "source_point_checked",
                "certificate_scope", "primal_scope", "global_bound_qualified", "suspended_transforms",
            ) if field in stats
        }
    return rec


def main():
    path, time_limit, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    rec = {"status": "error"}
    try:
        # Avoid extra solver concurrency: run discopt's HiGHS cross-check after the main solve.
        os.environ.setdefault("DISCOPT_MILP_CONCURRENT_CROSS", "0")
        rec["milp_concurrent_cross"] = os.environ.get("DISCOPT_MILP_CONCURRENT_CROSS")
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
        rec.update(diagnostics(r))
    except BaseException as e:  # record every failure, including import errors
        rec["status"] = "error"
        rec["error"] = repr(e)
        rec["traceback"] = traceback.format_exc()[-3000:]
    with open(out, "w") as f:
        json.dump(rec, f)


if __name__ == "__main__":
    main()
