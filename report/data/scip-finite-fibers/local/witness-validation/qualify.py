"""Final exact-option activations and deterministic feature-off comparisons."""
from pathlib import Path
import hashlib
import json
import os
import re
import subprocess

HERE = Path(__file__).resolve().parent
TREE = Path('/home/sgusev/worktrees/minlp-scip-finite-fibers')
BINARIES = {
    'baseline': '/home/sgusev/build-scip/fix-244-245/release/build/bin/scip',
    'candidate': '/home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers/bin/scip',
}
ENV = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
           MKL_NUM_THREADS='1', BLIS_NUM_THREADS='1')
COMMON = 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/time = 600\n'
(HERE / 'off.set').write_text(COMMON + 'limits/nodes = 20\n')
(HERE / 'on.set').write_text(COMMON + 'limits/nodes = 100\npresolving/finitefibers/enabled = TRUE\n')


def solve(arm, name, enabled, repeat):
    setting = HERE / ('on.set' if enabled else 'off.set')
    cmd = [BINARIES[arm], '-s', str(setting), '-c',
           f'read /home/sgusev/minlp-bench-data/minlplib/nl/{name}.nl optimize display statistics quit']
    result = subprocess.run(cmd, env=ENV, text=True, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=180, check=True)
    log = HERE / f'{name}-{arm}-{"on" if enabled else "off"}-{repeat}.log'
    log.write_text(result.stdout)

    def field(label):
        match = re.search(r'^' + label + r'\s*:\s*(.*)$', result.stdout, re.M)
        if match is None:
            raise AssertionError((name, arm, label, log))
        return match.group(1)

    lp_text = re.split(r'\n[^ \t\n]', result.stdout.split('\nLP                 :', 1)[1], maxsplit=1)[0]
    lp_rows = {}
    for line in lp_text.splitlines()[1:]:
        match = re.match(r'\s+([^:]+):\s+\S+\s+(\d+)\s+(\d+)', line)
        if match:
            lp_rows[match[1].strip()] = {'calls': int(match[2]), 'iterations': int(match[3])}
    assert len(lp_rows) == 9, (name, arm, lp_rows)
    record = {
        'status': field('SCIP Status'),
        'objective': field('Primal Bound').split(' (', 1)[0],
        'bound': field('Dual Bound'),
        'nodes': int(field('Solving Nodes').split()[0]),
        'lp_rows': lp_rows,
        'activation': re.findall(r'^finitefibers: .*', result.stdout, re.M),
    }
    return {'arm': arm, 'name': name, 'command': cmd, 'record': record,
            'log': log.name, 'sha256': hashlib.sha256(log.read_bytes()).hexdigest()}


off = []
for name in ('nvs03', 'nvs10', 'nvs11', 'nvs15', 'gear'):
    observations = [solve(arm, name, False, repeat)
                    for arm in ('baseline', 'candidate') for repeat in (1, 2)]
    assert all(r['record'] == observations[0]['record'] for r in observations), (name, observations)
    off.append({'name': name, 'all_four_equal': True, 'observations': observations})
(HERE / 'offcheck.json').write_text(json.dumps(off, indent=2) + '\n')

targets = [solve('candidate', name, True, 1) for name in
           ('nvs03', 'nvs04', 'nvs10', 'nvs11', 'nvs12', 'nvs15', 'nvs16',
            'gear', 'gear2', 'gear3', 'st_e40')]
for r in targets:
    assert 'optimal' in r['record']['status'], r
    if r['name'] != 'nvs12':
        assert r['record']['activation'], r
(HERE / 'targets.json').write_text(json.dumps(targets, indent=2) + '\n')
metadata = {
    'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=TREE, text=True).strip(),
    'clean': not subprocess.check_output(['git', 'status', '--porcelain'], cwd=TREE, text=True).strip(),
    'candidate_binary_sha256': hashlib.sha256(Path(BINARIES['candidate']).read_bytes()).hexdigest(),
    'candidate_library_sha256': hashlib.sha256(Path('/home/sgusev/build-scip/minlp-campaign-20261027/scip-finite-fibers/lib/libscip.so').read_bytes()).hexdigest(),
    'off_observations': sum(len(r['observations']) for r in off),
    'off_instance_count': len(off),
    'all_off_fields_equal': True,
    'target_count': len(targets),
    'target_activations': [r['name'] for r in targets if r['record']['activation']],
    'timing_claim': False,
    'limits': {'nodes_off': 20, 'nodes_target': 100, 'seconds_nonbinding': 600},
    'candidate_options': 'presolving/finitefibers/enabled=TRUE',
}
(HERE / 'qualification.json').write_text(json.dumps(metadata, indent=2) + '\n')
print(json.dumps(metadata, indent=2))
