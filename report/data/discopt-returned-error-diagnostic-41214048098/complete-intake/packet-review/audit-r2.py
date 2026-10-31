from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess
import tarfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-telemetry-diagnostic-20261031'
O = B / 'discopt-telemetry-intake-20261031/packet-review'
W = Path('/home/sgusev/.t3/worktrees/minlp-bench/t3-5e66d9c3')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
BASE = '255831890a6a446257916e8f9e2df039976a9456'
HEAD = '7c02bbc8db330f7eef27be26d1af2ac166aee2c2'
checks = []
inputs = {}


def check(name, result):
    checks.append({'check': name, 'pass': bool(result)})
    assert result, name


def hashed(path):
    data = path.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    inputs[str(path)] = {'bytes': len(data), 'sha256': digest}
    return digest


def read(name):
    path = P / name
    hashed(path)
    return json.loads(path.read_text())


def git_bytes(ref, name):
    data = subprocess.check_output(['git', '-C', str(W), 'show', ref + ':' + name])
    inputs['git:' + ref + ':' + name] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    return data


seal = read('SEAL.json')
check('final manifest seal', hashed(P / 'MANIFEST.json') == seal['manifest_sha256'])
check('final readiness seal', hashed(P / 'final-readiness.json') == seal['final_readiness_sha256'])
manifest = read('MANIFEST.json')
check('105 declared payloads', len(manifest['files']) == seal['files'] == 105)
for name, entry in manifest['files'].items():
    check('safe packet name ' + name, not Path(name).is_absolute() and '..' not in Path(name).parts)
    check('packet payload ' + name, hashed(P / name) == entry['sha256'] and (P / name).stat().st_size == entry['bytes'])
physical = {str(path.relative_to(P)) for path in P.rglob('*') if path.is_file()}
check('complete physical packet file closure', physical == set(manifest['files']) | {'MANIFEST.json', 'SEAL.json'})
preseal = read('PRE-DISPATCH-SEAL.json')
check('pre-dispatch manifest seal', hashed(P / 'PRE-DISPATCH-MANIFEST.json') == preseal['manifest_sha256'])
check('pre-dispatch readiness seal', hashed(P / 'readiness.json') == preseal['readiness_sha256'])
pre_dispatch_appends = []
for name, expected in read('PRE-DISPATCH-MANIFEST.json')['files'].items():
    current_sha = hashed(P / name)
    if current_sha == expected:
        check('pre-dispatch payload ' + name, True)
        continue
    check('only incident append differs from pre-dispatch bytes', name == 'incidents.jsonl')
    raw = (P / name).read_bytes()
    positions = [index + 1 for index, value in enumerate(raw) if value == 10
                 and hashlib.sha256(raw[:index + 1]).hexdigest() == expected]
    check('unique exact pre-dispatch incident prefix', positions == [354])
    original = raw[:positions[0]]
    appended = raw[positions[0]:]
    rows = [json.loads(line) for line in appended.splitlines()]
    check('append contains only disclosed source-fix/local-orchestration/correlation history',
          [row['action'] for row in rows] == ['v1 changed-SOURCE review', 'one-shot shell orchestration',
          'single allowed post-request run-list correlation'])
    (O / 'pre-dispatch-incidents-original-prefix.jsonl').write_bytes(original)
    (O / 'post-dispatch-incidents-appended-suffix.jsonl').write_bytes(appended)
    pre_dispatch_appends.append({'path': name, 'original_prefix_bytes': len(original),
        'original_prefix_sha256': expected, 'current_sha256': current_sha,
        'appended_rows': len(rows), 'interpretation': 'Exact old bytes remain as authenticated prefix; later disclosure-only rows append.'})
ready = read('readiness.json')
for name, expected in ready['bindings'].items():
    check('ready control ' + name, hashed(P / name) == expected)
check('ready all gates', ready['all_gates_pass'] and all(ready['checks'].values()) and not ready['unresolved_material_findings'])
final = read('final-readiness.json')
for label, name in [('readiness_sha256', 'readiness.json'), ('dispatch_receipt_sha256', 'dispatch-receipt.json'), ('handoff_sha256', 'HANDOFF.md')]:
    check('final readiness ' + label, final[label] == hashed(P / name))
