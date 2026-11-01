"""Read-only binding/protection reader; no solver, model, or retained program execution."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

OUT = Path(__file__).resolve().parent
TRIAGE = OUT.parent.parent / 'ROOT-next-native-owner-and-completed-data-20261101/scip-next-independent-topic-triage'
ENV = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
ENV['GIT_OPTIONAL_LOCKS'] = '0'

def bind(path):
    p = Path(path)
    b = p.read_bytes()
    return {'path': str(p), 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}

def git(root, *args):
    command = ['git', '-C', str(root), *args]
    r = subprocess.run(command, env=ENV, capture_output=True)
    return {'argv': command, 'returncode': r.returncode, 'stdout': r.stdout.decode(), 'stderr': r.stderr.decode()}

def protection():
    p = Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
    m = json.loads(p.read_bytes())
    results = []
    for rel, expected in m['files'].items():
        b = bind(Path(m['root']) / rel)
        b.update(expected_sha256=expected, matches=b['sha256'] == expected)
        results.append(b)
    staged = git(m['root'], 'diff', '--cached', '--name-only', '-z')
    staged_names = staged['stdout'].split('\0')
    h = Path('/home/sgusev/repo/minlp-bench')
    head = git(h, 'rev-parse', 'HEAD')
    status = git(h, 'status', '--porcelain=v1', '--untracked-files=all')
    return {'manifest': bind(p), 'protected_count': len(results), 'protected': results,
            'staged': staged, 'staged_protected': sorted(set(staged_names) & set(m['files'])),
            'H_head': head, 'H_status': status,
            'passed': len(results) == 476 and all(r['matches'] for r in results)
            and staged['returncode'] == 0 and not (set(staged_names) & set(m['files']))
            and head['returncode'] == 0 and head['stdout'].strip() == '255831890a6a446257916e8f9e2df039976a9456'
            and status['returncode'] == 0 and not status['stdout']}

def intake():
    expected = {
        'seal.json': '4b4f927197f0b16d3913c878f27555f352cbc49d52b0a4c76ac73a267568fd47',
        'evidence-index.json': '86cda69918709c086e117e82d0dd8542d7a4cd5127572ca08c9bcafb63a4f1ac',
        'source-bindings.json': 'f9b5818b5690c63281daca024a23620f11ead6d8d5aaffdfa0d7c2707259f595',
        'packet-bindings.json': '9dca665f3c353b9755673256029246d35c775c81a7da6a41647e8c01fd92de43',
        'dependencies-failures-limits.json': '35333fd43a2a3292b3020d99c0a90e6bb1a98719f8d0e5d141b98cde0c68af59',
        'suggested-task-1-bt11-current-bound-filter.md': '8f4e1057f0536d053a75b6c10966d709aa2c8a55695ced7033d41da80b9f35a5',
    }
    bindings = []
    for name, digest in expected.items():
        b = bind(TRIAGE / name)
        b.update(expected_sha256=digest, matches=b['sha256'] == digest)
        bindings.append(b)
    return {'bindings': bindings, 'passed': all(b['matches'] for b in bindings)}

def main():
    mode, receipt = sys.argv[1:]
    target = OUT / receipt
    if target.exists():
        raise FileExistsError(target)
    started = time.time()
    result = protection() if mode == 'protection' else intake()
    result.update(program=bind(__file__), python=sys.version, argv=sys.argv,
                  started_unix=started, elapsed_seconds=time.time()-started,
                  inherited_git_overrides_stripped=True, GIT_OPTIONAL_LOCKS='0')
    target.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'receipt': str(target), 'passed': result['passed']}))
    return 0 if result['passed'] else 1

if __name__ == '__main__':
    sys.exit(main())
