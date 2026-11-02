#!/usr/bin/env python3
"""Check the tracked files: size, what is under report/data/, no build products.

    check_repo.py [--warn-only]
"""
import fnmatch
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 5 * 1024 * 1024
RUN_FILE = re.compile(r"report/data/[^/]+/\d+/(summary\.json|instances\.csv|run\.json|report\.md)")
BUILD_PRODUCTS = ("*.aux", "*.log", "*.toc", "*.out", "*.fls", "*.fdb_latexmk", "*.synctex.gz")


def problems(root=ROOT):
    """One line per problem with a tracked file."""
    tracked = subprocess.run(["git", "-C", str(root), "ls-files", "-z"], check=True,
                             capture_output=True).stdout.decode().split("\0")
    found = []
    for path in filter(None, tracked):
        full = os.path.join(root, path)
        if os.path.isfile(full) and os.path.getsize(full) > MAX_BYTES:
            found.append(f"{path}: larger than 5 MB")
        if path.startswith("report/data/") and not RUN_FILE.fullmatch(path):
            found.append(f"{path}: not a core run file")
        if any(fnmatch.fnmatch(os.path.basename(path), pattern) for pattern in BUILD_PRODUCTS) \
                or path.startswith("report/build/") or (path.startswith("report/") and path.endswith(".pdf")):
            found.append(f"{path}: build product")
    return found


def main():
    found = problems()
    for line in found[:50]:
        print(line)
    if len(found) > 50:
        print(f"... and {len(found) - 50} more")
    print(f"{len(found)} problems")
    if found and "--warn-only" not in sys.argv[1:]:
        sys.exit(1)


if __name__ == "__main__":
    main()
