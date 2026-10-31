"""Local numerical contracts and activation, without timing comparisons."""
from pathlib import Path
import itertools
import json
import os
import re
import subprocess

OUT = Path(__file__).resolve().parent
SOURCE = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
BIN = {
    'base': '/home/sgusev/build-scip/fix-244-245/release/build/bin/scip',
    'cand': str(OUT / 'build/bin/scip'),
}
CAND_OPTS = 'presolving/cardinalitycore/enabled=TRUE'
ENV = {**os.environ, **{key: '1' for key in (
    'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS')}}


def fixture(name, n, k, factor, maximize, residual):
    potentials = [(i % 7) - 3 for i in range(n)]
    linear = [-(k - 1) * value for value in potentials]
    terms = [str(5 * factor)]
    for i, value in enumerate(linear):
        if value:
            terms.append(f'{factor * value:+.17g}*<x{i}>')
    for i in range(n):
        for j in range(i):
            value = potentials[i] + potentials[j] + residual.get((j, i), 0)
            if value:
                terms.append(f'{factor * value:+.17g}*<x{j}>*<x{i}>')
    variables = [f'  [binary] <x{i}>: obj=0, original bounds=[0,1]' for i in range(n)]
    variables.append('  [continuous] <z>: obj=1, original bounds=[-inf,+inf]')
    text = '\n'.join([
        'STATISTICS', f'  Problem name     : {name}', 'OBJECTIVE',
        f'  Sense            : {"maximize" if maximize else "minimize"}', 'VARIABLES',
        *variables, 'CONSTRAINTS',
        '  [linear] <count>: ' + ' +'.join(f'<x{i}>[B]' for i in range(n)) + f' == {k};',
        '  [nonlinear] <objective>: ' + ''.join(terms) + '-<z>' + (' >= 0;' if maximize else ' <= 0;'),
        'END', '',
    ])
    path = OUT / (name + '.cip')
    path.write_text(text)
    # Native NL reading creates immutable original rows, as the benchmark does.
    # CIP readers instead set their generic dynamic-constraint flag by default.
    nlpath = path.with_suffix('.nl')
    export = subprocess.run([BIN['base'], '-c', f'read {path}', '-c',
                             f'write problem {nlpath}', '-c', 'quit'],
                            env=ENV, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (OUT / (name + '-export.log')).write_text(export.stdout)
    assert export.returncode == 0 and nlpath.exists(), export.stdout
    support = sorted({i for pair in residual for i in pair})
    values = []
    for bits in itertools.product((0, 1), repeat=len(support)):
        chosen = dict(zip(support, bits))
        count = sum(bits)
        if count <= k and k - count <= n - len(support):
            values.append(factor * (5 + sum(value * chosen[i] * chosen[j]
                                            for (i, j), value in residual.items())))
    return nlpath, (max(values) if maximize else min(values))


def solve(arm, path, enabled, repeat, nodes=3, time_limit=3600):
    name = path.stem
    stem = f'{name}.{arm}.{"on" if enabled else "off"}.{repeat}'
    settings = OUT / (stem + '.set')
    params = {'lp/threads': 1, 'parallel/maxnthreads': 1,
              'limits/nodes': nodes, 'limits/time': time_limit}
    if enabled:
        params.update(token.split('=', 1) for token in CAND_OPTS.split())
    settings.write_text(''.join(f'{key} = {value}\n' for key, value in params.items()))
    cmd = [BIN[arm], '-s', str(settings), '-c', f'read {path}', '-c', 'optimize',
           '-c', 'display statistics', '-c', 'quit']
    run = subprocess.run(cmd, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                         text=True, timeout=300)
    log = run.stdout
    logfile = OUT / (stem + '.log')
    logfile.write_text(log)
    assert run.returncode == 0 and 'unknown parameter' not in log, (stem, log[-1000:])

    def read(pattern):
        match = re.search(pattern, log, re.M)
        assert match, (stem, pattern, log[-1000:])
        return match.group(1).strip()

    iterations = 0
    block = log[log.index('LP                 :'):]
    for line in block.splitlines()[1:]:
        if not line.startswith('  '):
            break
        match = re.match(r'  (?:primal LP|dual LP|lex dual LP|barrier LP|diving/probing LP)\s*:\s*\S+\s+\S+\s+(\d+)', line)
        if match:
            iterations += int(match.group(1))
    return {'status': read(r'^SCIP Status\s*:\s*(.+)$'),
            'objective': read(r'^Primal Bound\s*:\s*(\S+)'),
            'bound': read(r'^Dual Bound\s*:\s*(\S+)'),
            'nodes': int(read(r'^Solving Nodes\s*:\s*(\d+)')),
            'lp_iterations': iterations, 'activated': 'cardinalitycore: exact carrier value' in log,
            'command': cmd, 'log': str(logfile)}


results = {'cand_opts': CAND_OPTS, 'activation': {}, 'offcheck': {}}
targets = [
    fixture('weak20', 20, 7, 1, False, {(0, 4): -3, (2, 5): 4}),
    fixture('weak30-max-dyadic', 30, 10, 0.5, True, {(0, 4): -3, (2, 5): 4}),
    fixture('weak50-nontrivial-core', 50, 20, 1, False, {(0, 1): -7, (0, 2): -3, (1, 2): 4}),
]
for path, optimum in targets:
    record = solve('cand', path, True, 1)
    assert record['activated'] and 'optimal solution found' in record['status'], record
    assert float(record['objective']) == float(record['bound']) == optimum, (record, optimum)
    results['activation'][path.stem] = record
    print(path.stem, record, flush=True)

results['official_target'] = solve('cand', SOURCE / 'cardqp_iqp.nl', True, 1, 1, 60)
for name in ('nvs03', 'nvs06', 'autocorr_bern20-03', 'cardqp_iqp'):
    records = [solve(arm, SOURCE / (name + '.nl'), False, rep)
               for arm in ('base', 'cand') for rep in (1, 2)]
    fields = ('status', 'objective', 'bound', 'nodes', 'lp_iterations')
    assert len({tuple(record[key] for key in fields) for record in records}) == 1, (name, records)
    assert not any(record['activated'] for record in records)
    results['offcheck'][name] = records
    print('offcheck', name, [records[0][key] for key in fields], flush=True)
(OUT / 'local-results.json').write_text(json.dumps(results, indent=2) + '\n')
