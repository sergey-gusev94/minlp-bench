#!/usr/bin/env python3
"""Write report/noise/<solver>.json from self-comparisons and same-source controls.

The time limits of the given runs are replaced in the file; other limits are kept.

    noise.py RUN_DIR... [--solver S] [--time-limit T] [--note TEXT] [--out FILE]

For each time limit:
- s: the standard deviation of log((cand + shift) / (base + shift)) over the instances
  both arms finish, pooled over the runs. It sets the band of a subset S,
  band(S) = max(0.01, 2s / sqrt(|S|)).
- r: the share of material changes among the instances both arms stop at the limit.
- flaky: instances whose class differs between the arms in any run, or that finish
  after 11/12 of the limit in an arm.
- nondeterministic: instances both arms finish with different nodes or LP iterations.
- known_wrong: instances wrong in both arms of any run. They belong to the baseline.
- fairness: per run, the number of instances where both arms ran the same search and the
  median, 10th and 90th percentiles of their candidate time over base time. The widest
  p10 and p90 are the reference for the fairness check of other runs at this limit.
"""
import argparse
import json
import math
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools.decide import load_run  # noqa: E402
from tools.metrics import (both_limit, done, fairness_numbers, is_paired, late, material_change, pairs_of, shift_for,  # noqa: E402
                           value, wrong_in_both)


def noise_at_limit(rows_of_runs, time_limit):
    """The noise values from the rows of the runs at one time limit."""
    shift = shift_for(time_limit)
    logs, flaky, nondeterministic, known_wrong = [], set(), set(), set()
    changes = []
    for rows in rows_of_runs:
        for r in filter(is_paired, rows):
            name = r["instance"]
            if wrong_in_both(r):
                known_wrong.add(name)
            if r["base_class"] != r["cand_class"] or late(r, "base", time_limit) or late(r, "cand", time_limit):
                flaky.add(name)
            if done(r, "base") and done(r, "cand"):
                b, c = value(r, "base", "time"), value(r, "cand", "time")
                logs.append(math.log((c + shift) / (b + shift)))
                if any(x != y for x, y in pairs_of([r], "nodes") + pairs_of([r], "lp_iterations")):
                    nondeterministic.add(name)
            elif both_limit(r):
                changes.append(material_change(r) != 0)
    return {"s": round(statistics.stdev(logs), 6) if len(logs) > 1 else None,
            "r": round(sum(changes) / len(changes), 6) if changes else None,
            "flaky": sorted(flaky), "nondeterministic": sorted(nondeterministic), "known_wrong": sorted(known_wrong)}


def run_fairness(rows):
    """The fairness numbers of one self-comparison, rounded for the file."""
    return {key: v if v is None or key == "instances" else round(v, 6) for key, v in fairness_numbers(rows).items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dirs", nargs="+")
    ap.add_argument("--solver", choices=["scip", "discopt"], help="for runs whose run.json does not say")
    ap.add_argument("--time-limit", type=float, help="for runs whose run.json does not say")
    ap.add_argument("--note", help="a sentence stored in the file, for example about the source of the runs")
    ap.add_argument("--out", help="default: report/noise/<solver>.json")
    a = ap.parse_args()

    by_limit = {}
    solvers = set()
    for d in a.run_dirs:
        run = load_run(d, a.solver, a.time_limit)
        arms = run["run"].get("arms") or {}
        if arms and (arms["base"]["sha"], arms["base"]["opts"]) != (arms["cand"]["sha"], arms["cand"]["opts"]):
            sys.exit(f"{d}: the arms differ, so it is not a self-comparison")
        solvers.add(run["solver"])
        by_limit.setdefault(run["time_limit"], []).append((Path(d).name, run["rows"]))
    if len(solvers) > 1:
        sys.exit(f"these runs are of different solvers: {sorted(solvers)}")
    solver = solvers.pop()
    limits = {f"{tl:g}": {"runs": sorted(name for name, _ in runs),
                          **noise_at_limit([rows for _, rows in runs], tl),
                          "fairness": {name: run_fairness(rows) for name, rows in sorted(runs)}}
              for tl, runs in sorted(by_limit.items())}
    out = Path(a.out or ROOT / "report/noise" / f"{solver}.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Limits not measured by these runs stay as they are.
    existing = json.loads(out.read_text()) if out.exists() else {}
    if existing.get("solver", solver) != solver:
        sys.exit(f"{out} holds noise of {existing['solver']}, not of {solver}")
    limits = {**existing.get("limits", {}), **limits}
    limits = {key: limits[key] for key in sorted(limits, key=float)}
    note = a.note or existing.get("note")
    document = {"solver": solver, **({"note": note} if note else {}), "limits": limits}
    out.write_text(json.dumps(document, indent=1) + "\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
