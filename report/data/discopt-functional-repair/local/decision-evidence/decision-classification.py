#!/usr/bin/env python3
"""Independent raw classification audit for functional-repair run 40571357218.

Standard library only. This does not import or execute the benchmark checker,
calculate timing aggregates or paired quality, recommend a decision, solve a
model, or access the network. It is run only after the coordinator supplies the
complete local artifact. A read-only git show checks the executed harness AST.
"""

from __future__ import annotations

import argparse
import ast
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys


RUN_ID = "40571357218"
CANDIDATE = "6bdece656942eb755e4657dfc6ae60424de5ac58"
BASELINE = "8740242d1688072bd9b444cc106a5b2370ccad86"
BASELINE_RUN = "40441271447"
REFERENCE_SHA256 = "0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283"
CHECKER_AST = {
    "solve": "c7e5a7f1c7768f43c07b63c132483dbde8da7e338ca92327c8877fa6c10a9173",
    "fnum": "9c18d7e448b514b03bfd8bfc781fe401e8b7e6f8e9d9d1b7fea093ac08437b51",
    "tol": "c72aaf3fb2ce7fdc667696e1face22c8538c3643fb048984e092f19c0d4ab3ef",
    "classify": "68f08b8e288d9fe389a98971cc1afd08b2bd814c90f2a52aee3b00f4e4cd57c6",
    "gap": "4681dfb4fd7d754762337493a13dec3385fd5d49ee401135c9aa7e9153a76d72",
    "ATOL_RTOL": "31ec38489074e9f6e2a64ab6a9db8e73c772a92fbaf73920f418224e7f079440",
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def finite(value):
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    return number if math.isfinite(number) else None


def allowance(reference):
    return 0.000001 + 0.0001 * max(1.0, abs(reference))


def classify_independently(record, reference):
    """Re-derive the protocol rules in their required precedence order."""
    status = record.get("status")
    killed = bool(record.get("killed"))
    if status == "error":
        return "error", "explicit_error_status"
    if status is None and not killed:
        return "error", "missing_status_without_hard_kill"

    direction = -1 if reference["objsense"] == "max" else 1
    incumbent_reference = finite(reference.get("primalbound"))
    bound_reference = finite(reference.get("dualbound"))
    objective = finite(record.get("objective"))
    bound = finite(record.get("bound"))
    try:
        reference_infeasible = direction * float(reference.get("dualbound")) == math.inf
    except (TypeError, ValueError):
        reference_infeasible = False

    if status == "infeasible" and incumbent_reference is not None:
        return "wrong", "infeasible_despite_known_feasible_value"
    if reference_infeasible and objective is not None:
        return "wrong", "point_despite_proven_reference_infeasibility"
    if incumbent_reference is not None and bound is not None:
        if direction * bound > direction * incumbent_reference + allowance(incumbent_reference):
            return "wrong", "bound_excludes_known_feasible_value"
    if bound_reference is not None and objective is not None:
        if direction * objective < direction * bound_reference - allowance(bound_reference):
            return "wrong", "objective_beyond_reference_bound"

    if status == "optimal":
        if incumbent_reference is None:
            return ("limit", "hard_kill_after_unverified_optimal_status") if killed else (
                "unverified", "optimal_without_feasible_reference"
            )
        if objective is None:
            return "wrong", "optimal_without_finite_objective"
        if direction * objective > direction * incumbent_reference + allowance(incumbent_reference):
            return "wrong", "optimal_objective_worse_than_known_feasible_value"
        return ("limit", "hard_kill_after_optimal_status") if killed else (
            "solved", "optimal_consistent_with_reference"
        )
    if status == "infeasible":
        if killed:
            return "limit", "hard_kill_after_infeasible_status"
        return ("solved", "infeasible_confirmed_by_reference") if reference_infeasible else (
            "unverified", "infeasible_without_proven_reference"
        )
    return "limit", "hard_kill" if killed else "unfinished_status"


def reported_gap(record):
    first, second = finite(record.get("objective")), finite(record.get("bound"))
    if first is None or second is None:
        return 1.0
    if abs(first - second) <= allowance(second):
        return 0.0
    return 1.0 if first * second < 0 else abs(first - second) / max(abs(first), abs(second))


def same_number(raw, exported):
    if raw is None:
        return exported == ""
    try:
        first, second = float(raw), float(exported)
    except (TypeError, ValueError):
        return False
    return first == second or (math.isnan(first) and math.isnan(second))


def json_safe(value):
    """Retain nonfinite diagnostics explicitly without invalid JSON numerals."""
    if isinstance(value, float) and not math.isfinite(value):
        return repr(value)
    if isinstance(value, dict):
        return {key: json_safe(item) for key, item in value.items()}
    if isinstance(value, list):
        return [json_safe(item) for item in value]
    return value


def details(record, reference, reason):
    fields = (
        "name", "arm", "status", "objective", "bound", "nodes", "wall", "rc",
        "killed", "cpu", "load_time", "solver_time", "milp_concurrent_cross",
        "discopt_version", "error", "traceback", "output_tail",
    )
    result = {name: record[name] for name in fields if name in record}
    result.update(
        reason=reason,
        reference={name: reference.get(name) for name in ("objsense", "primalbound", "dualbound")},
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True, type=Path)
    parser.add_argument("--references", type=Path,
                        default=Path("/home/sgusev/minlp-bench-data/minlplib/instancedata.csv"))
    parser.add_argument("--harness-repo", type=Path,
                        default=Path("/home/sgusev/repo/minlp-bench"))
    parser.add_argument("--baseline-csv", type=Path,
                        default=Path("/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-baseline/40441271447/instances.csv"))
    parser.add_argument("--baseline-raw", type=Path)
    parser.add_argument("--output-prefix", type=Path,
                        default=Path("/home/sgusev/work/minlp-campaign/functional-repair/decision-classification"))
    args = parser.parse_args()

    # Refuse partial input. The coordinator, not this script, owns downloads.
    required = [args.run_dir / name for name in ("run.json", "instances.csv", "results.jsonl")]
    required.extend((args.references, args.baseline_csv))
    if args.baseline_raw is not None:
        required.append(args.baseline_raw)
    for path in required:
        if not path.is_file():
            parser.error(f"complete local input required: {path}")
    if digest(args.references) != REFERENCE_SHA256:
        parser.error("MINLPLib reference checksum differs from the pinned input")

    run = json.loads((args.run_dir / "run.json").read_text())
    failures = []

    def require(condition, message):
        if not condition:
            failures.append(message)

    require(Path(run["dir"]).name == RUN_ID + "-discopt-full", "unexpected run identity")
    require(run["solver"] == "discopt" and run["set"] == "full", "unexpected solver or set")
    require(run["time_limit"] == 60 and run["workers"] == 48, "unexpected time/worker inputs")
    require(run["memory_mb"] == 16000, "unexpected memory input")
    require(run["arms"]["base"]["sha"] == BASELINE, "unexpected baseline SHA")
    require(run["arms"]["cand"]["sha"] == CANDIDATE, "unexpected candidate SHA")
    require(run["arms"]["base"]["opts"] == {}, "unexpected baseline options")
    require(run["arms"]["cand"]["opts"] == {"DISCOPT_FUNCTIONAL_REPAIR": "1"},
            "unexpected candidate options")
    reused = run.get("base_reused_from") or {}
    require(Path(reused.get("run", "")).name == BASELINE_RUN + "-discopt-full",
            "baseline is not reused from the declared frozen self-comparison")

    # Parse but never execute code from the exact executed harness revision.
    commit = run["bench_commit"]
    harness = subprocess.check_output(
        ["git", "-C", str(args.harness_repo), "show", f"{commit}:bench.py"], text=True
    )
    tree = ast.parse(harness)
    observed_ast = {}
    for node in tree.body:
        name = node.name if isinstance(node, ast.FunctionDef) else None
        if isinstance(node, ast.Assign):
            if any(isinstance(target, ast.Tuple) and
                   [getattr(item, "id", None) for item in target.elts] == ["ATOL", "RTOL"]
                   for target in node.targets):
                name = "ATOL_RTOL"
        if name in CHECKER_AST:
            observed_ast[name] = hashlib.sha256(
                ast.dump(node, include_attributes=False).encode()
            ).hexdigest()
    if observed_ast != CHECKER_AST:
        parser.error("run harness checker AST changed; inspect it before using this independent audit")

    with args.references.open(newline="") as stream:
        references = {row["name"]: row for row in csv.DictReader(stream, delimiter=";")}
    with (args.run_dir / "instances.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    exported = {row["instance"]: row for row in rows}
    require(len(rows) == len(exported) == 1609, "CSV is incomplete or has duplicate instances")
    pinned_set = subprocess.check_output(
        ["git", "-C", str(args.harness_repo), "show", f"{commit}:sets/full.txt"], text=True
    )
    names = {line.strip() for line in pinned_set.splitlines()
             if line.strip() and not line.strip().startswith("#")}
    require(set(exported) == names, "CSV names differ from the executed full set")

    with (args.run_dir / "results.jsonl").open() as stream:
        records = [json.loads(line) for line in stream if line.strip()]
    indexed = {(record.get("name"), record.get("arm")): record for record in records}
    require(len(records) == len(indexed) == 3218, "raw input is incomplete or has duplicate keys")
    require(set(indexed) == {(name, arm) for name in names for arm in ("base", "cand")},
            "raw keys differ from the complete two-arm full set")

    class_counts = {arm: Counter() for arm in ("base", "cand")}
    reason_counts = {arm: Counter() for arm in ("base", "cand")}
    process_counts = {arm: Counter() for arm in ("base", "cand")}
    class_mismatches, scalar_mismatches, schema_issues = [], [], []
    wrong, errors, kills, unusual_process, overruns, nonfinite_values = [], [], [], [], [], []
    constant_reference_senses = {}
    field_map = {"objective": "objective", "bound": "bound", "nodes": "nodes"}
    for record in records:
        name, arm = record.get("name"), record.get("arm")
        if name not in exported or name not in references or arm not in class_counts:
            schema_issues.append({"name": name, "arm": arm, "issue": "unknown key or reference"})
            continue
        reference = references[name]
        constant_feasibility_source = (
            reference["objsense"] == ""
            and reference.get("objtype") == "constant"
            and finite(reference.get("primalbound")) == 0
            and finite(reference.get("dualbound")) == 0
        )
        require(reference["objsense"] in ("min", "max") or constant_feasibility_source,
                f"unrecognized reference sense: {name}")
        if constant_feasibility_source:
            constant_reference_senses[name] = {
                "objsense": "", "objtype": "constant", "primalbound": 0, "dualbound": 0,
                "interpretation": "Pinned constant-objective feasibility source; inspected checker uses minimization for non-max sense.",
            }
        for ref_key, csv_key in (("primalbound", "ref_primal"), ("dualbound", "ref_dual")):
            if not same_number(reference.get(ref_key), exported[name][csv_key]):
                # Missing library cells are exported as empty cells.
                if not (reference.get(ref_key) in (None, "") and exported[name][csv_key] == ""):
                    scalar_mismatches.append({"name": name, "field": csv_key, "issue": "reference differs"})
        classification, reason = classify_independently(record, reference)
        class_counts[arm][classification] += 1
        reason_counts[arm][reason] += 1
        row = exported[name]
        if row[arm + "_class"] != classification:
            class_mismatches.append({"name": name, "arm": arm,
                                     "independent": classification, "exported": row[arm + "_class"]})
        if record.get("status") != (row[arm + "_status"] or None):
            scalar_mismatches.append({"name": name, "arm": arm, "field": "status"})
        wall = finite(record.get("wall"))
        if wall is None or wall < 0:
            schema_issues.append({"name": name, "arm": arm, "issue": "invalid wall time"})
        elif not same_number(round(wall, 2), row[arm + "_time"]):
            scalar_mismatches.append({"name": name, "arm": arm, "field": "time"})
        for raw_field, csv_field in field_map.items():
            raw_value = record.get(raw_field)
            if raw_value is not None and (
                not isinstance(raw_value, (int, float)) or isinstance(raw_value, bool)
            ):
                schema_issues.append({"name": name, "arm": arm, "field": raw_field,
                                      "issue": "raw scalar violates worker numeric-or-None contract"})
            if not same_number(record.get(raw_field), row[arm + "_" + csv_field]):
                scalar_mismatches.append({"name": name, "arm": arm, "field": raw_field})
            value = record.get(raw_field)
            if value is not None and finite(value) is None:
                nonfinite_values.append({"name": name, "arm": arm, "field": raw_field, "value": repr(value)})
        expected_gap = round(reported_gap(record), 6) if classification == "limit" else None
        if not same_number(expected_gap, row[arm + "_gap"]):
            scalar_mismatches.append({"name": name, "arm": arm, "field": "gap"})
        rc, killed = record.get("rc"), record.get("killed")
        if type(rc) is not int or type(killed) is not bool:
            schema_issues.append({"name": name, "arm": arm, "issue": "invalid rc/killed type"})
        process_counts[arm][f"rc={rc};killed={killed}"] += 1
        item = details(record, reference, reason)
        if classification == "wrong":
            wrong.append(item)
        if classification == "error":
            errors.append(item)
        if killed:
            kills.append(item)
            if classification in ("solved", "unverified"):
                schema_issues.append({"name": name, "arm": arm, "issue": "hard-killed result marked finished"})
            if rc != -9:
                unusual_process.append({**item, "issue": "hard-kill flag with unexpected return code"})
            # Inspected solve(): hard=1.5*tl+30; wall starts before Popen and
            # killed=True is set only after wait(timeout=hard) expires. Allow
            # 0.1s for clock/record precision before flagging an early kill.
            if wall is not None and wall < 1.5 * run["time_limit"] + 30 - 0.1:
                unusual_process.append({**item, "issue": "hard-kill flag before inspected wait timeout"})
        if rc != 0 and not killed:
            unusual_process.append({**item, "issue": "nonzero process exit without hard-kill flag"})
        if wall is not None and wall > 1.5 * run["time_limit"] + 30 + 5:
            unusual_process.append({**item, "issue": "wall exceeds hard cap by more than five seconds"})
        if wall is not None and wall > run["time_limit"]:
            overruns.append({"name": name, "arm": arm, "wall": wall, "killed": killed, "status": record.get("status")})
        if not killed and record.get("milp_concurrent_cross") != "0":
            schema_issues.append({"name": name, "arm": arm, "issue": "missing or unexpected effective cross-check setting"})

    with args.baseline_csv.open(newline="") as stream:
        baseline_rows = {row["instance"]: row for row in csv.DictReader(stream)}
    baseline_differences = []
    for name, row in exported.items():
        previous = baseline_rows.get(name)
        if previous is None:
            baseline_differences.append({"name": name, "field": "missing baseline instance"})
            continue
        for field in ("ref_primal", "ref_dual", *(key for key in row if key.startswith("base_"))):
            if row[field] != previous[field]:
                baseline_differences.append({"name": name, "field": field,
                                             "frozen": previous[field], "run": row[field]})
    baseline_raw_differences = None
    if args.baseline_raw is not None:
        previous = {}
        for line in args.baseline_raw.read_text().splitlines():
            if line.strip():
                record = json.loads(line)
                if record.get("arm") == "base":
                    previous[record["name"]] = record
        baseline_raw_differences = [name for name in names if previous.get(name) != indexed.get((name, "base"))]

    require(not class_mismatches, "independent classification differs from CSV")
    require(not scalar_mismatches, "raw/reference scalar values differ from CSV")
    require(not schema_issues, "raw process/schema checks need investigation")
    require(not baseline_differences, "reused base CSV fields differ from frozen baseline")
    if baseline_raw_differences is not None:
        require(not baseline_raw_differences, "reused base raw records differ from frozen baseline")

    process_investigation_required = bool(unusual_process or nonfinite_values)
    result_attribution_required = bool(wrong or errors)

    payload = {
        "scope": "independent raw classification, scalar export, process/hard-kill and wrong/error audit only",
        "run_id": RUN_ID,
        "candidate": CANDIDATE,
        "baseline": BASELINE,
        "script_sha256": digest(__file__),
        "input_sha256": {str(path.resolve()): digest(path) for path in required},
        "harness": {"commit": commit, "source_sha256": hashlib.sha256(harness.encode()).hexdigest(),
                    "checked_ast": observed_ast, "source_executed": False},
        "raw_record_count": len(records),
        "csv_instance_count": len(rows),
        "classes": {arm: dict(counts) for arm, counts in class_counts.items()},
        "classification_reasons": {arm: dict(counts) for arm, counts in reason_counts.items()},
        "constant_objective_blank_reference_senses": constant_reference_senses,
        "process_counts": {arm: dict(counts) for arm, counts in process_counts.items()},
        "class_mismatches": class_mismatches,
        "scalar_mismatches": scalar_mismatches,
        "schema_issues": schema_issues,
        "baseline_csv_differences": baseline_differences,
        "baseline_raw_differences": baseline_raw_differences,
        "wrong_records": wrong,
        "error_records": errors,
        "hard_kill_records": kills,
        "unusual_process_records": unusual_process,
        "nonfinite_scalar_records": nonfinite_values,
        "over_time_limit_records": overruns,
        "failures": failures,
        "mechanical_consistency_pass": not failures,
        "process_investigation_required": process_investigation_required,
        "wrong_error_attribution_required": result_attribution_required,
        "process_scope": {
            "hard_cap_seconds": 1.5 * run["time_limit"] + 30,
            "early_kill_tolerance_seconds": 0.1,
            "late_kill_flag_threshold_seconds": 1.5 * run["time_limit"] + 30 + 5,
            "interpretation": "Process flags are unresolved observations; mechanical classification agreement does not clear them.",
        },
        "limits": [
            "Classifications use the pinned MINLPLib numerical reference and harness tolerance; they do not independently certify a solution vector.",
            "Wrong/error records and process anomalies require solver/reference attribution outside this mechanical audit.",
            "A hard kill always prevents a finished class, but wrong values and explicit errors retain precedence.",
            "No timing aggregate, paired-quality comparison, statistical conclusion or decision recommendation is computed.",
        ],
    }
    output_json = args.output_prefix.with_suffix(".json")
    output_markdown = args.output_prefix.with_suffix(".md")
    output_json.write_text(json.dumps(json_safe(payload), indent=2, sort_keys=True, allow_nan=False) + "\n")
    text = [
        f"# Independent raw classification audit: run {RUN_ID}", "",
        f"Candidate `{CANDIDATE}`; baseline `{BASELINE}`.", "",
        f"Reclassified {len(records)} raw records and checked {len(rows)} CSV instances.",
        f"Mechanical classification/export consistency: {'PASS' if not failures else 'REQUIRES INVESTIGATION'}.",
        f"Process flags: {'INVESTIGATION REQUIRED' if process_investigation_required else 'none flagged by the stated mechanical checks'}.",
        f"Wrong/error attribution: {'REQUIRED; this audit does not determine cause' if result_attribution_required else 'no wrong/error records'}.", "",
        f"JSON receipt SHA-256: `{digest(output_json)}`.",
        f"Audit script SHA-256: `{digest(__file__)}`.", "",
        "The exact executed harness checker AST matches the inspected rules; no harness code was imported or executed.",
        "References use pinned senses and bounds, and every exported scalar is checked against its raw record.",
        "Blank senses on pinned zero constant-objective feasibility sources are inventoried explicitly: "
        + (", ".join(sorted(constant_reference_senses)) or "none") + ".", "",
        "| Arm | Solved | Unverified | Limit | Wrong | Error |", "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for arm in ("base", "cand"):
        text.append("| " + arm + " | " + " | ".join(str(class_counts[arm][label]) for label in
                    ("solved", "unverified", "limit", "wrong", "error")) + " |")
    text.extend(("", f"Classification mismatches: {len(class_mismatches)}; scalar mismatches: {len(scalar_mismatches)}; schema issues: {len(schema_issues)}.",
                 f"Frozen-base CSV differences: {len(baseline_differences)}; raw base comparison: " +
                 ("not supplied" if baseline_raw_differences is None else str(len(baseline_raw_differences)) + " differences") + ".",
                 f"Hard kills: {len(kills)}; unusual process records: {len(unusual_process)}; nonfinite exported scalar records: {len(nonfinite_values)}.", ""))
    for title, items in (("Wrong results", wrong), ("Errors", errors), ("Hard kills", kills), ("Unusual processes", unusual_process)):
        text.extend(("## " + title, ""))
        if not items:
            text.extend(("None.", ""))
        for item in items:
            text.append(f"- `{item['name']}` / {item['arm']}: status `{item.get('status')}`, "
                        f"objective `{item.get('objective')}`, bound `{item.get('bound')}`, "
                        f"wall `{item.get('wall')}`, rc `{item.get('rc')}`, killed `{item.get('killed')}`; "
                        f"{item.get('issue', item['reason'])}.")
        text.append("")
    text.extend(("## Limits", "", *["- " + limit for limit in payload["limits"]], ""))
    if failures:
        text.extend(("## Investigation required", "", *["- " + message for message in failures], ""))
    if process_investigation_required:
        text.extend(("## Process investigation remains open", "",
                     "Unusual-process and nonfinite-scalar records are not cleared by agreement with the CSV. "
                     "The owning investigator must reconcile every flagged record before describing the process audit as complete.", ""))
    output_markdown.write_text("\n".join(text))
    print(json.dumps({"json": str(output_json), "markdown": str(output_markdown),
                      "mechanical_consistency_pass": not failures,
                      "process_investigation_required": process_investigation_required,
                      "wrong_error_attribution_required": result_attribution_required,
                      "records": len(records), "instances": len(rows)}))
    return 1 if failures else 2 if process_investigation_required else 0


if __name__ == "__main__":
    sys.exit(main())
