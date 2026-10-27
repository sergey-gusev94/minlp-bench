"""Local activation and deterministic off-equivalence evidence; no timings."""
import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path

import discopt.modeling as dm
import discopt.solver as solver

ROOT = Path('/home/sgusev/work/minlp-campaign/resource-band/discopt')
LIBRARY = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
CANDIDATE = Path('/home/sgusev/worktrees/minlp-discopt-resource-band/python')
SPECS = {
    'global-firstpass': dict(weights=[1 << i for i in range(9)], fees=[0] * 9,
                             capacity=257, quadratic=[2, -125, 17], sense='min'),
    'local-new-admission': dict(weights=[1 << i for i in range(10)],
                                fees=[0] * 9 + [10**9], capacity=512,
                                quadratic=[1, -400, 0], sense='min'),
    'duplicate-max-extra': dict(weights=[3, 1, 3, 1, 9, 9], fees=[5, -1, -2, 4, 1, 3],
                                capacity=257, quadratic=[100, -2800, 11], sense='max',
                                cardinality_cap=5),
}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def prepare():
    oracles = {}
    for name, spec in SPECS.items():
        n = len(spec['weights'])
        model = dm.Model(name)
        variables = [model.binary(f'z{i}') for i in range(n)]
        resource = sum(w * z for w, z in zip(spec['weights'], variables))
        model.subject_to(resource <= spec['capacity'])
        if 'cardinality_cap' in spec:
            model.subject_to(sum(variables) <= spec['cardinality_cap'])
        a, b, d = spec['quadratic']
        fee = sum(p * z for p, z in zip(spec['fees'], variables))
        expression = fee + a * resource**2 + b * resource + d
        if spec['sense'] == 'max':
            model.maximize(-expression)
        else:
            model.minimize(expression)
        path = ROOT / f'{name}.nl'
        model.to_nl(str(path))
        optimum = None
        witnesses = []
        checked = feasible = 0
        for point in itertools.product((0, 1), repeat=n):
            checked += 1
            r = sum(w * x for w, x in zip(spec['weights'], point))
            if r > spec['capacity']:
                continue
            if sum(point) > spec.get('cardinality_cap', n):
                continue
            feasible += 1
            original = sum(p * x for p, x in zip(spec['fees'], point)) + a*r*r + b*r + d
            original = -original if spec['sense'] == 'max' else original
            improves = optimum is None or (original > optimum if spec['sense'] == 'max' else original < optimum)
            if improves:
                optimum, witnesses = original, [list(point)]
            elif original == optimum:
                witnesses.append(list(point))
        assert optimum is not None
        oracles[name] = {'specification': spec, 'optimum': optimum,
                         'original_masks_checked': checked, 'original_masks_feasible': feasible,
                         'all_original_optimal_points': witnesses, 'nl_sha256': digest(path)}
        print(json.dumps({'instance': name, **oracles[name]}), flush=True)
    (ROOT / 'oracles.json').write_text(json.dumps(oracles, indent=2) + '\n')


def solve(args):
    is_candidate = Path(solver.__file__).is_relative_to(CANDIDATE)
    assert is_candidate == (args.source == 'candidate'), solver.__file__
    assert os.environ.get('DISCOPT_RESOURCE_BAND', '0') == ('1' if args.phase == 'on' else '0')
    oracles = json.loads((ROOT / 'oracles.json').read_text())
    names = list(SPECS) if args.phase == 'on' else ['global-firstpass', 'nvs01', 'nvs02', 'ex4_1_1']
    records = []
    for name in names:
        path = (ROOT if name in SPECS else LIBRARY) / f'{name}.nl'
        model = dm.from_nl(str(path))
        result = model.solve(time_limit=600, max_nodes=20, threads=1, deterministic=True)
        stats = {k: v for k, v in (result.solver_stats or {}).items() if k.startswith('resource_band/')}
        record = {'instance': name, 'status': result.status, 'objective': result.objective,
                  'bound': result.bound, 'nodes': result.node_count, 'route': result.algorithm_route,
                  'feature_stats': stats, 'input_sha256': digest(path)}
        if name in SPECS and result.x is not None:
            point = [int(result.x[v.name]) for v in model._variables]
            assert all(float(result.x[v.name]) == point[i] for i, v in enumerate(model._variables))
            record['original_point'] = point
            if args.phase == 'on':
                assert point in oracles[name]['all_original_optimal_points'], record
        records.append(record)
        print(json.dumps(record, allow_nan=False), flush=True)
        if args.phase == 'on':
            assert result.algorithm_route.startswith('resource-band:'), record
            assert result.status == 'optimal', record
            assert result.objective == result.bound == oracles[name]['optimum'], record
            assert stats, record
        else:
            assert not stats, record
            assert not result.algorithm_route.startswith('resource-band:'), record
    output = {'source': args.source, 'phase': args.phase, 'solver_module': solver.__file__,
              'solver_sha256': digest(solver.__file__),
              'cand_opts': 'DISCOPT_RESOURCE_BAND=1' if args.phase == 'on' else 'DISCOPT_RESOURCE_BAND=0',
              'settings': {'deterministic': True, 'time_limit': 600, 'max_nodes': 20, 'threads': 1},
              'records': records}
    (ROOT / f'{args.label}.json').write_text(json.dumps(output, indent=2, allow_nan=False) + '\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--prepare', action='store_true')
    parser.add_argument('--source', choices=('baseline', 'candidate'), default='baseline')
    parser.add_argument('--phase', choices=('off', 'on'), default='off')
    parser.add_argument('--label', default='check')
    arguments = parser.parse_args()
    prepare() if arguments.prepare else solve(arguments)
