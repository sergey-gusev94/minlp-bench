from pathlib import Path
import datetime, hashlib, json, os, resource, subprocess, sys

O = Path(__file__).resolve().parent
B = O.parent.parent
S = Path('/home/sgusev/repo/scip-dev')

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1024*1024), b''):
            h.update(chunk)
    return h.hexdigest()

def save(p, obj):
    with p.open('x') as f:
        json.dump(obj, f, indent=2)
        f.write('\n'); f.flush(); os.fsync(f.fileno())

def verify(mapping):
    for p, expected in mapping.items():
        assert sha(p) == expected, p

resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
source_binding = json.loads((B/'build-attempt8/before-build.json').read_text())
for key in ['sources', 'headers', 'config', 'direct_libraries', 'compiler_sha256']:
    verify(source_binding[key])
production = json.loads((B/'build-attempt8/compile-results.json').read_text())
assert len(production) == 435
verify({x['command'][-1]: x['object_sha256'] for x in production})
verify(json.loads((B/'complete-build-binding.json').read_text())['actual_dependency_files'])
verify(json.loads((B/'build-attempt8/runtime-identities.json').read_text()))
assert sha(B/'build-attempt8/scip') == '79fecef4c781c43deed741dd5ed6e4a89b7da9cb113d418b51775510c3f0627d'
cmake = json.loads((B/'cmake-current-final2/before.json').read_text())
for k in ['objects', 'libraries', 'sources', 'all_configured_headers']:
    verify(cmake[k])

env = os.environ.copy()
env.update({k: '1' for k in ['OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'MKL_NUM_THREADS', 'NUMEXPR_NUM_THREADS']})
(O/'tmp').mkdir(exist_ok=True)
env['TMPDIR'] = str(O/'tmp')
programs = []
for directory in ['owners-round2-final', 'callers-round2-final', 'memory-round2-final', 'focused-round2-final']:
    for pre in sorted((B/directory).glob('*-run-before.json')):
        meta = json.loads(pre.read_text())
        stem = pre.name[:-len('-run-before.json')]
        programs.append((directory+'-'+stem, meta['command'], pre))
for name, meta in cmake['executables'].items():
    programs.append(('cmake-'+name, [meta['path']], B/'cmake-current-final2/before.json'))

results = []
for name, command, antecedent in programs:
    D = O/('replay-'+name)
    D.mkdir()
    native_dir = Path(command[0]).parent
    captured = {}
    if name.startswith('cmake-'):
        for key in ['objects', 'libraries', 'sources', 'all_configured_headers']:
            captured.update(cmake[key])
    else:
        for p in native_dir.glob('*-before.json'):
            data = json.loads(p.read_text())
            captured.update(data.get('inputs', {}))
    verify(captured)
    ldd = subprocess.check_output(['ldd', command[0]], text=True)
    runtime = {}
    for word in ldd.split():
        if word.startswith('/') and Path(word).is_file():
            runtime[word] = sha(word)
    pre = {'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
           'head': 'b4a481d944097755c652877421d4d40ba043f3fa',
           'base': 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',
           'subject_sha256': sha(B/'subject-manifest.json'),
           'command': command, 'cwd': str(D), 'binary_sha256': sha(command[0]),
           'author_preexecution_receipt': str(antecedent), 'author_receipt_sha256': sha(antecedent),
           'verified_sources_commands_config_objects': captured,
           'verified_production_receipt_sha256': sha(B/'build-attempt8/before-build.json'),
           'runtime': runtime, 'ldd': ldd, 'timeout_seconds': 180,
           'environment_overrides': {k: env[k] for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','TMPDIR']}}
    save(D/'before.json', pre)
    with (D/'stdout-stderr.log').open('xb', buffering=0) as log:
        try:
            result = subprocess.run(command, cwd=D, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=180)
            code = result.returncode
        except subprocess.TimeoutExpired:
            code = 124
        os.fsync(log.fileno())
    result = {'name': name, 'returncode': code, 'log_sha256': sha(D/'stdout-stderr.log'),
              'binary_sha256_after': sha(command[0]), 'before_sha256': sha(D/'before.json')}
    save(D/'result.json', result)
    results.append(result)
    print(name, code, flush=True)
save(O/'replay-results.json', {'results': results, 'passed': all(x['returncode'] == 0 for x in results),
     'production_objects_checked': len(production), 'dependencies_checked': 1316,
     'shared_test_core_objects_checked': len(cmake['objects'])})
assert all(x['returncode'] == 0 for x in results)
