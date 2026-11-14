#!/usr/bin/env python3
"""Check one activation witness per SCIP feature whose latest decision is on.

Run through slot.sh, for example:
  ~/agent-tools/slot.sh python3 tools/check_scip_activation.py SCIP_BINARY --out SCRATCH
Only resource limits and single-thread settings override main's defaults. Every
solve uses solver.sh. Logs and summary.json go to the explicit scratch directory.
Activity uses the benchmark's markers/plugin statistics. Integer-energy's native
infeasibility certificate is explicit evidence because plugin change counts omit
cutoffs. The script prints a normalized [feature] marker for each witness.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from bench import DATA, feature_columns, parse_features, parse_scip  # noqa: E402
from tools.metrics import latest_decisions  # noqa: E402

# Witnesses were active in their recorded decision runs. They are checked with
# main defaults, so an earlier feature consuming a witness is a visible failure.
WITNESSES = {
    "binary-aliases": ("ising2_5-300_5555", "binaryaliases"),
    "boolean-lowreach": ("autocorr_bern20-03", "booleanlowreach"),
    "facility-lagrangian": ("supplychainr1_020306", "facility-lagrangian"),
    "finite-fibers": ("gear", "finitefibers"),
    "fractional-homogenization": ("csched1", "fractional-homogenization"),
    "grid-counts": ("graphpart_clique-20", "gridcounts"),
    "integer-energy": ("ball_mk4_10", "integerenergy"),
    "integer-quadratic": ("nvs10", "integerquadratic"),
    "log-space-monomials": ("cvxnonsep_nsig20", "logspace"),
    "nuclear-root-bounds": ("nuclearva", "nuclear"),
    "onehot-rlt": ("color_lab3_3x0", "onehot-rlt"),
    "onehot-transport-floor": ("crossdock_15x7", "onehotfloor"),
    "partition-patterns": ("sonetgr17", "partitionpatterns"),
    "pedigree-lifting": ("pedigree_ex485_2", "pedigreelift"),
    "polar-pair-cones": ("powerflow0009p", "polarpair"),
    "potts-elimination": ("graphpart_2g-0044-1601", "pottselimination"),
    "pump-floors": ("waterno2_01", "pumpfloors"),
    "reflection-rescue": ("autocorr_bern25-19", "reflectionrescue"),
    "shared-service-perspective": ("sssd15-04", "sharedservice"),
    "termwise-convexity": ("chem", "termwiseconvexity"),
    "trim-loss-cells": ("tln2", "trim-loss-cells"),
}


def cases(ledger):
    """Include every current on decision; an unknown witness must not be skipped."""
    names = sorted(r["name"] for r in latest_decisions(ledger, ("on",)) if r["solver"] == "scip")
    missing = set(names) - WITNESSES.keys()
    if missing:
        raise ValueError("add activation witnesses for: " + ", ".join(sorted(missing)))
    return [(name, *WITNESSES[name]) for name in names]


def activity(text, marker):
    rec = parse_scip(text)
    rec["features"] = parse_features(text)
    applicable, acted, seconds = feature_columns(rec, marker)
    if marker == "integerenergy" and re.search(
        r"^integerenergy: exact graph-square certificate proves original and live row <[^\n]+> infeasible$",
        text, re.M,
    ):
        applicable, acted = 1, 1
    return applicable, acted, seconds


def solve(case, args):
    name, instance, marker = case
    log = args.out / (name + ".log")
    settings = args.out / (name + ".set")
    settings.write_text(f"limits/time = {args.time_limit}\nlimits/nodes = {args.node_limit}\n"
                        "limits/memory = 4096\nlp/threads = 1\nparallel/maxnthreads = 1\n")
    command = [str(Path.home() / "agent-tools/solver.sh"), str(math.ceil(args.time_limit) + 15),
               str(args.binary), "-s", str(settings)]
    for action in [f"read {args.nl_dir / (instance + '.nl')}", "optimize", "display statistics", "quit"]:
        command += ["-c", action]
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1")
    try:
        with log.open("w") as out:
            result = subprocess.run(command, stdout=out, stderr=subprocess.STDOUT, env=env,
                                    timeout=math.ceil(args.time_limit) + 25)
        text = log.read_text()
        applicable, acted, seconds = activity(text, marker)
        status = parse_scip(text)["status"]
        error = bool(re.search(r"ERROR:|Invalid parameter", text))
        passed = result.returncode == 0 and status is not None and not error and acted == 1
        return dict(feature=name, instance=instance, marker=marker, applicable=applicable, acted=acted,
                    seconds=seconds, status=status, exit=result.returncode, passed=passed, log=str(log))
    except (OSError, subprocess.TimeoutExpired) as exc:
        return dict(feature=name, instance=instance, marker=marker, passed=False, error=str(exc), log=str(log))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("binary", type=Path)
    p.add_argument("--nl-dir", type=Path, default=DATA / "nl")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--workers", type=int, choices=range(1, 5), default=1)
    p.add_argument("--time-limit", type=float, default=10)
    p.add_argument("--node-limit", type=int, default=100)
    args = p.parse_args()
    if not math.isfinite(args.time_limit) or not 0 < args.time_limit <= 60 or args.node_limit < 1:
        p.error("use a positive time limit of at most 60 seconds and a positive node limit")
    args.binary = args.binary.resolve()
    args.out = args.out.resolve()
    if not args.binary.is_file():
        p.error(f"missing SCIP binary: {args.binary}")
    try:
        selected = cases((ROOT / "report/decisions.csv").read_text())
    except ValueError as exc:
        p.error(str(exc))
    absent = [instance for _, instance, _ in selected if not (args.nl_dir / (instance + ".nl")).is_file()]
    if absent:
        p.error("missing activation instances: " + ", ".join(absent))
    args.out.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        rows = list(pool.map(lambda case: solve(case, args), selected))
    summary = dict(binary=str(args.binary), time_limit=args.time_limit, node_limit=args.node_limit,
                   defaults=True, results=rows)
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    for row in rows:
        print(f"[feature] name={row['feature']} applicable={int(bool(row.get('applicable')))} "
              f"acted={int(row.get('acted') == 1)} seconds={row.get('seconds') or 0:.9f}")
        print(f"{'PASS' if row['passed'] else 'FAIL'} {row['feature']}: {row['instance']} "
              f"({row.get('status') or row.get('error') or 'no result'})")
    failed = [r["feature"] for r in rows if not r["passed"]]
    print(f"{len(rows) - len(failed)}/{len(rows)} on features activated")
    if failed:
        print("No confirmed activation: " + ", ".join(failed))
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
