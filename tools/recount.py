#!/usr/bin/env python3
"""Run the current default rule on the decision runs of the old ledger.

    recount.py [--ref archive/pre-cleanup]

For the latest on/off decision of each solver and feature in report/decisions.csv
(a feature whose latest row is not-merged is left out), it reads the decision run and
the declared affected list from the archive and writes report/recount/recount.csv and
sets/affected/<solver>-<feature>.txt. Without a declared list, A is empty and the
feature counts as class B. The ledger is not changed.
"""
import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools.metrics import decide, load_noise, read_list, read_rows  # noqa: E402

COLUMNS = ("solver", "feature", "run", "class_assumption", "old_decision", "new_default", "inconclusive_600s", "changed",
           "affected_size", "clear_gains", "clear_losses", "sgm_finished_A", "better", "worse", "benefit_routes", "identity_differs",
           "sgm_finished_outside", "new_wrong", "new_errors", "disagreements", "reasons")


def latest_decisions(ledger_text):
    """The latest row per (solver, feature) among on, off and not-merged, without the not-merged ones."""
    latest = {}
    for row in csv.DictReader(ledger_text.splitlines()):
        if row["kind"] == "feature" and row["outcome"] in ("on", "off", "not-merged"):
            latest[row["solver"], row["name"]] = row
    return [row for row in latest.values() if row["outcome"] != "not-merged"]


def pick_affected(paths, commit):
    """The declared list: the one of the measured commit, else the top-level one, else the newest path name."""
    if not paths:
        return None
    for path in paths:
        if f"/{commit}/" in path:
            return path
    top = [p for p in paths if p.endswith("/declaration/affected.txt")]
    return top[0] if top else sorted(paths)[-1]


def fmt(v):
    return "" if v is None else f"{v:.4f}"


def recount_row(row, rows, time_limit, affected, noise):
    """One line of recount.csv."""
    feature_class = "G" if affected else "B"
    result = decide([(rows, time_limit)], affected or [], feature_class, noise, row["solver"] == "scip")
    key = f"{time_limit:g}"
    a = result["affected"].get(key, {})
    out = result["outside"][key]
    return {
        "solver": row["solver"], "feature": row["name"], "class_assumption": feature_class,
        "old_decision": row["outcome"], "new_default": result["outcome"],
        "inconclusive_600s": int(result["inconclusive_600s"]), "changed": int(result["outcome"] != row["outcome"]),
        "affected_size": len(affected or []), **result["totals"], "sgm_finished_A": fmt(a.get("sgm_finished")),
        "benefit_routes": " ".join(result["benefit_routes"]),
        "identity_differs": len(out["identity_differs"]), "sgm_finished_outside": fmt(out["sgm_finished"]),
        "new_wrong": len(result["correctness"]["new_wrong"]), "new_errors": len(result["correctness"]["new_errors"]),
        "disagreements": len(result["correctness"]["disagreements"]), "reasons": " | ".join(result["reasons"])[:300],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref", default="archive/pre-cleanup")
    a = ap.parse_args()

    def show(path):
        return subprocess.run(["git", "-C", str(ROOT), "show", f"{a.ref}:{path}"], check=True, text=True,
                              capture_output=True).stdout

    files = subprocess.run(["git", "-C", str(ROOT), "ls-tree", "-r", "--name-only", a.ref, "report/data"], check=True,
                           text=True, capture_output=True).stdout.splitlines()
    instances = {}  # run id -> paths of its instances.csv
    for path in files:
        m = re.search(r"/(\d{8,})/instances\.csv$", path)
        if m:
            instances.setdefault(m.group(1), []).append(path)

    def decision_run(row):
        """The run in the ledger row whose candidate is the measured commit: id and instances.csv path."""
        home = f"report/data/{row['solver']}-{row['name']}/"
        for run_id in row["runs"].split():
            paths = sorted(instances.get(run_id, ()), key=lambda p: not p.startswith(home))
            for path in paths:
                run = json.loads(show(path.replace("instances.csv", "run.json")))
                if run["arms"]["cand"]["sha"].startswith(row["commit"]):
                    return run_id, path, run
        return None, None, None

    output = []
    lists = ROOT / "sets/affected"
    lists.mkdir(parents=True, exist_ok=True)
    for row in sorted(latest_decisions(show("report/decisions.csv")), key=lambda r: (r["solver"], r["name"])):
        run_id, path, run = decision_run(row)
        if run_id is None:
            print(f"no decision run for {row['solver']} {row['name']}: {row['runs']}", file=sys.stderr)
            continue
        prefix = f"report/data/{row['solver']}-{row['name']}/declaration/"
        declared = pick_affected([f for f in files if f.startswith(prefix) and f.endswith("/affected.txt")], row["commit"])
        affected = read_list(show(declared)) if declared else None
        if affected:
            (lists / f"{row['solver']}-{row['name']}.txt").write_text("\n".join(affected) + "\n")
        noise = load_noise(ROOT / "report/noise" / f"{row['solver']}.json")
        output.append({"run": run_id, **recount_row(row, read_rows(show(path)), float(run["time_limit"]), affected, noise)})
    target = ROOT / "report/recount/recount.csv"
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(output)
    print(f"wrote {target}: {len(output)} features, {sum(r['changed'] for r in output)} defaults differ from the ledger")


if __name__ == "__main__":
    main()
