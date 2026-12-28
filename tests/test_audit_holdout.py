import csv
import io
import json
import math
import random
from fractions import Fraction as F
from hashlib import sha256

import pytest

import bench
from holdout import generate
from tools import audit_holdout as audit
from tools.holdout_bounds import EX7, FIXED, SOURCES, VARIABLE, bounds, distance_certificate, radar, suffix_hessian_minors


def test_one_sided_limits_and_strict_tolerance_boundary():
    lo, hi = 10., 10.01
    low, high = lo-bench.tol(lo), hi+bench.tol(hi)
    below = math.nextafter(low, -math.inf)
    above = math.nextafter(high, math.inf)
    for st, obj, dual, reason in (
        ("optimal", low, high, ""),
        ("optimal", high, None, ""),
        ("feasible", below, above, "objective_below_lower bound_above_upper"),
        ("time_limit", above, None, ""),
        ("time_limit", None, above, "bound_above_upper"),
        ("optimal", above, None, "optimum_above_upper"),
        ("optimal", None, None, "missing_optimum"),
        ("infeasible", None, None, "infeasible"),
    ):
        assert audit.check(st, obj, dual, lo, hi) == reason
        cls = bench.classify({"status": st, "objective": obj, "bound": dual}, {"primalbound": hi, "dualbound": lo})
        assert (cls == "wrong") == bool(reason)
    with pytest.raises(ValueError, match="non-finite"):
        audit.check("feasible", math.nan, None, lo, hi)


def test_enclosure_survives_binary_and_decimal_output():
    for v in (F(1, 3), F("2435.718568883001428")):
        a, b = audit.enclosure(v, v)
        assert a <= v <= b
        assert F(str(a)) <= v <= F(str(b))


def test_suffix_hessian_minors():
    # At x = .16 and y = .40, the Hessian of x³ + (y − x)y²
    # is [[24, -20], [-20, 52]] / 25.
    minors = suffix_hessian_minors([F(".16"), F(".24")])
    assert list(minors) == [F(24, 25), F(24 * 52 - 20**2, 25**2)]


def test_radar_identical_sensors_and_unproved_mixture():
    assert radar({(F(1), F(9)): 5, (F(10), F(1)): 2}) == (6, 6)
    # One of each costs less than activating just the best unit-rate sensor.
    with pytest.raises(ValueError, match="mixed sensor"):
        radar({(F(1), F(4)): 1, (F("1.1"), F(4)): 1})


def test_distance_support_repaired_and_residual_paid():
    # At the anchor the true cost is zero. The proposed support is too
    # long and gives a positive constant, cancelled by the site residual.
    lo, hi = distance_certificate([(F(1), F(0))], [(-1, 0, F(1))], [1+0j], [-3+0j])
    assert lo == 0 <= hi < F("1e-15")


def test_confirmation_keeps_unchecked_and_unknown_rows(tmp_path):
    names = ["x_c", "y_c", "z_c"]
    manifest = {n[0]: {"name": n, "objsense": "min"} for n in names}
    run = {"set": "confirmation", "solver": "scip", "confirmation_manifest_sha256": "draw", "instances": names,
           "confirmation_senses": dict.fromkeys(names, "min")}
    (tmp_path / "run.json").write_text(json.dumps(run))
    data = ("instance,objsense,base_class,base_status,base_objective,base_bound,"
            "cand_class,cand_status,cand_objective,cand_bound\n"
            "x_c,min,limit,time_limit,,,unverified,optimal,10,10\n"
            "y_c,min,limit,feasible,3,0,limit,feasible,3,0\n"
            "z_c,min,error,,,,missing,,,\n")
    table = tmp_path / "instances.csv"
    table.write_text(data)
    intervals = {"x_c": (10., 10.), "y_c": "unsupported prices"}
    rows = list(audit.audit_run(tmp_path, "draw", manifest, intervals))
    assert [r["audit"] for r in rows] == ["no_claim", "consistent", "unknown", "unknown",
                                          "outside_scope", "outside_scope"]
    with pytest.raises(ValueError, match="manifest differ"):
        list(audit.audit_run(tmp_path, "other", manifest, intervals))
    table.write_text(data + data.splitlines()[-1])
    with pytest.raises(ValueError, match="duplicate"):
        list(audit.audit_run(tmp_path, "draw", manifest, intervals))


requires_library = pytest.mark.skipif(not (bench.DATA / "nl/ex7_3_5.nl").exists(),
                                      reason="requires the pinned MINLPLib inputs")


