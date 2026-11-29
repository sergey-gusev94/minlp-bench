#!/usr/bin/env python3
"""Check one activation witness per feature whose latest decision is on.

Run through slot.sh, for example:
  ~/agent-tools/slot.sh python3 tools/check_activation.py SCIP_BINARY --out SCRATCH
  ~/agent-tools/slot.sh python3 tools/check_activation.py DISCOPT_PYTHON --solver discopt --out SCRATCH
Discopt uses the benchmark worker's settings and clean environment, with no
feature overrides. SCIP overrides only resource limits and thread settings. Every
solve uses solver.sh. Logs and summary.json go to the explicit scratch directory.
Activity uses the benchmark's markers/plugin statistics. Integer-energy's native
infeasibility certificate is explicit evidence because plugin change counts omit
cutoffs. The script prints a normalized [feature] marker for each witness.
Explicit, dated pre-emption exceptions require the other on feature to act and
finish with the recorded objective.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bench import DATA, discopt_invocation, feature_columns, parse_features, parse_scip  # noqa: E402
from tools.metrics import fnum, latest_decisions, tol  # noqa: E402

# Witnesses come from recorded decision runs; tests document the historical
# location-allocation activity gap. Current checks require fresh action with
# main defaults. Pre-emption requires an explicit, checked exception below.
WITNESSES = {
    "allocation-exact": ("squfl010-025", "allocationexact"),
    "exclusive-region-points": ("p_ball_10b_5p_2d_h", "exclusive-region-points"),
    "exclusive-region-joint": ("p_ball_10b_5p_2d_h", "exclusive-region-joint"),
    "binary-aliases": ("ising2_5-300_5555", "binaryaliases"),
    "boolean-lowreach": ("autocorr_bern20-03", "booleanlowreach"),
    "boolean-levels": ("sporttournament18", "booleanlowreachlevels"),
    "chordal-shor": ("powerflow0057p", "chordalshor"),
    "dual-gap-budgets": ("smallinvDAXr1b010-011", "dual-gap-budgets"),
    "facility-lagrangian": ("supplychainr1_020306", "facility-lagrangian"),
    "finite-fibers": ("gear", "finitefibers"),
    "fractional-homogenization": ("csched1", "fractional-homogenization"),
    "frustrated-cycles": ("sporttournament14", "frustrated-cycles"),
    "grid-counts": ("graphpart_clique-20", "gridcounts"),
    "integer-energy": ("ball_mk4_10", "integerenergy"),
    "integer-quadratic": ("nvs10", "integerquadratic"),
    "log-space-monomials": ("cvxnonsep_nsig20", "logspace"),
    "location-allocation": ("sfacloc2_4_80", "location-allocation"),
    "low-dimension-engine": ("kriging_peaks-red010", "low-dimension-engine"),
    "mixfix": ("blend718", "mixfix"),
    "neighborhood-tours": ("tspn10", "neighborhoodtours"),
    "nuclear-root-bounds": ("nuclearva", "nuclear"),
    "onehot-rlt": ("color_lab3_3x0", "onehot-rlt"),
    "onehot-transport-floor": ("qspp_0_10_0_1_10_1", "onehotfloor"),
    # The grid bound is the only route that acts on qap.
    "onehot-transport-floor-gridbound": ("qap", "onehotfloor"),
    "option-zonotopes": ("rsyn0805m", "option-zonotopes"),
    "packing-floors": ("kall_congruentcircles_c31", "packingfloors"),
    "partition-patterns": ("sonetgr17", "partitionpatterns"),
    "pedigree-deep": ("pedigree_sim400", "pedigreedeep"),
    "pedigree-lifting": ("pedigree_ex485_2", "pedigreelift"),
    "polar-pair-cones": ("powerflow0009p", "polarpair"),
    "potts-elimination": ("graphpart_2g-0044-1601", "pottselimination"),
    "pump-floors": ("waterno2_01", "pumpfloors"),
    "rectangle-layouts": ("slay05m", "rectanglelayouts"),
    "reflection-rescue": ("autocorr_bern25-19", "reflectionrescue"),
    "shared-service-perspective": ("sssd15-04", "sharedservice"),
    "shared-service-models": ("sssd12-05persp", "shared-service-models"),
    "shared-service-conditional": ("sssd25-04persp", "sharedservice"),
    "termwise-convexity": ("chem", "termwiseconvexity"),
    "trim-loss-cells": ("tln2", "trim-loss-cells"),
}

DISCOPT_WITNESSES = {
    "low-dimension-engine": ("kriging_peaks-red010", "low-dimension-engine"),
    "exclusive-region-points": ("p_ball_10b_5p_2d_h", "exclusive-region-points"),
    "allocation-projection": ("squfl010-080persp", "allocationprojection"),
    "allocation-exact": ("squfl010-025", "allocationexact"),
    "binary-aliases": ("toroidal2g20_5555", "binary-aliases"),
    "boolean-exact": ("autocorr_bern20-03", "boolean-exact"),
    "boolean-levels": ("sporttournament18", "boolean-levels"),
    "chordal-shor": ("powerflow0057p", "chordal-shor"),
    "composite": ("ex14_1_8", "composite"),
    "diagonal-attainment": ("nvs09", "diagonal-attainment"),
    "dual-gap-budgets": ("st_miqp1", "dual-gap-budgets"),
    "dissection-layouts": ("fo9_ar3_1", "dissection-layouts"),
    "facility-lagrangian": ("supplychainp1_020306", "facility-lagrangian"),
    "finite-fibers": ("gear", "finite-fibers"),
    "fractional-homogenization": ("csched1a", "fractional-homogenization"),
    "frustrated-cycles": ("sporttournament14", "frustrated-cycles"),
    "grid-counts": ("graphpart_clique-20", "grid-counts"),
    "integer-quadratic": ("nvs12", "integer-quadratic"),
    "log-space-monomials": ("cvxnonsep_nsig20", "logspace"),
    # Its gate stops at 0.9 * min(5 s, limit/10) of wall-clock time, 4.5 s at 60 s, whatever the limit
    # above 50 s. On sfacloc2_4_80 it needed 3.3 s of that in its decision run and missed under load;
    # on sfacloc2_2_90 it needed 0.20 s and publishes its exact optimum through the same path.
    "location-allocation": ("sfacloc2_2_90", "location-allocation"),
    "mixfix": ("blend029", "mixfix"),
    "neighborhood-tours": ("tspn10", "neighborhoodtours"),
    "nuclear-root-bounds": ("nuclearvd", "nuclear-root-bounds"),
    "option-zonotopes": ("rsyn0805m", "option-zonotopes"),
    "onehot-transport-floor": ("qspp_0_10_0_1_10_1", "onehotfloor"),
    "packing-floors": ("kall_congruentcircles_c31", "packingfloors"),
    "partition-patterns": ("sonetgr17", "partitionpatterns"),
    "pedigree-deep": ("pedigree_sim400", "pedigree-deep"),
    "pedigree-grid": ("pedigree_sp_top5_200", "pedigree-grid"),
    "pedigree-lifting": ("pedigree_ex485", "pedigree-lifting"),
    "polar-pair-cones": ("transswitch0039p", "polarpair"),
    "potts-elimination": ("graphpart_2g-0044-1601", "potts-elimination"),
    "pump-floors": ("waterno2_01", "pumpfloors"),
    "rectangle-layouts": ("slay05h", "rectanglelayouts"),
    "reflection-rescue": ("autocorr_bern25-19", "reflection-rescue"),
    # The station proof finishes sssd08-04 first; it refuses sssd25-04 on its node budget.
    "shared-service-models": ("sssd12-05persp", "shared-service-models"),
    "shared-service-perspective": ("sssd25-04", "shared-service-perspective"),
    "termwise-convexity": ("arki0019", "termwiseconvexity"),
    "trim-loss-cells": ("tln2", "trim-loss-cells"),
}

# Exceptions remain checked solves, never skipped features. The expected
# objective comes from the feature's latest decision runs, or from the
# pre-emptor's when the feature never finished the witness, not a second table.
DISCOPT_PREEMPTIONS = {
    "allocation-projection": {
        "by": "allocation-exact",
        "date": "2026-11-24",
        "reason": "Solves all 14 perspective models of the cone route's affected set first, with the proved optimum.",
    },
    "integer-quadratic": {
        "by": "dual-gap-budgets",
        "date": "2026-11-14",
        "reason": "Solves all 15 affected instances first, retaining every objective and completion.",
    },
}


def cases(ledger, solver="scip"):
    """Include every current on decision; an unknown witness must not be skipped."""
    witnesses = DISCOPT_WITNESSES if solver == "discopt" else WITNESSES
    names = sorted(r["name"] for r in latest_decisions(ledger, ("on",)) if r["solver"] == solver)
    missing = set(names) - witnesses.keys()
    if missing:
        raise ValueError("add activation witnesses for: " + ", ".join(sorted(missing)))
    return [(name, *witnesses[name]) for name in names]


def recorded_objectives(decision, instance, marker):
    """The objectives of the decision's runs of this marker where the feature acted and finished the instance."""
    objectives = []
    for run in decision["runs"].split():
        path = ROOT / "report/data" / f"discopt-{decision['name']}" / run / "instances.csv"
        if not path.is_file() or json.loads(path.with_name("run.json").read_text()).get("feature") != marker:
            continue
        with path.open() as stream:
            for row in csv.DictReader(stream):
                objective = fnum(row.get("cand_objective"))
                if (row["instance"] == instance and row.get("cand_status") == "optimal"
                        and fnum(row.get("cand_feat_acted")) == 1 and objective is not None):
                    objectives.append(objective)
    return objectives


