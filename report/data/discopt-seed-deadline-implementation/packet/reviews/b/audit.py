"""Independent saved-evidence audit. Imports no solver or third-party package."""
import ast
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
PACKET = HERE.parents[1]
REPO = Path('/home/sgusev/repo/discopt-dev')
BASE_EXPORT = Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/src')


def sha(data):
    return hashlib.sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '--no-optional-locks', *args], cwd=REPO)


def read_json(path):
    return json.loads(path.read_bytes())


source = read_json(PACKET / 'source.json')
head, base = source['head'], source['base']
assert head == 'fd23b5645440da93167f5a6f8bbbabe432548ac6'
assert base == '8740242d1688072bd9b444cc106a5b2370ccad86'
assert git('rev-parse', 'HEAD').decode().strip() == head
assert git('branch', '--show-current').decode().strip() == 'fix/native-seed-absolute-deadline'
assert not git('status', '--porcelain')
assert git('rev-parse', head + '^{tree}').decode().strip() == source['tree']
assert git('rev-parse', head + '^').decode().strip() == base
changed = git('diff', '--name-only', base, head).decode().splitlines()
assert set(changed) == set(source['changed_files'])
tracked = git('ls-tree', '-r', '--name-only', head, 'python/discopt').decode().splitlines()
tracked_py = {p for p in tracked if p.endswith('.py')}
assert tracked_py == set(source['package_python'])
assert len(tracked_py) == 377
for path, expected in (source['package_python'] | source['changed_files']).items():
    blob = git('show', head + ':' + path)
    assert sha(blob) == expected, ('git', path)
    assert (REPO / path).read_bytes() == blob, ('checkout', path)
    compile(blob, path, 'exec')
    if path in source['changed_files']:
        assert (PACKET / 'final-source' / path).read_bytes() == blob, ('snapshot', path)
patch = git('diff', base, head)
assert patch == (PACKET / 'final.patch').read_bytes()
git('diff', '--check', base, head)

old = git('show', base + ':python/discopt/solver.py').decode()
new = git('show', head + ':python/discopt/solver.py').decode()
before = 'deadline = _role2_horizon(time.perf_counter() + float(_NATIVE_SEED_HEURISTIC_S))'
after = '''deadline = _role2_deadline(time.perf_counter() + float(_NATIVE_SEED_HEURISTIC_S))
    # The seed consumers compare absolute clocks; None means no wall-clock cap.
    if deadline is None:
        deadline = math.inf'''
assert old.count(before) == 1
assert old.replace(before, after) == new
old_ast, new_ast = ast.parse(old), ast.parse(new)
old_functions = {n.name: ast.get_source_segment(old, n) for n in old_ast.body if isinstance(n, ast.FunctionDef)}
new_functions = {n.name: ast.get_source_segment(new, n) for n in new_ast.body if isinstance(n, ast.FunctionDef)}
assert set(old_functions) == set(new_functions)
assert [k for k in old_functions if old_functions[k] != new_functions[k]] == ['_native_kernel_seed']
old_inventory = git('show', base + ':python/tests/test_912_wall_budget_inventory.py').decode()
new_inventory = (REPO / 'python/tests/test_912_wall_budget_inventory.py').read_text()
assert old_inventory.replace(before, after.splitlines()[0]) == new_inventory

calls = []


def walk(node, owner='<module>'):
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        owner = node.name
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        if node.func.id in ('_native_kernel_seed', '_native_kernel_seed_candidates', '_role2_deadline', '_role2_horizon'):
            calls.append({'line': node.lineno, 'function': owner, 'call': ast.get_source_segment(new, node)})
    for child in ast.iter_child_nodes(node):
        walk(child, owner)


walk(new_ast)
recorded = read_json(PACKET / 'callers.json')
assert sorted(calls, key=lambda d: d['line']) == sorted(recorded, key=lambda d: d['line'])
assert [x['function'] for x in calls if x['call'].startswith('_native_kernel_seed(')] == ['_try_native_spatial_kernel']

