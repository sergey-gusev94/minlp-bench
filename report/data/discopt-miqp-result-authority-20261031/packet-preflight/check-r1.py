from pathlib import Path
import ast
import hashlib
import json
import os
import re
import subprocess
import zipfile

P = Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/discopt-miqp-result-authority-20261031')
O = Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-miqp-result-authority-intake-20261031/packet-preflight')
G = Path('/home/sgusev/repo/discopt-dev')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
B = P.parent.parent
checks = []
details = {}

def check(name, condition):
    checks.append({'name': name, 'pass': bool(condition)})
    if not condition:
        raise AssertionError(name)

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()

def git(*args):
    return subprocess.check_output(['git', *args], cwd=G)

def payload_meta(path, meta, label):
    check(label + ':regular-file', path.is_file())
    check(label + ':bytes', path.stat().st_size == meta['bytes'])
    check(label + ':sha256', sha(path) == meta['sha256'])

try:
    expected = {
        'SEAL.json': '6c4157987bf722b5be8a4d5ed64bfed535ad612f68dd976720fd0470b5a2bfc6',
        'MANIFEST.json': 'ca6f92a093a0272a039a1a0d3e0838540f97920b10158115b96f487cac364bdf',
        'ready.json': '0f1d3c28bbdda01083fa7670528b0b8b6a5a3b12649367665f9a103044eb7c8d',
    }
    for name, value in expected.items():
        check('supplied-control:' + name, sha(P / name) == value)
    manifest = json.loads((P / 'MANIFEST.json').read_text())
    seal = json.loads((P / 'SEAL.json').read_text())
    ready = json.loads((P / 'ready.json').read_text())
    check('137-lightweight-payloads', len(manifest['files']) == 137)
    for name, meta in manifest['files'].items():
        check('safe-relative:' + name, not Path(name).is_absolute() and '..' not in Path(name).parts)
        payload_meta(P / name, meta, 'payload:' + name)
    terminal = set(manifest['excluded_terminal_controls'])
    check('terminal-controls-excluded', terminal == {'SEAL.json', 'MANIFEST.json', 'ready.json'} and not terminal.intersection(manifest['files']))
    check('seal-manifest-edge', seal['manifest_sha256'] == expected['MANIFEST.json'])
    check('seal-ready-edge', seal['ready_sha256'] == expected['ready.json'])
    check('ready-manifest-edge', ready['manifest_sha256'] == expected['MANIFEST.json'])
    check('ready-source-map-edge', ready['source_map_sha256'] == sha(P / 'source-map.json'))
    check('ready-runtime-edge', ready['runtime_sha256'] == sha(P / 'runtime-r3.json'))
    check('ready-preservation-edge', ready['preservation_final_sha256'] == sha(P / 'preservation-final.json'))
    private_dirs = set(manifest['external_private_dirs'])
    check('private-build-exclusions-explicit', private_dirs == {'target', 'venv', 'wheels', 'wheels-r2', 'wheels-r3'})
    files = set()
    links = []
    for root, dirs, names in os.walk(P, followlinks=False):
        root = Path(root)
        if root == P:
            dirs[:] = [name for name in dirs if name not in private_dirs]
        for name in names:
            path = root / name
            files.add(str(path.relative_to(P)))
            if path.is_symlink():
                links.append(str(path.relative_to(P)))
    extras = files - set(manifest['files']) - terminal
    details['unmanifested_outside_private_dirs'] = sorted(extras)
    details['lightweight_symlinks'] = links
    check('all-lightweight-files-accounted', not extras)
    check('lightweight-payload-not-symlinked', not links)

    base = 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
    head = 'f0fc221337af632b80a356d902f724e136b92527'
    source = json.loads((P / 'source-map.json').read_text())
    check('source-base-head', source['base'] == base and source['head'] == head)
    changed = set(git('diff', '--name-only', base, head).decode().splitlines())
    check('exact-seven-changed-files', len(changed) == 7 and changed == {name for name, item in source['files'].items() if item['changed']})
    for name, item in source['files'].items():
        for prefix, commit, digest in [('source-base', base, item['base_sha256']), ('source-head', head, item['head_sha256'])]:
            exists = subprocess.run(['git', 'cat-file', '-e', commit + ':' + name], cwd=G, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0
            if digest is None:
                check(prefix + ':genuine-absence:' + name, not exists and not (P / prefix / name).exists())
                continue
            data = git('show', commit + ':' + name)
            check(prefix + ':git-sha:' + name, hashlib.sha256(data).hexdigest() == digest)
            check(prefix + ':copy-sha:' + name, sha(P / prefix / name) == digest)
    check('all-Rust-bytes-match-native-build', git('diff', '--name-only', '45bce3cc', head, '--', 'crates') == b'')
    parsed = {key: ast.parse((P / key / 'python/discopt/solver.py').read_text()) for key in ['source-base', 'source-head']}
    for name in source['unchanged_guards']:
        found = {key: [ast.dump(node, include_attributes=False) for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name] for key, tree in parsed.items()}
        check('unchanged-guard:' + name, bool(found['source-base']) and found['source-base'] == found['source-head'])

    for prefix in ['reviews/reviewer-one', 'reviews/reviewer-two']:
        review_manifest = json.loads((P / prefix / 'output-manifest.json').read_text())
        for name, meta in review_manifest.items():
            digest = meta if isinstance(meta, str) else meta['sha256']
            check(prefix + ':review-output:' + name, sha(P / prefix / name) == digest)
    one = json.loads((P / 'reviews/reviewer-one/receipt-r2.json').read_text())
    two = json.loads((P / 'reviews/reviewer-two/receipt-final.json').read_text())
    prior_one = json.loads((P / 'reviews/reviewer-one/receipt-r1.json').read_text())
    prior_two = json.loads((P / 'reviews/reviewer-two/receipt-r1.json').read_text())
    for name, digest in ready['final_review_receipts'].items():
        check('ready-final-review-edge:' + name, sha(P / name) == digest)
    check('two-final-unconditional-PASS', one['verdict'] == two['verdict'] == 'SOURCE PASS' and one['unconditional'] and two['unconditional'])
    check('complete-source-scope', one['full_changed_source_review'] and two['complete_changed_source_review'])
    check('final-review-identities', one['base'] == two['base'] == base and one['head'] == two['head'] == head)
    check('no-final-required-findings', not one['required_findings'] and not two['remaining_required_findings'])
    check('initial-failed-votes-preserved', prior_one['verdict'] == prior_two['verdict'] == 'REQUEST_CHANGES')
    check('prior-complete-scopes-retained', prior_one['full_changed_source_review'] and prior_two['complete_changed_source_review'])
    check('review-one-reused-receipt-bound', one['reused_receipt_sha256'] == sha(P / 'reviews/reviewer-one/receipt-r1.json'))
    check('review-one-final-subject-bound', one['subject_sha256'] == sha(P / 'reviews/reviewer-one/subject-r2.json'))
    subject = json.loads((P / 'reviews/reviewer-one/subject-r2.json').read_text())
    check('review-subject-complete-seven', set(subject['changed_files']) == changed == set(two['files']))
    for name in changed:
        check('both-final-review-file-bindings:' + name, subject['changed_files'][name]['sha256'] == two['files'][name]['sha256'] == source['files'][name]['head_sha256'])
    for name, value in [('subject-r2.diff', subject['diff_sha256']), ('affected-r2.diff', subject['affected_diff_sha256'])]:
        check('review-one-diff:' + name, sha(P / 'reviews/reviewer-one' / name) == value)
    check('review-two-diffs-same-complete-and-affected', two['diff_sha256'] == subject['diff_sha256'] and two['affected_diff_sha256'] == subject['affected_diff_sha256'])
    check('prior-subject-preimage', subject['reuse']['prior_complete_subject_sha256'] == sha(P / 'reviews/reviewer-one/subject-r1.json'))
    check('prior-review-preimage', subject['reuse']['prior_complete_review_sha256'] == sha(P / 'reviews/reviewer-one/review-r1.md'))

    inventory = json.loads((P / 'binary-inventory.json').read_text())
    check('six-indexed-binary-objects', len(inventory['binaries']) == 6)
    for name, meta in inventory['binaries'].items():
        payload_meta(P / name, meta, 'retained-local-binary:' + name)
    runtime = json.loads((P / 'runtime-r3.json').read_text())
    check('runtime-final-head', runtime['head'] == head and not runtime['activation'])
    for name, meta in runtime['modules'].items():
        path = Path(meta['file'])
        check('runtime-private-path:' + name, path.is_relative_to(P / 'venv'))
        check('runtime-present-byte-binding:' + name, sha(path) == meta['sha256'])
    check('final-Python-runtime-is-final-source', runtime['modules']['discopt.solver']['sha256'] == source['files']['python/discopt/solver.py']['head_sha256'])
    wheel = P / 'wheels-r3/discopt-0.9.1.dev0-cp312-abi3-manylinux_2_35_x86_64.whl'
    with zipfile.ZipFile(wheel) as archive:
        wheel_native = hashlib.sha256(archive.read('discopt/_rust.abi3.so')).hexdigest()
        wheel_python = hashlib.sha256(archive.read('discopt/solver.py')).hexdigest()
    check('final-wheel-native-matches-runtime', wheel_native == runtime['modules']['discopt._rust']['sha256'])
    check('wheel-is-build-time-Python-not-final-copy', wheel_python != runtime['modules']['discopt.solver']['sha256'])
    details['wheel_runtime_distinction'] = {'wheel_native_sha256': wheel_native, 'wheel_solver_sha256': wheel_python, 'runtime_solver_sha256': runtime['modules']['discopt.solver']['sha256'], 'native_build_commit': git('rev-parse', '45bce3cc').decode().strip()}

    qual = json.loads((P / 'qualification.json').read_text())
    for key in ['DATA_ready', 'Model_MIQP_active', 'performance_qualified', 'combined_sibling_qualified', 'ROOT_accepted']:
        check('not-authorized:' + key, ready[key] is False and qual[key] is False)
    check('source-module-only-positive', ready['SOURCE_ready'] is True and ready['native_module_binding_qualified'] is True)
    check('both-feature-holds-explicit', ready['both_feature_holds_preserved'] is True)
    expected_logs = {
        'python-focused-r3.log': r'30 passed',
        'rust-bnb-r5.log': r'test result: ok\. 342 passed; 0 failed',
        'smoke-bounded.log': r'19 passed',
        'adversarial-synthetic.log': r'1 passed, 18 deselected',
        'python-controls-r2.log': r'2 failed, 60 passed, 3 skipped',
        'rust-core-r4.log': r'test result: ok\. 813 passed; 0 failed',
        'base-regression.log': r'left: -36\.0',
        'reviews/reviewer-one/pytest-r2.log': r'30 passed',
        'reviews/reviewer-two/independent-focused-final.log': r'30 passed',
        'reviews/reviewer-one/rust-lazy-r2.log': r'5 passed; 0 failed',
        'reviews/reviewer-two/rust-lazy-final.log': r'5 passed; 0 failed',
    }
    for name, pattern in expected_logs.items():
        check('recorded-log-summary:' + name, re.search(pattern, (P / name).read_text()) is not None)
    for name in ['rust-core-r4.log', 'base-presolve-controls.log']:
        text = (P / name).read_text()
        check('same-presolve-failures:' + name, 'deterministic_on_quartic_poly ... FAILED' in text and 'deterministic_on_singleton_eq ... FAILED' in text and 'expected polynomial reformulation to introduce aux vars' in text and 'expected eliminate to record progress on the singleton equality' in text)
    check('incidental-existing-corpus-parser-test-recorded', 'nl_parser::tests::test_minlplib_corpus_all_parse ... ok' in (P / 'rust-core-r4.log').read_text())
    implementation = (P / 'implementation.md').read_text()
    for phrase in ['Compiler-failure full source preimage was', 'not separately retained', 'not a final public', 'existing corpus-parser unit test', 'wheel therefore retains its build-time Python snapshot', '30 passed', '342 B&B Rust tests passed']:
        check('honest-limitation:' + phrase, phrase in implementation)
    details['recorded_native_checks_not_rerun'] = expected_logs
    details['base_native_reproduction_scope'] = 'Expected regression failure at exact base in production Rust module; no official benchmark or public Model false-optimal claim.'

    work = Path('/home/sgusev/worktrees/minlp-variable-layout-epoch')
    def work_git(*args):
        return subprocess.check_output(['git', *args], cwd=work).decode().strip()
    check('reserved-worktree-old-head', work_git('rev-parse', 'HEAD') == '8740242d1688072bd9b444cc106a5b2370ccad86')
    check('reserved-worktree-old-branch', work_git('branch', '--show-current') == 'feat/variable-layout-epoch')
    check('reserved-worktree-clean', not work_git('status', '--porcelain=v1', '--untracked-files=all'))
    check('reserved-old-ref-preserved', work_git('rev-parse', 'refs/heads/feat/variable-layout-epoch') == '8740242d1688072bd9b444cc106a5b2370ccad86')
    check('original-solver-old-head', git('rev-parse', 'HEAD').decode().strip() == '90d0dd45e64262ca1977cc7a8eaf3004b34b5200')
    check('original-solver-clean', not git('status', '--porcelain=v1', '--untracked-files=all').strip())
    preservation = json.loads((P / 'preservation-final.json').read_text())
    for link, target in preservation['original_links']:
        check('original-link:' + link, Path(link).is_symlink() and os.readlink(link) == target)
        check('original-linked-runtime:' + link, sha(Path(link)) == preservation['original_runtime_current_sha256'][link])
    protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
    check('476-protected-originals', len(protected) == 476)
    for name, digest in protected.items():
        check('protected:' + name, sha(R / name) == digest)
    staged = set(subprocess.check_output(['git', 'diff', '--cached', '--name-only', '-z'], cwd=R).decode().strip('\0').split('\0')) - {''}
    check('protected-UNSTAGED', not staged.intersection(protected))
    details['protected_checks_current'] = {'count': len(protected), 'exact': True, 'staged_intersection': sorted(staged.intersection(protected))}
    details['limits'] = ['No solver/native or saved-program execution', 'Recorded SOURCE and tests reused, no new SOURCE/DATA/performance vote', 'Only six inventoried local binary objects were hashed; incidental compiler artifacts remain outside portable payload', 'Compiler-failure full source preimage remains unavailable', 'Wheel alone is not the qualified final Python/native combination', 'No sibling inspection or combined qualification']
    result = {'status': 'PASS', 'checks': checks, 'check_count': len(checks), 'details': details}
except Exception as exc:
    result = {'status': 'FAIL', 'error': repr(exc), 'checks': checks, 'check_count': len(checks), 'details': details}
    (O / 'checks-r1.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'error': result['error'], 'checks': len(checks)}))
    raise
(O / 'checks-r1.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'checks': len(checks), 'unmanifested': details['unmanifested_outside_private_dirs'], 'wheel': details['wheel_runtime_distinction']}))
