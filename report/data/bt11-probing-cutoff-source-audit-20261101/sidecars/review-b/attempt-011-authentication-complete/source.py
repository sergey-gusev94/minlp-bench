import contextlib
import hashlib
import io
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import time
import traceback

OUT = Path(__file__).resolve().parent
AUDIT = OUT.parent.parent / 'ROOT-bt11-dc07-adoptions-and-followups-20261101' / 'bt11-probing-cutoff-source-audit'
PIN = 'b4a481d944097755c652877421d4d40ba043f3fa'
ENV = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
ENV['GIT_OPTIONAL_LOCKS'] = '0'

def digest(b):
    return hashlib.sha256(b).hexdigest()

def write(path, data):
    with path.open('xb') as f:
        f.write(data if isinstance(data, bytes) else data.encode())

def js(value):
    return json.dumps(value, indent=2, sort_keys=True) + '\n'

def git(root, args):
    p = subprocess.run(['git', '-C', str(root), *args], env=ENV, capture_output=True)
    receipt = {'command': ['git', '-C', str(root), *args], 'exit_status': p.returncode,
               'stdout': p.stdout.decode(), 'stderr': p.stderr.decode()}
    if p.returncode:
        raise RuntimeError(js(receipt))
    return receipt

def custody():
    path = Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
    raw = path.read_bytes()
    manifest = json.loads(raw)
    root = Path(manifest['root'])
    checked = []
    for name, expected in manifest['files'].items():
        b = (root / name).read_bytes()
        checked.append({'path': name, 'sha256': digest(b), 'expected': expected,
                        'exact': digest(b) == expected})
    index = git(root, ['diff', '--cached', '--name-only', '-z'])
    staged = set(index['stdout'].split('\0')) - {''}
    protected_staged = sorted(staged.intersection(manifest['files']))
    head = git('/home/sgusev/repo/minlp-bench', ['rev-parse', 'HEAD'])
    status = git('/home/sgusev/repo/minlp-bench', ['status', '--porcelain=v1', '--untracked-files=all'])
    result = {'manifest': str(path), 'manifest_sha256': digest(raw), 'count': len(checked),
              'all_exact': all(v['exact'] for v in checked), 'protected_staged': protected_staged,
              'protected_unstaged': not protected_staged, 'files': checked,
              'index_receipt': index, 'H_head_receipt': head, 'H_status_receipt': status,
              'H_ok': head['stdout'].strip() == '255831890a6a446257916e8f9e2df039976a9456' and not status['stdout'],
              'policy': 'Ignore unprotected R edits; no reset/stage/write; inherited GIT_* stripped, GIT_OPTIONAL_LOCKS=0'}
    print(js(result))
    assert len(checked) == 476 and result['all_exact'] and result['protected_unstaged'] and result['H_ok']

def read(paths):
    for item in paths:
        path = Path(item)
        if not path.is_absolute():
            path = AUDIT / path
        raw = path.read_bytes()
        print(js({'path': str(path), 'sha256': digest(raw), 'bytes': len(raw)}))
        print(raw.decode(), end='\n')

def authenticate():
    results = {}
    for name, expected in [('MANIFEST.json', 'f5341d95ec4d4e1bf81e9f0a98782cfe0d3f287b5390207f01e47d183b7217df'),
                           ('seal.json', '31b8d8241dc29334f13ba8a5c13f3a9ebc425dff57180a779c26528d6312b1c2')]:
        raw = (AUDIT / name).read_bytes()
        assert digest(raw) == expected
        results[name] = {'sha256': digest(raw), 'bytes': len(raw)}
    manifest = json.loads((AUDIT / 'MANIFEST.json').read_bytes())
    results['payloads'] = []
    for item in manifest['files']:
        raw = (AUDIT / item['path']).read_bytes()
        assert len(raw) == item['bytes'] and digest(raw) == item['sha256'], item
        results['payloads'].append(item)
    bindings = json.loads((AUDIT / 'input-bindings.json').read_bytes())
    print('INPUT BINDING SCHEMA', js(bindings))
    entries = bindings['references']
    assert len(entries) == 11
    results['inputs'] = []
    for item in entries:
        raw = Path(item['path']).read_bytes()
        assert len(raw) == item['bytes'] and digest(raw) == item['sha256'], item
        results['inputs'].append(item)
    root_bindings = json.loads(Path(entries[2]['path']).read_bytes())
    print('ROOT SOURCE BINDINGS', js(root_bindings))
    sources = json.loads((AUDIT / 'source-bindings.json').read_bytes())
    assert sources['revision'] == root_bindings['revision'] == PIN
    assert len(sources['files']) == len(root_bindings['files']) == 18
    for actual, authority in zip(sources['files'], root_bindings['files']):
        assert all(actual[k] == authority[k] for k in ['source_path', 'revision', 'blob', 'sha256', 'bytes', 'role'])
    results['sources'] = []
    for item in sources['files']:
        raw = (AUDIT / 'sources' / Path(item['source_path']).name).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        assert len(raw) == item['bytes'] and digest(raw) == item['sha256'] and blob == item['blob'], item
        results['sources'].append(item)
    semantics = json.loads((AUDIT / 'semantic-bindings.json').read_bytes())
    results['ranges'] = []
    for item in semantics['exact_selected_ranges']:
        lines = (AUDIT / 'sources' / item['source']).read_text().splitlines(keepends=True)
        lo, hi = item['lines']
        raw = ''.join(lines[lo-1:hi]).encode()
        assert len(raw) == item['excerpt_bytes'] and digest(raw) == item['excerpt_sha256'], item
        results['ranges'].append(item)
    print(js(results))
    print('COUNTS', js({k: len(results[k]) for k in ['payloads', 'inputs', 'sources', 'ranges']}))
    actual_inventory = {str(p.relative_to(AUDIT)) for p in AUDIT.rglob('*') if p.is_file()}
    expected_inventory = {item['path'] for item in manifest['files']} | {'MANIFEST.json', 'seal.json'}
    assert actual_inventory == expected_inventory
    print('EXACT AUTHOR INVENTORY', len(actual_inventory))
    for path, expected in [(OUT/'TASK.md', '9256c5fe2eccbfa0139f58888cd5e3602fb9332f2a158adce55fb3ab26d6f771'),
                           (OUT.parent/'BT11-review-common.md', '7bff4f611a16df22aef1034de271091a9b0721dfa035fa769862409e3641f0b5')]:
        raw = path.read_bytes()
        assert digest(raw) == expected
        print('INSTRUCTION', str(path), digest(raw), len(raw))
    for name in ['reader-010', 'reader-014']:
        index_source = None
        checked = 0
        for line in (AUDIT/name/'stdout.txt').read_text().splitlines():
            if line.startswith(('INDEX ', 'HEADER ')):
                index_source = line.split(' ', 1)[1]
                source_lines = (AUDIT/'sources'/index_source).read_text().splitlines()
            m = re.match(r'^(\d+): (.*)$', line)
            if m:
                assert source_lines[int(m[1])-1] == m[2], (name, index_source, line)
                checked += 1
        print('RETAINED INDEX AUTHENTICATED', name, checked)

