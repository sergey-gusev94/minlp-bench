#!/usr/bin/env python3
"""Audit every attempt from both solvers on one draw. Write JSON Lines to stdout.

Reads the matching GitHub Actions artifacts in memory via gh. Scores are
provisional. See holdout/replay.md for inputs, exit codes and manual review.
"""
import argparse
import csv
import hashlib
import inspect
import io
import json
import math
import subprocess
import sys
import zipfile
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bench import DATA, PASS_TIERS, classify  # noqa: E402
from tools import metrics  # noqa: E402
from tools.audit_holdout import SUFFIX, certificates, read_csv  # noqa: E402
from tools.collect import CORE_FILES, REPO  # noqa: E402
from tools.holdout_bounds import require  # noqa: E402

# Keep the scoring rules fixed across both draws and offline table replays.
ARMS = ("base", "cand")
STUDY_PASS_TIERS = {"zero_fp", "minlplib", "solver"}
STUDY_REV = "c6381ab99f5f1c0bed467b22c37b4c14d739241b"
# The two historical artifacts also have digests recorded at the initial audit.
FIRST_DRAW_SHA256 = {
    "52002031172": "60675052287498f7a7d945bf017c3cf3b149094285c730df4f367ad08485cce1",
    "52068065142": "5a9e91c50209957d92c8e088bfad7983b426efe35ac421b5f507ee30534f6328",
}


def emit(event, **fields):
    print(json.dumps(dict(event=event, **fields), allow_nan=False))


def at_study_revision(path):
    return subprocess.check_output(["git", "-C", ROOT, "show", f"{STUDY_REV}:{path}"])


def inputs(generated, draw):
    for path in ("tools/metrics.py", "tools/audit_holdout.py", "tools/holdout_bounds.py", "holdout/manifest.csv"):
        require(at_study_revision(path) == (ROOT / path).read_bytes(), f"{path} differs from study revision")
    require(inspect.getsource(classify) in at_study_revision("bench.py").decode() and
            set(PASS_TIERS) == STUDY_PASS_TIERS, "harness differs from study")
    raw = (generated / "manifest.csv").read_bytes()
    require(raw == at_study_revision(f"{draw}/manifest.csv"), "different generated manifest")
    manifest = read_csv(raw, "source")
    names = {row["name"]: row for row in manifest.values()}
    require(len(manifest) == len(names) == len({r["nl_sha256"] for r in names.values()}) == 1609
            and list(names) == at_study_revision(f"sets/{draw}.txt").decode().splitlines(), "wrong cohort")
    for source, row in manifest.items():
        name = row["name"]
        require(name == source + SUFFIX[draw] and row["objsense"] in ("min", "max", ""), name)
        for path, key in ((DATA / "nl" / f"{source}.nl", "source_sha256"),
                          (generated / "col" / f"{name}.col", "col_sha256"),
                          (generated / "nl" / f"{name}.nl", "nl_sha256")):
            with path.open("rb") as stream:
                require(hashlib.file_digest(stream, "sha256").hexdigest() == row[key], f"digest mismatch {path}")
    return names, hashlib.sha256(raw).hexdigest(), certificates(generated, manifest)


def api(path):
    return subprocess.check_output(["gh", "api", f"repos/{REPO}/actions/{path}"], timeout=90)


def obtain(path, run):
    rid = path.name
    name = f"bench-{rid}"
    listing = json.loads(api(f"runs/{rid}/artifacts?name={name}"))
    require(len(listing["artifacts"]) == 1, f"{rid} needs exactly one {name} artifact")
    item = listing["artifacts"][0]
    job = item["workflow_run"]
    require(item["name"] == name and not item["expired"] and str(job["id"]) == rid
            and job["head_sha"] == run["bench_commit"], f"{rid} artifact identity or expiry")
    data = api(f"artifacts/{item['id']}/zip")
    sha = hashlib.sha256(data).hexdigest()
    require("sha256:" + sha == item["digest"] and FIRST_DRAW_SHA256.get(rid, sha) == sha, f"{rid} artifact digest")
    archive = zipfile.ZipFile(io.BytesIO(data))
    require(len(archive.namelist()) == len(set(archive.namelist())), f"{rid} duplicate ZIP member")
    for filename in CORE_FILES:
        require(archive.read(filename) == (path / filename).read_bytes(), f"{rid} archive mismatch {filename}")
    emit("artifact", run=rid, solver=run["solver"], artifact=item["id"], sha256=sha,
         bench=run["bench_commit"], revisions={a: run["arms"][a]["sha"] for a in ARMS})
    return archive


