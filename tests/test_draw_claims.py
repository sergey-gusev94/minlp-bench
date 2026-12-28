"""Claim, audit and scoring boundaries for the two numerical draws."""
import io
import json
import math
from collections import Counter
from types import SimpleNamespace

import pytest

from tools import metrics
from tools.draw_claims import Solve, audit, details, paired_review, records, table, tolerance, validate


def solve(st="time_limit", p=None, d=None, *, sense="min", check=None, **raw):
    r = dict(status=st, objective=p, bound=d, wall=600.0, killed=False, **raw)
    cls = "unverified" if st in ("infeasible", "optimal") else "error" if st == "error" else "limit"
    return Solve(cls, r, check or {}, sense)


def check_group(*solves, cert=None):
    return audit(dict(enumerate(solves)), cert, [], Counter())


def test_gap_and_cut_at_adjacent_floats():
    t = tolerance(0)
    above = math.nextafter(t, math.inf)
    assert not check_group(solve("optimal", t, 0))
    assert not check_group(solve(p=above, d=0))
    assert not check_group(solve(p=0, d=t))
    s = solve("optimal", above, 0)
    assert check_group(s)[0]["reason"] == "open_optimal_gap"
    assert s.unresolved == {"optimum"}
    s = solve(p=0, d=above)
    check_group(s)
    assert s.unresolved == {"incumbent", "dual"}


@pytest.mark.parametrize("p, d, repeated", [
    (None, 0, set()), (math.nan, 0, set()), (0, math.inf, {"optimum"}), (0, None, {"optimum"}),
])
def test_incomplete_optimal_disputes_repeated_claim(p, d, repeated):
    s = solve("optimal", p, d)
    other = solve("optimal", 0, 0)
    check_group(s, other)
    assert s.outcome("audited") == "disputed"
    assert other.unresolved == repeated


@pytest.mark.parametrize("tier", [None, "marginal", "missing", "unsupported", "check_error"])
def test_review_alone_leaves_unverified_finish(tier):
    s = solve("optimal", 1, 1, check={"tier": tier, "tier_vector": "raw", "raw": {"obj_eval": -1}})
    assert not check_group(s)
    assert s.review
    assert s.outcome("audited") == "unverified"


def test_maximized_polished_stop_and_separate_claims():
    q = dict(tier="solver", tier_vector="polished", raw={"obj_eval": -3}, polished={"obj_eval": 4},
             polish_admissible=True, raw_tier="fail", flags={"term_scale_only": True})
    s = solve(p=1, d=3, sense="max", check=q)
    check_group(s)
    assert s.values == {"incumbent": -1, "dual": -3, "point": -4}
    assert s.unresolved == {"dual", "point"}
    assert {"term_scale_only", "raw_tier_fail", "polishing_rescue"} <= set(s.review)


def test_certified_endpoint_tolerance_and_simultaneous_removal():
    d = 100.0100015
    assert d - 100 < tolerance(100, d)
    s = solve(p=101, d=d, check=dict(tier="zero_fp", tier_vector="raw", raw={"obj_eval": 80}))
    other = solve(d=99)
    check_group(s, other, cert=(100, 100))
    assert s.refuted == {"point", "dual"}
    assert not other.unresolved

    # A refuted point leaves a separate reported claim in play.
    s = solve(p=99.991, check=dict(tier="minlplib", tier_vector="raw", raw={"obj_eval": 90}))
    other = solve(d=100.009)
    check_group(s, other, cert=(100, 100))
    assert s.refuted == {"point"}
    assert s.unresolved == {"incumbent"}
    assert other.unresolved == {"dual"}


def test_certificate_boundaries_and_adjacent_floats():
    low, high = 9.998999, 10.001001
    below, above = math.nextafter(low, -math.inf), math.nextafter(high, math.inf)
    for value, refuted in [(low, set()), (high, set()), (below, {"optimum"}), (above, {"optimum", "dual"})]:
        s = solve("optimal", value, value)
        check_group(s, cert=(10, 10))
        assert s.refuted == refuted
    for value, refuted in [(low, set()), (below, {"point", "incumbent"})]:
        s = solve(p=value, check=dict(tier="solver", tier_vector="raw", raw={"obj_eval": value}))
        check_group(s, cert=(10, 10))
        assert s.refuted == refuted


def test_asymmetric_harness_disagreement_across_finished_pair():
    p, q = 100, 100.0100015
    rows = [dict(instance="x", base_class="unverified", cand_class="solved", base_objective=p, cand_objective=q)]
    assert metrics.correctness(rows)["disagreements"] == ["x"]
    near = math.nextafter(q, p)
    group = {"1/base": solve("optimal", p, p), "1/cand": solve("optimal", q, q),
             "2/base": solve("optimal", q, q), "2/cand": solve("optimal", near, near),
             "3/base": solve(p=q, d=q)}
    flags = audit(group, None, ["1"], Counter())
    assert [f["reason"] for f in flags] == ["paired_finish_disagreement"]
    for key in ("1/base", "1/cand", "2/base"):
        assert group[key].unresolved == {"optimum"}
    assert not group["2/cand"].unresolved
    assert not group["3/base"].unresolved


