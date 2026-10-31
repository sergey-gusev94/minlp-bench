"""Deterministic off-check and exact candidate-option activation check."""
import json
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
BASE = Path('/home/sgusev/build-scip/fix-244-245/release/build/bin/scip')
CAND = Path('/home/sgusev/build-scip/minlp-campaign-20261027/scip-diagonal/bin/scip')
NL = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
CAND_OPTS = 'presolving/diagonal/enabled=TRUE'
SETTINGS = 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 100\nlimits/time = 600\n'
ENVIRONMENT = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1',
                   BLIS_NUM_THREADS='1', VECLIB_MAXIMUM_THREADS='1')
(ROOT/'off.set').write_text(SETTINGS)
(ROOT/'active.set').write_text(SETTINGS+'presolving/diagonal/enabled = TRUE\n')


def run(binary, instance, label, active=False):
    settings = ROOT/('active.set' if active else 'off.set')
    command = [str(binary), '-s', str(settings), '-c',
               f'read {NL/instance}.nl optimize display statistics quit']
    text = subprocess.run(command, check=True, text=True, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, cwd=ROOT, timeout=650, env=ENVIRONMENT).stdout
    (ROOT/f'{instance}-{label}.log').write_text(text)
    assert 'unknown parameter' not in text and 'ERROR:' not in text
    values = {}
    for key, pattern in [
        ('status', r'^SCIP Status\s*:\s*(.+)$'),
        ('objective', r'^\s*Primal Bound\s*:\s*(\S+)'),
        ('bound', r'^\s*Dual Bound\s*:\s*(\S+)'),
        ('nodes', r'^Solving Nodes\s*:\s*(\d+)'),
    ]:
        found = re.findall(pattern, text, re.M)
        assert found, (instance, label, key)
        values[key] = found[-1]
    lp = text.split('LP                 :', 1)[1].split('NLP relaxation', 1)[0]
    values['lp_iterations'] = {}
    for line in lp.splitlines():
        if ':' not in line or '(at root node)' in line:
            continue
        name, fields = line.split(':', 1)
        fields = fields.split()
        if len(fields) >= 3 and fields[2].isdigit():
            values['lp_iterations'][name.strip()] = int(fields[2])
    values['activated'] = 'diagonal: certified unique integer optimum' in text
    return values


records = {}
for name in ['nvs03', 'nvs04', 'nvs06', 'nvs09']:
    observed = []
    for label, binary in [('base1', BASE), ('base2', BASE), ('cand1', CAND), ('cand2', CAND)]:
        observed.append(run(binary, name, label))
    assert all(value == observed[0] for value in observed), (name, observed)
    assert 'time limit' not in observed[0]['status'].lower()
    records[name] = observed
active = run(CAND, 'nvs09', 'active', active=True)
assert active['activated'] and active['status'] == 'problem is solved [optimal solution found]'
assert abs(float(active['objective']) - -43.1343369180353) < 1e-10
records['activation'] = {'cand_opts': CAND_OPTS, 'nvs09': active}
(ROOT/'local-checks.json').write_text(json.dumps(records, indent=2)+'\n')
print(json.dumps(records, indent=2))
