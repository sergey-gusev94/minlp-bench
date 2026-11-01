import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

manifest = Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
data = json.loads(manifest.read_bytes())
env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
env['GIT_OPTIONAL_LOCKS'] = '0'
def git(root, *args):
    result = subprocess.run(['git', '--no-optional-locks', '-C', str(root), *args], env=env, capture_output=True)
    assert result.returncode == 0, result.stderr.decode()
    return result.stdout

root = Path(data['root'])
staged = set(git(root, 'diff', '--cached', '--name-only', '-z').decode().split('\0'))
checks = []
for rel, expected in data['files'].items():
    p = root / rel
    b = p.read_bytes()
    actual = hashlib.sha256(b).hexdigest()
    checks.append(dict(path=str(p), bytes=len(b), sha256=actual, expected=expected,
                       match=actual == expected, staged=rel in staged))
h = Path('/home/sgusev/repo/minlp-bench')
head = git(h, 'rev-parse', 'HEAD').decode().strip()
status = git(h, 'status', '--porcelain=v1', '-z').decode()
ok = len(checks) == 476 and all(c['match'] and not c['staged'] for c in checks)
ok = ok and head == '255831890a6a446257916e8f9e2df039976a9456' and not status
out = dict(phase=sys.argv[1], python=sys.version, manifest_path=str(manifest),
           manifest_sha256=hashlib.sha256(manifest.read_bytes()).hexdigest(),
           protected_count=len(checks), protected=checks,
           H=dict(path=str(h), head=head, porcelain=status), passed=ok)
print(json.dumps(out, indent=2))
sys.exit(0 if ok else 1)