check('final qualification and one POST', final['test_count'] == 29 and final['independent_final_SOURCE_passes'] == 2 and final['POST_attempts'] == 1 and final['HTTP_status'] == 204)
subject = read('subject-final.json')
repo_files = sorted(name for name in subject['files'] if not name.startswith('packet/'))
check('four repository files', len(repo_files) == 4)
changed = subprocess.check_output(['git', '-C', str(W), 'diff', '--name-only', BASE, HEAD]).decode().splitlines()
check('exact four-file immutable Git delta', sorted(changed) == repo_files)
for name in repo_files:
    data = git_bytes(HEAD, name)
    check('published source bytes ' + name, data == (P / 'source-final' / name).read_bytes())
    check('published source hash ' + name, hashlib.sha256(data).hexdigest() == subject['files'][name])
for label in ['a', 'b']:
    review = read('review-' + label + '-final.json')
    check('SOURCE ' + label + ' PASS and exact head', review['verdict'] == 'PASS' and review['head'] == HEAD and review['base'] == BASE and not review['findings'])
    for name, expected in review['file_sha256'].items():
        path = P / name[7:] if name.startswith('packet/') else P / 'source-final' / name
        check('SOURCE ' + label + ' subject ' + name, hashed(path) == expected)
    if label == 'a':
        for name, expected in review['check_log_sha256'].items():
            check('SOURCE A execution record ' + name, hashed(P / name) == expected)
    else:
        for key, name in [('test_log_sha256', 'reviewer-b-tests-final.log'),
                          ('full_test_log_sha256', 'tests-v2.log'), ('cache_log_sha256', 'cache-check-v2.log')]:
            check('SOURCE B execution record ' + name, hashed(P / name) == review['scoped_fix_recheck'][key])
    prior = review['prior_review'] if label == 'a' else review['prior_complete_review']
    check('retained prior SOURCE ' + label, hashed(P / prior['path']) == prior['sha256'])
fix = read('review-fix-disposition.json')
check('nested exact_source fix retained', 'dict' in fix['finding'] and 'Remove exact_source' in fix['fix'] and fix['prior_evidence_retained'])

worker = git_bytes(HEAD, 'solvers/discopt_worker.py')
old_worker = git_bytes(BASE, 'solvers/discopt_worker.py')
new_ast = ast.parse(worker)
old_ast = ast.parse(old_worker)
functions = lambda node: {item.name: item for item in node.body if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))}
nf, of = functions(new_ast), functions(old_ast)
check('legacy number conversion unchanged', ast.dump(nf['number'], include_attributes=False) == ast.dump(of['number'], include_attributes=False))
new_main = nf['main']
removed = 0
for node in ast.walk(new_main):
    if hasattr(node, 'body') and isinstance(node.body, list):
        kept = []
        for item in node.body:
            is_diagnostics = isinstance(item, ast.Expr) and isinstance(item.value, ast.Call) and isinstance(item.value.func, ast.Attribute) and isinstance(item.value.func.value, ast.Name) and item.value.func.value.id == 'rec' and item.value.func.attr == 'update' and len(item.value.args) == 1 and isinstance(item.value.args[0], ast.Call) and isinstance(item.value.args[0].func, ast.Name) and item.value.args[0].func.id == 'diagnostics'
            if is_diagnostics:
                removed += 1
            else:
                kept.append(item)
        node.body = kept
check('single post-extraction diagnostics addition', removed == 1)
check('legacy main AST otherwise identical', ast.dump(new_main, include_attributes=False) == ast.dump(of['main'], include_attributes=False))
for name in ['bench.py', '.github/workflows/bench.yml']:
    check('unchanged owning context ' + name, git_bytes(HEAD, name) == git_bytes(BASE, name) == (P / 'unchanged-context' / name).read_bytes())
check('bounded scalar and distinct returned_error static contract', b'value[:2000]' in worker and b'type(value)' in worker and b'"returned_error" if field == "error"' in worker and b'"exact_source"' not in worker)
for name in ['source-final/tests/test_discopt_worker.py', 'select_cohort.py', 'check_cache.py', 'submit_once.py']:
    ast.parse((P / name).read_text())
    check('parse supplied source as data ' + name, True)
log = (P / 'tests-v2.log').read_text()
check('retained29-pass unit log', 'Ran 29 tests' in log and log.rstrip().endswith('OK') and not re.search(r'(?m)^FAILED|^FAIL:|^ERROR:', log))
cache = json.loads((P / 'cache-check-v2.log').read_text())
check('supplied fake cache experiment scope', cache['PASS'] and cache['fake_solves_only'] and cache['build_recipe_unchanged'] and cache['canonical_full_cache_untouched'] and cache['diagnostic_base_solves'] == cache['diagnostic_cand_solves'] == 8)
builds = ['solvers/build_discopt.sh', 'solvers/toolchain.env', 'solvers/discopt-constraints.txt']
def fixture_recipe(ref, extra):
    digest = hashlib.sha256()
    for name in builds + extra:
        digest.update(name.encode() + b'\0' + git_bytes(ref, name))
    digest.update(b'fixture-package\n')
    return digest.hexdigest()[:12]