def records(archive, filename, expected):
    result = {}
    with archive.open(filename) as stream:
        for line in stream:
            row = json.loads(line)
            key = row["name"], row["arm"]
            require(key in expected and key not in result, f"{filename} unexpected or duplicate {key}")
            result[key] = row
    return result


def validate(row, arm, result, check):
    prefix = arm + "_"
    label = f"{row['instance']} {arm}"
    if result is None:
        require(row[prefix + "class"] == "missing" and not any(
            v for k, v in row.items() if k.startswith(prefix) and k != prefix + "class"), f"{label} missing result")
        return
    sense = row["objsense"]
    wall = metrics.fnum(result.get("wall"))
    cls = classify(dict(result, primal_check=check), {"objsense": sense})
    expected = {"status": result.get("status"), "class": cls, "time": round(wall, 2) if wall is not None else None,
                "objective": result.get("objective"), "bound": result.get("bound"),
                "primal_tier": check.get("tier"), "primal_vector": check.get("tier_vector")}
    for k, value in expected.items():
        require(row.get(prefix + k, "") == ("" if value is None else str(value)), f"{label} inconsistent CSV {k}")
    if check:
        require(check["reported_status"] == result.get("status")
                and check["reported_objective"] == metrics.fnum(result.get("objective"))
                and check.get("objsense", sense or "min") == (sense or "min"), f"{label} inconsistent check")


def read_run(path, run, names, digest):
    rid, draw = path.name, run["set"]
    require(run["solver"] in ("scip", "discopt") and run["time_limit"] == 600
            and set(run["arms"]) == set(ARMS), f"{rid} unexpected comparison")
    senses = {n: r["objsense"] for n, r in names.items()}
    require(run[f"{draw}_manifest_sha256"] == digest and run[f"{draw}_senses"] == senses
            and sorted(run["instances"]) == sorted(names), f"{rid} wrong draw, cohort or senses")
    with obtain(path, run) as archive:
        rows = read_csv(archive.read("instances.csv"), "instance")
        require(rows.keys() == names.keys(), f"{rid} CSV coverage")
        results = records(archive, "results.jsonl", set(product(names, ARMS)))
        checks = records(archive, "primal_check.jsonl", results) if "primal_check.jsonl" in archive.namelist() else {}
    if "primal_check" in run:
        pc = run["primal_check"]
        require(pc["checked"] == len(checks) and Counter(pc["counts"]) == Counter(q["tier"] for q in checks.values()),
                f"{rid} check totals disagree")
    solves = {}
    for n, row in rows.items():
        require(row["objsense"] == senses[n] and not row["ref_primal"] and not row["ref_dual"], f"{rid} {n} reference")
        for a in ARMS:
            r, q = results.get((n, a)), checks.get((n, a), {})
            validate(row, a, r, q)
            solves[n, a] = Solve(row[a + "_class"], r or {}, q, senses[n])
    for a in ARMS:
        missing = [n for n in names if (n, a) not in results]
        absent = [n for n in names if (n, a) in results and (n, a) not in checks]
        emit("coverage", run=rid, arm=a, expected=len(names), results=len(names) - len(missing),
             checks=len(names) - len(missing) - len(absent), missing=missing, absent_checks=absent,
             check_error=run.get("primal_check_error"))
    problems = metrics.correctness(rows.values())
    emit("harness", run=rid, **problems)
    return solves, set(problems["disagreements"])


def tolerance(*values):
    return metrics.tol(max(map(abs, values)))