def discopt_preemptions(ledger, selected):
    decisions = {r["name"]: r for r in latest_decisions(ledger, ("on",)) if r["solver"] == "discopt"}
    exceptions = {}
    for name, instance, marker in selected:
        exception = DISCOPT_PREEMPTIONS.get(name)
        if exception is None:
            continue
        other = exception["by"]
        if other == name or other not in decisions:
            raise ValueError(f"{name}: pre-emption requires another current on feature: {other}")
        objectives = (recorded_objectives(decisions[name], instance, marker)
                      or recorded_objectives(decisions[other], instance, DISCOPT_WITNESSES[other][1]))
        if not objectives or any(abs(v - objectives[0]) > tol(objectives[0]) for v in objectives):
            raise ValueError(f"{name}: missing or inconsistent recorded objective for {instance}")
        exceptions[name] = dict(exception, marker=DISCOPT_WITNESSES[other][1],
                                expected_objective=objectives[0])
    return exceptions


def activity(text, marker, solver="scip"):
    if solver == "discopt":
        feature = parse_features(text).get(marker, {})
        return tuple(feature.get(key) for key in ("applicable", "acted", "seconds"))
    rec = parse_scip(text)
    rec["features"] = parse_features(text)
    applicable, acted, seconds = feature_columns(rec, marker)
    if marker == "integerenergy" and re.search(
        r"^integerenergy: exact graph-square certificate proves original and live row <[^\n]+> infeasible$",
        text, re.M,
    ):
        applicable, acted = 1, 1
    return applicable, acted, seconds


