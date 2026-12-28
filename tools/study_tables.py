#!/usr/bin/env python3
"""Describe one 600 s draw from local collect.py files and draw_claims.py JSONL."""
import argparse
import csv
import hashlib
import json
import math
import struct
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bench import DATA  # noqa: E402
from holdout import binary  # noqa: E402
from tools import metrics as m  # noqa: E402
from tools.draw_claims import ARMS, STUDY_PASS_TIERS  # noqa: E402
from tools.holdout_bounds import require  # noqa: E402

MODES = ("raw", "audited", "strict")
THREE = {"squfl", "autocorr", "sssd"}
LIMIT = 600
PRIMAL_FIELDS = ("tier", "vector", "max_viol_abs", "max_viol_scaled", "max_int_viol", "obj_diff")
RULES = ("tolerance", "material")
OBJECTIVES = ("reported_objective", "tier_checked_objective")


def frozen(rev, file):
    return subprocess.check_output(["git", "-c", "protocol.allow=never", "-C", ROOT, "show", f"{rev}:{file}"])


def digest(data):
    return hashlib.sha256(data).hexdigest()


def nonobjective(path, sha, sense):
    """Compare all but the name line, O0 and G0 of these pinned single-objective NLs."""
    data = path.read_bytes()
    require(digest(data) == sha, f"NL digest mismatch in {path}")
    start = data.index(b"\n")
    if not sense:  # Feasibility problem
        return (data[start:],)
    if data.startswith(b"g"):
        obj = data.index(b"\nO0 ")
        k = data.index(b"\nk", obj)
        grad = data.find(b"\nG0 ", k)
        if grad < 0:
            grad = len(data)
    else:
        # Fixed-width k, J and G suffix as in holdout/binary.py.
        header = data[:1024].split(b"\n", 10)
        cols, rows = map(int, header[1].split()[:2])
        nj, ng = map(int, header[7].split()[:2])
        grad = len(data) - 9 - 12 * ng
        k = grad - 9 * rows - 12 * nj - 5 - 4 * (cols - 1)
        require(data.startswith(struct.pack("<cii", b"G", 0, ng), grad)
                and data.startswith(struct.pack("<ci", b"k", cols - 1), k), f"NL layout changed in {path}")
        obj = data.rindex(struct.pack("<cii", b"O", 0, sense == "max"), 0, k)
        for _ in binary._literals(data, obj, k):  # Check expression token boundaries up to k.
            pass
    return data[start:obj], data[k:grad]


def annotate(manifest, source_nl, generated):
    for x in manifest:
        sense = x["objsense"]
        source = source_nl / (x["source"] + ".nl")
        draw = generated / "nl" / (x["name"] + ".nl")
        x["objective_only"] = nonobjective(source, x["source_sha256"], sense) == nonobjective(draw, x["nl_sha256"], sense)
        x["family"] = m.family(x["source"])
        x["sensitivity"] = "sensitivity" in x["method"]
    require(sum(x["objective_only"] for x in manifest) == 1240, "unexpected objective-only count")


def run_files(path, names):
    run = json.loads((path / "run.json").read_bytes())
    rows = m.read_rows((path / "instances.csv").read_text())
    require(path.name.isdecimal() and run["time_limit"] == LIMIT and set(run["arms"]) == set(ARMS)
            and sorted(run["instances"]) == sorted(r["instance"] for r in rows) == sorted(names)
            and len(set(names)) == len(rows) == 1609, f"wrong cohort, arms or time limit in {path}")
    return run, {r["instance"]: r for r in rows}