@dataclass
class Solve:
    cls: str
    raw: dict
    check: dict
    sense: str
    values: dict = field(default_factory=dict, init=False)
    review: list = field(default_factory=list, init=False)
    wrong: list = field(default_factory=list, init=False)
    refuted: set = field(default_factory=set, init=False)
    unresolved: set = field(default_factory=set, init=False)

    def __post_init__(self):
        r, q = self.raw, self.check
        self.status = r.get("status")
        self.wall = metrics.fnum(r.get("wall"))
        self.report = "optimum" if self.status == "optimal" else "incumbent"
        self.error = self.cls == "error" or self.status == "error" or (
            self.cls != "missing" and self.status is None and not r.get("killed"))
        self.passing = False
        self.markers = {}
        if self.cls == "missing":
            self.review.append("missing_result")
            return
        tier, vector = q.get("tier"), q.get("tier_vector")
        self.passing = tier in PASS_TIERS and vector in ("raw", "polished")
        selected = (q.get(vector) or {}) if self.passing else {}
        for kind, value in ((self.report, r.get("objective")), ("dual", r.get("bound")), ("point", selected.get("obj_eval"))):
            v = metrics.fnum(value)
            if v is not None:
                self.values[kind] = -v if self.sense == "max" else v
            elif value is not None:
                self.review.append("nonfinite_" + kind)
        if tier in PASS_TIERS and "point" not in self.values:
            self.review.append("unknown_passing_evaluation")
        if q.get("raw_tier") == "fail" and vector == "polished" and q.get("polish_admissible"):
            self.review.append("polishing_rescue")
        if tier not in (*PASS_TIERS, "no_incumbent"):
            self.review.append(tier or "absent_check")
        if tier == "fail":
            self.wrong.append("final_fail")
        for flag in ("term_scale_only", "obj_conservative"):
            if (q.get("flags") or {}).get(flag):
                self.review.append(flag)
        for key in ("raw_tier", "polished_tier"):
            if q.get(key) in ("fail", "marginal"):
                self.review.append(key + "_" + q[key])
        for flag in ("killed", "orig_sol_infeasible", "sol_export_error", "warning", "warnings"):
            if r.get(flag):
                self.review.append(flag)
        if self.status in (None, "unknown") or self.error or r.get("rc") or r.get("error"):
            self.review.append("inspect_exit")
        if self.wall is None or (self.wall > 600 and self.cls in metrics.FINISHED):
            self.review.append("unknown_wall" if self.wall is None else "late_finish")

        # Check each independent failure even if classify returned on an earlier one.
        self.markers = {k: v["below_bound_incumbents"] for k, v in (r.get("features") or {}).items()
                        if v.get("below_bound_incumbents", 0) > 0}
        if r.get("wrong_result") or self.markers:
            self.wrong.append("wrong_result")
        point, bound = self.values.get("point"), self.values.get("dual")
        if ("obj_conservative" in self.review and point is not None and bound is not None
                and point < bound - metrics.tol(bound)):
            self.wrong.append("conservative_point_below_bound")
        if self.cls == "wrong" and not self.wrong:
            self.wrong.append("inspect_classify")

    def outcome(self, mode):
        if mode == "raw":
            return self.cls
        if self.wrong or self.refuted:
            return "wrong"
        if self.unresolved:
            return "disputed"
        if mode == "strict" and self.cls in metrics.FINISHED:
            if self.wall is None:
                return "unknown_wall"
            if self.wall > 600:
                return "limit"
        return self.cls