def ranges(names):
    semantics = json.loads((AUDIT / 'semantic-bindings.json').read_bytes())
    for item in semantics['exact_selected_ranges']:
        if item['source'] not in names:
            continue
        lines = (AUDIT / 'sources' / item['source']).read_text().splitlines()
        lo, hi = item['lines']
        print(js(item))
        for i in range(lo-1, hi):
            print(f'{i+1}: {lines[i]}')

def compact(names):
    semantics = json.loads((AUDIT / 'semantic-bindings.json').read_bytes())
    for name in names:
        selected = set()
        for item in semantics['exact_selected_ranges']:
            if item['source'] == name:
                selected.update(range(item['lines'][0], item['lines'][1] + 1))
        print('SOURCE', name, 'selected unique lines', len(selected))
        lines = (AUDIT / 'sources' / name).read_text().splitlines()
        in_doc = False
        for i, line in enumerate(lines, 1):
            if line.lstrip().startswith('/**'):
                in_doc = True
            docline = in_doc
            if '*/' in line:
                in_doc = False
            if i in selected and line.strip() and not docline:
                print(f'{i}: {line.strip()}')

def main():
    mode, *args = sys.argv[2:]
    if mode == 'custody':
        custody()
    elif mode == 'read':
        read(args)
    elif mode == 'inventory':
        for p in sorted(AUDIT.rglob('*')):
            if p.is_file():
                print(str(p.relative_to(AUDIT)), p.stat().st_size)
    elif mode == 'authenticate':
        authenticate()
    elif mode == 'ranges':
        ranges(args)
    elif mode == 'inputs':
        entries = json.loads((AUDIT / 'input-bindings.json').read_bytes())['references']
        read([entries[int(i)]['path'] for i in args])
    elif mode == 'compact':
        compact(args)
    else:
        raise ValueError(mode)

if __name__ == '__main__':
    attempt = OUT / sys.argv[1]
    attempt.mkdir()
    write(attempt / 'source.py', Path(__file__).read_bytes())
    write(attempt / 'command.json', js({'argv': sys.argv, 'cwd': os.getcwd(),
                                      'python_version': sys.version, 'python_executable': sys.executable,
                                      'environment_policy': 'strip GIT_* and set GIT_OPTIONAL_LOCKS=0',
                                      'inputs': sys.argv[2:]}))
    stdout, stderr = io.StringIO(), io.StringIO()
    started = time.time()
    code = 0
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        try:
            main()
        except BaseException:
            code = 1
            traceback.print_exc()
    write(attempt / 'stdout.txt', stdout.getvalue())
    write(attempt / 'stderr.txt', stderr.getvalue())
    write(attempt / 'status.json', js({'exit_status': code, 'elapsed_seconds': time.time() - started,
                                     'stdout_sha256': digest(stdout.getvalue().encode()),
                                     'stderr_sha256': digest(stderr.getvalue().encode())}))
    print(js({'attempt': str(attempt), 'exit_status': code, 'stdout_bytes': len(stdout.getvalue().encode()),
              'stderr': stderr.getvalue()}))
    sys.exit(code)
