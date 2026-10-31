"""Fresh read-only gate collection. No workflow POST or monitoring."""
import base64
import hashlib
import json
from pathlib import Path
import subprocess
from datetime import datetime, timezone

PACKET = Path(__file__).resolve().parent
ROOT = Path('/home/sgusev/.t3/worktrees/minlp-bench/t3-5e66d9c3')
HEAD = json.loads((PACKET / 'subject-final.json').read_text())['head']
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
CAND = 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
MAIN = '255831890a6a446257916e8f9e2df039976a9456'
BRANCH = 't3/worker-record-diagnostics'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read(label, argv):
    result = subprocess.run(argv, capture_output=True)
    (PACKET / (label + '.stdout')).write_bytes(result.stdout)
    (PACKET / (label + '.stderr')).write_bytes(result.stderr)
    assert result.returncode == 0, (label, result.returncode)
    return result.stdout


def api(label, path):
    return json.loads(read(label, ['gh', 'api', path]))


def main():
    assert not (PACKET / 'live-readiness.json').exists(), 'do not overwrite gate history'
    checks = {}
    pr = api('live-PR2', 'repos/sergey-gusev94/minlp-bench/pulls/2')
    checks['PR_open_unmerged_remote_head_exact'] = pr['state'] == 'open' and pr['merged_at'] is None and pr['head']['sha'] == HEAD and pr['base']['ref'] == 'main'
    refs = read('live-harness-refs', ['git', 'ls-remote', 'origin', 'refs/heads/main', 'refs/heads/' + BRANCH]).decode()
    checks['canonical_main_still255'] = f'{MAIN}\trefs/heads/main\n' in refs
    checks['reviewed_branch_remote_exact'] = f'{HEAD}\trefs/heads/{BRANCH}\n' in refs
    solver = read('live-solver-refs', ['git', 'ls-remote', 'https://github.com/sergey-gusev94/discopt-dev.git',
                  'refs/heads/main', 'refs/heads/fix/certified-affine-source-r2', 'refs/tags/baseline', 'refs/tags/baseline^{}']).decode()
    checks['solver_candidate_exact'] = f'{CAND}\trefs/heads/fix/certified-affine-source-r2\n' in solver
    checks['solver_BASE_main_exact'] = f'{BASE}\trefs/heads/main\n' in solver
    checks['baseline_tag_dereferences874'] = f'{BASE}\trefs/tags/baseline^{{}}\n' in solver or f'{BASE}\trefs/tags/baseline\n' in solver
    workflow = api('live-workflow', 'repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml')
    contents = api('live-branch-workflow', 'repos/sergey-gusev94/minlp-bench/contents/.github/workflows/bench.yml?ref=' + BRANCH)
    workflow_bytes = base64.b64decode(contents['content'])
    checks['branch_workflow_exact_unchanged_dispatchable'] = workflow['state'] == 'active' and workflow['path'] == '.github/workflows/bench.yml' and workflow_bytes == (ROOT / '.github/workflows/bench.yml').read_bytes() and b'workflow_dispatch:' in workflow_bytes
    subject = json.loads((PACKET / 'subject-final.json').read_text())
    checks['reviewed_subject_exact'] = all(sha((PACKET / n[7:] if n.startswith('packet/') else ROOT / n).read_bytes()) == h for n, h in subject['files'].items())
    changes = read('live-changed-files', ['git', '-C', str(ROOT), 'diff', '--name-only', MAIN, HEAD]).decode().splitlines()
    checks['only_explicit_repo_changes'] = set(changes) == {n for n in subject['files'] if not n.startswith('packet/')}
    checks['prepared_worktree_clean'] = not read('live-status', ['git', '-C', str(ROOT), 'status', '--porcelain'])
    checks['local_head_exact'] = read('live-local-head', ['git', '-C', str(ROOT), 'rev-parse', 'HEAD']).decode().strip() == HEAD
    protected = json.loads((PACKET.parent / 'preserved-worktree.json').read_text())
    checks['protected476_exact_UNSTAGED'] = len(protected['files']) == 476 and all(sha((Path(protected['root']) / n).read_bytes()) == h for n, h in protected['files'].items()) and not read('live-report-index', ['git', '-C', protected['root'], 'diff', '--cached', '--name-only'])
    (PACKET / 'live-readiness.json').write_text(json.dumps({'UTC': datetime.now(timezone.utc).isoformat(), 'head': HEAD, 'checks': checks, 'all_live_gates_pass': all(checks.values()), 'reads_only': True}, indent=2) + '\n')
    print(json.dumps(checks, indent=2))
    assert all(checks.values())


if __name__ == '__main__':
    main()
