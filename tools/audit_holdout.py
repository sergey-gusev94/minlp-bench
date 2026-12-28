#!/usr/bin/env python3
"""Audit reported objectives against independent bounds. See holdout/audit.md."""
import argparse
import csv
import io
import json
import math
import sys
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bench import DATA  # noqa: E402
from tools.holdout_bounds import MAX_WIDTH, SOURCES, bounds, require  # noqa: E402
from tools.metrics import FINISHED, compare, tol  # noqa: E402

SUFFIX = {"holdout": "_h", "confirmation": "_c"}


def read_csv(data, key):
    rows = csv.DictReader(io.StringIO(data.decode()), strict=True)
    require(rows.fieldnames and len(set(rows.fieldnames)) == len(rows.fieldnames), "invalid CSV header")
    result = {}
    for row in rows:
        require(None not in row and None not in row.values(), "incomplete or extra CSV fields")
        name = row[key]
        require(name and name not in result, f"empty or duplicate {key} {name!r}")
        result[name] = row
    return result


def enclosure(lo, hi):
    """Round outwards both in binary64 and in the decimal CSV representation."""
    require(0 <= hi - lo <= MAX_WIDTH, "inconsistent or loose certificate")
    a, b = float(lo), float(hi)
    require(math.isfinite(a) and math.isfinite(b), "non-finite certificate")
    if a > lo or Fraction(str(a)) > lo:
        a = math.nextafter(a, -math.inf)
    if b < hi or Fraction(str(b)) < hi:
        b = math.nextafter(b, math.inf)
    return a, b


def certificates(generated, manifest):
    # Anchor the invariant equations to the repository's pinned sources,
    # independently of the draw's manifest and reported solver values.
    frozen = read_csv((ROOT / "holdout/manifest.csv").read_bytes(), "source")
    require(set(manifest) == set(frozen), "manifest source set differs from the frozen cohort")
    result = {}
    for source in sorted(SOURCES):
        row = manifest[source]
        name = row["name"]
        require(name in (source + suffix for suffix in SUFFIX.values()) and row["objsense"] == "min",
                f"{source}: invalid variant name or sense")
        original = (DATA / "nl" / f"{source}.nl").read_bytes()
        model = (generated / "nl" / f"{name}.nl").read_bytes()
        require(sha256(original).hexdigest() == frozen[source]["source_sha256"] == row["source_sha256"],
                f"{name}: source digest mismatch")
        require(sha256(model).hexdigest() == row["nl_sha256"], f"{name}: generated NL digest mismatch")
        try:
            result[name] = enclosure(*bounds(source, name, model, original))
        except (ValueError, ArithmeticError) as exc:
            # A well-identified input can still be outside the proof's domain.
            result[name] = str(exc)
    return result


def check(status, objective, bound, lo, hi):
    """The two one-sided tests also apply to unfinished runs."""
    require(all(x is None or math.isfinite(x) for x in (objective, bound)), "non-finite reported value")
    reasons = []
    if status in ("infeasible", "unbounded", "inf_or_unbd"):
        reasons.append(status)
    if status == "optimal" and objective is None:
        reasons.append("missing_optimum")
    if objective is not None and compare(lo, objective) == 1:
        reasons.append("objective_below_lower")
    if status == "optimal" and objective is not None and compare(hi, objective) == -1:
        reasons.append("optimum_above_upper")
    if bound is not None and compare(hi, bound) == -1:
        reasons.append("bound_above_upper")
    return " ".join(reasons)


def audit_run(path, digest, manifest, intervals):
    run = json.loads((path / "run.json").read_text())
    draw = run["set"]
    suffix = SUFFIX[draw]
    require(run[f"{draw}_manifest_sha256"] == digest, f"{path}: run and generated manifest differ")
    require(all(r["name"] == source + suffix for source, r in manifest.items()), f"{path}: wrong draw")
    rows = read_csv((path / "instances.csv").read_bytes(), "instance")
    sources = {r["name"]: source for source, r in manifest.items()}
    senses = {r["name"]: r["objsense"] for r in manifest.values()}
    require(run[f"{draw}_senses"] == senses, f"{path}: run and manifest senses differ")
    require(len(sources) == len(manifest) == len(run["instances"])
            and sources.keys() == rows.keys() == set(run["instances"]),
            f"{path}: inconsistent instance lists")
    for name, row in rows.items():
        source = sources[name]
        require(row["objsense"] == senses[name], f"{name}: objective sense mismatch")
        for arm in ("base", "cand"):
            record = {"run": path.name, "solver": run["solver"], "set": draw, "manifest_sha256": digest,
                      "source": source, "instance": name, "arm": arm, "objsense": row["objsense"]}
            record.update({key: row[f"{arm}_{key}"] for key in ("class", "status", "objective", "bound")})
            if name not in intervals:
                yield dict(record, audit="outside_scope")
                continue

            if isinstance(intervals[name], str):
                yield dict(record, audit="unknown", reason=intervals[name])
                continue
            lo, hi = intervals[name]
            record.update(lower=lo, upper=hi, lower_tol=tol(lo), upper_tol=tol(hi))
            if record["class"] in ("error", "missing"):
                yield dict(record, audit=record["class"])
                continue
            require(record["class"] in (*FINISHED, "limit", "wrong"), f"{name}: unknown class")
            if record["class"] in FINISHED:
                require(record["status"] in ("optimal", "infeasible"), f"{name}: missing finish status")
            try:
                obj, dual = (float(record[k]) if record[k] else None for k in ("objective", "bound"))
                reason = check(record["status"], obj, dual, lo, hi)
            except ValueError as exc:
                raise ValueError(f"{path}/{name}/{arm}: {exc}") from exc
            if obj is not None:
                record["lower_minus_objective"] = lo - obj
                record["objective_minus_upper"] = obj - hi
            if dual is not None:
                record["bound_minus_upper"] = dual - hi
            state = "no_claim" if obj is None and dual is None else "consistent"
            yield dict(record, audit="discrepancy" if reason else state, reason=reason)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("generated", type=Path, help="directory with the draw's manifest.csv and nl/")
    parser.add_argument("runs", type=Path, nargs="+", help="run directories for this same draw")
    args = parser.parse_args(argv)
    try:
        data = (args.generated / "manifest.csv").read_bytes()
        manifest = read_csv(data, "source")
        intervals = certificates(args.generated, manifest)
        digest = sha256(data).hexdigest()
        rows = [row for path in args.runs for row in audit_run(path, digest, manifest, intervals)]
    except (OSError, ValueError, KeyError, csv.Error) as exc:
        parser.error(str(exc))

    for row in rows:
        row["audited_class"] = "wrong" if row["audit"] == "discrepancy" else row["class"]
    writer = csv.DictWriter(sys.stdout, fieldnames=(
        "run", "solver", "set", "manifest_sha256", "source", "instance", "arm", "objsense", "class", "audited_class",
        "status", "objective", "bound", "lower", "upper", "lower_tol", "upper_tol",
        "lower_minus_objective", "objective_minus_upper", "bound_minus_upper", "audit", "reason"))
    writer.writeheader()
    writer.writerows(rows)
    if any(row["audit"] == "unknown" or row["class"] == "missing" for row in rows):
        return 2
    return int(any(row["audit"] == "discrepancy" for row in rows))


if __name__ == "__main__":
    sys.exit(main())
