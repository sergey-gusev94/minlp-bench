#!/usr/bin/env python3
"""Copy the core files of a finished run into report/data/<NAME>/<RUN_ID>/.

    collect.py RUN_ID NAME        (NAME is <solver>-<feature>)
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "sergey-gusev94/minlp-bench"
CORE_FILES = ("summary.json", "instances.csv", "run.json", "report.md")


def collect(run_id, name, report_data=ROOT / "report/data"):
    if not re.fullmatch(r"\d+", run_id) or not re.fullmatch(r"[\w.-]+", name):
        sys.exit("usage: collect.py RUN_ID NAME")
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["gh", "run", "download", run_id, "-R", REPO, "-n", f"bench-{run_id}", "-D", tmp], check=True)
        missing = [f for f in CORE_FILES if not (Path(tmp) / f).exists()]
        if missing:
            sys.exit(f"run {run_id}: the artifact lacks {', '.join(missing)}")
        target = Path(report_data) / name / run_id
        target.mkdir(parents=True, exist_ok=True)
        for f in CORE_FILES:
            shutil.copy(Path(tmp) / f, target / f)
    print(f"copied {len(CORE_FILES)} files to {target}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    collect(sys.argv[1], sys.argv[2])
