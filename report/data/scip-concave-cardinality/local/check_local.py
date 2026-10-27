"""Exact-setting activation and deterministic 2+2 disabled-feature qualification."""
from pathlib import Path
import json
import os
import re
import subprocess

ROOT = Path(__file__).parent
BASE = '/home/sgusev/build-scip/fix-244-245/release/build/bin/scip'
CAND = '/home/sgusev/build-scip/minlp-campaign-20261027/scip-concave-cardinality/bin/scip'
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
ENV = dict(os.environ, OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1', LC_ALL='C')
COMMON = 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 100\nlimits/time = 600\n'
(ROOT/'off.set').write_text(COMMON)
(ROOT/'on.set').write_text(COMMON+'presolving/concavecardinality/enabled = TRUE\n')


def run(binary, path, settings, label):
    result = subprocess.run([binary, '-s', str(ROOT/settings), '-c', f'read {path} optimize display statistics quit'], env=ENV, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=650)
    (ROOT/f'{path.stem}.{label}.log').write_text(result.stdout)
    assert result.returncode == 0 and 'ERROR:' not in result.stdout and 'not available' not in result.stdout, (path, label, result.stdout)
    def number(name):
        match = re.search(rf'^{name}\s*:\s*(\S+)', result.stdout, re.M)
        assert match, (path, label, name)
        return match.group(1)
    record = {
        'status': re.search(r'^SCIP Status\s*:\s*.*\[(.*)\]', result.stdout, re.M)[1],
        'objective': number('Primal Bound'), 'bound': number('Dual Bound'), 'nodes': number('Solving Nodes'),
        'lp_iterations': dict(re.findall(r'^\s*(primal LP|dual LP|lex dual LP|barrier LP|resolve instable|diving/probing LP|strong branching|conflict analysis)\s*:\s+\S+\s+\d+\s+(\d+)', result.stdout, re.M)),
        'activated': 'concavecardinality: certified an optimizing binary point' in result.stdout,
        'certificate': 'chord' if ', chord)' in result.stdout else 'kinetic sweep' if ', kinetic sweep)' in result.stdout else None,
    }
    return record


activation = {}
for name, optimum in [('rank4-min', -1), ('rank4-max', 1), ('rank4-range', -1), ('rank70', -41427), ('rank3-fallback', -3), ('rank70-sweep', -35000483)]:
    source = ROOT.parent/'discopt'/f'{name}.nl'
    target = ROOT/f'{name}.nl'
    target.write_bytes(source.read_bytes())
    record = run(CAND, target, 'on.set', 'on')
    assert record['activated'] and record['status'] == 'optimal solution found' and float(record['objective']) == optimum and float(record['bound']) == optimum, (name, record, optimum)
    activation[name] = record
    print('activation', name, record, flush=True)
off = {}
for path in [ROOT/'rank4-min.nl'] + [NL/f'{name}.nl' for name in ['nvs01', 'nvs02', 'ex4_1_1']]:
    records = [run(binary, path, 'off.set', f'{label}{rep}') for label, binary in [('baseline', BASE), ('off', CAND)] for rep in [1, 2]]
    assert all(record == records[0] for record in records), (path, records)
    assert not any(record['activated'] for record in records)
    off[path.stem] = records
    print('offcheck', path.stem, records[0], flush=True)
(ROOT/'local-results.json').write_text(json.dumps({'activation': activation, 'offcheck': off, 'threads': 1, 'max_nodes': 100, 'time_limit': 600, 'cand_opts': 'presolving/concavecardinality/enabled=TRUE'}, indent=2)+'\n')
