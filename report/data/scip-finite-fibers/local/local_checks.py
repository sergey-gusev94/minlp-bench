"""Protocol target activation and deterministic feature-off comparison."""
from pathlib import Path
import json, os, re, subprocess
ROOT = Path(__file__).resolve().parent
EXES = {'baseline': '/home/sgusev/build-scip/fix-244-245/release/build/bin/scip', 'candidate': '/home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers/bin/scip'}
ENV = dict(os.environ)
ENV.update({key: '1' for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'BLIS_NUM_THREADS')})
COMMON = 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/time = 300\n'
(ROOT/'off.set').write_text(COMMON + 'limits/nodes = 20\n')
(ROOT/'feature.set').write_text(COMMON + 'limits/nodes = 100\npresolving/finitefibers/enabled = TRUE\n')
def solve(arm, name, setting, suffix):
    result = subprocess.run([EXES[arm], '-s', str(ROOT/setting), '-c', f'read /home/sgusev/minlp-bench-data/minlplib/nl/{name}.nl optimize display statistics quit'], env=ENV, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=120, check=True)
    (ROOT/f'{name}.{suffix}.log').write_text(result.stdout)
    def field(label):
        matches = re.findall(r'^'+label+r'\s*:\s*(.*)$', result.stdout, re.M)
        return matches[0] if matches else None
    lps = result.stdout.split('\nLP                 :', 1)[1].split('\nNLP relaxation', 1)[0]
    iterations = {}
    for line in lps.splitlines():
        match = re.match(r'\s{2}([^:]+):\s+\S+\s+\d+\s+(\d+)', line)
        if match: iterations[match[1].strip()] = int(match[2])
    return {'status': field('SCIP Status'), 'objective': field('Primal Bound').split(' (')[0], 'bound': field('Dual Bound'), 'nodes': int(field('Solving Nodes').split()[0]), 'lp_iterations': iterations, 'activation': re.findall(r'^finitefibers: .*', result.stdout, re.M)}
off = []
for name in ('nvs03','nvs10','nvs11','nvs15','gear'):
    records = [solve(arm,name,'off.set',f'{arm}-off-{repeat}') for arm in ('baseline','candidate') for repeat in (1,2)]
    assert all(record == records[0] for record in records), (name,records)
    off.append({'name':name, 'identical_four_runs':True, **records[0]})
(ROOT/'offcheck.json').write_text(json.dumps(off,indent=2))
print('Off-check: 5 instances, 2 baseline + 2 candidate runs each, all fields identical')
targets=[]
for name in ('nvs03','nvs04','nvs10','nvs11','nvs12','nvs15','nvs16','gear','gear2','gear3','st_e40'):
    targets.append({'name':name, **solve('candidate',name,'feature.set','on')})
(ROOT/'targets.json').write_text(json.dumps(targets,indent=2))
print(json.dumps(targets,indent=2))
