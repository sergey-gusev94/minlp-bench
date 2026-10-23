"""Generate the test sets from MINLPLib metadata (fixed seed).

full:  every instance available as .nl.
dev:   200 instances with a known feasible value and bound, at most 1000
       variables and at most 2 per family. Chosen round-robin from four
       strata (integer or continuous, convex or not), so each stratum is
       represented equally rather than by its share of the library.
smoke: 50 instances from dev with at most 100 variables, 1 per family,
       chosen the same way.

A family is the instance name with digit runs replaced, e.g. nvs01 -> nvs#.
"""
import csv
import os
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = Path(os.environ.get("BENCH_HOME", Path.home() / "minlp-bench-data")) / "minlplib"


def pick(rows, size, per_family, rng):
    strata = defaultdict(list)
    for r in rows:
        integer = int(r["nbinvars"]) + int(r["nintvars"]) > 0
        strata[(integer, r["convex"] == "True")].append(r)
    for s in strata.values():
        rng.shuffle(s)
    chosen, families = [], Counter()
    keys = sorted(strata)
    while len(chosen) < size and any(strata.values()):
        for k in keys:
            while strata[k]:
                r = strata[k].pop()
                fam = re.sub(r"\d+", "#", r["name"])
                if families[fam] < per_family:
                    families[fam] += 1
                    chosen.append(r)
                    break
            if len(chosen) == size:
                break
    return sorted(r["name"] for r in chosen)


def main():
    have = {p.stem for p in (DATA / "nl").glob("*.nl")}
    with open(DATA / "instancedata.csv") as f:
        rows = [r for r in csv.DictReader(f, delimiter=";") if r["name"] in have]
    rows.sort(key=lambda r: r["name"])
    checkable = [r for r in rows if r["primalbound"] and r["dualbound"] and int(r["nvars"]) <= 1000]
    dev = pick(checkable, 200, 2, random.Random(2026))
    small = [r for r in checkable if r["name"] in set(dev) and int(r["nvars"]) <= 100]
    smoke = pick(small, 50, 1, random.Random(2026))
    for name, names in (("full", [r["name"] for r in rows]), ("dev", dev), ("smoke", smoke)):
        (HERE / f"{name}.txt").write_text("\n".join(names) + "\n")
        print(name, len(names))


if __name__ == "__main__":
    main()