def test_removed_disagreement_leaves_repeated_claim_clear():
    p, q = 100, 100.0100015
    group = {"1/base": solve("optimal", p, p), "1/cand": solve("optimal", q, q),
             "2/base": solve("optimal", p, p)}
    flags = audit(group, (p, p), ["1"], Counter())
    assert flags[0]["removed_by_certificate"]
    assert group["1/cand"].refuted == {"optimum", "dual"}
    assert not any(s.unresolved for s in group.values())


def test_infeasible_finish_disputes_status_and_keeps_incumbent():
    base, cand = solve("optimal", 100, 100), solve("infeasible", 120)
    flags = audit({"1/base": base, "1/cand": cand}, (100, 100), ["1"], Counter())
    pair = [f["claims"] for f in flags if f["reason"] == "paired_finish_disagreement"]
    assert pair == [(("1/base", "optimum"), ("1/cand", "status"))]
    assert all(f["removed_by_certificate"] for f in flags)
    assert cand.refuted == {"status"}
    assert not cand.unresolved
    t = table({("x", "base"): base, ("x", "cand"): cand}, ["x"], "audited")
    assert t["losses"] == ["x"]
    assert t["score"] == -1

    cand, other = solve("infeasible", 99.991), solve(d=100.009)
    check_group(cand, other, cert=(100, 100))
    assert cand.refuted == {"status"}
    assert cand.unresolved == {"incumbent"}
    assert other.unresolved == {"dual"}


def test_status_combinations():
    assert not check_group(solve("unbounded"), solve("feasible", 1))
    assert not check_group(solve("inf_or_unbd"), solve(d=1))
    assert not check_group(solve("inf_or_unbd"), solve(p=1))
    cases = [(solve("inf_or_unbd"), solve("feasible"), solve(d=1)),
             (solve("inf_or_unbd"), solve("optimal")),
             (solve("infeasible"), solve("unbounded")),
             (solve("unbounded", d=0),), (solve("infeasible", p=1),),
             (solve("infeasible"), solve(check=dict(tier="solver", tier_vector="raw", raw={"obj_eval": 1})))]
    for group in cases:
        check_group(*group)
        assert all(s.unresolved for s in group)
    x, y = solve("infeasible"), solve("feasible")
    check_group(x, y, cert=(0, 0))
    assert x.refuted == {"status"}
    assert not y.unresolved


def test_failed_checks_markers_and_paired_error_evidence():
    s = solve("error", 1, 0, check=dict(tier="fail", raw={"max_int_viol": math.inf}, polish_admissible=False),
              features={"audit": {"below_bound_incumbents": 3}}, output_tail="trace", traceback="worker",
              load_time=0.0, error="solve")
    assert s.outcome("audited") == "wrong"
    assert set(s.wrong) == {"final_fail", "wrong_result"}
    evidence = details(s)
    assert evidence["diagnostic"]["output_tail"] == "trace"
    assert evidence["diagnostic"]["traceback"] == "worker"
    assert evidence["diagnostic"]["load_time"] == 0.0
    assert "review_both_error_diagnoses" in paired_review(solve("error"), s)
    assert "candidate_specific_error" in paired_review(solve(), s)
    assert evidence["failed_check"]["raw"]["max_int_viol"] == "inf"
    json.dumps(evidence, allow_nan=False)


def test_scoring_exclusions_strict_wall_and_incomplete_attempt():
    finish = solve("optimal", 0, 0)
    late = solve("optimal", 0, 0)
    late.wall = math.nextafter(600, math.inf)
    disputed = solve(d=2)
    check_group(disputed, solve(p=1))
    pairs = {"g": (solve(), finish), "e": (solve("error"), finish), "d": (disputed, finish),
             "l": (finish, disputed), "s": (finish, late), "w": (solve(check={"tier": "fail"}), finish)}
    solves = {(n, a): s for n, pair in pairs.items() for a, s in zip(("base", "cand"), pair)}
    t = table(solves, pairs, "audited")
    assert t["score"] == 0
    assert t["candidate_only_excluded"] == {"wrong": ["w"], "disputed": ["d"], "error": ["e"]}
    assert table(solves, pairs, "strict")["losses"] == ["l", "s"]
    solves["g", "base"] = Solve("missing", {}, {}, "min")
    assert table(solves, pairs, "audited")["score"] is None


def test_record_integrity_and_missing_check():
    line = b'{"name":"x","arm":"base"}\n'
    archive = SimpleNamespace(open=lambda _: io.BytesIO(line * 2))
    with pytest.raises(ValueError, match="duplicate"):
        records(archive, "results", {("x", "base")})
    row = dict(instance="x", objsense="min", base_status="optimal", base_class="unverified",
               base_time="600.0", base_objective="1", base_bound="1")
    r = solve("optimal", 1, 1).raw
    validate(row, "base", r, {})
    with pytest.raises(ValueError, match="inconsistent CSV bound"):
        validate(dict(row, base_bound="1.0000000001"), "base", r, {})