def packed(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def joint_audit(data, expected_runs):
    """Require one joint export, including complete summaries for every listed attempt."""
    records, models = defaultdict(dict), {}
    for line_no, line in enumerate(data.splitlines(), 1):
        v = json.loads(line)
        event = v["event"]
        if event == "model":
            name = v["name"]
            require(name not in models, f"duplicate audit model {name}")
            models[name] = dict(v, line=line_no)
        else:
            group = records[v.get("run")]
            key = event, v.get("arm", v.get("mode"))
            require(key not in group, f"duplicate audit record {key}")
            group[key] = v
    global_records = records.pop(None, {})
    require(global_records.keys() == {("draw", None), ("comparisons", None)}, "incomplete draw audit")
    require(sorted(records) == sorted(expected_runs), "audit must cover exactly the listed run IDs")
    required = {("artifact", None), ("harness", None), ("errors", None)}
    required.update((event, arm) for event in ("coverage", "audit") for arm in ARMS)
    required.update(("table", mode) for mode in MODES)
    for rid, group in records.items():
        require(rid.isdecimal() and group.keys() == required, f"incomplete audit for {rid}")
    solvers = {rid: group["artifact", None]["solver"] for rid, group in records.items()}
    require(set(solvers.values()) == {"scip", "discopt"}, "joint SCIP and Discopt audit required")
    keys = {f"{rid}/{a}" for rid in records for a in ARMS}
    for name, v in models.items():
        require(v["solves"].keys() == keys and v["manual"].keys() == records.keys(),
                f"incomplete joint audit for {name}")
    return global_records["draw", None], solvers, records, models


def check_coverage(coverage, arm, rows, check_error):
    missing = {n for n, r in rows.items() if not m.has_result(r, arm)}
    absent = {n for n, r in rows.items() if n not in missing and not r.get(arm + "_primal_tier")}
    require(coverage["expected"] == len(rows) and sorted(coverage["missing"]) == sorted(missing)
            and coverage["results"] == len(rows) - len(missing)
            and sorted(coverage["absent_checks"]) == sorted(absent)
            and coverage["checks"] == coverage["results"] - len(absent)
            and coverage["check_error"] == check_error, f"result or check coverage mismatch for {arm}")


def read_audit(path, rid, run, manifest, rows, expected_runs):
    data = path.read_bytes()
    draw, solvers, attempts, models = joint_audit(data, expected_runs)
    require(rid in attempts, f"audit lacks requested run {rid}")
    records = attempts[rid]
    artifact, errors = records["artifact", None], records["errors", None]
    require(draw["draw"] == run["set"] and draw["manifest"] == run[run["set"] + "_manifest_sha256"]
            and artifact["bench"] == run["bench_commit"] and artifact["solver"] == run["solver"]
            and artifact["revisions"] == {a: run["arms"][a]["sha"] for a in ARMS}, f"audit mismatch for {rid}")
    certs = draw["certificates"]
    require(len(certs) == 9 and certs.keys() <= manifest.keys(), "expected nine certificate entries")
    info = {
        "audit_runs": solvers, "audit_sha256": digest(data), "artifact": artifact["artifact"],
        "artifact_sha256": artifact["sha256"], "certificates": certs,
        "unknown_certificates": [n for n, c in certs.items() if isinstance(c, str)],
        "primal_check_error": run.get("primal_check_error"), "new_errors": len(errors["new_errors"]),
        "paired_errors": len(errors["manual_pairs"]), "masked_by_wrong": len(errors["masked_by_wrong"]),
    }
    details, flags = {}, {}
    for name, v in models.items():
        require(v["nl_sha256"] == manifest[name]["nl_sha256"] and v["sense"] == rows[name]["objsense"]
                and v["certificate"] == certs.get(name), f"invalid model record {name}")
        details[name] = {a: v["solves"][f"{rid}/{a}"] for a in ARMS}
        flags[name] = {
            "audit_line": v["line"], "pair_review": v["manual"][rid], "conflicts": v["conflicts"],
            "certificate": v["certificate"], "new_error": name in errors["new_errors"],
            "paired_error": name in errors["manual_pairs"],
            "masked_by_wrong": [a for n, a in errors["masked_by_wrong"] if n == name],
        }
    for a in ARMS:
        coverage, audit = records["coverage", a], records["audit", a]
        check_coverage(coverage, a, rows, info["primal_check_error"])
        for key in ("results", "checks", "absent_checks", "missing"):
            info[a + "_" + key] = len(coverage[key]) if isinstance(coverage[key], list) else coverage[key]
        for field in ("wrong", "unresolved"):
            require(set(audit[field]) == {n for n, s in details.items() if s[a][field] or
                    (field == "wrong" and s[a]["refuted"])}, f"incomplete {a} {field} details")
            info[a + "_" + field] = len(audit[field])
        for field in ("review", "refuted"):
            require(Counter(k for s in details.values() for k in s[a][field]) == audit[field],
                    f"incomplete {a} {field} details")
            info[a + "_" + field] = audit[field]
        for field, flag in (("absent_checks", "absent_check"), ("missing", "missing_result")):
            require(set(coverage[field]) == {n for n, s in details.items() if flag in s[a]["review"]},
                    f"incomplete {a} {flag} details")
        error_names = {n for n, r in rows.items() if r[a + "_class"] == "error"}
        require(set(errors[a]) == error_names and error_names <= details.keys(), f"error list mismatch for {a}")
    return details, flags, {mode: records["table", mode] for mode in MODES}, info


def apply_audit(row, detail):
    audited, strict = {}, {}
    for a, s in detail.items():
        key = a + "_class"
        wall = s["wall"]
        require(row[key] == s["raw"] and row[a + "_status"] == (s["status"] or "")
                and row.get(a + "_primal_tier", "") == (s["tier"] or "")
                and row.get(a + "_primal_vector", "") == (s["vector"] or "")
                and m.value(row, a, "time") == (None if wall is None else round(wall, 2)),
                f"CSV does not match audit on {row['instance']} {a}")
        sign = -1 if row["objsense"] == "max" else 1
        for col, kind in (("objective", "optimum" if s["status"] == "optimal" else "incumbent"), ("bound", "dual")):
            value = m.value(row, a, col)
            require(s["minimized"].get(kind) == (sign * value if value is not None else None),
                    f"CSV {col} mismatch on {row['instance']} {a}")
        audited[key] = s["audited"]
        if audited[key] in m.FINISHED:
            if wall is None:
                strict[key] = "unknown_wall"
            elif wall > LIMIT:
                strict[key] = "limit"
    return {**row, **audited}, {**row, **audited, **strict}


def state(r):
    if not m.is_paired(r) or "unknown_wall" in (r["base_class"], r["cand_class"]):
        return "missing_pair"
    if m.done(r, "base"):
        return "both" if m.done(r, "cand") else "loss"
    if m.done(r, "cand"):
        return "gain" if m.gained(r) else "excluded"
    return "both_limit" if m.both_limit(r) else "other_neither"


def counts(rows):
    c = Counter(r["state"] for r in rows)
    return {"n": len(rows), "both": c["both"], "candidate_only": c["gain"] + c["excluded"], "base_only": c["loss"],
            "neither": c["both_limit"] + c["other_neither"], "missing_pair": c["missing_pair"],
            "both_limit": c["both_limit"], "gains": c["gain"], "excluded": c["excluded"], "losses": c["loss"],
            "provisional_score": None if c["missing_pair"] else c["gain"] - c["loss"]}


def reconcile(rows, table):
    totals = counts(rows)
    excluded = defaultdict(list)
    for r in rows:
        if r["state"] == "excluded":
            excluded[r["base_class"]].append(r["instance"])
    require(table["counts"] == {k: totals[k] for k in ("both", "candidate_only", "base_only", "neither", "missing_pair")}
            and table["score"] == totals["provisional_score"]
            and table["gains"] == [r["instance"] for r in rows if r["state"] == "gain"]
            and table["losses"] == [r["instance"] for r in rows if r["state"] == "loss"]
            and table["candidate_only_excluded"] == excluded, f"{table['mode']} disagrees with audit")


def groups(rows):
    yield "subset", "all", rows
    slices = defaultdict(list)
    for r in rows:
        change = r["nl_change"]
        slices["family", r["family"]].append(r)
        slices["subset", "numeric_only" if change == "numbers" else "operator_change"].append(r)
        if change != "numbers":
            slices["subset", change].append(r)
        slices["subset", "objective_only" if r["objective_only"] else "nonobjective_change"].append(r)
        slices["subset", "sensitivity" if r["sensitivity"] else "not_flagged"].append(r)
        slices["subset", "three_families" if r["family"] in THREE else "outside_three"].append(r)
    for (kind, name), group in sorted(slices.items()):
        yield kind, name, group


def timing(rows, raw, summary, details):
    """Remove unused terms from the harness sum of logs, then add the required censoring."""
    shift = m.shift_for(LIMIT)
    original = [r for r in raw.values() if m.is_paired(r)]
    require(summary["names"] == len(original), "wrong timing cohort in summary.json")
    paired = [r for r in rows if r["state"] != "missing_pair"]
    for label, cohort in (("all_paired", paired), ("both_finished", [r for r in paired if r["state"] == "both"])):
        result = {"cohort": label, "n": len(cohort), "missing_pair": len(rows) - len(paired), "shift": shift}
        exact, rounded = [], []
        for a, sgm in zip(ARMS, summary["sgm"], strict=True):
            keep = {r["instance"] for r in cohort if m.done(r, a)}
            times = [m.value(r, a, "time") if m.done(r, a) else LIMIT for r in cohort]
            rounded.append(m.sgm(times, shift) if times and None not in times else None)
            omitted = [r["instance"] for r in original if m.done(r, a) and r["instance"] not in keep]
            walls = [details.get(n, {}).get(a, {}).get("wall") for n in omitted]
            if rounded[-1] is None or sgm is None or None in walls:
                exact.append(None)
                continue
            change = len(cohort) - len(original) + len(omitted)  # Net count of censored times
            total = (len(original) * math.log(sgm + shift) + change * math.log(LIMIT + shift)
                     - math.fsum(math.log(t + shift) for t in walls))
            value = math.exp(total / len(cohort)) - shift
            # CSV times differ by at most 0.005 s before taking shifted logs.
            require(abs(math.log((value + shift) / (rounded[-1] + shift))) <= 0.005 / shift + 1e-9,
                    f"{a} timing inconsistent with instances.csv")
            exact.append(value)
        for prefix, (b, c) in (("", exact), ("csv_", rounded)):
            result[prefix + "base_sgm_s"] = b
            result[prefix + "cand_sgm_s"] = c
            result[prefix + "shifted_ratio"] = (c + shift) / (b + shift) if None not in (b, c) else None
        yield result


def raw_diagnostics(out, run, rows, noise):
    affected = set((run.get("affected") or {}).get("instances") or (r["instance"] for r in rows))
    paired = [r for r in rows if m.is_paired(r)]
    controls = m.fairness_controls(paired, affected)
    f = m.fairness(controls, LIMIT, noise)
    desc = m.fairness_numbers(rows)
    for kind, sample, nums, verdict in (
        ("protocol", controls, f, {None: "unknown", True: "disturbed", False: "pass"}[f["disturbed"]]),
        ("descriptive", rows, desc, "descriptive_only"),
    ):
        out["fairness"].append({"kind": kind, "n": len(sample), "eligible": nums["instances"], "median": nums["median"],
                                    "p10": nums["p10"], "p90": nums["p90"], "verdict": verdict})
    both = [r for r in rows if m.done(r, "base") and m.done(r, "cand")]
    eligible = m.identical_search(rows)
    primal = {f"{a}_primal_{key}" for a in ARMS for key in PRIMAL_FIELDS}
    for field in [*rows[0], *sorted(primal - rows[0].keys())]:
        def missing(sample, col=field):
            return sum(r.get(col, "").strip().lower().lstrip("+-") in ("", "missing", "nan", "inf", "infinity")
                       for r in sample)
        out["missing"].append({"field": field, "absent_column": field not in rows[0],
                                   "n": len(rows), "missing": missing(rows),
                                   "both_finished": len(both), "missing_on_both_finished": missing(both),
                                   "eligible": len(eligible), "missing_on_eligible": missing(eligible)})


def direction(base, cand, sense, endpoint, rule):
    if not sense:
        return "no_objective"
    if base is None or cand is None:
        return "missing_both" if base == cand else ("missing_base" if base is None else "missing_cand")
    delta = abs(cand - base)
    if rule == "material":
        same = delta < m.MATERIAL_GAP * max(1, abs(base))
    else:
        same = delta <= m.tol(max(abs(base), abs(cand)))
    if same:
        return "same"
    higher = sense == ("max" if endpoint == "objective" else "min")
    return "better" if (cand > base) == higher else "worse"


def objective_check(sense, objective, tier, vector, review):
    if not sense:
        return "no_objective"
    if objective is None:
        return "missing"
    if tier in STUDY_PASS_TIERS and vector in ("raw", "polished") and "unknown_passing_evaluation" not in review:
        return "tier_checked"
    return "unknown"


def checked_direction(reported, base, cand):
    if "unknown" not in (base, cand):
        return reported
    if base == cand:
        return "unknown_both"
    return "_".join(f"{status}_{arm}" for arm, status in zip(ARMS, (base, cand)) if status != "tier_checked")


def tradeoff(obj, bound):
    pair = {obj, bound}
    if pair == {"better", "worse"}:
        return "values"
    if pair in ({"worse", "missing_base"}, {"better", "missing_cand"}, {"missing_base", "missing_cand"}):
        return "availability"
    return ""


def progress(out):
    joint = Counter()
    for item in out["both_limited"]:
        for rule in RULES:
            reported, bound = (direction(item["base_" + key], item["cand_" + key], item["sense"], key, rule)
                               for key in ("objective", "bound"))
            checked = checked_direction(reported, item["base_objective_check"], item["cand_objective_check"])
            item[rule + "_bound"] = bound
            for view, obj in zip(OBJECTIVES, (reported, checked)):
                item[rule + "_" + view] = obj
                trade = tradeoff(obj, bound)
                item[rule + "_" + view + "_tradeoff"] = trade
                joint[rule, view, obj, bound, trade] += 1
    for (rule, view, obj, bound, trade), n in sorted(joint.items()):
        out["joint"].append({"mode": "audited", "rule": rule, "objective_view": view, "objective": obj,
                             "bound": bound, "tradeoff": trade, "n": n})
    categories = ("better", "worse", "same", "missing_base", "missing_cand", "missing_both", "unknown_base",
                  "unknown_cand", "unknown_both", "missing_base_unknown_cand", "unknown_base_missing_cand",
                  "no_objective")
    for rule in RULES:
        for key in (*OBJECTIVES, "bound"):
            c = Counter(r[rule + "_" + key] for r in out["both_limited"])
            mixed = availability = None
            if key in OBJECTIVES:
                trades = Counter(r[rule + "_" + key + "_tradeoff"] for r in out["both_limited"])
                mixed, availability = trades["values"], trades["availability"]
            out["movement"].append(dict(mode="audited", rule=rule, endpoint=key, n=c.total(),
                                        **{label: c[label] for label in categories},
                                        mixed_pairs=mixed, availability_tradeoffs=availability))


def retention(rows):
    original = [r for r in rows if r["original"] in ("gain", "excluded")]
    gains = [r for r in original if r["original"] == "gain"]
    return {"original_candidate_only": len(original),
            "original_candidate_only_missing": sum(r["state"] == "missing_pair" for r in original),
            "still_candidate_only": sum(r["state"] in ("gain", "excluded") for r in original),
            "original_gains": len(gains), "original_gains_missing": sum(r["state"] == "missing_pair" for r in gains),
            "retained_gains": sum(r["state"] == "gain" for r in gains)}


def endpoints(row, detail):
    """Keep the reported values distinct from the audit's occasional point evaluation."""
    result = {"sense": row["objsense"]}
    for a in ARMS:
        s = detail.get(a, {})
        prefix = a + "_"
        for field in ("status", "time"):
            result[prefix + field] = row[prefix + field]
        result[prefix + "wall"] = s.get("wall")
        result[prefix + "killed"] = "killed" in s.get("review", [])
        for field in ("objective", "bound"):
            result[prefix + field] = m.value(row, a, field)
        for field in ("tier", "vector"):
            result[prefix + field] = row.get(prefix + "primal_" + field)
        point = s.get("minimized", {}).get("point")
        result[prefix + "audit_point"] = -point if point is not None and row["objsense"] == "max" else point
        result[prefix + "objective_check"] = objective_check(
            row["objsense"], result[prefix + "objective"], result[prefix + "tier"],
            result[prefix + "vector"], s.get("review", []))
    return result


def describe(out, manifest, raw, full, details, flags, tables, summary):
    views = defaultdict(list)
    info = out["run"][0]
    cohort = {"original_run": info["original"], "original_mode": "raw", "same_revisions": info["same_revisions"]}
    context = {k: info[k] for k in ("base_unresolved", "cand_unresolved", "base_absent_checks", "cand_absent_checks",
                                    "primal_check_error", "new_errors", "paired_errors", "masked_by_wrong")}
    for name, x in manifest.items():
        row, original = raw[name], full[x["source"]]
        detail = details.get(name, {})
        audited, strict = apply_audit(row, detail)
        item = {k: x[k] for k in ("source", "family", "method", "nl_change", "objective_only", "sensitivity")}
        item.update(instance=name, original=state(original))
        for a in ARMS:
            item["original_" + a] = original[a + "_class"]
            item[a + "_class"] = row[a + "_class"]
            item["audited_" + a] = audited[a + "_class"]
            item["strict_" + a] = strict[a + "_class"]
        for mode, current in zip(MODES, (row, audited, strict), strict=True):
            item[mode] = state(current)
            views[mode].append({**current, **x, "original": item["original"], "state": item[mode]})
        item["loss_modes"] = " ".join(mode for mode in MODES if item[mode] == "loss")
        evidence = endpoints(row, detail)
        item.update(nl_sha256=x["nl_sha256"], audit_line=flags.get(name, {}).get("audit_line"), **evidence)
        out["sources"].append(item)
        if item["loss_modes"]:
            out["losses"].append(item)
        if item["audited"] == "both_limit":
            out["both_limited"].append(dict(mode="audited", source=x["source"], instance=name,
                                            audit_line=item["audit_line"], **evidence))
        if detail:
            flag = flags[name]
            if (flag["pair_review"] or flag["conflicts"] or isinstance(flag["certificate"], str)
                    or flag["masked_by_wrong"] or any(s["review"] or s["audited"] in ("error", "wrong", "disputed")
                                                      for s in detail.values())):
                extra = dict(flag)
                for a, solve in detail.items():
                    for field in ("review", "wrong", "refuted", "unresolved", "check_reason"):
                        extra[a + "_" + field] = solve.get(field)
                    extra[a + "_rc"] = solve.get("diagnostic", {}).get("rc")
                out["exceptions"].append({**item, **extra})
    for mode, rows in views.items():
        reconcile(rows, tables[mode])
        diagnostics = {a + "_" + cls: sum(r[a + "_class"] == cls for r in rows)
                       for a in ARMS for cls in ("wrong", "disputed", "error")}
        out["summary"].append(dict(mode=mode, **counts(rows), **diagnostics, **context, **cohort, **retention(rows)))
        out["timing"].extend(dict(mode=mode, **t) for t in timing(rows, raw, summary, details))
        c = Counter((r["original"], r["state"]) for r in rows)
        for (before, after), n in sorted(c.items()):
            out["transitions"].append(dict(mode=mode, **cohort, original=before, draw=after, n=n))
        for a in ARMS:
            c = Counter((r[a + "_class"], r[a + "_status"]) for r in rows)
            for (cls, status), n in sorted(c.items()):
                out["outcomes"].append({"mode": mode, "arm": a, "outcome": cls, "raw_status": status, "n": n})
    incomplete = any(r["state"] == "missing_pair" for r in views["audited"])
    for kind, label, rows in groups(views["audited"]):
        totals = counts(rows)
        if incomplete:
            totals["provisional_score"] = None
        out["families" if kind == "family" else "subsets"].append(
            {kind: label, "mode": "audited", "attempt_incomplete": incomplete, **totals, **cohort, **retention(rows)})
    progress(out)


def analyze(args):
    rid = args.run.name
    data = (args.generated / "manifest.csv").read_bytes()
    models = m.read_rows(data.decode())
    manifest = {r["name"]: r for r in models}
    run, rows = run_files(args.run, list(manifest))
    original, full = run_files(args.original, [x["source"] for x in models])
    draw, solver, rev = run["set"], run["solver"], run["bench_commit"]
    require(draw in ("holdout", "confirmation") and solver in ("scip", "discopt") and len(models) == 1609
            and original["set"] == "full" and original["solver"] == solver and all(map(m.is_paired, full.values())),
            "expected a draw and a complete full comparison of the same solver")
    require(digest(data) == run[draw + "_manifest_sha256"] and data == frozen(rev, f"{draw}/manifest.csv")
            and all(rows[n]["objsense"] == x["objsense"] and not rows[n]["ref_primal"] and not rows[n]["ref_dual"]
                    for n, x in manifest.items()), "manifest, senses or references disagree")
    for module, filename in ((m, "tools/metrics.py"), (binary, "holdout/binary.py")):
        require(Path(module.__file__).read_bytes() == frozen(rev, filename), f"local {filename} differs from run revision")
    noise = json.loads(frozen(rev, f"report/noise/{solver}.json"))
    details, flags, tables, info = read_audit(args.audit, rid, run, manifest, rows, args.audit_runs)
    annotate(models, args.source_nl, args.generated)
    out = defaultdict(list)
    out["run"].append(dict(run=rid, draw=draw, solver=solver, original=args.original.name,
                           benchmark=rev, original_benchmark=original["bench_commit"],
                           same_revisions=all(run["arms"][a]["sha"] == original["arms"][a]["sha"] for a in ARMS),
                           **{a: run["arms"][a]["sha"] for a in ARMS},
                           **{a + "_opts": run["arms"][a]["opts"] for a in ARMS},
                           **{"original_" + a + "_opts": original["arms"][a]["opts"] for a in ARMS},
                           **{k: run[k] for k in ("recipe", "deps", "host", "workers", "memory_mb", "time_limit")},
                           **{"original_" + a: original["arms"][a]["sha"] for a in ARMS},
                           csv_sha256=digest((args.run / "instances.csv").read_bytes()),
                           original_csv_sha256=digest((args.original / "instances.csv").read_bytes()),
                           manifest_sha256=digest(data), server_load=m.load_text(run.get("load")), **info))
    raw_diagnostics(out, run, list(rows.values()), noise)
    describe(out, manifest, rows, full, details, flags, tables, json.loads((args.run / "summary.json").read_bytes()))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path, help="collected draw run to describe")
    parser.add_argument("audit", type=Path, help="joint JSON Lines output from draw_claims.py")
    parser.add_argument("original", type=Path, help="complete 600 s full run for the same solver")
    parser.add_argument("generated", type=Path, help="directory produced by holdout.generate")
    parser.add_argument("output", type=Path, help="new directory for the CSV tables")
    parser.add_argument("--audit-runs", nargs="+", required=True, metavar="ID",
                        help="all expected attempt IDs for this draw from both solvers, including superseded runs")
    parser.add_argument("--source-nl", type=Path, default=DATA / "nl", help="original NL directory under BENCH_HOME")
    args = parser.parse_args()
    require(not args.output.exists(), "choose a new output directory")
    out = analyze(args)
    args.output.mkdir()
    for name in sorted(set(out) | {"exceptions", "losses"}):
        with (args.output / f"{name}.csv").open("x", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=(out[name] or out["sources"])[0].keys(), lineterminator="\n")
            writer.writeheader()
            for row in out[name]:
                writer.writerow({k: packed(v) if isinstance(v, (dict, list)) else v for k, v in row.items()})
    print(f"{args.run.name} provisional tables in {args.output}")


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, csv.Error, subprocess.CalledProcessError) as exc:
        sys.exit(f"Stopped. Discard any partial output. {exc}")
