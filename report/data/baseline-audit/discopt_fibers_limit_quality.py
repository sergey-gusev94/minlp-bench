#!/usr/bin/env python3
"""Summarize quality changes from the already-audited fibers JSON only."""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


def gap(value, reference):
    if not reference:
        return None
    if not value:
        return 1.0
    value, reference = Fraction(value), Fraction(reference)
    tolerance = Fraction("0.000001") + Fraction("0.0001") * max(1, abs(reference))
    if abs(value - reference) <= tolerance:
        return 0.0
    if value * reference < 0:
        return 1.0
    return float(abs(value - reference) / max(abs(value), abs(reference)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audited_json", type=Path)
    parser.add_argument("output_prefix", type=Path)
    args = parser.parse_args()
    data = json.loads(args.audited_json.read_text())
    cohort = {r["instance"] for r in data["affected_rows"]}

    def details(change, field):
        row = change["row"]
        base, candidate = row["base_" + field], row["cand_" + field]
        kind = ("newly present" if change["base_normalized"] is None else
                "disappeared" if change["candidate_normalized"] is None else
                "finite numeric " + change["change"])
        return {
            "instance": row["instance"], "in_declared_cohort": row["instance"] in cohort,
            "sense": change["sense"], "kind": kind,
            "base_actual": base or None, "candidate_actual": candidate or None,
            "base_normalized_minimization": change["base_normalized"],
            "candidate_normalized_minimization": change["candidate_normalized"],
            "reference_feasible": row["ref_primal"] or None,
            "reference_bound": row["ref_dual"] or None,
            "reference_gap_base": gap(base, row["ref_primal"]),
            "reference_gap_candidate": gap(candidate, row["ref_primal"]),
            "row": row,
        }

    def view(key):
        original = data[key]
        result = {k: original[k] for k in ("instances", "with_reference", "incumbents", "incumbent_change", "bound_change")}
        for label, changed_key, count_key, field in (
                ("incumbent", "incumbent_changed_rows", "incumbent_change", "objective"),
                ("bound", "bound_changed_rows", "bound_change", "bound")):
            changes = original[changed_key]
            present = [x for x in changes if x["base_normalized"] is None and x["candidate_normalized"] is not None]
            absent = [x for x in changes if x["base_normalized"] is not None and x["candidate_normalized"] is None]
            finite = [x for x in changes if x["base_normalized"] is not None and x["candidate_normalized"] is not None]
            result[label + "_availability"] = {
                "newly_present": len(present), "newly_absent": len(absent),
                "missing_both": original[count_key].get("missing", 0),
                "present_both": original["instances"] - original[count_key].get("missing", 0) - len(present) - len(absent),
                "finite_better": sum(x["change"] == "better" for x in finite),
                "finite_worse": sum(x["change"] == "worse" for x in finite),
            }
            availability = result[label + "_availability"]
            availability["present_base"] = availability["present_both"] + len(absent)
            availability["present_candidate"] = availability["present_both"] + len(present)
            result[label + "_newly_present_rows"] = [details(x, field) for x in present]
            result[label + "_newly_absent_rows"] = [details(x, field) for x in absent]
            result[label + "_worse_rows"] = [details(x, field) for x in changes if x["change"] == "worse"]
        return result

    out = {
        "scope": "Saved audited analysis only; no CSV reaggregation, raw classification, solver/source tests, activation, causal or recommendation inference.",
        "run": "40564946748", "full": view("limits"), "declared_177": view("affected_limits"),
        "gap_definition": "Relative gap to listed feasible reference: zero within 1e-6+1e-4*max(1,abs(reference)); one if a value is missing or signs differ; otherwise abs(value-reference)/max(abs(value),abs(reference)). Missing reference yields null. Maximization values are shown in original sense; explicit normalized-minimization fields are also retained.",
        "material_change_definition": "Use the existing audit's direction-aware changed-row classification, which requires a finite difference beyond tolerance at the base value; disappearance/presence is separate. No second materiality filter removes rows.",
        "input_sha256": {str(args.audited_json): hashlib.sha256(args.audited_json.read_bytes()).hexdigest()},
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    assert len(out["full"]["incumbent_worse_rows"]) == 4
    assert len(out["full"]["bound_worse_rows"]) == 45
    assert not out["declared_177"]["bound_worse_rows"]
    args.output_prefix.with_suffix(".json").write_text(json.dumps(out, indent=2) + "\n")
    lines = [
        "# Discopt finite fibers: paired-limit quality supplement", "",
        "No completion loss does not mean no solution-quality loss. The saved run has two disappearing incumbents, two finite worse incumbents and 45 worse finite bounds across the full paired-limit set. Within the declared 177 cases, the only incumbent worsening is the disappearance on autocorr_bern30-30; no bound worsens.", "",
        "This supplement reads only the completed independent audit JSON for run 40564946748. It does not rerun CSV aggregation, raw classification or a solver, and makes no activation, causal or recommendation claim.", "",
        "| View | Paired limits / with reference | Incumbents better/worse/same/missing | Bounds better/worse/same/missing |",
        "|---|---:|---:|---:|",
    ]
    for label, key in (("Full", "full"), ("Declared 177", "declared_177")):
        v = out[key]
        counts = lambda which: "/".join(str(v[which].get(k, 0)) for k in ("better", "worse", "same", "missing"))
        lines.append(f"| {label} | {v['instances']}/{v['with_reference']} | {counts('incumbent_change')} | {counts('bound_change')} |")
    lines += ["", "Missing in the comparison counts means absent in both arms. Availability changes below are separate and explain why total incumbent counts can increase despite losses.", "",
        "| View / value | Present base/candidate | Newly present | Newly absent | Present both | Absent both | Finite better/worse |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for label, key in (("Full", "full"), ("Declared 177", "declared_177")):
        for value in ("incumbent", "bound"):
            a = out[key][value + "_availability"]
            lines.append(f"| {label} / {value} | {a['present_base']}/{a['present_candidate']} | {a['newly_present']} | {a['newly_absent']} | {a['present_both']} | {a['missing_both']} | {a['finite_better']}/{a['finite_worse']} |")
    show = lambda x: "absent" if x is None else str(x)
    fg = lambda x: "no reference" if x is None else f"{x:.8f}"
    lines += ["", "## All four worse incumbents", "",
        "| Instance / sense | Cohort | Type | Base | Candidate | Feasible reference | Reference gap base/candidate |",
        "|---|---|---|---:|---:|---:|---:|",
    ]
    for x in out["full"]["incumbent_worse_rows"]:
        lines.append(f"| {x['instance']} / {x['sense']} | {'yes' if x['in_declared_cohort'] else 'no'} | {x['kind']} | {show(x['base_actual'])} | {show(x['candidate_actual'])} | {show(x['reference_feasible'])} | {fg(x['reference_gap_base'])}/{fg(x['reference_gap_candidate'])} |")
    lines += ["", "Autocorr_bern30-30 reports feasible -22703.99999999091 at 63.82 seconds in the base, versus no incumbent at time_limit after 60.66 seconds in the candidate. Both report seven nodes and bound -818480. Watertreatnd_flow reports feasible 360420.09712604573 at 60.71 seconds versus no incumbent at time_limit after 63.66 seconds; both report three nodes and bound 293318.26046301617. These are lost limited-run incumbent reports, without an attributed cause. The other two losses retain finite incumbent values: maximization 22.90→22.70 and minimization -1.0851142444→-1.0840323898.", "",
        "## All 45 worse bounds", "",
        "Every worse bound is finite in both arms and outside the declared cohort. These are the original audit's material direction-aware changes, without a second selection threshold. Lower is weaker for a minimization lower bound; higher is weaker for a maximization upper bound. Relative gaps use the listed feasible reference and the protocol tolerance/sign conventions; a capped gap can remain unchanged despite a weaker bound.", "",
        "| Instance / sense | Base bound | Candidate bound | Feasible reference | Reference gap base/candidate |",
        "|---|---:|---:|---:|---:|",
    ]
    for x in out["full"]["bound_worse_rows"]:
        lines.append(f"| {x['instance']} / {x['sense']} | {show(x['base_actual'])} | {show(x['candidate_actual'])} | {show(x['reference_feasible'])} | {fg(x['reference_gap_base'])}/{fg(x['reference_gap_candidate'])} |")
    lines += ["", "The JSON also retains every newly present/absent value, original source rows, normalized-minimization values and references. These losses coexist with better observations; they do not change the previously audited no-completion-loss result or independently determine a recommendation.", "",
        f"Input SHA-256: `{out['input_sha256'][str(args.audited_json)]}`. Supplement script: `{out['script_sha256']}`.", ""]
    args.output_prefix.with_suffix(".md").write_text("\n".join(lines))
    print(json.dumps({k: {x: out[k][x] for x in ("incumbent_availability", "bound_availability")} for k in ("full", "declared_177")}, indent=2))


if __name__ == "__main__":
    main()
