"""Run deterministic feature-off checks and exact-option target activations."""
from pathlib import Path
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent
BASE = Path("/home/sgusev/build-scip/fix-244-245/release/build/bin/scip")
CAND = Path("/home/sgusev/build-scip/minlp-campaign-20261027/integer-aggregate-row/bin/scip")
NL = Path("/home/sgusev/minlp-bench-data/minlplib/nl")
common = "lp/threads=1\nparallel/maxnthreads=1\nlimits/nodes=1\nlimits/time=1000\n"
for label, option in [("base", ""), ("off", "presolving/integeraggrow/enabled=FALSE\n"),
                      ("on", "presolving/integeraggrow/enabled=TRUE\n")]:
    (ROOT / (label + ".set")).write_text(common + option)
(ROOT / "complete.set").write_text(common.replace("limits/nodes=1\n", "limits/nodes=100000\n")
                                    + "presolving/integeraggrow/enabled=TRUE\n")

def run(binary, settings, path, tag):
    command = [str(binary), "-s", str(ROOT / (settings + ".set")),
               "-c", "read " + str(path), "-c", "optimize", "-c", "display statistics", "-c", "quit"]
    result = subprocess.run(command, text=True, capture_output=True, timeout=180)
    text = result.stdout + result.stderr
    (ROOT / (tag + ".log")).write_text(text)
    if result.returncode or "ERROR:" in text:
        raise RuntimeError(tag)
    fields = {}
    for key, pattern in [("status", r"^SCIP Status\s*:\s*(.*)$"),
                         ("objective", r"^Primal Bound\s*:\s*(\S+)"),
                         ("bound", r"^Dual Bound\s*:\s*(\S+)"),
                         ("nodes", r"^Solving Nodes\s*:\s*(.*)$")]:
        fields[key] = re.findall(pattern, text, re.M)[0]
    fields["lp_iterations"] = {}
    inside = False
    for line in text.splitlines():
        if line.startswith("LP                 :"):
            inside = True
        elif inside and not line.startswith(" "):
            inside = False
        if inside and ":" in line:
            name, values = line.split(":", 1)
            pieces = values.split()
            if len(pieces) >= 3 and pieces[2].isdigit():
                fields["lp_iterations"][name.strip()] = int(pieces[2])
    feature = re.findall(r"^  integeraggrow\s*:(.*)$", text, re.M)
    return fields, feature, command

output = {"cand_opts": "presolving/integeraggrow/enabled=TRUE", "offcheck": {}, "activation": {}}
for name in ["nvs04", "gear", "autocorr_bern20-03", "nvs09"]:
    arms = {}
    for label, binary, setting in [("base1", BASE, "base"), ("base2", BASE, "base"),
                                    ("cand1", CAND, "off"), ("cand2", CAND, "off")]:
        fields, _, command = run(binary, setting, NL / (name + ".nl"), "offcheck-" + name + "-" + label)
        arms[label] = {"fields": fields, "command": command}
    values = [arm["fields"] for arm in arms.values()]
    assert all(value == values[0] for value in values), (name, values)
    output["offcheck"][name] = arms
for name, reference in json.loads((ROOT / "targets/references.json").read_text()).items():
    fields, feature, command = run(CAND, "complete", ROOT / "targets" / (name + ".nl"), name + "-on")
    assert "optimal solution found" in fields["status"]
    assert float(fields["objective"]) == reference["expected_objective"]
    assert feature and int(feature[0].split()[9]) > 0, (name, feature)
    output["activation"][name] = {"fields": fields, "presolver_statistics": feature, "command": command}
(ROOT / "local-results.json").write_text(json.dumps(output, indent=2) + "\n")
print("Offcheck:4 instances,4 arms each identical;3 targets activate and attain exact DP references")
