#!/usr/bin/env python3
"""Generate the report's LaTeX tables into report/generated/.

From report/decisions.csv and the runs in report/data/<solver>-<feature>/<run-id>/:
- <topic>-<solver>-results.tex: metrics of the current decision run at 60 s and 600 s;
- <topic>-<solver>-history.tex: one row per earlier ledger row;
- <topic>-<solver>-affected.tex: A instance by instance, at most 40 rows;
- summary-<solver>.tex: the current decisions;
- run-index.tex: every run with its commits.

The tables need the LaTeX packages booktabs and longtable.
"""
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools.decide import mismatch  # noqa: E402
from tools.metrics import decide, is_paired, latest_decisions, read_list, read_rows  # noqa: E402

SOLVERS = ("scip", "discopt")
FEATURE_TO_TOPIC = {("scip", "boolean-lowreach"): "boolean-exact", ("scip", "shared-scalar-cubic-cuts"): "shared-scalar-graphs"}
AFFECTED_ROWS = 40
CURRENT_OUTCOMES = ("on", "off", "fail-correctness")


def tex(value):
    """A value as LaTeX text."""
    text = "--" if value in (None, "") else str(value)
    return re.sub(r"([&%$#_{}])", r"\\\1", text)


def table(columns, rows, spec=None):
    head = " & ".join(columns) + " \\\\"
    body = "\n".join(" & ".join(tex(c) for c in row) + " \\\\" for row in rows)
    return (f"\\begin{{tabular}}{{{spec or 'l' * len(columns)}}}\n\\toprule\n{head}\n\\midrule\n{body}\n"
            "\\bottomrule\n\\end{tabular}\n")


def long_table(columns, rows):
    head = " & ".join(columns) + " \\\\"
    body = "\n".join(" & ".join(tex(c) for c in row) + " \\\\" for row in rows)
    return (f"\\begin{{longtable}}{{{'l' * len(columns)}}}\n\\toprule\n{head}\n\\midrule\n\\endhead\n{body}\n"
            "\\bottomrule\n\\end{longtable}\n")


def load_runs(data):
    """{(name, run id): (run.json, rows)} of the run directories under report/data/."""
    runs = {}
    for csv_path in sorted(Path(data).glob("*/*/instances.csv")):
        if csv_path.parent.name.isdigit() and (csv_path.parent / "run.json").exists():
            runs[csv_path.parent.parent.name, csv_path.parent.name] = (
                json.loads((csv_path.parent / "run.json").read_text()), read_rows(csv_path.read_text()))
    return runs


def current_runs(row, runs):
    """The runs of a ledger row that measured its commit, as {time limit: (run id, run.json, rows)}."""
    name = f"{row['solver']}-{row['name']}"
    found = {}
    for run_id in row["runs"].split():
        if (name, run_id) in runs:
            run, rows = runs[name, run_id]
            if run["arms"]["cand"]["sha"].startswith(row["commit"]):
                found[float(run["time_limit"])] = (run_id, run, rows)
    return found


def affected_of(row, sets_dir):
    path = Path(sets_dir) / f"{row['solver']}-{row['name']}.txt"
    return read_list(path.read_text()) if path.exists() else []


def declared_class(report_dir, topic, solver, feature, affected):
    """The class in the topic's meta.json, else the recount's assumption, else G with a list and B without."""
    meta = Path(report_dir) / "topics" / topic / "meta.json"
    declared = ((json.loads(meta.read_text()).get("solvers") or {}).get(solver) or {}).get("class") if meta.exists() else None
    if declared:
        if declared not in ("G", "C", "B"):
            sys.exit(f"{meta}: class must be G, C or B, not {declared!r}")
        return declared
    recount = Path(report_dir) / "recount/recount.csv"
    if recount.exists():
        for row in csv.DictReader(recount.read_text().splitlines()):
            if (row["solver"], row["feature"]) == (solver, feature):
                return row["class_assumption"]
    return "G" if affected else "B"


def number(v, digits=3):
    return None if v is None else f"{v:.{digits}f}"


