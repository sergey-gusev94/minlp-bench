#!/usr/bin/env python3
"""The numbers, flags, recommended outcome and next action of a feature, from its runs.

An agent reads this and makes the decision (PROTOCOL.md, section 5).

    decide.py RUN_DIR... --class G|C|B [--affected FILE] [--noise FILE]
              [--reference RUN_DIR] [--solver-deterministic] [--json]

Give the `full` run at 60 s and, when there is one, the run on A at 600 s: metrics
are computed per time limit, and an A instance is judged at the longest limit it
ran. A defaults to the list stored in run.json. `--noise` is a report/noise/<solver>.json
file, `--reference` the baseline's 600 s self-comparison, which the 60 s triage reports.
Old runs may lack run.json fields: --solver and --time-limit fill them in.
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.metrics import STEPS, affected_lines, load_noise, outside_lines, read_list, read_rows, recommend  # noqa: E402


def load_run(path, solver=None, time_limit=None):
    """A run directory as {rows, time_limit, solver, run}; flags fill fields run.json lacks."""
    path = Path(path)
    run_file = path / "run.json"
    run = json.loads(run_file.read_text()) if run_file.exists() else {}
    limit = run.get("time_limit") or time_limit
    solver = run.get("solver") or solver
    if limit is None or solver is None:
        sys.exit(f"{path}: run.json does not give the time limit and solver; use --time-limit and --solver")
    return {"rows": read_rows((path / "instances.csv").read_text()), "time_limit": float(limit),
            "solver": solver, "run": run}


def declaration(run):
    """What a run declares: solver, commits, options, feature and affected set."""
    arms = run.get("arms") or {}
    return {"solver": run.get("solver"), "feature": run.get("feature") or None,
            "affected set": sorted((run.get("affected") or {}).get("instances") or ()),
            **{f"{arm} commit": (arms.get(arm) or {}).get("sha") for arm in ("base", "cand")},
            **{f"{arm} options": (arms.get(arm) or {}).get("opts") or {} for arm in ("base", "cand")}}


def mismatch(runs):
    """Which declarations differ between runs (dicts of run.json), which cannot then be judged together."""
    first, *others = [declaration(run) for run in runs]
    return sorted({key for other in others for key in first if first[key] != other[key]})


def format_result(result, deterministic):
    close = " (close call: a second agent checks the decision)" if result["close_call"] else ""
    lines = [f"Recommended outcome: {result['recommended']} (class {result['class']})",
             f"Next action: {result['next_action']}{close}", ""]
    word = {True: "yes", False: "no", None: "not evaluated"}
    cost = result["cost"]
    number = lambda v: "unknown" if v is None else f"{v:.3f}"  # noqa: E731
    lines += [f"Safe: {word[result['safe']]}. No harm on A: {word[result['no_harm']]}. Benefit: {word[result['benefit']]}.",
              f"Cost: small cost {'unknown' if cost['small'] is None else word[cost['small']]}, outside slowdown {number(cost['outside_slowdown'])}, "
              f"full ratio {number(cost['full_ratio'])}.",
              "Totals: {clear_gains} clear gains, {clear_losses} clear losses, {better} materially better, "
              "{worse} materially worse.".format(**result["totals"])]
    if result["next_action"].startswith("investigate"):
        steps = {int(step) for step in re.findall(r"-> step (\d)", result["next_action"])}
        lines += ["", "Suggested steps:"] + [f"{step}. {STEPS[step]}" for step in sorted(steps)]
    for title, items in (("Flags", result["flags"]), ("Reasons", result["reasons"]), ("Notes", result["notes"])):
        if items:
            lines += ["", f"{title}:"] + [f"- {item}" for item in items]
    for limit, m in result["affected"].items():
        lines += ["", f"Affected set A, judged at {limit} s:"] + affected_lines(m)
    for limit, m in result["outside"].items():
        lines += ["", f"Outside A at {limit} s:"] + outside_lines(m, deterministic)
    for limit, t in result["triage"].items():
        lines += ["", f"Triage of the {limit} s run on A:"]
        lines += [f"- {name}: {cls}" for name, cls in t["classes"].items()]
        if t["reference_reach"]:
            lines.append(f"- Acted, times out here, solved by the 600 s reference: {', '.join(t['reference_reach'])}")
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_dirs", nargs="+")
    ap.add_argument("--class", dest="feature_class", choices=["G", "C", "B"], required=True)
    ap.add_argument("--affected", help="file with the instance names of A")
    ap.add_argument("--noise")
    ap.add_argument("--reference", help="run directory of the baseline's 600 s self-comparison")
    ap.add_argument("--solver-deterministic", action="store_true",
                    help="use the identity check although the solver is not SCIP")
    ap.add_argument("--solver", choices=["scip", "discopt"], help="for runs whose run.json does not say")
    ap.add_argument("--time-limit", type=float, help="for runs whose run.json does not say")
    ap.add_argument("--json", action="store_true", help="print all metrics as JSON")
    a = ap.parse_args()

    runs = [load_run(d, a.solver, a.time_limit) for d in a.run_dirs]
    limits = [r["time_limit"] for r in runs]
    if len(set(limits)) != len(limits):
        sys.exit(f"several runs at one time limit: {limits}; metrics are never mixed")
    if len({r["solver"] for r in runs}) > 1:
        sys.exit("these runs are of different solvers")
    different = mismatch([r["run"] for r in runs])
    if different:
        sys.exit(f"these runs differ in {', '.join(different)}, so they cannot be judged together")

    if a.affected:
        affected = read_list(Path(a.affected).read_text())
    else:
        affected = sorted({n for r in runs for n in ((r["run"].get("affected") or {}).get("instances") or ())})
    deterministic = a.solver_deterministic or runs[0]["solver"] == "scip"
    reference = load_run(a.reference, a.solver, 600)["rows"] if a.reference else None
    result = recommend([(r["rows"], r["time_limit"]) for r in runs], affected, a.feature_class,
                       load_noise(a.noise), deterministic, reference, runs[0]["run"].get("feature"))
    print(json.dumps(result, indent=1) if a.json else format_result(result, deterministic))


if __name__ == "__main__":
    main()
