import contextlib
import hashlib
import io
import json
import os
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
    else:
        raise ValueError(mode)

if __name__ == '__main__':
    attempt = OUT / sys.argv[1]
    attempt.mkdir()
    write(attempt / 'source.py', Path(__file__).read_bytes())
    write(attempt / 'command.json', js({'argv': sys.argv, 'cwd': os.getcwd(),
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
