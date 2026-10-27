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


ANCESTOR = "d913f3de81a8939b43cac626443a302ffae48d3b"
NATIVE = {"scip-boolean-lowreach", "scip-grid-counts", "scip-reflection-rescue"}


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
    assert len(events) == 12 and len(latest) == len(records) == 11
    assert len({r["feature"] for r in records}) == 11
    assert collections.Counter(r["accepted_recommendation"] for r in records) == {"on": 10, "off": 1}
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
        generated = r["feature"] + ("-main-only" if r["feature"] in {"scip-boolean-lowreach", "scip-grid-counts"} else "")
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
            assert r["accepted_recommendation"] == r["numerical_default"] == "on"
            assert r["performance_thresholds_pass"] is True
            assert r["loss_explanation_gate_pass"] is True
            assert "empirical explanation" in r["loss_explanation_basis"]
            assert "remain unquantified" in r["loss_explanation_basis"]
            assert r["diagnostic_runs"] == ["40555497107"]
            assert not set(r["feature_runs"]) & set(r["diagnostic_runs"])
            assert r["feature_runs"] + r["diagnostic_runs"] == r["runs"]
            assert r["run"] in r["feature_runs"]
            assert set(r["used_run_roles"]) == set(r["runs"])
            root = js(r["root_receipt"])
            assert str(root["run"]) == r["run"] and root["candidate"] == r["candidate"]
            assert root["accepted_recommendation"] == root["numerical_default"] == "on"
            assert root["used_runs"] == r["runs"]
            assert root["merged"] is False and root["branch_switch_default"] == "off"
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
                "loss_explanation_basis": r["loss_explanation_basis"],
            })
        checks.append(check)
    assert all("40555497107" not in r["runs"].split() for r in rows if r["kind"] == "baseline")
    old_boolean = next(r for r in json.loads(old(matrix_path)) if r["feature"] == "scip-boolean-lowreach")
    historic_path = "report/data/campaign-decisions/history/scip-boolean-lowreach-off-before-baseline-diagnostic.json"
    historic = js(historic_path)
    assert historic == old_boolean
    assert historic["accepted_recommendation"] == "off" and historic["loss_explanation_gate_pass"] is False
    root_path = "report/data/scip-boolean-lowreach/local/main-only/decision-evidence/decision-root-independent.json"
    historic_root = "report/data/scip-boolean-lowreach/local/main-only/decision-evidence/history/decision-root-independent-before-baseline-diagnostic.json"
    assert read(historic_root) == old(root_path)
    table_path = "report/features/generated/decision-impact.tex"
    table = read(table_path).decode()
    tool_path = "report/tools/decision_impact_table.py"
    read(tool_path)
    spec = importlib.util.spec_from_file_location("decision_impact", repo / tool_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.render(records) == table
    assert table.count("\\hyperref[") == 11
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
        "impact_renderer_exact": True, "impact_rows": 11,
        "earlier_review_findings": [
            {"finding": "Current Boolean gate retained the earlier false value despite ON reassessment.", "resolution": "Current gate true with empirical-control/residual-uncertainty basis; historical OFF gate remains false.", "resolved": True},
            {"finding": "README still described the preceding nine-decision view.", "resolution": "README now describes eleven current features, twelve events, ten ON and one OFF, with explicit diagnostic/history roles.", "resolved": True},
        ],
        "manual_prose_review": "Current three native decisions, overview, README and Appendix D agree on current ON, historical Boolean OFF, unchanged primary feature results, explicit separate diagnostic role and remaining uncertainty. No default change, merge, adjusted effect, combined gain, unique-cause or zero-overhead claim.",
        "not_reviewed_in_this_receipt": "PDF pagination/build logs and checkpoint/source-map metadata refresh; existing numerical/raw/source/math audit authority is unchanged.",
        "sha256": sha,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ["status", "feature_event_count", "latest_unique_features", "current_advice_counts", "impact_rows"]}))


if __name__ == "__main__":
    main()
