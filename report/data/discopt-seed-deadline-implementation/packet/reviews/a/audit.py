"""Read-only byte and provenance audit; never imports the solver or runs tests."""
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess

PACKET = Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/discopt-seed-deadline')
REPO = Path('/home/sgusev/repo/discopt-dev')
OUT = PACKET / 'reviews/a'
BASE_SOURCE = Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/src')
HEAD = 'fd23b5645440da93167f5a6f8bbbabe432548ac6'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def git(*args):
    return subprocess.check_output(['git', '-C', str(REPO), *args], env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'})

def function(source, name):
    node = next(n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == name)
    return ast.get_source_segment(source, node)

manifest = json.loads((PACKET / 'source.json').read_bytes())
assert manifest['head'] == HEAD and manifest['base'] == BASE
assert git('rev-parse', 'HEAD').decode().strip() == HEAD
assert git('branch', '--show-current').decode().strip() == 'fix/native-seed-absolute-deadline'
assert git('rev-parse', HEAD + '^{tree}').decode().strip() == manifest['tree']
assert git('merge-base', BASE, HEAD).decode().strip() == BASE
assert not git('status', '--porcelain')
changed = git('diff', '--name-only', BASE, HEAD).decode().splitlines()
assert set(changed) == set(manifest['changed_files'])
changed_blobs = {}
for path, expected in manifest['changed_files'].items():
    blob = git('show', HEAD + ':' + path)
    assert sha(blob) == expected
    assert (REPO / path).read_bytes() == blob
    assert (PACKET / 'final-source' / path).read_bytes() == blob
    compile(blob, path, 'exec')
    changed_blobs[path] = {'sha256': expected, 'git_blob': git('rev-parse', HEAD + ':' + path).decode().strip(), 'bytes': len(blob)}
assert git('diff', BASE, HEAD) == (PACKET / 'final.patch').read_bytes()
subprocess.run(['git', '-C', str(REPO), 'diff', '--check', BASE, HEAD], check=True, env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'})

tracked_python = {p for p in git('ls-tree', '-r', '--name-only', HEAD, 'python/discopt').decode().splitlines() if p.endswith('.py')}
assert tracked_python == set(manifest['package_python'])
actual_python = {str(p.relative_to(REPO)) for p in (REPO / 'python/discopt').rglob('*.py')}
assert actual_python == tracked_python
for path, expected in manifest['package_python'].items():
    blob = git('show', HEAD + ':' + path)
    assert sha(blob) == expected and (REPO / path).read_bytes() == blob
    compile(blob, path, 'exec')

old_solver = git('show', BASE + ':python/discopt/solver.py').decode()
new_solver = (REPO / 'python/discopt/solver.py').read_text()
old_seed = function(old_solver, '_native_kernel_seed')
new_seed = function(new_solver, '_native_kernel_seed')
expected_seed = old_seed.replace(
    'deadline = _role2_horizon(time.perf_counter() + float(_NATIVE_SEED_HEURISTIC_S))',
    'deadline = _role2_deadline(time.perf_counter() + float(_NATIVE_SEED_HEURISTIC_S))\n'
    '    # The seed consumers compare absolute clocks; None means no wall-clock cap.\n'
    '    if deadline is None:\n'
    '        deadline = math.inf',
)
assert new_seed == expected_seed
assert old_solver.replace(old_seed, '<SEED>') == new_solver.replace(new_seed, '<SEED>')
helpers = {}
for name in ('_role2_horizon', '_role2_deadline', '_role2_budget', '_role1_remaining', '_role1_deadline'):
    excerpt = function(new_solver, name)
    assert excerpt == function(old_solver, name)
    helpers[name] = sha(excerpt.encode())
old_inventory = git('show', BASE + ':python/tests/test_912_wall_budget_inventory.py').decode()
new_inventory = (REPO / 'python/tests/test_912_wall_budget_inventory.py').read_text()
assert new_inventory == old_inventory.replace('deadline = _role2_horizon(time.perf_counter() + float(_NATIVE_SEED_HEURISTIC_S))', 'deadline = _role2_deadline(time.perf_counter() + float(_NATIVE_SEED_HEURISTIC_S))')

calls = []
def walk(node, current='<module>'):
    if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        current = node.name
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {'_role2_deadline', '_role2_horizon', '_native_kernel_seed', '_native_kernel_seed_candidates'}:
        calls.append({'line': node.lineno, 'function': current, 'call': ast.get_source_segment(new_solver, node)})
    for child in ast.iter_child_nodes(node):
        walk(child, current)
walk(ast.parse(new_solver))
assert sorted(calls, key=lambda x: x['line']) == sorted(json.loads((PACKET / 'callers.json').read_text()), key=lambda x: x['line'])

build = json.loads((PACKET / 'build-reuse.json').read_bytes())
assert len(build['candidate_build_inputs']) == build['count'] == 140
for path, entry in build['candidate_build_inputs'].items():
    head_blob = git('show', HEAD + ':' + path)
    assert git('show', BASE + ':' + path) == head_blob
    assert git('rev-parse', HEAD + ':' + path).decode().strip() == entry['git_blob']
    assert sha(head_blob) == entry['sha256']
    assert (REPO / path).read_bytes() == head_blob
    assert (BASE_SOURCE / path).read_bytes() == head_blob
artifact = build['artifact']
assert str(Path(artifact['path']).resolve()) == artifact['resolved']
assert sha(Path(artifact['path']).read_bytes()) == artifact['sha256'] == '8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224'
prior_receipt = Path(build['prior_build_receipt']['path'])
assert sha(prior_receipt.read_bytes()) == build['prior_build_receipt']['sha256']
prior = json.loads(prior_receipt.read_bytes())
for entry in prior['unchanged_rust_and_build_blobs']:
    assert build['candidate_build_inputs'][entry['path']]['git_blob'] == entry['git_blob']
assert prior['native_extension']['sha256'] == artifact['sha256']

imports = {}
for path in sorted((PACKET / 'checks').glob('*/identity.json')):
    d = json.loads(path.read_bytes())
    for name, entry in d['imports'].items():
        if Path(entry['path']).suffix == '.py':
            relative = str(Path(entry['path']).relative_to(REPO))
            assert entry['sha256'] == manifest['package_python'][relative]
            assert sha(Path(entry['path']).read_bytes()) == entry['sha256']
            assert entry['resolved'] == str(Path(entry['path']).resolve())
        elif name == 'discopt._rust':
            assert entry['sha256'] == artifact['sha256'] and entry['resolved'] == artifact['resolved']
    assert d['pycache_exists'] is False and not (path.parent / 'pycache').exists()
    if d['legacy_seed_override']:
        assert d['legacy_seed_sha256'] == sha(old_seed.encode())
    imports[path.parent.name] = {'imports': len(d['imports']), 'git_head_at_execution': d['git_head'], 'legacy_seed_override': d['legacy_seed_override'], 'package_imports_match_final': True, 'pycache_absent': True, 'identity_sha256': sha(path.read_bytes())}

evidence_paths = [PACKET / p for p in ('source.json', 'final.patch', 'callers.json', 'author-audit.md', 'checks.json', 'build-reuse.json', 'import-verification.json', 'run_checks.py', 'attempt-history.md', 'focused-final.log', 'new-regressions.log', 'legacy-negative-control.log', 'optional-jax-final.log', 'ruff-check.log', 'ruff-format.log', 'tool-install.log', 'optional-test-deps.log')]
evidence_paths += [Path('/home/sgusev/work/minlp-theory-speed-20261030/report-batch-next/launch-release.json'), Path('/home/sgusev/worktrees/minlp-campaign-report/PROTOCOL.md'), Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/discopt-nonbinding-off-correction/ready.json'), Path('/home/sgusev/worktrees/minlp-campaign-report/report/chapters/evidence/discopt-clock-qualification.tex')]
result = {
    'status': 'PASS',
    'head': HEAD, 'base': BASE, 'tree': manifest['tree'], 'branch': 'fix/native-seed-absolute-deadline',
    'source_json_sha256': sha((PACKET / 'source.json').read_bytes()),
    'changed_files': changed_blobs,
    'package_python_verified_and_compiled_in_memory': len(tracked_python),
    'production_change_exactly_helper_substitution_and_none_adapter': True,
    'unchanged_helpers_source_sha256': helpers,
    'caller_inventory_matches_ast': True, 'caller_entries': len(calls),
    'build_inputs_verified_against_final_base_checkout_and_immutable_export': 140,
    'prior_build_receipt_input_count': len(prior['unchanged_rust_and_build_blobs']),
    'native_artifact': artifact, 'ignored_extension_link': os.readlink(REPO / 'python/discopt/_rust.abi3.so'),
    'saved_run_identity_verification': imports,
    'evidence_sha256': {str(p): sha(p.read_bytes()) for p in evidence_paths},
    'independent_runtime_tests_run': False, 'solver_imported': False,
    'tracked_checkout_clean': not git('status', '--porcelain').strip(),
}
(OUT / 'audit.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