def results_table(found, affected, solver, noise, feature_class):
    """Metric rows with one column per time limit, then the outcome from all limits together.

    Each column shows its run's metrics alone, so that the limits can be compared. The
    outcome judges each A instance at the longest limit it ran.
    """
    limits = [tl for tl in (60.0, 600.0) if tl in found]
    different = mismatch([found[tl][1] for tl in limits]) if limits else []
    if different:
        return f"\\noindent The runs differ in {tex(', '.join(different))}, so they are not judged together.\n"
    feature = found[limits[0]][1].get("feature") if limits else None
    deterministic = solver == "scip"
    per_limit = []
    for tl in limits:
        result = decide([(found[tl][2], tl)], affected, feature_class, noise, deterministic, feature=feature)
        key = f"{tl:g}"
        a, out = result["affected"].get(key), result["outside"][key]
        a = a or {"instances": 0, "clear_gains": {"counted": []}, "clear_losses": {"counted": []}, "better": [], "worse": []}
        per_limit.append([
            found[tl][0], a["instances"], len(a["clear_gains"]["counted"]), len(a["clear_losses"]["counted"]),
            number(a.get("sgm_finished")), number(a.get("node_ratio")), number(a.get("lp_ratio")),
            len(a["better"]), len(a["worse"]), number(a.get("pdi_ratio")),
            len(out["identity_differs"]), number(out["sgm_finished"]), number(out["gate_fraction"], 5),
            len(result["correctness"]["new_wrong"]) + len(result["correctness"]["new_errors"])
            + len(result["correctness"]["disagreements"]),
        ])
    labels = ["Run", "Instances in A", "Clear gains", "Clear losses", "SGM ratio, finished by both", "Node ratio",
              "LP-iteration ratio", "Materially better", "Materially worse", "Primal-dual integral ratio",
              "Identity differences", "SGM ratio outside A", "Gate share of solve time", "Correctness problems"]
    rows = [[label] + [col[i] for col in per_limit] for i, label in enumerate(labels)]
    combined = decide([(found[tl][2], tl) for tl in limits], affected, feature_class, noise, deterministic, feature=feature)
    return (table(["Metric"] + [f"{tl:g} s" for tl in limits], rows, "l" + "r" * len(limits))
            + f"\n\\noindent Default outcome for class {tex(feature_class)}, from all limits: {tex(combined['outcome'])}.\n")


def affected_table(found, affected):
    """A's instances at the longest limit they ran, capped to a fixed number of rows."""
    limits = sorted(found, reverse=True)
    rows, names = [], sorted(set(affected))
    for name in names:
        for tl in limits:
            r = next((x for x in found[tl][2] if x["instance"] == name and is_paired(x)), None)
            if r:
                rows.append([name, f"{tl:g}"] + [r.get(f"{arm}_{k}") for arm in ("base", "cand")
                                                 for k in ("class", "time", "gap", "nodes")])
                break
    columns = ["Instance", "Limit", "Base class", "Base time", "Base gap", "Base nodes",
               "Cand. class", "Cand. time", "Cand. gap", "Cand. nodes"]
    note = f"\n\\noindent Showing {AFFECTED_ROWS} of {len(rows)} instances.\n" if len(rows) > AFFECTED_ROWS else ""
    return table(columns, rows[:AFFECTED_ROWS], "ll" + "lrrr" * 2) + note


def generate(report_dir, sets_dir):
    report_dir = Path(report_dir)
    out = report_dir / "generated"
    out.mkdir(parents=True, exist_ok=True)
    runs = load_runs(report_dir / "data")
    ledger_text = (report_dir / "decisions.csv").read_text()
    ledger = list(csv.DictReader(ledger_text.splitlines()))
    latest = {(row["solver"], row["name"]): row for row in latest_decisions(ledger_text, CURRENT_OUTCOMES)}
    for solver in SOLVERS:
        summary = []
        for (s, feature), row in sorted(latest.items()):
            if s != solver:
                continue
            topic = FEATURE_TO_TOPIC.get((s, feature), feature)
            summary.append([topic, feature, row["outcome"], row["runs"].split()[-1] if row["runs"] else ""])
            noise_path = report_dir / "noise" / f"{s}.json"
            noise = json.loads(noise_path.read_text()) if noise_path.exists() else None
            affected = affected_of(row, sets_dir)
            found = current_runs(row, runs)
            stem = out / f"{topic}-{s}"
            if found:
                feature_class = declared_class(report_dir, topic, s, feature, affected)
                Path(f"{stem}-results.tex").write_text(results_table(found, affected, s, noise, feature_class))
                Path(f"{stem}-affected.tex").write_text(affected_table(found, affected))
            else:
                text = "\\noindent No run data for the current decision.\n"
                Path(f"{stem}-results.tex").write_text(text)
                Path(f"{stem}-affected.tex").write_text(text)
            earlier = [r for r in ledger if (r["solver"], r["name"]) == (s, feature) and r is not row]
            Path(f"{stem}-history.tex").write_text(table(
                ["Baseline", "Runs", "Outcome"],
                [[r["baseline"][:8], " ".join(r["runs"].split()), r["outcome"]] for r in earlier]) if earlier
                else "\\noindent No earlier decisions.\n")
        (out / f"summary-{solver}.tex").write_text(long_table(["Topic", "Feature", "Decision", "Run"], summary))
    index = []
    for (name, run_id), (run, _) in sorted(runs.items(), key=lambda item: item[0][1]):
        arms = run.get("arms") or {}
        index.append([run_id, name, run.get("set"), run.get("time_limit"),
                      (arms.get("base") or {}).get("sha", "")[:8], (arms.get("cand") or {}).get("sha", "")[:8]])
    (out / "run-index.tex").write_text(long_table(["Run", "Name", "Set", "Limit (s)", "Base", "Candidate"], index))


if __name__ == "__main__":
    generate(ROOT / "report", ROOT / "sets/affected")
