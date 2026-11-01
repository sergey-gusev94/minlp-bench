"""Independent read-only custody/protection check; never imports retained code."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

OUT = Path(__file__).resolve().parent
BASE = OUT.parent.parent / 'ROOT-two-independent-source-theory-tasks-20261101/dc07-scflp-affine-residual-tensor'
env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
env['GIT_OPTIONAL_LOCKS'] = '0'
def git(root, *args):
    r = subprocess.run(['git', '--no-optional-locks', '-C', str(root), *args], env=env, capture_output=True)
    assert r.returncode == 0, r.stderr.decode()
    return r.stdout
def check(p, expected=None, size=None):
    b = Path(p).read_bytes()
    h = hashlib.sha256(b).hexdigest()
    assert expected is None or expected == h, str(p)
    assert size is None or size == len(b), str(p)
    return dict(path=str(p), bytes=len(b), sha256=h)

inventory = Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
protected = json.loads(inventory.read_bytes())
staged = set(git(protected['root'], 'diff', '--cached', '--name-only', '-z').decode().split('\0'))
checks = []
for rel, expected in protected['files'].items():
    assert rel not in staged, rel
    checks.append(check(Path(protected['root']) / rel, expected))
assert len(checks) == 476
hroot = Path('/home/sgusev/repo/minlp-bench')
head = git(hroot, 'rev-parse', 'HEAD').decode().strip()
status = git(hroot, 'status', '--porcelain=v1', '-z').decode()
assert head == '255831890a6a446257916e8f9e2df039976a9456' and not status
result = dict(phase=sys.argv[1], python=sys.version, executable=sys.executable,
              program=check(__file__), preserved_inventory=check(inventory),
              protected=checks, protected_count=476, protected_staged_count=0,
              H=dict(path=str(hroot), head=head, porcelain=status),
              git_environment='all inherited GIT_* stripped; GIT_OPTIONAL_LOCKS=0')
if sys.argv[1] == 'before':
    pins = {
        'MANIFEST.json': ('d4240a38931f32269c2c6a6d443325932dd166066764746ca1ad6fbeb91f4fc8', 86135),
        'seal.json': ('41ae720fbb91012c6d65d73a0f6101d97bc32d0d13108e25adcf8fc65fda0963', 1450),
        'development.md': ('291ac4fc601507de59165fc42c2e28d8448926111f6da16e014599b7f406f5e2', 14118),
        'certificates-v1.json': ('8ce8dc3dcc2a621e10917c8cc64a13f60938f0aea93fef8571ac541ab4cd159e', 41189),
        'cap-token-map-v1.json': ('b2bf0ed1ea203c0a8f0dc15e1bd1f8ba819a2b28380722dc33a9630c54d30d24', 163260),
        'results-v1.json': ('4059db59f20ea73ecd9b234103d6d87c713ae63dd32be7a4d42628085e3faf8c', 1415),
    }
    result['pinned'] = [check(BASE / n, h, size) for n, (h, size) in pins.items()]
    result['review_briefs'] = [check(OUT / 'TASK.md', 'f5bcdba695d7967c1a539a5f2f8b6cd364d24a88a389708da78c810e3a007cc3'),
        check(OUT.parent / 'REVIEW-COMMON.md', 'b91e6a0ae1690b37c5baa83254710c1c8d25633ae60892370b1708efe55759bc')]
    m = json.loads((BASE / 'MANIFEST.json').read_bytes())
    result['payload'] = [check(BASE / r['path'], r['sha256'], r['bytes']) for r in m['files']]
    assert len(result['payload']) == 36
    assert set(p.name for p in BASE.iterdir()) == {r['path'] for r in m['files']} | {'MANIFEST.json', 'seal.json'}
    result['external'] = [check(r['path'], r['sha256'], r['bytes']) for r in m['external_exact_references']]
    assert len(result['external']) == 156
    result['immutable_sources'] = []
    for r in m['immutable_sources']:
        blob = git('/home/sgusev/repo/scip-dev', 'rev-parse', r['revision'] + ':' + r['source_path']).decode().strip()
        assert blob == r['blob']
        b = git('/home/sgusev/repo/scip-dev', 'cat-file', 'blob', blob)
        assert len(b) == r['bytes'] and hashlib.sha256(b).hexdigest() == r['sha256']
        assert b == Path(r['capture']).read_bytes()
        result['immutable_sources'].append(dict(r, independently_verified=True))
    assert len(result['immutable_sources']) == 20
    result['root_additional_evidence'] = check(OUT.parent / 'ROOT-intake-and-exact-replay.json',
        '08349ff609e0f290521427f34b6a4531aebba096a580262ba066cdaaa6b0dbe6')
result['passed'] = True
print(json.dumps(result, indent=2))