def solve_scip(case, args):
    name, instance, marker = case
    log = args.out / (name + ".log")
    settings = args.out / (name + ".set")
    limit = max(args.time_limit, MIN_TIME_LIMITS["scip"].get(name, 0))
    settings.write_text(f"limits/time = {limit}\nlimits/nodes = {args.node_limit}\n"
                        "limits/memory = 4096\nlp/threads = 1\nparallel/maxnthreads = 1\n")
    command = [str(Path.home() / "agent-tools/solver.sh"), str(math.ceil(limit) + 15),
               str(args.binary), "-s", str(settings)]
    for action in [f"read {args.nl_dir / (instance + '.nl')}", "optimize", "display statistics", "quit"]:
        command += ["-c", action]
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    try:
        with log.open("w") as out:
            result = subprocess.run(command, stdout=out, stderr=subprocess.STDOUT, env=env,
                                    timeout=math.ceil(limit) + 25)
        text = log.read_text()
        applicable, acted, seconds = activity(text, marker)
        status = parse_scip(text)["status"]
        error = bool(re.search(r"ERROR:|Invalid parameter", text))
        passed = result.returncode == 0 and status is not None and not error and acted == 1
        return dict(feature=name, instance=instance, marker=marker, applicable=applicable, acted=acted,
                    seconds=seconds, status=status, exit=result.returncode, passed=passed, log=str(log))
    except (OSError, subprocess.TimeoutExpired) as exc:
        return dict(feature=name, instance=instance, marker=marker, passed=False, error=str(exc), log=str(log))


# Witnesses whose feature budget is a share of the solve's time limit: run them at this limit
# at least, so the check sees the budget a benchmark run gives (chordal-shor uses 10% of the
# limit, capped at 5 s). Discopt's polar pair builds its first relaxation in root OBBT, which runs
# only if more than the root fallback's reserve, min(3 s, 0.3 * limit), is left after two convexity
# classifications of up to 0.2 * limit each. At 10 s, OBBT starts after 5 to 6 s, so a machine at
# about two-thirds speed left it under 3 s and polar pair never built; at 60 s, the limit of its
# decision run, about 50 s are left.
MIN_TIME_LIMITS = {"scip": {"chordal-shor": 60, "location-allocation": 60},
                   "discopt": {"chordal-shor": 60, "location-allocation": 60, "polar-pair-cones": 60}}


