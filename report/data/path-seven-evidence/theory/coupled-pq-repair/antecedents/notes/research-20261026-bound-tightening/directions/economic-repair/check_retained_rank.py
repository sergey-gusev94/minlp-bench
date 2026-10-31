#!/usr/bin/env python3
"""Bounded exact column-rank audit on five retained PQ inputs; no point/solve."""
import argparse
from collections import Counter
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def run(root):
    topic = root/'research-20261026-bound-tightening'
    reader = module('economic_rank_static_reader', topic/'audit/native-structure-fit/check_structure.py')
    checks = module('economic_rank_circuit_checker', HERE/'check_exact.py')
    records = []
    # Four spp PQ files and the single-definition Adhya2 PQ file; not STP/Lee2.
    for relative in reader.INPUTS[:5]:
        path = root/relative
        data = reader.read(path)
        physical = reader.pq_physical(data)
        defs = reader.path_definitions(data)
        pool_records = []
        for li, pool in enumerate(physical['pools']):
            sources = pool['q']
            outlets = [arc for arc in physical['arcs'] if arc['pool'] == li]
            path_of = {}
            for w, definition in defs.items():
                pair = definition[0][1]
                for q in set(pair)&set(sources):
                    y, = set(pair)-{q}
                    assert (q, y) not in path_of
                    path_of[q, y] = w
            assert set(path_of) == {(q, arc['flow']) for q in sources for arc in outlets}
            # Each signature coordinate is an ACTUAL terminal quality row's coefficient
            # on that source's unique local path to that terminal. No source identity
            # or source-attribute equivalence is inferred across different pools.
            rows_and_flow = [(row, arc['flow']) for arc in outlets
                             for row in physical['terminals'][arc['terminal']]['quality_rows']]
            columns = [tuple([F(1)]+[data['rows'][row]['lin'].get(path_of[q, flow], F(0))
                                     for row, flow in rows_and_flow]) for q in sources]
            basis, coordinates, circuits = checks.compiled_circuits(columns)
            # Independently replay emitted sparse signatures and coloop rank removal.
            for i, h in enumerate(circuits):
                if h is not None:
                    assert h[i] == 1 and len(h) <= len(basis)+1
                    assert all(sum(v*columns[j][k] for j, v in h.items()) == 0
                               for k in range(len(columns[0])))
                removed = len(checks.basis_coordinates(columns[:i]+columns[i+1:])[0])
                assert (h is None) == (removed < len(basis))
            # Read-only rank facts only. No current point, fiber, row-margin check,
            # coefficient-to-physical-attribute equivalence or complete adapter.
            pool_records.append(dict(pool_index=li, q_variables=sources,
                outlet_variables=[a['flow'] for a in outlets],
                path_variables=[[path_of[q,a['flow']] for a in outlets] for q in sources],
                signature_row_flow_pairs=rows_and_flow,
                signature_dimension=1+len(rows_and_flow), moment_rank=len(basis),
                basis_q=[sources[i] for i in basis],
                noncoloop_q=[sources[i] for i,h in enumerate(circuits) if h is not None],
                coloop_q=[sources[i] for i,h in enumerate(circuits) if h is None],
                support_histogram=dict(sorted(Counter(len(h) for h in circuits if h is not None).items()))))
        records.append(dict(source=relative, sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                            pools=pool_records,
                            source_labels=sum(len(p['q_variables']) for p in pool_records),
                            noncoloops=sum(len(p['noncoloop_q']) for p in pool_records)))
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo-root', type=Path, default=Path.cwd())
    parser.add_argument('--output', type=Path, help='write only this explicitly chosen output path')
    args = parser.parse_args()
    records = run(args.repo_root.resolve())
    serialized = json.dumps(records, indent=2, sort_keys=True)+'\n'
    dest = HERE/'retained-rank.json'
    if args.output is not None:
        args.output.write_text(serialized)
    else:
        assert dest.read_text() == serialized, 'retained rank record drift'
    for r in records:
        print(r['source'].split('/')[-1], f"noncoloops={r['noncoloops']}/{r['source_labels']}",
              'pool_ranks='+','.join(str(p['moment_rank']) for p in r['pools']))


if __name__ == '__main__':
    main()
