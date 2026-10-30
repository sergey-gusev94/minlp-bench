#!/usr/bin/env python3
"""Bounded static audit of seven named retained OSiL files; standard library only.

No optimization, point evaluation, generated relaxation, or general frontend.
All indices in the output are zero-based OSiL indices. See RESULTS.md for
the deliberately different fixed-input projections.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SPP = "research-20260922/pooling-multiattribute/code/spp_data/"
CAM = "research-20261002-convexification/experiments/campaign-v1/"
INPUTS = [SPP + f"pooling_spp{x}pq.osil" for x in ("a0", "a5", "b0", "c0")]
INPUTS += [CAM + "snapshot/original-osil/" + x + ".osil" for x in
           ("pooling_adhya2pq", "pooling_adhya2stp", "genpooling_lee2")]
NS = "{os.optimizationservices.org}"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    """Exact decimal coefficients, only the explicit schema used by these files."""
    root = ET.parse(path).getroot()
    d = root.find(NS + "instanceData")
    allowed = {"variables", "objectives", "constraints",
               "linearConstraintCoefficients", "quadraticCoefficients"}
    assert {e.tag.removeprefix(NS) for e in d} <= allowed, "unsupported section"
    vs = d.find(NS + "variables")
    cs = d.find(NS + "constraints")
    assert len(vs) == int(vs.get("numberOfVariables"))
    assert len(cs) == int(cs.get("numberOfConstraints"))
    bounds = [(F(v.get("lb", "0")), F(v.get("ub", "1" if v.get("type") == "B" else "INF"))) for v in vs]
    rows = [dict(name=c.get("name"), lo=c.get("lb", "-INF"),
                 hi=c.get("ub", "INF"), lin=defaultdict(F), quad=defaultdict(F)) for c in cs]
    objs = d.find(NS + "objectives")
    assert len(objs) == 1 and objs[0].get("maxOrMin") == "min"
    assert F(objs[0].get("constant", "0")) == 0
    obj = defaultdict(F)
    for e in objs[0]:
        obj[int(e.get("idx"))] += F(e.text)

    def expand(e):
        ans = []
        for v in e:
            val, inc = F(v.text), F(v.get("incr", "0"))
            ans.extend(val + k * inc for k in range(int(v.get("mult", "1"))))
        return ans

    a = d.find(NS + "linearConstraintCoefficients")
    start = expand(a.find(NS + "start"))
    assert all(x.denominator == 1 for x in start)
    start = list(map(int, start))
    values = expand(a.find(NS + "value"))
    bycol = a.find(NS + "rowIdx") is not None
    ids = expand(a.find(NS + ("rowIdx" if bycol else "colIdx")))
    assert all(x.denominator == 1 for x in ids)
    ids = list(map(int, ids))
    assert start[0] == 0 and start[-1] == len(values) == len(ids) == int(a.get("numberOfValues"))
    assert len(start) == (len(vs) if bycol else len(cs)) + 1
    assert all(x <= y for x, y in zip(start, start[1:]))
    for outer in range(len(start) - 1):
        for k in range(start[outer], start[outer + 1]):
            r, v = (ids[k], outer) if bycol else (outer, ids[k])
            assert 0 <= r < len(cs) and 0 <= v < len(vs)
            rows[r]["lin"][v] += values[k]
    q = d.find(NS + "quadraticCoefficients")
    if q is not None:
        assert len(q) == int(q.get("numberOfQuadraticTerms"))
        for e in q:
            r, v, w = map(int, (e.get("idx"), e.get("idxOne"), e.get("idxTwo")))
            assert 0 <= r < len(cs) and 0 <= v < len(vs) and 0 <= w < len(vs)
            rows[r]["quad"][tuple(sorted((v, w)))] += F(e.get("coef", "1"))
    for r in rows:
        for key in ("lin", "quad"):
            r[key] = {v: c for v, c in r[key].items() if c}
        assert F(r["lo"]) <= F(r["hi"]) if "INF" not in r["lo"] + r["hi"] else True
    return dict(name=root.find(NS + "instanceHeader").find(NS + "name").text,
                names=[v.get("name") for v in vs], types=[v.get("type", "C") for v in vs],
                bounds=bounds, rows=rows, obj={v: c for v, c in obj.items() if c})


def graph(edges, nodes=()):
    g = {v: set() for v in nodes}
    for a, b in edges:
        assert a != b
        g.setdefault(a, set()).add(b)
        g.setdefault(b, set()).add(a)
    return g


def components(g, removed=frozenset()):
    unseen = set(g) - removed
    ans = []
    while unseen:
        v = min(unseen)
        unseen.remove(v)
        stack, comp, twice = [v], {v}, 0
        while stack:
            u = stack.pop()
            ng = g[u] - removed
            twice += len(ng)
            for w in ng & unseen:
                unseen.remove(w)
                comp.add(w)
                stack.append(w)
        ans.append((comp, twice // 2))
    return ans


def stats(g):
    cs = components(g)
    v, e = len(g), sum(map(len, g.values())) // 2
    ranks = [edges - len(nodes) + 1 for nodes, edges in cs]
    return dict(vertices=v, edges=e, components=len(cs), cycle_rank=e-v+len(cs),
                forest=all(r == 0 for r in ranks),
                cyclic_components=sum(r > 0 for r in ranks),
                max_component_vertices=max((len(c) for c, _ in cs), default=0),
                max_degree=max(map(len, g.values()), default=0))


def blocks(g):
    """Biconnected edge blocks of a simple physical graph, for size reporting."""
    clock = 0
    disc, low, stack, out = {}, {}, [], []

    def visit(v, parent=None):
        nonlocal clock
        clock += 1
        disc[v] = low[v] = clock
        for w in sorted(g[v]):
            if w not in disc:
                stack.append((v, w))
                visit(w, v)
                low[v] = min(low[v], low[w])
                if low[w] >= disc[v]:
                    es = []
                    while True:
                        edge = stack.pop()
                        es.append(edge)
                        if edge == (v, w):
                            break
                    vs = {x for edge in es for x in edge}
                    out.append(dict(vertices=len(vs), edges=len(es), cycle_rank=len(es)-len(vs)+1))
            elif w != parent and disc[w] < disc[v]:
                stack.append((v, w))
                low[v] = min(low[v], disc[w])
    for v in sorted(g):
        if v not in disc:
            visit(v)
    return sorted((b for b in out if b["cycle_rank"] > 0), key=lambda b: (-b["edges"], -b["vertices"]))


def action_shapes(g, labels):
    cs = components(g)
    compof = {v: k for k, (c, _) in enumerate(cs) for v in c}
    shaped, localforest, residual_ranks = [], [], {}
    for label, forced in sorted(labels.items()):
        groups = defaultdict(set)
        for v in forced:
            groups[compof[v]].add(v)
        eligible = True
        rank = 0
        for k, group in groups.items():
            if len(group) > 1 and not set.intersection(*(g[v] for v in group)):
                eligible = False
            subg = {v: g[v] & cs[k][0] for v in cs[k][0]}
            rank += sum(e-len(c)+1 for c, e in components(subg, group))
        if eligible:
            shaped.append(label)
        if rank == 0:
            localforest.append(label)
        residual_ranks[str(label)] = rank
    return dict(product_labels=len(labels), star_shape_labels=shaped,
                affected_residual_forest_labels=localforest,
                affected_residual_cycle_rank=residual_ranks,
                note="Structural eligibility only; no point, fiber, feasibility, or PASS/FAIL is evaluated.")


def all_original(d):
    pairs = sorted({p for r in d["rows"] for p in r["quad"]})
    key = {p: "u:" + ":".join(map(str, p)) for p in pairs}
    g = graph((("r:"+str(i), key[p]) for i, r in enumerate(d["rows"]) for p in r["quad"]), key.values())
    labels = defaultdict(set)
    for p, u in key.items():
        for v in set(p):
            labels[v].add(u)
    return dict(projection="Every retained OSiL variable fixed; one shared new lift per unordered original monomial pair.",
                products=len(pairs), original_only_rows=sum(not r["quad"] for r in d["rows"]),
                residual_cost_nonzeros=0, graph=stats(g), actions=action_shapes(g, labels),
                affine_only_originals=len(d["names"])-len(labels)), g, key


def path_definitions(d):
    defs = defaultdict(list)
    for i, r in enumerate(d["rows"]):
        if not r["quad"]:
            continue
        assert len(r["lin"]) == len(r["quad"]) == 1
        (w, a), = r["lin"].items()
        (pair, b), = r["quad"].items()
        assert a == 1 and b == -1 and r["lo"] == r["hi"] == "0"
        defs[w].append((i, pair))
    W = set(defs)
    inputs = {v for ds in defs.values() for _, p in ds for v in p}
    assert not (W & inputs), "recursive or ambiguous path product"
    return defs


def path_projection(d):
    defs = path_definitions(d)
    W = set(defs)
    single = all(len(ds) == 1 for ds in defs.values())
    labels = defaultdict(set)
    if single:
        # Exact named alias: each path coordinate IS its single product lift.
        nodes = ["w:"+str(w) for w in W]
        edges = [("r:"+str(i), "w:"+str(w)) for i, r in enumerate(d["rows"])
                 if not r["quad"] for w in r["lin"] if w in W]
        for w, ds in defs.items():
            for v in set(ds[0][1]):
                labels[v].add("w:"+str(w))
    else:
        # Two expressions per path are NOT merged. Keep bounded path recourse
        # and two different product nodes with two equality factors.
        assert all(len(ds) == 2 for ds in defs.values())
        nodes = ["w:"+str(w) for w in W]
        edges = [("r:"+str(i), "w:"+str(w)) for i, r in enumerate(d["rows"])
                 if not r["quad"] for w in r["lin"] if w in W]
        for w, ds in defs.items():
            for i, p in ds:
                u = "u:"+str(i)
                nodes.append(u)
                edges += [("r:"+str(i), "w:"+str(w)), ("r:"+str(i), u)]
                for v in set(p):
                    labels[v].add(u)
    g = graph(edges, nodes)
    return dict(projection="Fix all OSiL variables except the named path coordinates W.",
                representation="single product alias" if single else "two distinct product lifts and bounded shared path recourse",
                path_coordinates=len(W), definition_count_histogram=dict(Counter(len(ds) for ds in defs.values())),
                path_map=[dict(path=w, definitions=[dict(row=i, inputs=p) for i, p in ds]) for w, ds in sorted(defs.items())],
                residual_cost_nonzeros=sum(w in d["obj"] for w in W),
                graph=stats(g), actions=action_shapes(g, labels))


def pq_physical(d):
    """Restricted support grouping used by old spp.py, with explicit checks.

    Reports a PQ-implied pool/terminal graph, not a P relaxation equivalence.
    """
    defs = path_definitions(d)
    assert all(len(ds) == 1 for ds in defs.values())
    # OSiL product operand order is ignored: simplex membership declares q.
    inputs = {v for ds in defs.values() for _, p in ds for v in p}
    pools = []
    qpool = {}
    for i, r in enumerate(d["rows"]):
        if not r["quad"] and r["lo"] == r["hi"] == "1" and set(r["lin"]) <= inputs:
            assert set(r["lin"].values()) == {F(1)}
            qs = sorted(r["lin"])
            pools.append(dict(simplex_row=i, q=qs))
            for q in qs:
                assert q not in qpool
                qpool[q] = len(pools)-1
    assert pools
    wy, ypool = {}, {}
    for w, ds in defs.items():
        p = ds[0][1]
        qs = set(p) & set(qpool)
        assert len(qs) == 1
        q, = qs
        y, = set(p)-{q}
        wy[w] = y
        assert ypool.get(y, qpool[q]) == qpool[q]
        ypool[y] = qpool[q]
    qual = [(i, r) for i, r in enumerate(d["rows"]) if not r["quad"] and r["hi"] == "0"
            and set(r["lin"].values()) - {F(1)}]
    assert qual
    eg = [("r:"+str(i), "v:"+str(v)) for i, r in qual for v in r["lin"]]
    eg += [("v:"+str(w), "y:"+str(y)) for w, y in wy.items()]
    comps = components(graph(eg))
    jof, terminals = {}, []
    for nodes, _ in comps:
        rs = sorted(int(v[2:]) for v in nodes if v.startswith("r:"))
        assert rs
        js = len(terminals)
        terminals.append(dict(quality_rows=rs))
        for v in nodes:
            if v.startswith("y:"):
                jof[int(v[2:])] = js
    assert set(jof) == set(ypool)
    # A declared terminal must have one explicit unit inflow capacity row.
    for j, terminal in enumerate(terminals):
        flows = {w for w, y in wy.items() if jof[y] == j}
        for i in terminal["quality_rows"]:
            flows |= set(d["rows"][i]["lin"])
        caps = [i for i, r in enumerate(d["rows"]) if not r["quad"] and set(r["lin"]) == flows
                and set(r["lin"].values()) == {F(1)} and r["hi"] not in ("0", "INF")]
        assert len(caps) == 1, "ambiguous terminal capacity grouping"
        terminal["capacity_row"] = caps[0]
    arcs = [dict(flow=y, pool=ypool[y], terminal=jof[y]) for y in sorted(ypool)]
    assert len({(a["pool"], a["terminal"]) for a in arcs}) == len(arcs), "parallel arcs need multigraph handling"
    g = graph((("l:"+str(a["pool"]), "j:"+str(a["terminal"])) for a in arcs))
    return dict(status="PQ-implied topology with explicit support maps; not a P-form equivalence certificate",
                pools=pools, terminals=terminals, arcs=arcs, graph=stats(g), cyclic_blocks=blocks(g))


def lee_native(d):
    """Exhaustive, named coordinate/row identity for this one retained file."""
    assert len(d["names"]) == 53 and len(d["rows"]) == 92
    a = lambda i, l: 4*i+l
    f = lambda l, j: 20+3*l+j
    p = lambda l, k: 32+3*l+k
    C = [[d["rows"][10+k]["lin"][a(i, 0)] for k in range(3)] for i in range(5)]
    for l in range(4):
        mass = {a(i, l): F(1) for i in range(5)} | {f(l, j): F(-1) for j in range(3)}
        r = d["rows"][6+l]
        assert r["lin"] == mass and not r["quad"] and r["lo"] == r["hi"] == "0"
        for k in range(3):
            r = d["rows"][10+3*l+k]
            assert r["lin"] == {a(i, l): C[i][k] for i in range(5)}
            assert r["quad"] == {tuple(sorted((f(l, j), p(l, k)))): F(-1) for j in range(3)}
            assert r["lo"] == r["hi"] == "0"
    for j in range(3):
        for k in range(3):
            lo, hi = d["rows"][22+3*j+k], d["rows"][31+3*j+k]
            assert lo["lin"] == {v: -c for v, c in hi["lin"].items()}
            assert lo["quad"] == {v: -c for v, c in hi["quad"].items()}
            assert hi["quad"] == {tuple(sorted((f(l, j), p(l, k)))): F(1) for l in range(4)}
            assert set(hi["lin"]) == {f(l, j) for l in range(4)} and len(set(hi["lin"].values())) == 1
            assert lo["lo"] == hi["lo"] == "-INF" and lo["hi"] == hi["hi"] == "0"
    assert all(not r["quad"] for r in d["rows"][:10]+d["rows"][40:])
    assert all(t == "C" for t in d["types"][:44]) and d["types"][44:] == ["B"]*9
    assert all(lo >= 0 for lo, hi in d["bounds"][:32])
    assert not (set(d["obj"]) & set(range(32, 44)))
    g = graph((("l:"+str(l), "j:"+str(j)) for l in range(4) for j in range(3)))
    # Explicit sign-pair normalization makes one terminal equality per attribute.
    edges = []
    labels = defaultdict(set)
    for l in range(4):
        for j in range(3):
            for k in range(3):
                u = f"u:{l}:{j}:{k}"
                edges += [(u, f"pool:{l}:{k}"), (u, f"terminal:{j}:{k}")]
                labels[f(l, j)].add(u)
                labels[p(l, k)].add(u)
    residual = graph(edges)
    return dict(status="Direct concentration P core; finite affine-only activation coordinates; explicit terminal sign-pair normalization required",
                sources=5, pools=4, terminals=3, attributes=3,
                coordinate_map=dict(intake="a[i,l]=4*i+l", outlet="f[l,j]=20+3*l+j",
                                    concentration="p[l,k]=32+3*l+k", activation=list(range(44, 53))),
                row_map=dict(original_only=list(range(10))+list(range(40, 92)),
                             pool_quality=list(range(10, 22)), terminal_lower=list(range(22, 31)),
                             terminal_upper=list(range(31, 40))),
                source_qualities=[[str(c) for c in row] for row in C],
                graph=stats(g), cyclic_blocks=blocks(g),
                normalized_residual=stats(residual), actions=action_shapes(residual, labels),
                pool_to_pool_arcs=0, residual_cost_nonzeros=0,
                integrality="Activation coordinates must be checked or their relaxed status explicitly declared; no integer rounding certificate supplied.")


def build():
    manifest = json.loads((ROOT / (CAM+"source-manifest.json")).read_text())
    results = []
    for rel in INPUTS:
        d = read(ROOT/rel)
        r = dict(name=d["name"], source=rel, sha256=sha(ROOT/rel),
                 variables=len(d["names"]), rows=len(d["rows"]), types=dict(Counter(d["types"])),
                 author_review="0/2", status="parsed with exact decimal coefficients")
        r["underlying_identity"] = "adhya2" if "adhya2" in d["name"] else d["name"].removeprefix("pooling_").removesuffix("pq")
        if "snapshot/" in rel:
            r["campaign_manifest_hash_matches"] = r["sha256"] == manifest["original-osil/"+Path(rel).name]
            assert r["campaign_manifest_hash_matches"]
        r["all_original_projection"], _, _ = all_original(d)
        if d["name"] == "genpooling_lee2":
            r["native_mapping"] = lee_native(d)
        else:
            r["native_mapping"] = dict(status="outside literal direct P: source/path proportion products, not concentration products")
            r["path_repair_projection"] = path_projection(d)
            if "stp" not in d["name"]:
                r["physical_mapping"] = pq_physical(d)
            else:
                # No additional physical identity counted for this formulation.
                r["physical_mapping"] = dict(status="same named Adhya2 problem; first 35 rows match PQ under explicit path-coordinate offset",
                    paired_with="pooling_adhya2pq", independently_counted_identity=False)
                other = read(ROOT/INPUTS[4])
                for i in range(35):
                    s, t = other["rows"][i], d["rows"][i]
                    assert s["lo"] == t["lo"] and s["hi"] == t["hi"]
                    assert {v+13: c for v, c in s["lin"].items()} == t["lin"]
        results.append(r)
    records = [json.loads(line) for line in (ROOT/(CAM+"records.jsonl")).read_text().splitlines()]
    prior = []
    for name in ("pooling_adhya2pq", "pooling_adhya2stp", "genpooling_lee2"):
        rs = [r for r in records if r.get("name") == name]
        prior.append(dict(name=name, records=len(rs),
                          original_value_lengths=dict(Counter(len(r.get("original_values") or []) for r in rs)),
                          discovered_atoms=dict(Counter(str((r.get("discovery") or {}).get("atoms")) for r in rs)),
                          model_hashes=sorted({r.get("model_sha256", "missing") for r in rs}),
                          use="Historical metadata only; numerical original points are not checked current termwise-relaxation primal/lower-bound pairs."))
    return dict(author_review="0/2 for every new structural conclusion and recommendation",
                selected_source_files=len(results), distinct_byte_hashes=len({r["sha256"] for r in results}),
                underlying_identity_groups=len({r["underlying_identity"] for r in results}),
                selection="Seven explicit retained files, not a repository or MINLPLib census.",
                models=results, prior_artifact_metadata=prior)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="recompute and compare retained table without writing")
    args = parser.parse_args()
    ans = build()
    target = HERE/"structure.json"
    payload = json.dumps(ans, indent=2, sort_keys=True)+"\n"
    if args.check:
        assert target.read_text() == payload, "retained table differs"
        print("PASS: exact source/mapping/graph checks and table reproduction; all author conclusions remain 0/2")
    else:
        target.write_text(payload)
        print(f"Wrote {target.relative_to(ROOT)}")
    for r in ans["models"]:
        s = r["all_original_projection"]
        print(r["name"], "original projection:", s["products"], "products; rank", s["graph"]["cycle_rank"])
        if "path_repair_projection" in r:
            q = r["path_repair_projection"]
            print("  path repair: rank", q["graph"]["cycle_rank"], "residual cost nonzeros", q["residual_cost_nonzeros"])
        p = r.get("physical_mapping", r["native_mapping"])
        if "graph" in p:
            print("  physical:", p["graph"], "cyclic blocks", p["cyclic_blocks"])


if __name__ == "__main__":
    main()