def solve_discopt(case, args):
    name, instance, marker = case
    log = args.out / (name + ".log")
    record = args.out / (name + ".json")
    record.unlink(missing_ok=True)
    limit = max(args.time_limit, MIN_TIME_LIMITS["discopt"].get(name, 0))
    command, env, hard = discopt_invocation(args.binary, args.nl_dir / (instance + ".nl"),
                                            limit, record, {"PYTHONUNBUFFERED": "1"})
    command = [str(Path.home() / "agent-tools/solver.sh"), str(hard), *command]
    row = dict(feature=name, instance=instance, marker=marker, passed=False, log=str(log), time_limit=limit)
    exception = args.preemptions.get(name)
    if exception is not None:
        row["preemption"] = exception
    try:
        with log.open("w") as out:
            result = subprocess.run(command, stdout=out, stderr=subprocess.STDOUT,
                                    env=env, cwd=args.out,
                                    timeout=hard + 10)
        output = log.read_text()
        applicable, acted, seconds = activity(output, marker, "discopt")
        row.update(applicable=applicable, acted=acted, seconds=seconds, exit=result.returncode)
        rec = json.loads(record.read_text())
        status = rec.get("status")
        row.update(status=status, error=rec.get("error"),
                   passed=result.returncode == 0 and status not in (None, "error") and acted == 1)
        if exception is not None:
            other_applicable, other_acted, other_seconds = activity(output, exception["marker"], "discopt")
            objective = fnum(rec.get("objective"))
            expected = exception["expected_objective"]
            matches = objective is not None and abs(objective - expected) <= tol(expected)
            row.update(preemptor_applicable=other_applicable,
                       preemptor_acted=other_acted, preemptor_seconds=other_seconds,
                       objective=objective, objective_matches=matches,
                       passed=result.returncode == 0 and applicable is None and status == "optimal"
                       and other_acted == 1 and matches)
            if applicable is not None:
                row["error"] = "stale pre-emption exception: the feature was reached and printed a marker"
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        row["error"] = str(exc)
    return row


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("binary", type=Path, help="SCIP binary, or discopt build's venv/bin/python")
    p.add_argument("--solver", choices=("scip", "discopt"), default="scip")
    p.add_argument("--nl-dir", type=Path, default=DATA / "nl")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--workers", type=int, choices=range(1, 5), default=1)
    p.add_argument("--time-limit", type=float, default=10)
    p.add_argument("--node-limit", type=int, default=100, help="SCIP only (default: 100)")
    args = p.parse_args()
    if not math.isfinite(args.time_limit) or not 0 < args.time_limit <= 60 or args.node_limit < 1:
        p.error("use a positive time limit of at most 60 seconds and a positive node limit")
    # Resolving a venv's Python symlink would bypass its installed packages.
    args.binary = args.binary.absolute()
    args.nl_dir = args.nl_dir.resolve()
    args.out = args.out.resolve()
    if not args.binary.is_file():
        p.error(f"missing {args.solver} executable: {args.binary}")
    try:
        ledger = (ROOT / "report/decisions.csv").read_text()
        selected = cases(ledger, args.solver)
        args.preemptions = discopt_preemptions(ledger, selected) if args.solver == "discopt" else {}
    except ValueError as exc:
        p.error(str(exc))
    absent = [instance for _, instance, _ in selected if not (args.nl_dir / (instance + ".nl")).is_file()]
    if absent:
        p.error("missing activation instances: " + ", ".join(absent))
    args.out.mkdir(parents=True, exist_ok=True)
    solve = solve_discopt if args.solver == "discopt" else solve_scip
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        rows = list(pool.map(lambda case: solve(case, args), selected))
    summary = dict(solver=args.solver, binary=str(args.binary), time_limit=args.time_limit,
                   node_limit=args.node_limit if args.solver == "scip" else None,
                   defaults=True, results=rows)
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    for row in rows:
        print(f"[feature] name={row['feature']} applicable={int(bool(row.get('applicable')))} "
              f"acted={int(row.get('acted') == 1)} seconds={row.get('seconds') or 0:.9f}")
        print(f"{'PASS' if row['passed'] else 'FAIL'} {row['feature']}: {row['instance']} "
              f"({row.get('status') or row.get('error') or 'no result'})")
        if row.get("error") and row.get("status"):
            print(f"  {row['error']}")
        if row.get("preemption"):
            exception = row["preemption"]
            print(f"  pre-empted by {exception['by']} ({exception['date']}): {exception['reason']} "
                  f"acted={row.get('preemptor_acted')}; objective={row.get('objective')}; "
                  f"expected={exception['expected_objective']}; matches={row.get('objective_matches')}")
    failed = [r["feature"] for r in rows if not r["passed"]]
    preempted = sum(r["passed"] and bool(r.get("preemption")) for r in rows)
    print(f"{len(rows) - len(failed)}/{len(rows)} on features passed; documented pre-emptions: {preempted}")
    if failed:
        print("No confirmed activation or pre-emption: " + ", ".join(failed))
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