def audit(group, interval, disagreements, counts):
    """One unique NL digest. A claim is (run/arm, kind), never just a solve."""
    lower, upper, statuses = {}, {}, defaultdict(list)
    status_claim, occurrences = {}, defaultdict(list)
    flags = []
    for key, s in group.items():
        kind = "optimum" if "optimum" in s.values else "status"
        status_claim[key] = (key, kind)
        statuses[s.status].append(status_claim[key])
        if kind == "status":
            occurrences[kind, s.status].append(s)
        for kind, value in s.values.items():
            occurrences[kind, value].append(s)
            if kind in ("dual", "optimum"):
                lower[key, kind] = value
            if kind != "dual":
                upper[key, kind] = value

    # Collect all refutations first. Keep the original claims for the raw flag list.
    if isinstance(interval, tuple):
        lo, hi = interval
        for claim, v in upper.items():
            if metrics.compare(lo, v) == 1:
                group[claim[0]].refuted.add(claim[1])
        for claim, v in lower.items():
            if metrics.compare(hi, v) == -1:
                group[claim[0]].refuted.add(claim[1])
        for st in ("infeasible", "inf_or_unbd", "unbounded"):
            for key, kind in statuses[st]:
                group[key].refuted.add(kind)

    def conflict(reason, *claims):
        counts[reason] += 1
        removed = any(kind in group[key].refuted for key, kind in claims)
        flags.append(dict(reason=reason, claims=claims, removed_by_certificate=removed))
        if not removed:
            for key, kind in claims:
                group[key].unresolved.add(kind)

    for l, u in product(lower, upper):
        counts["lower_upper_pairs"] += 1
        counts["within_solve"] += l[0] == u[0]
        if lower[l] - upper[u] > tolerance(lower[l], upper[u]):
            conflict("lower_above_upper", l, u)
    for key, kind in statuses["optimal"]:
        p, d = group[key].values.get("optimum"), group[key].values.get("dual")
        if p is None or d is None:
            conflict("incomplete_optimal", (key, kind))
        elif p - d > tolerance(p, d):
            conflict("open_optimal_gap", (key, kind))

    # An infeasible finish claims infeasibility even if it also reports an incumbent.
    for rid in disagreements:
        conflict("paired_finish_disagreement", *(status_claim[f"{rid}/{arm}"] for arm in ARMS))

    optimum = set(statuses["optimal"])
    feasible = set(upper) | set(statuses["feasible"]) | optimum
    feasible.update((k, "point") for k, s in group.items() if s.passing)
    for i, other in product(statuses["infeasible"], sorted(feasible | set(statuses["unbounded"]))):
        conflict("infeasible_conflict", i, other)
    for u, other in product(statuses["unbounded"], sorted(set(lower) | optimum)):
        conflict("unbounded_conflict", u, other)
    for either, opt in product(statuses["inf_or_unbd"], sorted(optimum)):
        conflict("inf_or_unbd_optimal", either, opt)
    for either, f, l in product(statuses["inf_or_unbd"], sorted(feasible), lower):
        if f != l:
            conflict("inf_or_unbd_feasible_lower", either, f, l)

    # A surviving conflict disputes every exact occurrence, even in another attempt.
    for (kind, _), solves in occurrences.items():
        if any(kind in s.unresolved for s in solves):
            for s in solves:
                if kind not in s.refuted:
                    s.unresolved.add(kind)
    return flags


def evidence(value):
    """Keep nonfinite diagnostics distinct from null in standards-compliant JSON."""
    if isinstance(value, dict):
        return {k: evidence(v) for k, v in value.items()}
    if isinstance(value, list):
        return [evidence(v) for v in value]
    return str(value) if isinstance(value, float) and not math.isfinite(value) else value


def details(s):
    """Preserve full paired error evidence and all tested vectors for a failed check."""
    item = dict(status=s.status, raw=s.cls, audited=s.outcome("audited"), wall=s.wall,
                tier=s.check.get("tier"), vector=s.check.get("tier_vector"), minimized=s.values,
                review=s.review, wrong=s.wrong, refuted=sorted(s.refuted), unresolved=sorted(s.unresolved))
    if s.wrong or s.error or s.review:
        item["diagnostic"] = {k: s.raw[k] for k in (
            "objective", "bound", "rc", "killed", "error", "traceback", "load_time", "output_tail", "orig_sol_infeasible",
            "sol_export_error", "warning", "warnings"
        ) if k in s.raw}
        item["check_reason"] = s.check.get("reason")
    if s.wrong:
        item["below_bound_incumbents"] = s.markers
        if "final_fail" in s.wrong:
            item["failed_check"] = {k: s.check.get(k) for k in ("polish_admissible", "raw", "polished")}
    return evidence(item)


def paired_review(base, cand):
    notes = []
    if base.status != cand.status:
        notes.append("different_status")
    for label, b, c in (("objective", base.report, cand.report), ("bound", "dual", "dual")):
        v, w = base.values.get(b), cand.values.get(c)
        if v is None or w is None:
            if v != w:
                notes.append("one_missing_" + label)
        elif abs(v - w) > tolerance(v, w):
            notes.append("different_" + label)
    if cand.error:
        notes.append("review_both_error_diagnoses" if base.error else "candidate_specific_error")
        for field in ("rc", "killed"):
            if base.error and base.raw.get(field) != cand.raw.get(field):
                notes.append("different_error_" + field)
    for cause in cand.wrong:
        notes.append(("review_paired_" if cause in base.wrong else "candidate_specific_") + cause)
    if cand.markers != base.markers and cand.markers:
        notes.append("different_below_bound_incumbents")
    for kind in sorted(cand.refuted):
        if kind == "status":
            match = kind in base.refuted and base.status == cand.status
        else:
            v, w = base.values.get(kind), cand.values[kind]
            match = kind in base.refuted and abs(v - w) <= tolerance(v, w)
        notes.append(("review_paired_refutation_" if match else "candidate_specific_refutation_") + kind)
    return notes