check('independent unchanged build recipe bytes', fixture_recipe(BASE, []) == fixture_recipe(HEAD, []))
check('independent fixture results recipe change', fixture_recipe(BASE, ['solvers/discopt_worker.py']) == cache['fixture_old_results_recipe'] and fixture_recipe(HEAD, ['solvers/discopt_worker.py']) == cache['fixture_new_results_recipe'] and cache['fixture_old_results_recipe'] != cache['fixture_new_results_recipe'])

for name, entry in read('external-bindings.json').items():
    check('external named source ' + name, hashed(Path(name)) == entry['sha256'] == hashed(P / entry['copy']))
for name, entry in read('portable-inputs.json')['copies'].items():
    check('portable selection input ' + name, hashed(P / name) == entry['sha256'] == hashed(Path(entry['origin'])))
normalized_lines = (P / 'inputs/paired-normalized.jsonl').read_bytes().splitlines(keepends=True)
rows = [json.loads(line) for line in normalized_lines]
lookup = {row['instance']: (number, row, line) for number, (row, line) in enumerate(zip(rows, normalized_lines), 1)}
full = [name for name in (P / 'inputs/full1609.txt').read_text().splitlines() if name and not name.startswith('#')]
check('complete accepted normalized/full input scope', len(rows) == len(lookup) == len(set(full)) == 1609 and set(lookup) == set(full))
errors = sorted((row for row in rows if row['cand_class'] == 'error'), key=lambda row: row['instance'])
early = [row for row in errors if row['cand_wall'] < 5]
selected = []
for warning in [True, False]:
    eligible = [row for row in early if row['cand_warning'] is warning]
    check('early stratum present ' + str(warning), len(eligible) >= 2)
    selected += [('early-warning' if warning else 'early-no-warning', row) for row in eligible[:2]]
used = {row['instance'] for _, row in selected}
near = [row for row in errors if row['cand_wall'] >= 50 and row['instance'] not in used]
first = near[0]
prefix = lambda name: (re.match('[A-Za-z]+', name).group() if re.match('[A-Za-z]+', name) else name[0])
second = next(row for row in near[1:] if prefix(row['instance']) != prefix(first['instance']))
selected += [('near-cap-first', first), ('near-cap-distinct-prefix', second)]
used.update([first['instance'], second['instance']])
feasible = sorted((row for row in rows if row['cand_status'] == 'feasible' and row['cand_class'] == 'limit' and row['instance'] not in used), key=lambda row: row['instance'])
selected += [('feasible-formerly-finished', next(row for row in feasible if row['base_class'] in ['solved', 'unverified'])),
             ('feasible-both-limit', next(row for row in feasible if row['both_limit']))]
selected.sort(key=lambda item: item[1]['instance'])
cohort = read('cohort-selection.json')
raw = (P / 'inputs/original-results.jsonl').read_bytes().splitlines(keepends=True)
check('eight selected distinct names and sorted set file', len({row['instance'] for _, row in selected}) == 8 and [row['instance'] for _, row in selected] == [name for name in (P / 'source-final/sets/diag-discopt-affine-telemetry-20261031.txt').read_text().splitlines() if name and not name.startswith('#')])
check('frozen rule binds cohort', cohort['rule_sha256'] == hashed(P / 'cohort-rule.json') and cohort['input_bindings'] == read('cohort-input-bindings.json'))
for (stratum, row), saved in zip(selected, cohort['selected']):
    number, value, line = lookup[row['instance']]
    check('independent selected row ' + row['instance'], saved['row'] == value and saved['stratum'] == stratum and saved['normalized_line'] == number and saved['normalized_line_sha256'] == hashlib.sha256(line).hexdigest())
    for arm in ['base', 'cand']:
        line = raw[row[arm + '_line'] - 1]
        value = json.loads(line)
        check('exact original selected arm ' + row['instance'] + '/' + arm, hashlib.sha256(line).hexdigest() == row[arm + '_line_sha256'] and (value['name'], value['arm']) == (row['instance'], arm))
for name, expected in cohort['input_bindings'].items():
    path = W / name if not Path(name).is_absolute() else Path(name)
    check('preselection input binding ' + name, hashed(path) == expected)

