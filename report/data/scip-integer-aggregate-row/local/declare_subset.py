"""Declare a structural superset from NL headers without solving models."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
FULL = Path("/home/sgusev/repo/minlp-bench/sets/full.txt")
NL = Path("/home/sgusev/minlp-bench-data/minlplib/nl")

def integers(raw):
    return [int(value) for value in raw.decode("ascii").split("#", 1)[0].split()]

selected = []
headers = {}
for name in FULL.read_text().splitlines():
    if not name or name.startswith("#"):
        continue
    with (NL / (name + ".nl")).open("rb") as stream:
        lines = [stream.readline() for _ in range(10)]
    # Standard NL header line 3: nonlinear constraints, nonlinear objectives.
    # Line 7: binary, integer and nonlinear integer coordinate counts.
    nonlinear_rows = integers(lines[2])[0]
    discrete_counts = integers(lines[6])
    if nonlinear_rows > 0 and sum(discrete_counts) > 0:
        selected.append(name)
        headers[name] = {"nonlinear_constraints": nonlinear_rows,
                         "discrete_counts": discrete_counts,
                         "header_sha256": hashlib.sha256(b"".join(lines)).hexdigest()}

(HERE / "affected.txt").write_text("\n".join(selected) + "\n")
summary = {
    "definition": "NL header nonlinear-constraint count > 0 and sum of declared discrete-coordinate counts > 0; includes all recognizer refusals and overhead within that structural family.",
    "affected_count": len(selected),
    "full_count": len(FULL.read_text().splitlines()),
    "header_candidates": len(selected),
    "header_excluded": len(FULL.read_text().splitlines()) - len(selected),
    "affected": selected,
    "headers": headers,
    "full_list_sha256": hashlib.sha256(FULL.read_bytes()).hexdigest(),
    "declaration_script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "inspection_only": True,
    "optimization_performed": False,
}
if (HERE / "source-census.tsv").exists():
    rows = [line.split("\t") for line in (HERE / "source-census.tsv").read_text().splitlines()]
    summary["source_counts"] = {status: sum(row[1] == status for row in rows)
                                for status in sorted({row[1] for row in rows})}
    summary["source_admissions"] = [row[0] for row in rows if row[1] == "eligible"]
    summary["source_admission_count"] = len(summary["source_admissions"])
    summary["source_inspection_scope"] = "Just-transformed rows, not an exhaustive runtime activation claim. The source-only helper omits the production stop query because it runs before solving; source/arithmetic caps are unchanged."
    summary["read_errors"] = [row for row in rows if row[1] == "read-error"]
(HERE / "affected.json").write_text(json.dumps(summary, indent=2) + "\n")
print("Declared", len(selected), "header-structural instances before the decision run")
