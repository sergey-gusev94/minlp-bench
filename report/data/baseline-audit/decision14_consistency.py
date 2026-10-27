#!/usr/bin/env python3
"""Audit saved report event/current-view consistency; execute no solver."""
import argparse
import collections
import csv
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import subprocess


ANCESTOR = "9def430d50c6b5d1bfbe151616ff40dd419ab8e0"
HISTORY_ANCESTOR = "d913f3de81a8939b43cac626443a302ffae48d3b"
NATIVE = {"scip-boolean-lowreach", "scip-grid-counts", "scip-reflection-rescue", "scip-integer-quadratic", "scip-potts-elimination"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    repo = args.repository.resolve()
    sha = {}

    def read(path):
        b = (repo / path).read_bytes()
        sha[path] = hashlib.sha256(b).hexdigest()
        return b

    def js(path):
        return json.loads(read(path))

    def old(path):
        return subprocess.check_output(["git", "show", f"{ANCESTOR}:{path}"], cwd=repo)

    ledger_path = "report/decisions.csv"
    ledger_bytes = read(ledger_path)
    old_ledger = old(ledger_path)
    assert ledger_bytes.startswith(old_ledger)
    rows = list(csv.DictReader(io.StringIO(ledger_bytes.decode())))
    events = [r for r in rows if r["kind"] == "feature"]
    latest = {(r["solver"], r["name"]): (i, r) for i, r in enumerate(events, 1)}
    matrix_path = "report/data/campaign-decisions/measured-decisions.json"
    records = js(matrix_path)
    assert len(events) == 14 and len(latest) == len(records) == 13
    assert len({r["feature"] for r in records}) == 13
    assert collections.Counter(r["accepted_recommendation"] for r in records) == {"on": 12, "off": 1}
    checks = []
    for r in records:
        name = r["feature"].removeprefix(r["solver"] + "-")
        position, event = latest[(r["solver"], name)]
        assert event["commit"] == r["candidate"]
        assert event["baseline"] == r["baseline"]
        assert event["outcome"] == r["accepted_recommendation"]
        used_runs = r.get("runs", [r["run"]])
        assert event["runs"].split() == used_runs
        expected_default = "simplex" if r["feature"] == "discopt-highs-node-lp-v2" else "off"
        assert r["merged"] is False and r["branch_switch_default"] == expected_default
        assert not r.get("recommendation_status", "").startswith("historical")
        run = js(r["artifacts"] + "/run.json")
        assert run["arms"]["base"]["sha"] == r["baseline"]
        assert run["arms"]["base"]["opts"] == {}
        assert run["arms"]["cand"]["sha"] == r["candidate"]
        assert run["arms"]["cand"]["opts"] == r["candidate_options"]
        assert run["set"] == "full" and run["time_limit"] == 60 and run["workers"] == 48
        generated = r["feature"] + ("-main-only" if r["feature"] in {"scip-boolean-lowreach", "scip-grid-counts"} else "-repeat" if r["feature"] == "scip-integer-quadratic" else "")
        analysis = js(f"report/features/generated/{generated}/analysis.json")
        assert analysis["full"] == r["full"] and analysis["affected"] == r["affected"]
        check = {
            "feature": r["feature"], "latest_feature_event_position": position,
            "event_count": sum(x["solver"] == event["solver"] and x["name"] == name for x in events),
            "advice": r["accepted_recommendation"], "candidate": r["candidate"],
            "primary_run": r["run"], "all_used_runs": used_runs,
            "primary_feature_metrics_unchanged": True,
        }
        if r["feature"] in NATIVE:
            assert r["accepted_recommendation"] == "on"
            if r["feature"] == "scip-integer-quadratic":
                assert r["numerical_default"] == "off" and r["judgment_override"] is True
                assert r["full"]["net_finished"] == -1
                assert r["full"]["gained"] == [] and r["full"]["lost"] == ["crudeoil_lee2_09"]
                assert r["full"]["borderline_flips"] == ["crudeoil_lee2_09"]
                assert r["runs"] == ["40530506259", "40555497107", "40558754978"]
                initial_analysis = js("report/features/generated/scip-integer-quadratic/analysis.json")
                assert r["used_initial_measurement"]["full"] == initial_analysis["full"]
                assert r["used_initial_measurement"]["affected"] == initial_analysis["affected"]
                assert r["self_comparison_full"] == analysis["self_comparison"]
                assert r["self_comparison_affected"] == analysis["self_comparison_affected"]
            elif r["feature"] == "scip-potts-elimination":
                assert r["numerical_default"] == "off" and r["judgment_override"] is True
                assert r["full"]["net_finished"] == -1
                assert r["full"]["gained"] == ["p_ball_30b_5p_3d_m"]
                assert r["full"]["lost"] == ["crudeoil_lee2_09", "crudeoil_lee3_05"]
                assert set(r["full"]["borderline_flips"]) == set(r["full"]["gained"] + r["full"]["lost"])
                assert r["runs"] == ["40555497107", "40562017755"]
                assert r["run"] == "40562017755" and r["run"] != r["runs"][0]
                assert r["feature_runs"] == ["40562017755"]
                assert r["affected"]["instances"] == 31
                assert r["affected"]["finished"] == {"base": 26, "cand": 26}
                assert r["small_target_rounded_time_savings"]["cases"] == 6
                assert r["small_target_rounded_time_savings"]["total_seconds"] == 1.84
                assert r["small_target_rounded_time_savings"]["maximum_seconds"] == 0.59
                assert r["self_comparison_full"] == analysis["self_comparison"]
                assert r["self_comparison_affected"] == analysis["self_comparison_affected"]
                prior_audit = js("report/data/report-calculator/report-data-review-scip-potts.json")
                for view in ("full", "affected"):
                    assert r[view]["instances"] == prior_audit[view]["n"]
                    assert r[view]["sgm_ratio"] == prior_audit[view]["sgm_ratio"]
                    assert r[view]["both_finished_sgm_ratio"] == prior_audit[view]["common_ratio"]
                    assert r[view]["gained"] == prior_audit[view]["gained"]
                    assert r[view]["lost"] == prior_audit[view]["lost"]
                assert prior_audit["saved_diagnostic_context"]["outside_cohort_class_differences"] == []
                assert all(x["feature_row"]["cand_class"] == x["separate_baseline_only_diagnostic_row"]["cand_class"] for x in prior_audit["saved_diagnostic_context"]["rows"])
            else:
                assert r["numerical_default"] == "on"
                assert r["performance_thresholds_pass"] is True
            assert r["loss_explanation_gate_pass"] is True
            if r["feature"] not in {"scip-integer-quadratic", "scip-potts-elimination"}:
                assert "empirical explanation" in r["loss_explanation_basis"]
                assert "remain unquantified" in r["loss_explanation_basis"]
            assert r["diagnostic_runs"] == ["40555497107"]
            assert not set(r["feature_runs"]) & set(r["diagnostic_runs"])
            assert set(r["feature_runs"]) | set(r["diagnostic_runs"]) == set(r["runs"])
            assert r["run"] in r["feature_runs"]
            assert set(r["used_run_roles"]) == set(r["runs"])
            root = js(r["root_receipt"])
            assert str(root["run"]) == r["run"] and root["candidate"] == r["candidate"]
            assert root["accepted_recommendation"] == "on" and root["numerical_default"] == r["numerical_default"]
            assert root["used_runs"] == r["runs"]
            assert root["merged"] is False and root["branch_switch_default"] == "off"
            if r["feature"] in {"scip-integer-quadratic", "scip-potts-elimination"}:
                evidence_parent = Path(r["root_receipt"]).parent
                for external, expected in root["final_audit_bindings"].items():
                    packet_path = str(evidence_parent / Path(external).name)
                    read(packet_path)
                    assert sha[packet_path] == expected
                    assert hashlib.sha256(Path(external).read_bytes()).hexdigest() == expected
            if r["feature"] == "scip-integer-quadratic":
                author_receipt = js(str(evidence_parent / "decision-final-receipt.json"))
                assert author_receipt["candidate"] == r["candidate"]
                assert author_receipt["final_run"] == r["run"]
                assert author_receipt["initial_run"]["run"] == r["feature_runs"][0]
                assert author_receipt["control"] == r["diagnostic_runs"][0]
                assert author_receipt["raw_net_solved"] == -1
                assert author_receipt["numerical_default"] == "OFF"
                assert author_receipt["root_judgment"].startswith("Pending root;")
            if r["feature"] == "scip-potts-elimination":
                source_note = js(str(evidence_parent / "decision-loss-source-review.json"))
                assert source_note["run"] == r["run"] and source_note["candidate"] == r["candidate"]
                assert source_note["all_31_rows"] == {x["instance"]: x for x in prior_audit["affected_rows"]}
            context = r["diagnostic_context"]
            assessment = context["root_assessment"]
            read(assessment)
            assert sha[assessment] == context["root_assessment_sha256"]
            assert root["diagnostic_context"]["root_assessment_sha256"] == sha[assessment]
            check.update({
                "feature_runs": r["feature_runs"], "diagnostic_runs": r["diagnostic_runs"],
                "roles": r["used_run_roles"], "root_receipt": r["root_receipt"],
                "root_receipt_sha256": sha[r["root_receipt"]],
                "diagnostic_assessment_exact_hash": True,
                "loss_explanation_gate_pass": r["loss_explanation_gate_pass"],
                "loss_explanation_basis": r.get("loss_explanation_basis", r["judgment_reason"]),
                "numerical_default": r["numerical_default"], "judgment_override": r.get("judgment_override", False),
            })
        checks.append(check)
    assert all("40555497107" not in r["runs"].split() for r in rows if r["kind"] == "baseline")
    old_records = json.loads(old(matrix_path))
    current_by = {r["feature"]: r for r in records}
    assert all(r == current_by[r["feature"]] for r in old_records)
    historical_matrix = subprocess.check_output(["git", "show", f"{HISTORY_ANCESTOR}:{matrix_path}"], cwd=repo)
    old_boolean = next(r for r in json.loads(historical_matrix) if r["feature"] == "scip-boolean-lowreach")
    historic_path = "report/data/campaign-decisions/history/scip-boolean-lowreach-off-before-baseline-diagnostic.json"
    historic = js(historic_path)
    assert historic == old_boolean
    assert historic["accepted_recommendation"] == "off" and historic["loss_explanation_gate_pass"] is False
    root_path = "report/data/scip-boolean-lowreach/local/main-only/decision-evidence/decision-root-independent.json"
    historic_root = "report/data/scip-boolean-lowreach/local/main-only/decision-evidence/history/decision-root-independent-before-baseline-diagnostic.json"
    assert read(historic_root) == subprocess.check_output(["git", "show", f"{HISTORY_ANCESTOR}:{root_path}"], cwd=repo)
    table_path = "report/features/generated/decision-impact.tex"
    table = read(table_path).decode()
    tool_path = "report/tools/decision_impact_table.py"
    read(tool_path)
    spec = importlib.util.spec_from_file_location("decision_impact", repo / tool_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.render(records) == table
    assert table.count("\\hyperref[") == 13
    assert "not additive gains or a combined-feature result" in table
    for r in records:
        assert table.count("\\hyperref[" + r["chapter_label"] + "]") == 1
    prose_paths = [
        "report/data/campaign-decisions/README.md", "report/chapters/features.tex",
        "report/chapters/baseline-diagnostic.tex",
        *["report/features/" + feature + ".tex" for feature in sorted(NATIVE)],
    ]
    for p in prose_paths:
        read(p)
    result = {
        "scope": "Focused chronological-event/current-view/history consistency. No numerical replay, source/solver tests, new causal assessment or independent recommendation inferred beyond explicit root decisions.",
        "status": "PASS",
        "immutable_pushed_prefix_commit": ANCESTOR,
        "ledger_prefix_byte_identical": True,
        "preserved_prefix_sha256": hashlib.sha256(old_ledger).hexdigest(),
        "feature_event_count": len(events), "latest_unique_features": len(latest),
        "current_advice_counts": dict(collections.Counter(r["accepted_recommendation"] for r in records)),
        "latest_event_checks": checks,
        "diagnostic_adds_no_baseline_event": True,
        "prior_boolean_off_matrix_semantically_exact_pushed_record": True,
        "prior_boolean_off_gate_retained_false": True,
        "prior_boolean_root_receipt_byte_exact_pushed_record": True,
        "impact_renderer_exact": True, "impact_rows": 13,
        "twelve_prior_current_records_unchanged": True,
        "historical_boolean_off_binding_commit": HISTORY_ANCESTOR,
        "earlier_review_findings": [],
        "manual_prose_review": "Potts current ON explicitly overrides raw numerical OFF/net minus one for modest time benefit; primary feature is the second chronological used run after the separate control. Thirteen current recommendations/fourteen events preserve prior current records and Boolean OFF history. Six small targets, adverse rows, all losses and source/copy limitations remain explicit without broad-gain or unique-cause claims.",
        "not_reviewed_in_this_receipt": "PDF pagination/build logs and checkpoint/source-map metadata refresh; existing numerical/raw/source/math audit authority is unchanged.",
        "sha256": sha,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ["status", "feature_event_count", "latest_unique_features", "current_advice_counts", "impact_rows"]}))


if __name__ == "__main__":
    main()
