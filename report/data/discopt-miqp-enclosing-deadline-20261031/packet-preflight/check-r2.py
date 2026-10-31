from pathlib import Path
import ast
import hashlib
import json
import os
import re
import stat
import subprocess
import zipfile

P = Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/discopt-miqp-enclosing-deadline-20261031')
B = P.parents[1]
O = Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-miqp-deadline-intake-20261031/packet-preflight')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
G = Path('/home/sgusev/repo/discopt-dev')
BASE = 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
HEAD = 'b8c685459b693ee67a720fa1a120145a91cde758'
NATIVE = '6cebc952b4836c47837397ee574960aac960e10fe5214fc6868d6f6476268988'
checks = []

def check(name, ok, detail=None):
    checks.append({'name': name, 'ok': bool(ok), 'detail': detail})
    if not ok:
        raise AssertionError(name + ': ' + str(detail))

def sha_bytes(v):
    return hashlib.sha256(v).hexdigest()

def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for c in iter(lambda: f.read(1024 * 1024), b''):
            h.update(c)
    return h.hexdigest()

def read(f):
    return json.loads((P / f).read_text())

def git(*a, cwd=G):
    return subprocess.check_output(['git', *a], cwd=cwd)

def verify_regular(p, v, name):
    check(name + ':regular', stat.S_ISREG(p.lstat().st_mode))
    check(name + ':size/hash', p.stat().st_size == v['bytes'] and sha(p) == v['sha256'])

