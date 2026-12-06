"""Solve one .nl file with discopt and write a JSON record.

Usage: discopt_worker.py MODEL.nl TIME_LIMIT OUT.json [SOL_OUT]

This worker is part of how results are produced: a change to it is a harness change
and needs a new self-comparison.

The record holds what discopt's SolveResult reports. `lp_iterations` is the
"lp/iters" counter, which only the LP and MILP routes set, so it is None on spatial
branch and bound. `pdi` stays None: the result has no incumbent or bound history,
and the callbacks that could build one change the solve (a node callback moves a
MILP off HiGHS, and any callback skips the recentring and convex-kernel routes).

When SOL_OUT is given and the solve reports a finite objective and a primal point
(`r.x`), the original `.nl` columns are written in `.nl` column order to SOL_OUT as
a standard AMPL `.sol` file at 17 significant digits, after `result.json` has been
written atomically.
"""
import json
import math
import os
import sys
import time
import traceback


def number(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def _nl_dimensions(path):
    """Read (nvar, ncon) from line 1 of an AMPL .nl file header."""
    with open(path, "rb") as f:
        f.readline()  # line 0: magic / ampl options
        line1 = f.readline().decode("latin1").split("#")[0].split()
    return int(line1[0]), int(line1[1])


def _extract_nl_vector(model, x_map, nvar):
    """Extract a flat list of `nvar` finite float64 values in exact .nl column order.

    Fails loudly if any original .nl variable is missing or has an unexpected shape,
    so reformulation auxiliaries never enter and missing entries never shift columns.
    """
    import numpy as np

    vals = []
    rep = getattr(model, "_nl_repr", None)
    if rep is not None and hasattr(rep, "var_names") and hasattr(rep, "var_shapes"):
        for vname, shape in zip(rep.var_names(), rep.var_shapes()):
            if vname not in x_map:
                raise ValueError(f"missing original .nl variable {vname!r} in SolveResult.x")
            arr = np.asarray(x_map[vname], dtype=np.float64).ravel()
            expected = math.prod(shape) if shape else 1
            if arr.size != expected:
                raise ValueError(f"variable {vname!r} has size {arr.size}, expected {expected}")
            vals.extend(arr.tolist())
    else:
        for var in getattr(model, "_variables", ()):
            if len(vals) >= nvar:
                break
            vname = var.name
            if vname not in x_map:
                raise ValueError(f"missing variable {vname!r} in SolveResult.x")
            arr = np.asarray(x_map[vname], dtype=np.float64).ravel()
            vals.extend(arr.tolist())
    if len(vals) != nvar:
        raise ValueError(f"extracted {len(vals)} primal values, expected {nvar}")
    if not all(math.isfinite(v) for v in vals):
        raise ValueError("non-finite value in extracted primal vector")
    return vals


def _write_ampl_sol(path, status_msg, ncon, values):
    nvar = len(values)
    # Match SCIP's 3-entry Options block; classic ASL readsol rejects `Options 0`.
    lines = [
        str(status_msg or "done").splitlines()[0], "",
        "Options", "3", "0", "1", "0",
        str(ncon), "0", str(nvar), str(nvar),
    ]
    for v in values:
        lines.append("0" if v == 0.0 else f"{v:.17g}")
    lines.append("objno 0 0")
    tmp = f"{path}.tmp.{os.getpid()}"
    with open(tmp, "w") as f:
        f.write("\n".join(lines) + "\n")
    os.replace(tmp, path)


def _write_json_atomic(path, obj):
    tmp = f"{path}.tmp.{os.getpid()}"
    with open(tmp, "w") as f:
        json.dump(obj, f)
    os.replace(tmp, path)


def main():
    path, time_limit, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    sol_out = sys.argv[4] if len(sys.argv) > 4 and sys.argv[4] else None
    rec = {"status": "error"}
    model = None
    solve_result = None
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
        solve_result = r
    except BaseException as e:  # record every failure, including import errors
        rec["status"] = "error"
        rec["error"] = repr(e)
        rec["traceback"] = traceback.format_exc()[-3000:]

    # Commit result.json atomically before exporting .sol so a kill or crash during export
    # never loses the solve record.
    _write_json_atomic(out, rec)

    if sol_out and solve_result is not None and rec.get("objective") is not None:
        if getattr(solve_result, "x", None) is None:
            rec["sol_export_error"] = "SolveResult.x is None despite reported objective"
            _write_json_atomic(out, rec)
        else:
            try:
                nvar, ncon = _nl_dimensions(path)
                vec = _extract_nl_vector(model, solve_result.x, nvar)
                _write_ampl_sol(sol_out, rec["status"], ncon, vec)
            except Exception as sol_err:
                rec["sol_export_error"] = repr(sol_err)
                _write_json_atomic(out, rec)


if __name__ == "__main__":
    main()