def table(solves, names, mode):
    counts = dict(both=0, candidate_only=0, base_only=0, neither=0, missing_pair=0)
    gains, losses, other = [], [], defaultdict(list)
    for name in names:
        b, c = (solves[name, a].outcome(mode) for a in ARMS)
        if "missing" in (b, c) or "unknown_wall" in (b, c):
            counts["missing_pair"] += 1
            continue
        done_b, done_c = b in metrics.FINISHED, c in metrics.FINISHED
        counts[("neither", "candidate_only", "base_only", "both")[2 * done_b + done_c]] += 1
        if done_c and not done_b:
            (gains if b == "limit" else other[b]).append(name)
        if done_b and not done_c:
            losses.append(name)
    return dict(mode=mode, counts=counts, gains=gains, losses=losses, candidate_only_excluded=other,
                score=None if counts["missing_pair"] else len(gains) - len(losses))


def summarize(rid, solves, names):
    for mode in ("raw", "audited", "strict"):
        emit("table", run=rid, **table(solves, names, mode))
    errors = {a: [n for n in names if solves[n, a].cls == "error"] for a in ARMS}
    emit("errors", run=rid, **errors, new_errors=sorted(set(errors["cand"]) - set(errors["base"])),
         manual_pairs=sorted(set(errors["base"]) & set(errors["cand"])),
         masked_by_wrong=[k for k, s in solves.items() if s.error and s.cls == "wrong"])
    for a in ARMS:
        arm = {n: solves[n, a] for n in names}
        refuted = Counter(k for s in arm.values() for k in s.refuted)
        review = Counter(k for s in arm.values() for k in s.review)
        emit("audit", run=rid, arm=a, wrong=[n for n, s in arm.items() if s.wrong or s.refuted],
             unresolved=[n for n, s in arm.items() if s.unresolved],
             refuted=dict(sorted(refuted.items())), review=dict(sorted(review.items())))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("generated", type=Path, help="directory produced by holdout.generate")
    parser.add_argument("runs", type=Path, nargs="+", help="collected run directories, including superseded attempts")
    args = parser.parse_args()
    require(len({p.name for p in args.runs}) == len(args.runs) and all(p.name.isdecimal() for p in args.runs),
            "supply unique numeric run folders")
    runs = {p: json.loads((p / "run.json").read_bytes()) for p in args.runs}
    draw = next(iter(runs.values()))["set"]
    require(draw in SUFFIX and all(r["set"] == draw for r in runs.values()), "supply one draw at a time")
    names, digest, certs = inputs(args.generated, draw)
    emit("draw", draw=draw, manifest=digest, certificates=certs,
         manual="Investigate all flags. Match failures and diagnose paired errors within each run. Scores provisional.")
    attempts, disagreements = {}, defaultdict(list)
    for path, run in runs.items():
        attempts[path.name], issues = read_run(path, run, names, digest)
        for n in issues:
            disagreements[n].append(path.name)
    counts = Counter()
    for name, row in names.items():
        group = {f"{rid}/{a}": solves[name, a] for rid, solves in attempts.items() for a in ARMS}
        cert = certs.get(name)
        flags = audit(group, cert, disagreements[name], counts)
        review = {rid: paired_review(solves[name, "base"], solves[name, "cand"]) for rid, solves in attempts.items()}
        if flags or any(review.values()) or isinstance(cert, str) or any(
                s.review or s.wrong or s.refuted or s.error for s in group.values()):
            emit("model", name=name, nl_sha256=row["nl_sha256"], sense=row["objsense"], certificate=cert,
                 conflicts=flags, manual=review, solves={k: details(s) for k, s in group.items()})
    emit("comparisons", **counts)
    for rid, solves in attempts.items():
        summarize(rid, solves, names)
    if any(s.cls == "missing" for solves in attempts.values() for s in solves.values()):
        print("Audit complete with missing solves. See the coverage records.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, csv.Error, subprocess.SubprocessError, zipfile.BadZipFile) as exc:
        print(f"Audit stopped. Discard partial output. {exc}", file=sys.stderr)
        sys.exit(2)