def run():
    O.mkdir(parents=True, exist_ok=True)
    expected = {'SEAL.json': '5f319307d9cefae5300b23cd6d4f8c87ef25982c808b1464b083d8eaf076766d',
                'manifest.json': 'f55a4f9d569c7f9d43ee24b5b06f00157798e713a0209919e298cb0b9a44d1ad',
                'ready.json': '76fd0f5e18d9fb09f4019fbf75f95b862de59f61b4cbb1b669a675fb4bfd9e28'}
    for f, h in expected.items():
        check('terminal:' + f, sha(P / f) == h)
    seal, manifest, ready = read('SEAL.json'), read('manifest.json'), read('ready.json')
    check('terminal graph', seal['manifest_sha256'] == expected['manifest.json'] and seal['ready_sha256'] == expected['ready.json'] and ready['manifest_sha256'] == expected['manifest.json'])
    check('terminal exclusions', set(manifest['excludes']) == set(expected) and not set(expected) & set(manifest['files']))
    check('payload count', len(manifest['files']) == 1487)
    for f, v in manifest['files'].items():
        verify_regular(P / f, v, 'payload:' + f)
    inv = read('heavy-artifact-inventory.json')
    check('heavy inventory count', len(inv['files']) == 5073)
    heavy_bytes = 0
    heavy_symlinks = 0
    for f, v in inv['files'].items():
        p = P / f
        check('heavy confined:' + f, not Path(f).is_absolute() and '..' not in Path(f).parts)
        if 'symlink' in v:
            check('heavy symlink:' + f, p.is_symlink() and os.readlink(p) == v['symlink'])
            heavy_symlinks += 1
        else:
            check('heavy ancestor:' + f, not any(x.is_symlink() for x in p.parents if x != P and P in x.parents))
            verify_regular(p, v, 'heavy:' + f)
            heavy_bytes += v['bytes']
    declared = set(manifest['files']) | set(expected) | set(inv['files'])
    actual = {str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() or p.is_symlink()}
    extras = sorted(actual - declared)
    check('all files accounted', not extras, extras)
    runtime = read('runtime-map-r4.json')
    check('exact source identities', runtime['base'] == BASE and runtime['head'] == HEAD and ready['base'] == BASE and ready['head'] == HEAD)
    changed = set(git('diff', '--name-only', BASE, HEAD).decode().splitlines())
    check('nine changed files', changed == set(runtime['source']) and len(changed) == 9)
    check('eight production files', len([f for f in changed if not f.startswith('python/tests/')]) == 8)
    wheel = Path(runtime['wheel']['path'])
    check('wheel byte identity', sha(wheel) == runtime['wheel']['sha256'])
    with zipfile.ZipFile(wheel) as z:
        for f, v in runtime['source'].items():
            data = git('show', HEAD + ':' + f)
            check('head source:' + f, sha_bytes(data) == v['head_sha256'] and len(data) == v['bytes'])
            check('copied source:' + f, sha(P / 'source-final-r4' / f) == v['head_sha256'])
            if v.get('base_tree_entry') is None:
                check('genuine base absence:' + f, not git('ls-tree', BASE, '--', f))
            else:
                check('base source:' + f, sha_bytes(git('show', BASE + ':' + f)) == v['base_sha256'])
            if f.startswith('python/discopt/'):
                check('installed/runtime source:' + f, sha(Path(v['loaded_path'])) == v['head_sha256'] and sha(Path(v['runtime_path'])) == v['head_sha256'])
                check('wheel source:' + f, sha_bytes(z.read(f.removeprefix('python/'))) == v['head_sha256'])
        check('wheel native', sha_bytes(z.read('discopt/_rust.abi3.so')) == NATIVE)
    for f, v in runtime['cargo_inputs'].items():
        check('unchanged native/build Git:' + f, git('rev-parse', BASE + ':' + f) == git('rev-parse', HEAD + ':' + f) and git('rev-parse', HEAD + ':' + f).decode().strip() == v['blob'])
        check('native/build source hash:' + f, sha_bytes(git('show', HEAD + ':' + f)) == v['sha256'])
    for k, v in runtime['modules'].items():
        check('loaded module:' + k, sha(Path(v['path'])) == v['sha256'])
        for x in v.get('shared_objects', []):
            check('loaded shared object:' + x['path'], sha(Path(x['path'])) == x['sha256'])
    check('native module expected', runtime['modules']['discopt._rust']['sha256'] == NATIVE)
    for v in runtime['native_build_outputs']:
        check('native build output:' + v['path'], sha(Path(v['path'])) == NATIVE)
    for f in ['crates/discopt-core/src/bnb/tree_manager.rs', 'crates/discopt-core/src/bnb/milp_driver.rs', 'crates/discopt-python/src/bnb_bindings.rs']:
        check('result sibling absent:' + f, git('show', BASE + ':' + f) == git('show', HEAD + ':' + f))
    trees = {r: ast.parse(git('show', r + ':python/discopt/solver.py')) for r in [BASE, HEAD]}
    for name in ['_solve_miqp_bb', '_solve_nlp_bb', '_withhold_stale_certificate', '_matrix_solution_feasible']:
        dumps = []
        for rev, tree in trees.items():
            found = [n for n in ast.walk(tree) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == name]
            check('guard unique:' + rev + ':' + name, len(found) == 1)
            dumps.append(ast.dump(found[0], include_attributes=False))
        check('guard unchanged:' + name, dumps[0] == dumps[1])
    for f in ['python/discopt/solvers/qp_pounce.py']:
        a = ast.dump(ast.parse(git('show', '66a7b760abaad4130fa32496bd3744290cbb3f91:' + f)), include_attributes=False)
        z = ast.dump(ast.parse(git('show', HEAD + ':' + f)), include_attributes=False)
        check('final formatting AST unchanged:' + f, a == z)
    for role in ['one', 'two']:
        receipt = read(f'reviews/{role}/receipt-r4.json')
        check('final SOURCE verdict:' + role, receipt['verdict'] == 'SOURCE PASS' and receipt['unconditional'] and receipt['complete_changed_source_review'] and receipt['head'] == HEAD and receipt['base'] == BASE and not receipt['required_findings'] and not receipt['conditions'])
        old = P / f'reviews/{role}/receipt-r3.json'
        bound = receipt.get('reused_receipt_sha256') or receipt['artifacts_sha256']['receipt-r3.json']
        check('reused complete r3 receipt:' + role, sha(old) == bound)
        older = json.loads(old.read_text())
        check('prior complete verdict:' + role, older['verdict'] == 'SOURCE PASS' and older['unconditional'])
        check('initial request changes preserved:' + role, 'REQUEST_CHANGES' in (P / f'reviews/{role}/receipt-r1.json').read_text() or 'REQUEST CHANGES' in (P / f'reviews/{role}/receipt-r1.json').read_text())
    for x in ready['two_unconditional_complete_changed_source_reviews']:
        check('ready SOURCE receipt:' + x['path'], sha(P / x['path']) == x['sha256'])
    logs = {f: (P / f).read_text() for f in ['wheel-tests-r4.log', 'tests-r7.log', 'recovery-controls-r3.log', 'smoke-focused.log', 'fresh-native-source.log', 'fresh-native-capture.log', 'base-controls.log', 'tests-r3.log']}
    for f in ['wheel-tests-r4.log', 'tests-r7.log']:
        check('final focused result:' + f, re.search(r'145 passed, 2 skipped', logs[f]) is not None)
    for f, text in [('recovery-controls-r3.log', '8 passed'), ('smoke-focused.log', '2 passed'), ('fresh-native-source.log', '1 passed'), ('fresh-native-capture.log', '1 passed')]:
        check('recorded control:' + f, text in logs[f])
    names = lambda s: sorted(set(re.findall(r'^FAILED\s+(.+?)(?:\s+-\s+|$)', s, re.M)))
    failures_base, failures_cand = names(logs['base-controls.log']), names(logs['tests-r3.log'])
    check('six exact-base failure names', len(failures_base) == 6 and failures_base == failures_cand, failures_base)
    source_test = ast.parse(git('show', HEAD + ':python/tests/test_enclosing_deadline.py'))
    test_functions = [n for n in ast.walk(source_test) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    tests = [n.name for n in test_functions]
    case_count = 0
    for node in test_functions:
        variants = 1
        for deco in node.decorator_list:
            if isinstance(deco, ast.Call) and getattr(deco.func, 'attr', '') == 'parametrize':
                check('literal parameter-list:' + node.name, len(deco.args) > 1 and isinstance(deco.args[1], (ast.List, ast.Tuple)))
                variants *= len(deco.args[1].elts)
        case_count += variants
    check('27 new deadline cases', len(tests) == 25 and case_count == 27, {'functions': tests, 'parameterized_cases': case_count})
    pre = read('preflight.json')
    for path, before in pre.items():
        if not isinstance(before, dict) or 'runtime_ignored' not in before:
            continue
        root = Path(path)
        check('preserved head:' + path, git('rev-parse', 'HEAD', cwd=root).decode().strip() == before['head'])
        check('preserved tracked/worktree cleanliness:' + path, git('status', '--porcelain=v1', '--untracked-files=all', cwd=root).decode().strip() == before['status'])
        for f, v in before['runtime_ignored'].items():
            q = root / f
            if v['symlink'] is not None:
                check('preserved ignored symlink:' + str(q), q.is_symlink() and os.readlink(q) == v['symlink'])
                # Only the explicitly captured original native extension's
                # recorded absolute target is read; no generic symlink walk.
                check('preserved explicit ignored target:' + str(q), sha(Path(v['symlink'])) == v['sha256'])
            else:
                check('preserved ignored file:' + str(q), not q.is_symlink() and sha(q) == v['sha256'])
    check('reserved old ref', git('rev-parse', 'refs/heads/feat/singleton-repair').decode().strip() == '33dbb6ab53db755a8db7795c2694fb2caa7d8bd8')
    check('reserved current branch', git('branch', '--show-current', cwd=Path('/home/sgusev/worktrees/minlp-singleton-repair')).decode().strip() == 'feat/singleton-repair')
    protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
    check('protected count', len(protected) == 476)
    staged = set(git('diff', '--cached', '--name-only', '-z', cwd=R).decode().strip('\0').split('\0')) - {''}
    check('protected unstaged', not staged & set(protected))
    for f, h in protected.items():
        check('protected:' + f, sha(R / f) == h)
    summary = {'status': 'PASS', 'checks': len(checks), 'payload_files': len(manifest['files']), 'heavy_entries': len(inv['files']), 'heavy_regular_files': len(inv['files']) - heavy_symlinks, 'heavy_symlinks': heavy_symlinks, 'heavy_regular_bytes_physically_hashed': heavy_bytes, 'unaccounted_files': extras, 'changed_files': sorted(changed), 'native_binary_sha256': NATIVE, 'source_base': BASE, 'source_head': HEAD, 'final_suite': '145 passed, 2 skipped', 'new_deadline_test_functions': len(tests), 'new_deadline_cases': case_count, 'legacy_failed_test_names': failures_base, 'protected_count': len(protected), 'no_solver_or_native_execution': True}
    (O / 'checks-r2.json').write_text(json.dumps({'summary': summary, 'checks': checks}, indent=2) + '\n')
    print(json.dumps(summary, indent=2))

try:
    run()
except Exception as exc:
    O.mkdir(parents=True, exist_ok=True)
    (O / 'checks-r2-failed.json').write_text(json.dumps({'error': repr(exc), 'checks': checks}, indent=2) + '\n')
    raise
