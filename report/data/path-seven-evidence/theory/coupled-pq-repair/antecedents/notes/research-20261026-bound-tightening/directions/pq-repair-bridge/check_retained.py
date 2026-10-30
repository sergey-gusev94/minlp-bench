#!/usr/bin/env python3
"""Bounded structural checks of five retained PQ files, never point acquisition.

The reused parser is read-only and has no solver imports. No optimization runs.
Output paths are explicit so frozen-review runs can write into reviewer scratch.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def repo_root():
    for p in HERE.parents:
        if (p / "research-20261026-bound-tightening/PROGRAM.md").is_file():
            return p
    raise RuntimeError("repository root not found")


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def build():
    root = repo_root()
    parser = root / "research-20261026-bound-tightening/audit/native-structure-fit/check_structure.py"
    spec = importlib.util.spec_from_file_location("pq_bridge_retained_parser", parser)
    sf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sf)
    models = []
    for rel in sf.INPUTS:
        if not rel.endswith("pq.osil"):
            continue
        d = sf.read(root / rel)
        defs = sf.path_definitions(d)
        physical = sf.pq_physical(d)
        records = []
        all_q = set()
        all_y = set()
        for pool_no, pool in enumerate(physical["pools"]):
            qs = set(pool["q"])
            all_q |= qs
            paths = {}
            for w, ds in defs.items():
                pair = set(ds[0][1])
                overlap = pair & qs
                if not overlap:
                    continue
                assert len(overlap) == 1
                q, = overlap
                y, = pair - {q}
                assert (q, y) not in paths
                paths[q, y] = w
            ys = {y for q, y in paths}
            all_y |= ys
            assert qs and ys
            assert set(paths) == {(q, y) for q in qs for y in ys}
            q0, y0 = min(qs), min(ys)
            costs = {(q, y): d["obj"].get(w, F(0)) for (q, y), w in paths.items()}
            alpha = {q: costs[q, y0] for q in qs}
            beta = {y: costs[q0, y] - costs[q0, y0] for y in ys}
            assert all(c == alpha[q] + beta[y] for (q, y), c in costs.items())
            assert all(F(0) <= d["bounds"][q][0] <= d["bounds"][q][1] <= F(1) for q in qs)
            assert all(F(0) <= d["bounds"][y][0] <= d["bounds"][y][1] for y in ys)
            column_rows = {}
            for y in sorted(ys):
                expected = {paths[q, y]: F(1) for q in qs} | {y: F(-1)}
                negative = {v: -a for v, a in expected.items()}
                matches = [r for r, row in enumerate(d["rows"])
                           if not row["quad"] and row["lo"] == row["hi"]
                           and "INF" not in row["lo"] and F(row["lo"]) == 0
                           and row["lin"] in (expected, negative)]
                column_rows[str(y)] = matches
            records.append(dict(pool=pool_no, simplex_row=pool["simplex_row"],
                                q=sorted(qs), outlets=sorted(ys), paths=len(paths),
                                complete_rectangle=True, additive_path_cost=True,
                                all_q_boxes_unit=all(d["bounds"][q] == (F(0), F(1)) for q in qs),
                                alpha={str(q): str(a) for q, a in sorted(alpha.items())},
                                beta={str(y): str(b) for y, b in sorted(beta.items())},
                                explicit_column_rows=column_rows,
                                all_columns_explicit=all(column_rows.values())))
        assert not (all_q & set(d["obj"]))
        assert not (all_y & set(d["obj"]))
        assert all(p["all_q_boxes_unit"] for p in records)
        affine_y_nonzeros = sum(len(all_y & set(row["lin"])) for row in d["rows"] if not row["quad"])
        assert affine_y_nonzeros == 0
        assert sum(p["paths"] for p in records) == len(defs)
        models.append(dict(name=d["name"], source=rel, sha256=sha(root / rel),
                           pools=len(records), paths=len(defs), q_objective_nonzeros=0,
                           y_objective_nonzeros=0, all_q_boxes_unit=True,
                           affine_y_nonzeros=affine_y_nonzeros,
                           all_rectangles=True, all_additive_costs=True,
                           all_columns_explicit=all(p["all_columns_explicit"] for p in records),
                           records=records))
    assert len(models) == 5
    return dict(status="author candidate; all static conclusions need two independent reviews",
                scope="rectangle/cost/bounds/column-row features only; no point, delta, gap or flag",
                parser=str(parser.relative_to(root)), parser_sha256=sha(parser), models=models)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path)
    args = ap.parse_args()
    data = build()
    if args.output:
        args.output.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    for d in data["models"]:
        print(d["name"], "pools", d["pools"], "paths", d["paths"],
              "rectangles", d["all_rectangles"], "additive", d["all_additive_costs"],
              "explicit-column-identities", d["all_columns_explicit"])


if __name__ == "__main__":
    main()
