"""Small joint exports and reporting boundaries, independent of stored runs."""
import json
from collections import defaultdict

import pytest

from tools import study_tables as tables


def audit_records(solvers):
    """One flagged model and the summary records required for each attempt."""
    yield dict(event="draw")
    for run, solver in solvers.items():
        yield dict(event="artifact", run=run, solver=solver)
        yield dict(event="harness", run=run)
        for arm in ("base", "cand"):
            yield dict(event="coverage", run=run, arm=arm)
    yield dict(event="model", name="x", manual={run: [] for run in solvers},
               solves={f"{run}/{arm}": {} for run in solvers for arm in ("base", "cand")})
    yield dict(event="comparisons")
    for run in solvers:
        for mode in ("raw", "audited", "strict"):
            yield dict(event="table", run=run, mode=mode)
        yield dict(event="errors", run=run)
        for arm in ("base", "cand"):
            yield dict(event="audit", run=run, arm=arm)


def export(records):
    return b"\n".join(json.dumps(row).encode() for row in records)


def test_joint_audit_requires_both_solvers_and_all_attempts():
    solvers = {"1": "scip", "2": "discopt", "3": "scip"}
    records = list(audit_records(solvers))
    _, found, _, models = tables.joint_audit(export(records), solvers)
    assert found == solvers
    assert records[models["x"]["line"] - 1]["name"] == "x"
    with pytest.raises(ValueError, match="joint SCIP and Discopt"):
        tables.joint_audit(export(audit_records({"1": "scip"})), ["1"])
    with pytest.raises(ValueError, match="listed run IDs"):
        tables.joint_audit(export(records), [*solvers, "4"])
    with pytest.raises(ValueError, match="incomplete audit"):
        tables.joint_audit(export(records[:-1]), solvers)
    model = next(r for r in records if r["event"] == "model")
    del model["solves"]["1/base"]
    with pytest.raises(ValueError, match="incomplete joint audit"):
        tables.joint_audit(export(records), solvers)


def test_missing_result_absent_check_and_missing_tier_are_distinct():
    row = {"instance": "x", "base_class": "missing", "cand_class": "limit"}
    out = defaultdict(list)
    tables.raw_diagnostics(out, {}, [row], None)
    fields = {r["field"]: r for r in out["missing"]}
    assert fields["base_class"]["missing"] == 1
    assert fields["cand_primal_tier"]["absent_column"] and fields["cand_primal_tier"]["missing"] == 1
    coverage = {"expected": 1, "results": 1, "missing": [], "checks": 0, "absent_checks": ["x"], "check_error": "failed"}
    tables.check_coverage(coverage, "cand", {"x": row}, "failed")
    with pytest.raises(ValueError, match="coverage"):
        tables.check_coverage(coverage, "cand", {"x": row}, None)
    with pytest.raises(ValueError, match="coverage"):
        tables.check_coverage(coverage, "cand", {"x": dict(row, cand_primal_tier="missing")}, "failed")


def test_descriptive_ratios_do_not_supply_protocol_controls():
    row = dict(base_class="solved", cand_class="solved", base_time="10", cand_time="20", base_nodes="2", cand_nodes="2")
    out = defaultdict(list)
    tables.raw_diagnostics(out, {}, [dict(row, instance=name) for name in ("x", "y")], None)
    protocol, descriptive = out["fairness"]
    assert protocol["eligible"] == 0 and protocol["verdict"] == "unknown"
    assert descriptive["eligible"] == 2 and descriptive["median"] == 2
    assert descriptive["verdict"] == "descriptive_only"


def test_excluded_and_missing_pairs_in_original_gain_cohort():
    pairs = [("disputed", "unverified"), ("solved", "wrong"), ("missing", "solved")]
    rows = [{"original": "gain", "state": tables.state(dict(base_class=b, cand_class=c))} for b, c in pairs]
    assert tables.counts(rows[:2])["provisional_score"] == -1
    assert tables.counts(rows[:2])["excluded"] == 1
    assert tables.counts(rows)["provisional_score"] is None
    retained = tables.retention(rows)
    assert retained["original_gains_missing"] == 1
    assert retained["still_candidate_only"] == 1 and retained["retained_gains"] == 0


def test_movement_at_material_threshold_and_missing_endpoints():
    assert tables.direction(0, .005, "max", "objective", "material") == "better"
    assert tables.direction(0, .005, "max", "bound", "material") == "worse"
    assert tables.direction(None, 0, "", "bound", "material") == "no_objective"
    assert tables.direction(10, None, "max", "bound", "material") == "missing_cand"
    for tier in (None, "missing", "marginal", "unsupported", "check_error"):
        assert tables.objective_check("min", 0, tier, "raw", []) == "unknown"
    assert tables.objective_check("min", 0, "solver", "raw", ["unknown_passing_evaluation"]) == "unknown"
    assert tables.checked_direction("missing_base", "missing", "unknown") == "missing_base_unknown_cand"


def test_movement_separates_value_tradeoffs_from_availability():
    out = defaultdict(list)
    out["both_limited"] = [
        dict(sense="min", base_objective=2, cand_objective=1, base_bound=0, cand_bound=-1,
             base_objective_check="tier_checked", cand_objective_check="unknown"),
        dict(sense="min", base_objective=None, cand_objective=1, base_bound=0, cand_bound=None,
             base_objective_check="missing", cand_objective_check="tier_checked"),
    ]
    tables.progress(out)
    reported, checked, bound = [r for r in out["movement"] if r["rule"] == "material"]
    assert reported["mixed_pairs"] == 1 and checked["mixed_pairs"] == 0
    assert reported["availability_tradeoffs"] == checked["availability_tradeoffs"] == 1
    assert checked["unknown_cand"] == bound["worse"] == 1
    assert sum(r["n"] for r in out["joint"]
               if r["rule"] == "material" and r["objective_view"] == "tier_checked_objective") == 2


def test_strict_cutoff_and_censoring_use_unrounded_wall():
    raw = {"instance": "x", "objsense": "min", "base_class": "solved", "base_time": "600.0",
           "base_status": "optimal", "cand_class": "solved", "cand_time": "600.0", "cand_status": "optimal"}
    details = {a: {"wall": t, "raw": "solved", "audited": "solved", "status": "optimal",
                   "minimized": {}, "tier": None, "vector": None}
               for a, t in (("base", 600), ("cand", 600.004))}
    audited, strict = tables.apply_audit(raw, details)
    assert tables.state(audited) == "both"
    assert tables.state(strict) == "loss"
    summary = {"names": 1, "sgm": [600.0, 600.004]}
    all_rows, both = tables.timing([{**strict, "state": "loss"}], {"x": raw}, summary, {"x": details})
    assert all_rows["shifted_ratio"] == pytest.approx(1, abs=1e-12)
    assert both["shifted_ratio"] is None
