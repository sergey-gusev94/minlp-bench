"""Link the labelled results in Supplements A and B to the proofs in Supplement C.

Run after compiling A and B. Each verification note provides both an overview
and the statement-level entries. The link text and destinations come from
the compiled LaTeX labels and the lines declaring the Lean theorems.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
from tools.tables import strip_comments, tex  # noqa: E402

STATEMENT = re.compile(r"\\begin\{(theorem|proposition|corollary|lemma)\}(.*?)\\end\{\1\}", re.S)
CLAIM = re.compile(r"\\leanclaim\s*\{([^{}]+)\}")
REFERENCE = re.compile(r"\\leanref\s*\{(\w+)\}\s*\{([^{}]+)\}")
# Use the hyperref destination. The page recorded by TeX can precede the
# statement when a theorem heading moves to the next page.
LABEL = re.compile(r"^\\newlabel\{([^{}]+)\}\{\{([^{}]+)\}\{\d+\}\{.*\}\{([^{}]+)\}\{\}\}$", re.M)


def statements(location):
    """Every numbered result, in chapter order, including its appendix."""
    result = {}
    paths = (location / "method.tex", location / "details.tex") if location.is_dir() else (location,)
    for path in paths:
        if path.exists():
            for kind, body in STATEMENT.findall(strip_comments(path.read_text())):
                label = re.search(r"\\label\{([^{}]+)\}", body)
                if not label or label[1] in result:
                    raise ValueError(f"{path}: missing or repeated {kind} label")
                result[label[1]] = kind.capitalize()
    return result


def declarations(directory):
    """Index theorem declarations in the public Lean source files by line."""
    pattern = re.compile(r"^\s*(?:@\[.*?\]\s*)?(?:public\s+)?(?:theorem|lemma)\s+([\w'.]+)")
    lines = {}
    for path in directory.glob("*.lean"):
        for n, line in enumerate(path.read_text().splitlines(), 1):
            match = pattern.match(line)
            if match:
                lines.setdefault((path.stem, match[1]), []).append(n)
    return lines


def source_line(path, source, module, name):
    lines = source.get((module, name), [])
    if len(lines) != 1:
        raise ValueError(f"{path}: expected a unique declaration of {module}.{name}, found {lines}")
    return lines[0]


def check_links(notes, source, compiled):
    """Check that each link opens the named public theorem in the built library."""
    locations = {}
    for record in compiled.splitlines():
        module, line, name = record.split("\t")
        locations.setdefault((module.removeprefix("Minlp."), int(line)), []).append(name)
    checked = set()
    for path in notes:
        text = strip_comments(path.read_text())
        for entry in re.split(r"\\lean(?:claim|extra)\s*\{", text)[1:]:
            if not REFERENCE.search(entry):
                raise ValueError(f"{path}: no theorem link for {entry.split('}', 1)[0]}")
        for module, name in REFERENCE.findall(text):
            line = source_line(path, source, module, name)
            names = locations.get((module, line), [])
            matches = [n for n in names if n == name or n.endswith("." + name)]
            if len(matches) != 1:
                raise ValueError(f"{path}: no unique public theorem {name} at {module}.lean:{line}")
            checked.add(matches[0])
    return len(checked)


def check_lean(root):
    formal = root / "formal"
    result = subprocess.run(["lake", "env", "lean", "-j1", "-DwarningAsError=true", "ProofLinks.lean"],
                            cwd=formal, stdout=subprocess.PIPE, text=True)
    if result.returncode:
        raise SystemExit(result.stdout or "Lean failed to load the proof library.")
    report = root / "report"
    notes = [report / "chapters/numerical-safety-lean.tex"]
    for volume in ("topics", "theory"):
        notes.extend(p.with_name("lean.tex") for p in (report / volume).glob("*/meta.json"))
    count = check_links(notes, declarations(formal / "Minlp"), result.stdout)
    print(f"Checked links to {count} distinct public theorems in {len(notes)} verification notes.")


def chapter(location, labels, source):
    if location.is_dir():
        slug = location.name
        path = location / "lean.tex"
        key = f"ch:{slug}"
        title = tex(json.loads((location / "meta.json").read_text())["title"])
    else:
        slug = location.stem
        path = location.with_name(f"{slug}-lean.tex")
        key = f"sec:{slug}"
        title = "Numerical safety of published results"
    entry = strip_comments(path.read_text())
    results = statements(location)
    if entry.count(r"\leanref") != len(REFERENCE.findall(entry)):
        raise ValueError(f"{path}: malformed Lean reference")
    if (entry.count(r"\leanoverview") != 1 or entry.count(r"\leanclaim") != len(results)
            or CLAIM.findall(entry) != list(results)):
        raise ValueError(f"{path}: expected one overview and these claims in order: {', '.join(results)}")

    def link(match):
        module, name = match.groups()
        line = source_line(path, source, module, name)
        visible = tex(name).replace(r"\_", r"\_\allowbreak{}").replace(".", r".\allowbreak{}")
        return rf"\proofsource{{{module}}}{{{line}}}{{{visible}}}"

    def statement(match):
        key = match[1]
        number, destination = labels[key]
        return rf"\leanclaim{{\sourcelink{{{destination}}}{{{results[key]}~{number}}}}}"

    number, destination = labels[key]
    heading = rf"\proofchapter{{{slug}}}{{{number}}}{{{destination}}}{{{title}}}"
    return heading + "\n" + CLAIM.sub(statement, REFERENCE.sub(link, entry))


def generate(root):
    report = root / "report"
    source = declarations(root / "formal" / "Minlp")
    output = ["% Generated by tools/proof_index.py."]
    counts = [output[0]]
    for folder, document, letter, title in (("topics", "main", "A", "Measured methods"),
                                             ("theory", "theory", "B", "Unmeasured theory")):
        aux = (report / "build" / f"{document}.aux").read_text()
        labels = {key: (number, dest) for key, number, dest in LABEL.findall(aux)}
        output.append(rf"\proofcatalogue{{{letter}}}{{{letter.lower()}}}{{{title}}}")
        if document == "main":
            safety = chapter(report / "chapters/numerical-safety.tex", labels, source)
            output.append(safety)
            n_safety = safety.count(r"\leanclaim{")
            counts.append(rf"\newcommand{{\safetyResults}}{{{n_safety}}}")
        folders = [p.parent for p in (report / folder).glob("*/meta.json")]
        results = 0
        for path in sorted(folders, key=lambda p: int(labels[f"ch:{p.name}"][0])):
            entry = chapter(path, labels, source)
            output.append(entry)
            results += entry.count(r"\leanclaim{")
        counts.append(rf"\newcommand{{\topicCount{letter}}}{{{len(folders)}}}")
        counts.append(rf"\newcommand{{\resultCount{letter}}}{{{results}}}")
    (report / "generated" / "verification-counts.tex").write_text("\n".join(counts) + "\n")
    (report / "generated" / "verification.tex").write_text("\n\n".join(output) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-lean", action="store_true",
                        help="check the links against a built Lean library instead of writing the catalogue")
    if parser.parse_args().check_lean:
        check_lean(ROOT)
    else:
        generate(ROOT)
