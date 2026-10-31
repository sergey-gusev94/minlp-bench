"""Final-head local qualification; no local timing claim or server action."""
from pathlib import Path
import hashlib
import json
import os
import re
import subprocess

ROOT = Path(__file__).resolve().parent
BASE = Path('/home/sgusev/build-scip/fix-244-245/release/build/bin/scip')
CAND = Path('/home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases/bin/scip')
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
SHA = 'a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a'
COMMON = 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1000\n'
ENV = os.environ.copy()
ENV.update({name: '1' for name in ['OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS']})
ENV['LD_LIBRARY_PATH'] = '/home/sgusev/minlp-bench-data/conda/scip-deps/lib'
for label, option in [('base', ''), ('off', 'presolving/binaryaliases/enabled = FALSE\n'),
                      ('on', 'presolving/binaryaliases/enabled = TRUE\n')]:
    (ROOT / (label + '.set')).write_text(COMMON + option)

def run(binary, settings, name, tag):
    command = [str(binary), '-s', str(ROOT / (settings + '.set')),
        '-c', 'read ' + str(NL / (name + '.nl')), '-c', 'optimize',
        '-c', 'display statistics', '-c', 'quit']
    result = subprocess.run(command, env=ENV, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, timeout=180)
    output = result.stdout
    (ROOT / (tag + '.log')).write_text(output)
    if result.returncode or 'ERROR:' in output:
        raise RuntimeError(tag + ' process failure')
    if binary == CAND and '[GitHash: ' + SHA[:10] + ']' not in output:
        raise RuntimeError(tag + ' wrong candidate runtime identity')
    fields = {}
    for key, pattern in [('status', r'^SCIP Status\s*:\s*(.*)$'),
            ('objective', r'^Primal Bound\s*:\s*([^\s]+)'),
            ('bound', r'^Dual Bound\s*:\s*([^\s]+)'), ('nodes', r'^Solving Nodes\s*:\s*(.*)$')]:
        values = re.findall(pattern, output, re.M)
        if not values:
            raise RuntimeError(tag + ' missing ' + key)
        fields[key] = values[0]
    fields['lp_counts'] = {}
    in_lp = False
    for line in output.splitlines():
        if line.startswith('LP                 :'):
            in_lp = True
            continue
        if in_lp and not line.startswith(' '):
            in_lp = False
        if in_lp and ':' in line:
            label, values = line.split(':', 1)
            pieces = values.split()
            if len(pieces) >= 3:
                fields['lp_counts'][label.strip()] = {
                    'calls': pieces[1], 'iterations': pieces[2],
                    'calls_zero_iterations': pieces[6] if len(pieces) >= 7 else None}
    fields['presolver_statistics'] = re.findall(r'^  binaryaliases\s*:(.*)$', output, re.M)
    fields['command'] = command
    return fields

result = {'candidate': SHA, 'cand_opts': 'presolving/binaryaliases/enabled=TRUE',
    'settings': COMMON, 'thread_environment': {k: ENV[k] for k in [
        'OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS']},
    'offcheck': {}, 'activation': {}, 'scope_controls': {}, 'local_timing_claim': False}
for name in ['nvs04', 'gear', 'autocorr_bern20-03', 'nvs09']:
    records = {}
    for tag, binary, settings in [('base1', BASE, 'base'), ('base2', BASE, 'base'),
            ('cand1', CAND, 'off'), ('cand2', CAND, 'off')]:
        records[tag] = run(binary, settings, name, 'offcheck-' + name + '-' + tag)
    comparable = [{k: value[k] for k in ['status', 'objective', 'bound', 'nodes', 'lp_counts']}
        for value in records.values()]
    if any(value != comparable[0] for value in comparable):
        raise AssertionError((name, comparable))
    result['offcheck'][name] = records
for name in ['chimera_k64maxcut-01', 'chimera_k64maxcut-02', 'ising2_5-300_5555',
        'chimera_k64ising-01', 'chimera_k64ising-02']:
    record = run(CAND, 'on', name, 'activation-' + name)
    statistics = record['presolver_statistics']
    if not statistics or int(statistics[0].split()[4]) <= 0:
        raise AssertionError((name, 'no native aggregation activation', statistics))
    result['activation'][name] = record
for name in ['chimera_mis-01', 'chimera_mis-02', 'crudeoil_pooling_ct2']:
    record = run(CAND, 'on', name, 'scope-' + name)
    result['scope_controls'][name] = record
(ROOT / 'local-results.json').write_text(json.dumps(result, indent=2) + '\n')
for group in ['offcheck', 'activation', 'scope_controls']:
    print(group, {name: (record['presolver_statistics'] if group != 'offcheck' else 'four identical records')
        for name, record in result[group].items()})
