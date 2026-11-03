#!/usr/bin/env python3
"""Run the current recommendation on every feature's latest ledger row.

    recount.py

It reads each feature's latest row in report/decisions.csv, the runs under report/data
that measured that row's commit, the class declared in report/topics/*/meta.json and the
affected list, and writes report/recount/recount.csv. A feature with no meta.json counts
as class G with a list and class B without. The ledger is not changed.
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools.metrics import family_text, latest_decisions, load_noise  # noqa: E402
from tools.tables import FEATURE_TO_TOPIC, affected_of, current_runs, declared_class, judge, load_runs, run_list, settle  # noqa: E402

COLUMNS = ("solver", "feature", "run", "class", "ledger_outcome", "recommended", "next_action", "close_call",
           "fairness", "fairness_instances", "fairness_median", "fairness_p10", "fairness_p90", "affected_size",
           "clear_gains", "gains_by_family", "gains_min_seconds", "clear_losses", "clear_gains_outside", "clear_losses_outside",
           "sgm_finished_A", "band_finished_A", "seconds_saved_A", "node_ratio_A", "better", "worse", "benefit_routes",
           "small_cost", "gate_coverage", "gate_fraction", "gate_max_seconds", "outside_slowdown", "full_ratio", "identity_differs",
           "new_wrong", "new_errors", "disagreements", "flags", "reasons", "notes")


def fmt(v, digits=4):
    return "" if v is None else f"{v:.{digits}f}"


def recount_row(row, found, affected, feature_class, noise):
    """One line of recount.csv from the current runs, {time limit: (run id, run.json, rows)}.

    `run` lists the measured runs, and each fairness column has one value per run, in that order. A
    fairness repeat that passes has taken the place of a disturbed run.
    """
    found = settle(found, judge(found, affected, row["solver"], noise, feature_class))
    result = judge(found, affected, row["solver"], noise, feature_class)
    ids = [run_id for run_id, _, _, _ in run_list(found)]
    fair = [f for f in result["fairness"] if f["measured"]]
    longest = f"{max(found):g}"
    a = result["affected"].get(longest, {})
    cost = result["cost"]
    out = result["outside"][f"{cost['limit']:g}"]
    return {
        "solver": row["solver"], "feature": row["name"], "run": " ".join(ids[f["run"]] for f in fair),
        "class": feature_class, "ledger_outcome": row["outcome"], "recommended": result["recommended"],
        "next_action": result["next_action"], "close_call": int(result["close_call"]),
        "fairness": " ".join({True: "disturbed", False: "passes", None: "unknown"}[f["disturbed"]] for f in fair),
        "fairness_instances": " ".join(str(f["instances"]) for f in fair),
        **{f"fairness_{key}": " ".join(fmt(f[key]) or "-" for f in fair) for key in ("median", "p10", "p90")},
        "affected_size": len(affected),
        **{k: result["totals"][k] for k in ("clear_gains", "clear_losses", "better", "worse")},
        "gains_by_family": "; ".join(family_text(m["gains_by_family"]) for m in result["affected"].values()),
        "gains_min_seconds": fmt(sum(m["gains_min_seconds"] for m in result["affected"].values()), 1),
        "clear_gains_outside": len(out["clear_gains"]), "clear_losses_outside": len(out["clear_losses"]),
        "sgm_finished_A": fmt(a.get("sgm_finished")), "band_finished_A": fmt(a.get("band_finished")),
        "seconds_saved_A": fmt(a.get("seconds_saved"), 2), "node_ratio_A": fmt(a.get("node_ratio")),
        "benefit_routes": " | ".join(result["benefit_routes"]),
        "small_cost": {True: "yes", False: "no", None: "unknown"}[cost["small"]],
        "gate_coverage": f"{cost['gate_rows']}/{cost['outside_rows']}", "gate_fraction": fmt(out["gate_fraction"], 6), "gate_max_seconds": fmt(out["gate_max_seconds"], 3),
        "outside_slowdown": fmt(cost["outside_slowdown"]), "full_ratio": fmt(cost["full_ratio"]),
        "identity_differs": len(out["identity_differs"]),
        "new_wrong": len(result["correctness"]["new_wrong"]), "new_errors": len(result["correctness"]["new_errors"]),
        "disagreements": len(result["correctness"]["disagreements"]),
        "flags": " | ".join(result["flags"]), "reasons": " | ".join(result["reasons"]), "notes": " | ".join(result["notes"]),
    }


def recount(report_dir, sets_dir):
    """The lines of recount.csv, in solver and feature order. Features without run data are skipped with a message."""
    report_dir = Path(report_dir)
    runs = load_runs(report_dir / "data")
    ledger = (report_dir / "decisions.csv").read_text()
    latest = latest_decisions(ledger, ("on", "off", "not-merged", "fail-correctness"))
    output = []
    for row in sorted(latest, key=lambda r: (r["solver"], r["name"])):
        found = current_runs(row, runs)
        if not found:
            print(f"no run data for {row['solver']} {row['name']}: {row['runs']}", file=sys.stderr)
            continue
        affected = affected_of(row, sets_dir, [run for _, run, _ in found.values()])
        topic = FEATURE_TO_TOPIC.get((row["solver"], row["name"]), row["name"])
        feature_class = declared_class(report_dir, topic, row["solver"], affected)
        noise = load_noise(report_dir / "noise" / f"{row['solver']}.json")
        output.append(recount_row(row, found, affected, feature_class, noise))
    return output


def main():
    output = recount(ROOT / "report", ROOT / "sets/affected")
    target = ROOT / "report/recount/recount.csv"
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS)
        w.writeheader()
        w.writerows(output)
    differ = sum(r["recommended"] != r["ledger_outcome"] for r in output)
    print(f"wrote {target}: {len(output)} features, {differ} recommendations differ from the ledger")
    for r in output:
        if "disturbed" in r["fairness"].split():
            print(f"disturbed: {r['solver']} {r['feature']}, runs {r['run']}: median {r['fairness_median']}, "
                  f"p10 {r['fairness_p10']}, p90 {r['fairness_p90']}")


if __name__ == "__main__":
    main()
