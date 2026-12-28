#!/usr/bin/env python3
"""The numbers, flags, recommended outcome and next action of a feature, from its runs.

An agent reads this and makes the decision (PROTOCOL.md, section 5).

    decide.py RUN_DIR... --class G|C|B [--affected FILE] [--noise FILE]
              [--reference RUN_DIR] [--solver-deterministic] [--json]

Give the `full` run at 60 s and every later run of the feature: an A instance is judged
at the longest limit it ran. Metrics stay separate by limit except for the PDI ratio
over all judged A instances. Runs at one limit that share no instance are merged;
a run that shares one with a larger run is a
repeat, reported apart and counted only for correctness. A defaults to the list stored in run.json. `--noise` is a report/noise/<solver>.json
file, `--reference` the baseline's 600 s self-comparison, which the 60 s triage reports.
Old runs may lack run.json fields: --solver and --time-limit fill them in.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from tools.metrics import (STEPS, affected_lines, fairness_text, load_noise, load_text, outside_lines, ratio_text,  # noqa: E402
                           read_list, read_rows, recommend, run_options, split_same_limit)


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


def measurement_and_repeats(runs):
    """Split dicts with `time_limit` and `rows` into those forming the measurement and the repeats."""
    measured, repeats = [], []
    for limit in sorted({r["time_limit"] for r in runs}):
        at_limit = [r for r in runs if r["time_limit"] == limit]
        merged, others = split_same_limit([r["rows"] for r in at_limit])
        measured += [at_limit[i] for i in merged]
        repeats += [at_limit[i] for i in others]
    return measured, repeats


def repeat_mismatch(measured_run, repeat_run):
    """Which declarations of a repeat differ from the measurement. Its options may differ, as a seed does."""
    return sorted(key for key in mismatch([measured_run, repeat_run]) if not key.endswith("options"))


def format_result(result, deterministic, runs):
    """The text output. `runs` holds (label, run.json) of the runs in the order they were given."""
    close = " (close call: a second agent checks the decision)" if result["close_call"] else ""
    disturbed = " (rests on a disturbed run)" if any(f["disturbed"] for f in result["fairness"] if f["measured"]) else ""
    lines = [f"Recommended outcome: {result['recommended']} (class {result['class']}){disturbed}",
             f"Next action: {result['next_action']}{close}", "", "Run fairness:"]
    for f in result["fairness"]:
        label, run = runs[f["run"]]
        role = "" if f["measured"] else f" ({f['kind']}, not part of the measurement)"
        lines += [f"- {label} at {f['time_limit']:g} s{role}: {fairness_text(f)}",
                  f"  Server load: {load_text(run.get('load'))}"]
    lines.append("")
    word = {True: "yes", False: "no", None: "not evaluated"}
    cost = result["cost"]
    number = lambda v: "unknown" if v is None else f"{v:.3f}"  # noqa: E731
    lines += [f"Safe: {word[result['safe']]}. No harm on A: {word[result['no_harm']]}. Benefit: {word[result['benefit']]}. "
              f"Hidden harm: {word[result['hidden_harm']]}.",
              f"Cost: small cost {'unknown' if cost['small'] is None else word[cost['small']]}, gate seconds known on "
              f"{cost['gate_rows']} of {cost['outside_rows']} instances outside A, outside slowdown {number(cost['outside_slowdown'])}, "
              f"full ratio {number(cost['full_ratio'])}.",
              "Totals: {clear_gains} clear gains, {clear_losses} clear losses, {better} materially better, "
              "{worse} materially worse.".format(**result["totals"])]
    pdi = result["pdi"]
    lines.append(f"Primal-dual integral ratio on all of A: {ratio_text(pdi['ratio'])} on {pdi['instances']} instances "
                 f"(band {pdi['band']:.3f}).")
    if result["step_instances"]:
        lines += ["", "Suggested steps:"]
        for step, names in result["step_instances"].items():
            lines.append(f"{step}. {STEPS[step]}" + (f" Instances: {', '.join(names)}." if names else ""))
    for repeat in result["repeats"]:
        lines += ["", f"{repeat['kind'].capitalize()} run at {repeat['time_limit']:g} s, not part of the measurement: {repeat['instances']} instances, "
                      f"clear gains {', '.join(repeat['clear_gains']) or 'none'}, clear losses {', '.join(repeat['clear_losses']) or 'none'}, "
                      f"finished-by-both SGM {ratio_text(repeat['sgm_finished'])}, "
                      f"class differs from the measurement on {', '.join(repeat['class_changes']) or 'none'}."]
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
    if len({r["solver"] for r in runs}) > 1:
        sys.exit("these runs are of different solvers")
    measured, repeats = measurement_and_repeats(runs)
    different = mismatch([r["run"] for r in measured]) + [k for r in repeats for k in repeat_mismatch(measured[0]["run"], r["run"])]
    if different:
        sys.exit(f"these runs differ in {', '.join(different)}, so they cannot be judged together")

    if a.affected:
        affected = read_list(Path(a.affected).read_text())
    else:
        affected = sorted({n for r in runs for n in ((r["run"].get("affected") or {}).get("instances") or ())})
    deterministic = a.solver_deterministic or runs[0]["solver"] == "scip"
    reference = load_run(a.reference, a.solver, 600)["rows"] if a.reference else None
    result = recommend([(r["rows"], r["time_limit"], run_options(r["run"])) for r in runs], affected, a.feature_class,
                       load_noise(a.noise), deterministic, reference, runs[0]["run"].get("feature"))
    labels = [(Path(d).name, r["run"]) for d, r in zip(a.run_dirs, runs)]
    print(json.dumps(result, indent=1) if a.json else format_result(result, deterministic, labels))


if __name__ == "__main__":
    main()
