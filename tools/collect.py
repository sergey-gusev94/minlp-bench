#!/usr/bin/env python3
"""Copy the core files of a finished run into report/data/<NAME>/<RUN_ID>/.

    collect.py RUN_ID NAME [--solutions]        (NAME is <solver>-<feature>)

With --solutions, also copies any MINLPLib-bar (`zero_fp` or `minlplib`) improved
MINLPLib `.sol` + `.meta.json` files from `notable_solutions/` in the run artifact
into `report/solutions/`.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "sergey-gusev94/minlp-bench"
CORE_FILES = ("summary.json", "instances.csv", "run.json", "report.md")
KEEP_TIERS = ("zero_fp", "minlplib")
MAX_SOL_BYTES = 5 * 1024 * 1024  # matches tools/check_repo.py's 5 MB limit


def _is_plain_name(value):
    return (isinstance(value, str)
            and bool(re.fullmatch(r"[\w.-]+", value))
            and value not in (".", "..")
            and ".." not in value)


def collect_notable_solutions(src_dir, run_id, solutions_dir=ROOT / "report/solutions"):
    """Copy verified (`zero_fp` or `minlplib`) improved MINLPLib solutions from `notable_solutions/`."""
    src_dir = Path(src_dir)
    if not src_dir.is_dir():
        return []
    src_resolved = src_dir.resolve()
    copied = []
    solutions_dir = Path(solutions_dir)
    for meta_path in sorted(src_dir.glob("*.meta.json")):
        meta = json.loads(meta_path.read_text())
        if meta.get("tier") not in KEEP_TIERS:
            continue
        reasons = meta.get("reasons") or []
        if "improves_primalbound" not in reasons and "unverified_optimal" not in reasons:
            continue
        instance = meta.get("instance")
        arm = meta.get("arm")
        solver = meta.get("solver") or "solver"
        sol_name = meta.get("minlplib_sol")
        if not all(_is_plain_name(v) for v in (instance, arm, solver, sol_name)):
            print(f"skipping {meta_path.name}: invalid metadata filename field", file=sys.stderr)
            continue
        src_sol = src_dir / sol_name
        if not src_sol.is_file() or src_sol.resolve().parent != src_resolved:
            print(f"skipping {meta_path.name}: solution file missing or outside source directory", file=sys.stderr)
            continue
        if src_sol.stat().st_size > MAX_SOL_BYTES:
            print(f"skipping {sol_name}: exceeds 5 MB repository limit", file=sys.stderr)
            continue
        solutions_dir.mkdir(parents=True, exist_ok=True)
        stem = f"{instance}.{solver}.{run_id}.{arm}"
        dst_sol = solutions_dir / f"{stem}.sol"
        dst_meta = solutions_dir / f"{stem}.meta.json"
        shutil.copy(src_sol, dst_sol)
        meta["run_id"] = str(run_id)
        meta["minlplib_sol"] = dst_sol.name
        dst_meta.write_text(json.dumps(meta, indent=2) + "\n")
        copied.append(dst_sol)
    return copied


def collect(run_id, name, report_data=ROOT / "report/data", with_solutions=False,
            solutions_dir=ROOT / "report/solutions"):
    if not re.fullmatch(r"\d+", run_id) or not re.fullmatch(r"[\w.-]+", name):
        sys.exit("usage: collect.py RUN_ID NAME [--solutions]")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["gh", "run", "download", run_id, "-R", REPO, "-n", f"bench-{run_id}", "-D", tmp], check=True)
        missing = [f for f in CORE_FILES if not (Path(tmp) / f).exists()]
        if missing:
            sys.exit(f"run {run_id}: the artifact lacks {', '.join(missing)}")
        target = Path(report_data) / name / run_id
        target.mkdir(parents=True, exist_ok=True)
        for f in CORE_FILES:
            shutil.copy(Path(tmp) / f, target / f)
        copied_sols = []
        if with_solutions:
            copied_sols = collect_notable_solutions(Path(tmp) / "notable_solutions", run_id, solutions_dir)
    msg = f"copied {len(CORE_FILES)} files to {target}"
    if with_solutions:
        msg += f" and {len(copied_sols)} solution(s) to {solutions_dir}"
    print(msg)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("run_id")
    ap.add_argument("name")
    ap.add_argument("--solutions", action="store_true",
                    help="also copy verified (zero_fp/minlplib) improved MINLPLib .sol files into report/solutions/")
    a = ap.parse_args()
    collect(a.run_id, a.name, with_solutions=a.solutions)


if __name__ == "__main__":
    main()
