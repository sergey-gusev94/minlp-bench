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


ANCESTOR = "7089faaf86f2494e9c708838c35ffe58d16851b0"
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
    assert len(events) == 15 and len(latest) == len(records) == 14
    assert len({r["feature"] for r in records}) == 14
    assert collections.Counter(r["accepted_recommendation"] for r in records) == {"on": 13, "off": 1}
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
        if r["feature"] == "discopt-finite-fibers":
            assert r["accepted_recommendation"] == r["numerical_default"] == "on"
            assert not r.get("judgment_override", False)
            assert r["run"] == "40564946748"
            assert r["runs"] == r["feature_runs"] == ["40564946748"]
            assert r.get("diagnostic_runs", []) == [] and "diagnostic_context" not in r
            assert r["used_run_roles"] == {"40564946748": "USED Discopt finite-fibers feature measurement"}
            assert r["self_comparison_full"] == analysis["self_comparison"]
            assert r["self_comparison_affected"] == analysis["self_comparison_affected"]
            prior_audit = js("report/data/report-calculator/report-data-review-discopt-fibers.json")
            for view in ("full", "affected"):
                assert r[view]["instances"] == prior_audit[view]["n"]
                assert r[view]["sgm_ratio"] == prior_audit[view]["sgm_ratio"]
                assert r[view]["both_finished_sgm_ratio"] == prior_audit[view]["common_ratio"]
                assert r[view]["gained"] == prior_audit[view]["gained"] == []
                assert r[view]["lost"] == prior_audit[view]["lost"] == []
                assert r[view]["borderline_flips"] == []
            assert r["affected"]["instances"] == 177 and r["affected"]["finished"] == {"base":154,"cand":154}
            assert r["full"]["finished"] == {"base":605,"cand":605}
            for k, v in r["limits"].items():
                assert prior_audit["limits"][k] == v
            root = js(r["root_receipt"])
            assert sha[r["root_receipt"]] == r["root_receipt_sha256"]
            assert str(root["run"]) == r["run"] and root["candidate"] == r["candidate"]
            assert root["accepted_recommendation"] == root["numerical_default"] == "on"
            assert root["used_runs"] == ["40564946748"] and "diagnostic_context" not in root
            assert root["merged"] is False and root["branch_switch_default"] == "off"
            evidence_parent = Path(r["root_receipt"]).parent
            quality_path = str(evidence_parent / "discopt-fibers-limit-quality.json")
            quality = js(quality_path)
            read(r["paired_limit_quality"]["supplement"])
            quality_full, quality_cohort = quality["full"], quality["declared_177"]
            root_quality = root["paired_limit_quality"]
            assert root_quality["paired_limit_instances"] == quality_full["instances"]
            assert root_quality["with_references"] == quality_full["with_reference"]
            assert [root_quality["incumbent_available_base"], root_quality["incumbent_available_candidate"]] == quality_full["incumbents"]
            for field in ("incumbent", "bound"):
                root_counts = {("missing" if k == "absent_both" else k): v for k, v in root_quality[field + "_changes"].items()}
                assert root_counts == quality_full[field + "_change"]
            assert root["paired_limit_quality"]["worse_incumbent_rows"] == [x["row"] for x in quality_full["incumbent_worse_rows"]]
            assert r["paired_limit_quality"]["worse_incumbent_outcomes"] == [x["instance"] for x in quality_full["incumbent_worse_rows"]]
            assert r["paired_limit_quality"]["disappearing_incumbents"] == [x["instance"] for x in quality_full["incumbent_newly_absent_rows"]]
            assert r["paired_limit_quality"]["weaker_bounds"] == len(quality_full["bound_worse_rows"]) == 45
            assert r["paired_limit_quality"]["weaker_bounds_in_cohort"] == len(quality_cohort["bound_worse_rows"]) == 0
            assert quality_full["incumbent_availability"]["newly_present"] == 3
            assert quality_full["incumbent_availability"]["newly_absent"] == 2
            assert quality_full["bound_availability"]["newly_present"] == 4
            assert quality_full["bound_availability"]["newly_absent"] == 0
            assert quality_cohort["incumbents"] == [17,16]
            assert quality_cohort["bound_availability"]["present_base"] == 17
            assert quality_cohort["bound_availability"]["present_candidate"] == 18
            assert quality_full["incumbent_change"] == prior_audit["limits"]["incumbent_change"]
            assert quality_full["bound_change"] == prior_audit["limits"]["bound_change"]
            assert quality_cohort["incumbent_change"] == prior_audit["affected_limits"]["incumbent_change"]
            assert quality_cohort["bound_change"] == prior_audit["affected_limits"]["bound_change"]
            check.update({"root_receipt":r["root_receipt"],"root_receipt_sha256":sha[r["root_receipt"]],"feature_runs":r["feature_runs"],"diagnostic_runs":[],"numerical_default":"on","judgment_override":False,"quality_supplement":quality_path,"quality_supplement_sha256":sha[quality_path],"four_worse_incumbents_and_45_weaker_bounds_retained":True})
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
    assert table.count("\\hyperref[") == 14
    assert "not additive gains or a combined-feature result" in table
    for r in records:
        assert table.count("\\hyperref[" + r["chapter_label"] + "]") == 1
    prose_paths = [
        "report/data/campaign-decisions/README.md", "report/chapters/features.tex",
        "report/chapters/baseline-diagnostic.tex",
        *["report/features/" + feature + ".tex" for feature in sorted(NATIVE | {"discopt-finite-fibers"})],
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
        "impact_renderer_exact": True, "impact_rows": 14,
        "thirteen_prior_current_records_unchanged": True,
        "historical_boolean_off_binding_commit": HISTORY_ANCESTOR,
        "earlier_review_findings": [],
        "manual_prose_review": "Fibers current ON matches the numerical ON default with sole feature run and no SCIP control. Fourteen current recommendations/fifteen events preserve thirteen prior current records and Boolean OFF history. The complete 177-case declaration and explicit limited-run quality tradeoff remain visible; no all-cohort activation, server-trace or causal claim.",
        "not_reviewed_in_this_receipt": "PDF pagination/build logs and checkpoint/source-map metadata refresh; existing numerical/raw/source/math audit authority is unchanged.",
        "sha256": sha,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ["status", "feature_event_count", "latest_unique_features", "current_advice_counts", "impact_rows"]}))


if __name__ == "__main__":
    main()
