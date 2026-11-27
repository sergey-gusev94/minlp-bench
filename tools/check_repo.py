#!/usr/bin/env python3
"""Check the tracked files: size, what is under report/data/, no build products, and the prose of
topic chapters in the new layout and of the entries of unmeasured theory.

    check_repo.py [--warn-only]
"""
import fnmatch
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from tools.tables import CLASSIFICATION_TEXT, new_layout, strip_comments  # noqa: E402

MAX_BYTES = 5 * 1024 * 1024
RUN_FILE = re.compile(r"report/data/[^/]+/\d+/(summary\.json|instances\.csv|run\.json|report\.md)")
BUILD_PRODUCTS = ("*.aux", "*.log", "*.toc", "*.out", "*.fls", "*.fdb_latexmk", "*.synctex.gz")
ENTRY_FILE = re.compile(r"report/(topics|theory)/([^/]+)/(meta\.json|.+\.tex)")
# What the hand-written files of a topic in the new layout or of a theory entry must not contain (report/README.md).
PROSE = ((re.compile(r"\b(?=[0-9a-f]*[a-f])(?=[0-9a-f]*[0-9])[0-9a-f]{7,}\b"), "a commit-like hexadecimal string"),
         (re.compile(r"PR[\s~]*\\?#|pull/"), "a pull request reference"),
         (re.compile(r"[\w.-]+/[\w./-]*\.[A-Za-z][A-Za-z0-9]{0,7}\b"), "a file path"),
         (re.compile(r"Phase[\s~]+[0-9]"), "a phase number"),
         (re.compile("---|\u2014"), "an em dash"),
         (re.compile(r"this\s+is\s+a\s+new\s+topic|first\s+version|does\s+not\s+claim", re.IGNORECASE),
          "a phrase about the project"),
         (re.compile(r"\\section(?![a-zA-Z])"), "a \\section heading, which the generator writes"))
# Commands whose first argument is an address or a file name, not prose.
MARKUP = re.compile(r"\\(?:url|href|includegraphics\*?|input|include)[ \t]*(?:\[[^\]\n]*\])?[ \t]*\{[^}\n]*\}")


def prose_problems(path, text):
    """One line per pattern of PROSE found outside comments and the arguments of MARKUP, with its line number."""
    return pattern_problems(path, strip_comments(MARKUP.sub("", text)))


def pattern_problems(path, text):
    """One line per pattern of PROSE found in the text, with its line number."""
    found = {(text.count("\n", 0, match.start()) + 1, what) for pattern, what in PROSE for match in pattern.finditer(text)}
    return [f"{path}:{number}: {what}" for number, what in sorted(found)]


def meta_problems(path, text):
    """The prose problems of the classification's text fields in a meta.json."""
    c = json.loads(text).get("classification") or {}
    return [line for key in CLASSIFICATION_TEXT if isinstance(c.get(key), str)
            for line in pattern_problems(f"{path}, {key}", c[key])]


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
        entry = ENTRY_FILE.fullmatch(path)
        if entry and (entry.group(1) == "theory" or new_layout(Path(root, "report/topics", entry.group(2)))):
            check = meta_problems if entry.group(3) == "meta.json" else prose_problems
            found += check(path, Path(full).read_text())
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
