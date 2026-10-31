"""al_compare.py OFF_DIR ON_DIR : AL-specific paired comparison of two panel runs.

Prints solved/WRONG counts, node counts on common solves (from tree/nodes),
shifted geometric mean time, flips, and the tree/al_* counters. Exits non-zero
when no record carries AL counters (the ON arm never ran the AL path).
"""
import glob
import json
import math
import os
import sys
from collections import Counter

sys.path.insert(0, "/home/sgusev/repo/minlp-notes/research-20261009-broad/bench")
from analyze import classify  # noqa: E402


def load(d):
    out = {}
    for f in glob.glob(d + "/*.json"):
        if f.endswith(".req.json"):
            continue
        r = json.load(open(f))
        out[r["name"]] = r
    return out


def nodes(r):
    v = (r.get("stats") or {}).get("tree/nodes")
    return None if v is None else int(v)


def t(r):
    return r.get("solve_time") or r.get("process_time") or 0.0


def sgm(ts, s=1.0):
    return math.exp(sum(math.log(x + s) for x in ts) / len(ts)) - s


a, b = load(sys.argv[1]), load(sys.argv[2])
names = sorted(set(a) & set(b))
ca, cb = Counter(), Counter()
for n in names:
    ca[classify(a[n])] += 1
    cb[classify(b[n])] += 1
print(f"paired {len(names)}  OFF {dict(ca)}  ON {dict(cb)}")
wrong = [n for n in names if "WRONG" in (classify(a[n]), classify(b[n]))]
print("WRONG:", wrong)
flips = [(n, classify(a[n]), classify(b[n]), round(t(a[n]), 1), round(t(b[n]), 1))
         for n in names if classify(a[n]) != classify(b[n])]
print("flips:", flips)
both = [n for n in names if classify(a[n]) == "solved" == classify(b[n])]
ta, tb = [t(a[n]) for n in both], [t(b[n]) for n in both]
print(f"common solves {len(both)}: sgm(1s) OFF {sgm(ta):.3f}s ON {sgm(tb):.3f}s "
      f"ratio {sgm(tb) / sgm(ta):.3f}; total {sum(ta):.0f}s vs {sum(tb):.0f}s")
nb = [(n, nodes(a[n]), nodes(b[n])) for n in both if nodes(a[n]) and nodes(b[n])]
if nb:
    tot_a = sum(x[1] for x in nb)
    tot_b = sum(x[2] for x in nb)
    fewer = [x for x in nb if x[2] < x[1]]
    more = [x for x in nb if x[2] > x[1]]
    print(f"node counts on {len(nb)} common native solves: total {tot_a} -> {tot_b}; "
          f"sgm {sgm([x[1] for x in nb]):.1f} -> {sgm([x[2] for x in nb]):.1f}; "
          f"fewer {len(fewer)}, more {len(more)}, equal {len(nb) - len(fewer) - len(more)}")
    print("  largest reductions:", sorted(fewer, key=lambda x: x[2] / x[1])[:10])
    print("  largest increases:", sorted(more, key=lambda x: -x[2] / x[1])[:10])
keys = ["attempts", "certified", "node_attempts", "node_certified", "node_certified_kkt",
        "region_attempts", "region_certified", "improved", "fathoms", "cache_fathoms",
        "declined", "time_s"]
tot = Counter()
with_al = 0
rows = []
for n in names:
    st = b[n].get("stats") or {}
    if "tree/al_attempts" not in st:
        continue
    with_al += 1
    for k in keys:
        tot[k] += float(st.get(f"tree/al_{k}", 0.0))
    rows.append((n, int(st["tree/al_attempts"]), int(st["tree/al_certified"]),
                 int(st["tree/al_fathoms"]), round(float(st["tree/al_time_s"]), 3),
                 nodes(a[n]), nodes(b[n])))
print(f"ON records with AL counters: {with_al}")
print("AL totals:", {k: round(v, 3) for k, v in tot.items()})
print("instances with AL fathoms (name, attempts, certified, fathoms, al_time_s, nodes off, nodes on):")
for r in sorted(rows, key=lambda r: -r[3]):
    if r[3] > 0:
        print("  ", r)
cert_only = [r for r in rows if r[2] > 0 and r[3] == 0]
print(f"instances certified but no fathom: {len(cert_only)}")
print("top AL time:", sorted(rows, key=lambda r: -r[4])[:8])
if with_al == 0:
    sys.exit("no AL counters in the ON arm: the probe did not fire")

WATCH = ["pooling_adhya1pq", "pooling_adhya2pq", "pooling_adhya3pq", "pooling_adhya2tp",
         "pooling_adhya4tp", "st_m1", "st_qpc-m3a", "st_rv2", "st_rv3", "st_rv7", "st_rv8",
         "st_rv9", "st_fp7a", "st_fp7b", "st_fp7c", "st_fp7d", "st_fp7e", "ex2_1_9", "nvs17",
         "pooling_adhya1stp", "pooling_adhya2stp", "house", "bayes2_20", "bayes2_30",
         "ex8_4_4", "ex8_4_5", "ex8_4_6", "tanksize", "nous2", "hydro", "fuel"]
print("\nwatch list (name: class off/on, nodes off/on, time off/on, AL att/cert/node_cert/region_cert/fathoms/time):")
for n in WATCH:
    if n not in a or n not in b:
        print(f"  {n}: not in panel")
        continue
    st = b[n].get("stats") or {}
    al = "/".join(str(round(float(st.get(f"tree/al_{k}", 0)), 3)) for k in
                  ("attempts", "certified", "node_certified", "region_certified", "fathoms", "time_s"))
    print(f"  {n}: {classify(a[n])}/{classify(b[n])} nodes {nodes(a[n])}/{nodes(b[n])} "
          f"t {t(a[n]):.1f}/{t(b[n]):.1f} AL {al if 'tree/al_attempts' in st else 'none'}")