build = read_json(PACKET / 'build-reuse.json')
assert len(build['candidate_build_inputs']) == build['count'] == 140
for path, rec in build['candidate_build_inputs'].items():
    blob = git('show', head + ':' + path)
    assert blob == git('show', base + ':' + path), path
    assert sha(blob) == rec['sha256'], path
    assert git('rev-parse', head + ':' + path).decode().strip() == rec['git_blob'], path
    assert (BASE_EXPORT / path).read_bytes() == blob, ('export', path)
artifact = build['artifact']
artifact_path = Path(artifact['path'])
assert str(artifact_path.resolve()) == artifact['resolved']
assert sha(artifact_path.read_bytes()) == artifact['sha256']
prior = build['prior_build_receipt']
assert sha(Path(prior['path']).read_bytes()) == prior['sha256']
before_state = read_json(PACKET / 'before.json')
assert str(artifact_path.readlink()) == before_state['extension']['link']
assert artifact['sha256'] == before_state['extension']['target_sha256']

imports = {}
for path in sorted((PACKET / 'checks').glob('*/identity.json')):
    identity = read_json(path)
    count = 0
    for name, rec in identity['imports'].items():
        p = Path(rec['path'])
        if p.suffix == '.py':
            rel = str(p.relative_to(REPO))
            assert rec['sha256'] == source['package_python'][rel], (path, name)
            assert sha(git('show', head + ':' + rel)) == rec['sha256'], (path, name)
            count += 1
        else:
            assert name == 'discopt._rust'
            assert rec['sha256'] == artifact['sha256']
            assert rec['resolved'] == artifact['resolved']
    assert identity['pycache_exists'] is False
    assert not (path.parent / 'pycache').exists()
    if identity['legacy_seed_override']:
        assert identity['legacy_seed_sha256'] == sha(old_functions['_native_kernel_seed'].encode())
    imports[path.parent.name] = {
        'recorded_git_head': identity['git_head'],
        'package_python_imports_matched_to_final_head': count,
        'total_imports': len(identity['imports']),
        'legacy_seed_override': identity['legacy_seed_override'],
        'identity_sha256': sha(path.read_bytes()),
        'argv': identity['argv'],
    }

expected_logs = {
    'new-regressions.log': '32 passed, 1 warning',
    'legacy-negative-control.log': '10 failed, 22 passed, 1 warning',
    'focused-final.log': '1 failed, 111 passed, 14 deselected, 2 warnings',
    'optional-jax-final.log': '1 passed',
    'ruff-check.log': 'All checks passed!',
    'ruff-format.log': '3 files already formatted',
}
for path, marker in expected_logs.items():
    assert marker in (PACKET / path).read_text(), path
assert (PACKET / 'legacy-negative-control.log').read_text().count('\nFAILED python/tests/test_native_seed_deadline.py::') == 10
files = ['source.json', 'final.patch', 'callers.json', 'author-audit.md', 'checks.json', 'build-reuse.json',
         'import-verification.json', 'run_checks.py', 'attempt-history.md', 'private-environment-packages.json',
         'optional-test-deps.log', *expected_logs]
bindings = {f: sha((PACKET / f).read_bytes()) for f in files}
report = {
    'status': 'PASS',
    'method': 'Read-only Git, source, AST and saved-evidence verification; no solver import or test run.',
    'head': head, 'base': base, 'tree': source['tree'],
    'branch': 'fix/native-seed-absolute-deadline',
    'source_json_sha256': sha((PACKET / 'source.json').read_bytes()),
    'changed_files': source['changed_files'],
    'package_python_files_verified': len(tracked_py),
    'changed_snapshots_verified': len(changed),
    'exact_patch_verified': True,
    'sole_changed_production_function': '_native_kernel_seed',
    'duration_and_absolute_helpers_unchanged': True,
    'solver_call_inventory_verified': len(calls),
    'build_inputs_verified_unchanged': 140,
    'artifact': artifact,
    'saved_run_imports': imports,
    'evidence_sha256': bindings,
    'current_checkout_clean': not bool(git('status', '--porcelain')),
}
(HERE / 'audit.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({k:v for k,v in report.items() if k not in ('saved_run_imports', 'evidence_sha256')}, indent=2))
