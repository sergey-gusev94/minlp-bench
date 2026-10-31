#!/usr/bin/env python3
"""Read-only cross-check against the retained old parser and a DSU rank count.

This is an author check, not an independent agent review. No solver imports.
"""
from collections import defaultdict
import importlib.util
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("fit", HERE/"check_structure.py")
fit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fit)
sys.path.insert(0, str(fit.ROOT/"research-20260922/scouting/minlplib-open-data"))
import osil  # retained standard-library reader; no solver or instance module


def rank(edges, nodes=()):
    parent = {}

    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for v in nodes:
        find(v)
    cycles = 0
    for a, b in edges:
        x, y = find(a), find(b)
        if x == y:
            cycles += 1
        else:
            parent[x] = y
    return cycles


for rel in fit.INPUTS:
    path = fit.ROOT/rel
    a, b = fit.read(path), osil.read(str(path))
    assert a["names"] == b["names"] and a["types"] == b["vt"]
    assert all((float(l), float(u)) == (bl, bu) for (l, u), bl, bu in zip(a["bounds"], b["lb"], b["ub"]))
    assert {v: float(c) for v, c in a["obj"].items()} == {v: c for v, c in b["rows"][-1]["lin"].items() if c}
    pairs, edges = set(), []
    for i, r in enumerate(a["rows"]):
        t = b["rows"][i]
        assert {v: float(c) for v, c in r["lin"].items()} == {v: c for v, c in t["lin"].items() if c}
        assert float(r["lo"].replace("INF", "inf")) == t["lb"]
        assert float(r["hi"].replace("INF", "inf")) == t["ub"]
        q = defaultdict(float)
        for v, w, c in t["quad"]:
            q[tuple(sorted((v, w)))] += c
        assert {p: float(c) for p, c in r["quad"].items()} == {p: c for p, c in q.items() if c}
        for p in q:
            pairs.add(p)
            edges.append((("row", i), ("product", p)))
    # Compare only counts here: native mapping checks are in the main checker.
    raw = rank(edges, (("product", p) for p in pairs))
    assert raw == (45 if a["name"] == "genpooling_lee2" else 0)
    if a["name"] != "genpooling_lee2":
        defs = fit.path_definitions(a)
        W = set(defs)
        e = [(("row", i), ("path", w)) for i, r in enumerate(a["rows"])
             if not r["quad"] for w in r["lin"] if w in W]
        expected = {"pooling_sppa0pq": 8151, "pooling_sppa5pq": 24762,
                    "pooling_sppb0pq": 40720, "pooling_sppc0pq": 116954,
                    "pooling_adhya2pq": 116, "pooling_adhya2stp": 116}
        # STP's extra two-edge equality/product branches are trees attached at
        # one path coordinate; they add no cycle. W is retained recourse there.
        assert rank(e, (("path", w) for w in W)) == expected[a["name"]]
    print("PASS retained-parser and independent DSU rank:", Path(rel).name)