@requires_library
def test_archived_claims_and_unchanged_denominator(tmp_path, capsys):
    data = (generate.ROOT / "holdout/manifest.csv").read_bytes()
    manifest = list(csv.DictReader(io.StringIO(data.decode())))
    seed = (generate.ROOT / "holdout/seed.txt").read_text().strip()
    with (bench.DATA / "instancedata.csv").open() as f:
        meta = {r["name"]: r for r in csv.DictReader(f, delimiter=";")}
    (tmp_path / "manifest.csv").write_bytes(data)
    (tmp_path / "nl").mkdir()
    for source in SOURCES:
        parent = (bench.DATA / "nl" / f"{source}.nl").read_bytes()
        nl, _ = generate.variant(source, parent, random.Random(seed + "/" + source), meta[source])
        (tmp_path / "nl" / f"{source}_h.nl").write_bytes(nl.replace(b"\n", b"_h\n", 1))

    # First-draw reported values, lower and upper decimal enclosures.
    claims = {
        EX7: ("optimal", "1.12756115096768", "1.128494684847362", "1.128494684847363"),
        FIXED: ("optimal", "1.49221501634869", "1.492474594482445", "1.492474594482446"),
        VARIABLE: ("optimal", "1.53583784140546", "1.536415162179317", "1.536415162179319"),
        "emfl050_5_5": ("feasible", "19.488672555046936", "19.4906981327026", "19.4906981327029"),
        "radar-2000-10-a-6_lat_7": ("feasible", "2435.379228780237", "2435.718568883001", "2435.718568883002"),
    }
    run = {"set": "holdout", "solver": "scip", "holdout_manifest_sha256": sha256(data).hexdigest(),
           "instances": [r["name"] for r in manifest], "holdout_senses": {r["name"]: r["objsense"] for r in manifest}}
    (tmp_path / "run.json").write_text(json.dumps(run))
    with (tmp_path / "instances.csv").open("w") as f:
        writer = csv.writer(f)
        writer.writerow(["instance", "objsense", "base_class", "base_status", "base_objective", "base_bound",
                         "cand_class", "cand_status", "cand_objective", "cand_bound"])
        for r in manifest:
            st, obj, _, hi = claims.get(r["source"], ("time_limit", "", "", ""))
            cls = "unverified" if st == "optimal" else "limit"
            writer.writerow([r["name"], r["objsense"], cls, st, obj, "", cls, st, hi, ""])

    assert audit.main([str(tmp_path), str(tmp_path)]) == 1
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert len(rows) == 2*len(manifest)
    flags = {(r["instance"], r["arm"]) for r in rows if r["audit"] == "discrepancy"}
    assert flags == {(n + "_h", "base") for n in claims}
    for r in rows:
        if r["audit"] == "discrepancy":
            _, _, lo, hi = claims[r["instance"][:-2]]
            assert F(lo) <= F(r["lower"]) <= F(r["upper"]) <= F(hi)
            assert float(r["lower_minus_objective"]) > float(r["lower_tol"])
            assert r["class"] in ("limit", "unverified") and r["audited_class"] == "wrong"
        else:
            assert r["audited_class"] == r["class"]

    model = tmp_path / "nl/ex7_3_5_h.nl"
    model.write_bytes(model.read_bytes().replace(b"n-4.53", b"n-4.52"))
    with pytest.raises(SystemExit) as exit_code:
        audit.main([str(tmp_path), str(tmp_path)])
    assert exit_code.value.code == 2
    output = capsys.readouterr()
    assert not output.out and "digest mismatch" in output.err


@requires_library
def test_repriced_input_and_unsupported_changes():
    parent = (bench.DATA / "nl/ex7_3_5.nl").read_bytes()
    nl = parent.replace(b"\n", b"_c\n", 1).replace(b"10 -.145", b"10 -.16")
    assert bounds(EX7, EX7 + "_c", nl, parent) == (F(".175") / F(".16"),)*2
    for changed in (nl.replace(b"n-4.53", b"n-4.52"), nl.replace(b"10 -.16", b"10 -.15", 1),
                    nl.replace(b"10 -.15", b"10 -.3"), nl.replace(b"10 -.15", b"10 nan")):
        with pytest.raises(ValueError):
            bounds(EX7, EX7 + "_c", changed, parent)
    parent = (bench.DATA / "nl/hybriddynamic_varcc.nl").read_bytes()
    nl = parent.replace(b"\n", b"_c\n", 1).replace(b"n1e3", b"n1")
    with pytest.raises(ValueError, match="penalty"):
        bounds(VARIABLE, VARIABLE + "_c", nl, parent)
