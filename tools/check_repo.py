#!/usr/bin/env python3
"""Check the tracked files: size, what is under report/data/, no build products, and the prose of
topic chapters in the new layout.

    check_repo.py [--warn-only]
"""
import fnmatch
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools.tables import HAND_WRITTEN, new_layout  # noqa: E402

MAX_BYTES = 5 * 1024 * 1024
RUN_FILE = re.compile(r"report/data/[^/]+/\d+/(summary\.json|instances\.csv|run\.json|report\.md)")
BUILD_PRODUCTS = ("*.aux", "*.log", "*.toc", "*.out", "*.fls", "*.fdb_latexmk", "*.synctex.gz")
TOPIC_FILE = re.compile(r"report/topics/([^/]+)/([^/]+)\.tex")
# What the hand-written files of a topic in the new layout must not contain (report/README.md).
PROSE = ((re.compile(r"\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*[0-9])[0-9a-f]{7,}\b"), "a commit-like hexadecimal string"),
         (re.compile(r"PR\s*\\?#|pull/"), "a pull request reference"),
         (re.compile(r"[\w.-]+/[\w./-]*\.[A-Za-z][A-Za-z0-9]{0,4}\b"), "a file path"),
         (re.compile(r"Phase[ ~][0-9]"), "a phase number"),
         (re.compile("---|\u2014"), "an em dash"),
         (re.compile(r"this is a new topic|first version|does not claim", re.IGNORECASE), "a phrase about the project"))


def prose_problems(path, text):
    """One line per pattern of PROSE found outside comments."""
    found = []
    for number, line in enumerate(text.splitlines(), 1):
        line = re.sub(r"(?<!\\)%.*", "", line)
        found += [f"{path}:{number}: {what}" for pattern, what in PROSE if pattern.search(line)]
    return found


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
        topic_file = TOPIC_FILE.fullmatch(path)
        if topic_file and topic_file.group(2) in HAND_WRITTEN and new_layout(Path(root, "report/topics", topic_file.group(1))):
            found += prose_problems(path, Path(full).read_text())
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