request = read('dispatch-inputs.json')
journal = read('SUBMITTING_ONCE.json')
receipt = read('dispatch-receipt.json')
command = read('dispatch-command.json')
check('one-shot accepted request receipt', receipt['POST_attempts'] == 1 and receipt['accepted_HTTP_response'] and not receipt['retried'] and not receipt['monitored'] and command['returncode'] == 0 and not command['timed_out'])
check('actual HTTP204 bytes retained', re.search(rb'HTTP/\S+ 204', (P / 'dispatch.stdout').read_bytes()) is not None)
check('journal precedes accepted receipt', journal['UTC'] < receipt['UTC'] and journal['inputs_sha256'] == hashed(P / 'dispatch-inputs.json') and journal['pre_dispatch_seal_sha256'] == hashed(P / 'PRE-DISPATCH-SEAL.json') and journal['readiness_sha256'] == hashed(P / 'readiness.json'))
check('exact authorized diagnostic request', request == {'ref': 't3/worker-record-diagnostics', 'inputs': {'solver': 'discopt', 'candidate': 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c', 'base': '8740242d1688072bd9b444cc106a5b2370ccad86', 'set': 'diag-discopt-affine-telemetry-20261031', 'time_limit': '60', 'workers': '24', 'cpus': '', 'base_opts': '', 'cand_opts': '', 'fresh_base': False}})
check('supplied live gates all pass', read('live-readiness.json')['all_live_gates_pass'])
check('source qualification and cohort ceilings', ready['authorized_POST_ceiling'] == 1 and ready['CAND_solve_ceiling'] == ready['normal_BASE_solve_ceiling'] == 8 and ready['both_feature_holds_remain'])
for name in ['runs-before.stdout', 'runs-after.stdout']:
    value = json.loads((P / name).read_text())
    check('bounded branch-filtered run-list record ' + name, 'workflow_runs' in value)
    check('bounded branch-filtered command ' + name, 'branch=t3%2Fworker-record-diagnostics' in read(name.replace('.stdout', '-command.json'))['argv'][-1])

archive = P.with_suffix('.tar.gz')
archive_sha = hashed(archive)
archive_files = {}
with tarfile.open(archive, 'r:gz') as stream:
    for item in stream:
        check('safe archive member ' + item.name, not Path(item.name).is_absolute() and '..' not in Path(item.name).parts)
        if item.isdir():
            continue
        check('regular inert archive member ' + item.name, item.isfile())
        name = item.name.removeprefix(P.name + '/')
        check('unique archive member ' + name, name not in archive_files)
        data = stream.extractfile(item).read()
        digest = hashlib.sha256(data).hexdigest()
        check('archive exact bytes ' + name, digest == hashed(P / name) and len(data) == (P / name).stat().st_size)
        archive_files[name] = {'bytes': len(data), 'sha256': digest}
check('portable archive complete107 regular payload/control bytes', set(archive_files) == physical)

protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
staged = set(subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).decode().split('\0'))
for name, expected in protected.items():
    check('protected original ' + name, hashed(R / name) == expected and name not in staged)
result = {'verdict': 'PASS', 'scope': 'Bounded complete code/cohort/qualification/accepted-request packet intake, reusing existing two SOURCE reviews; not a new SOURCE/DATA/report/native/speed/release vote.',
    'checks': len(checks), 'input_paths_hashed': len(inputs), 'head': HEAD, 'base': BASE,
    'packet_payload_files': 105, 'packet_physical_files': len(physical), 'archive_sha256': archive_sha,
    'archive_members': len(archive_files), 'cohort': [row['instance'] for _, row in selected],
    'pre_dispatch_incident_appends': pre_dispatch_appends, 'required_findings': [], 'both_feature_holds_remain': True,
    'protected476_exact_UNSTAGED': True,
    'no_saved_program_native_build_test_solve_remote_or_mutation': True,
    'limitations': ['HTTP204 proves acceptance of the request, not run identity or completion.', 'Live-ref and test/cache execution evidence is supplied; no remote refresh or test replay was done.', 'Fake lock recipe values and saved fixture do not attest runner packages/cache/runtime.', 'Eight cases are development-exposed diagnosis, not a holdout or census.', 'Diagnostics are solver-reported claims, not independent causes/points/certificates.', 'Original full1609 comparison remains on harness255; no diagnostic rescore or baseline/default/merge action.', 'Physical runtime, heavy archives and original artifact ZIPs are external to this selected packet.']}
(O / 'audit-result-r2.json').write_text(json.dumps({'summary': result, 'checks': checks, 'input_bindings': inputs,
    'archive_members': archive_files}, indent=2) + '\n')
print(json.dumps(result, indent=2))
