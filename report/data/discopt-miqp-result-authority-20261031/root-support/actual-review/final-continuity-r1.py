from pathlib import Path
import hashlib
import json
import subprocess

R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-miqp-result-authority-intake-20261031')
O = D / 'actual-review'
checks = []

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def check(label, value):
    checks.append({'label': label, 'pass': bool(value)})
    if not value:
        raise AssertionError(label)

s = json.loads((D / 'review-input.json').read_text())
check('frozen-subject', sha(D / 'review-input.json') == '37ff65cddb174f8ca45179366e71af2fa3040ac2918a542eff0dac7356e84ad3')
for f, m in {**s['files'], **s['unchanged_controls']}.items():
    p = R / f
    check('final-size:' + f, p.stat().st_size == m['bytes'])
    check('final-sha:' + f, sha(p) == m['sha256'])
protected = json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
staged = set(subprocess.check_output(['git', 'diff', '--cached', '--name-only', '-z'], cwd=R).decode().strip('\0').split('\0'))
for f, h in protected.items():
    check('final-protected:' + f, sha(R / f) == h)
    check('final-UNSTAGED:' + f, f not in staged)
packet = R / 'report/data/discopt-miqp-result-authority-20261031/packet'
for f, phrase in [
    ('python-focused-r3.log', '30 passed'),
    ('reviews/reviewer-one/pytest-r2.log', '30 passed'),
    ('reviews/reviewer-two/independent-focused-final.log', '30 passed'),
    ('rust-bnb-r5.log', '342 passed; 0 failed'),
    ('rust-core-r4.log', '813 passed; 0 failed'),
    ('python-controls-r2.log', '2 failed, 60 passed, 3 skipped'),
    ('smoke-bounded.log', '19 passed'),
    ('adversarial-synthetic.log', '1 passed, 18 deselected'),
]:
    check('recorded-test-result:' + f, phrase in (packet / f).read_text())
for f in ['rust-core-r4.log', 'base-presolve-controls.log']:
    text = (packet / f).read_text()
    for name in ['deterministic_on_quartic_poly', 'deterministic_on_singleton_eq']:
        check('recorded-presolve-failure:' + f + ':' + name, name in text)
check('all-six-page-images-present', all((O / f'page-{p}-r1.png').is_file() for p in s['required_pages']))
result = {
    'status': 'PASS',
    'checks': len(checks),
    'scope': 'final repeated frozen-input/protected continuity and recorded-log checks; no new solver tests or heavy-binary rehash',
    'records': checks,
}
(O / 'final-continuity-r1.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'status': 'PASS', 'checks': len(checks)}))
