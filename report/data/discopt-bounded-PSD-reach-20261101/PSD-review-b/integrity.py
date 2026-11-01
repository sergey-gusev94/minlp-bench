"""Fresh read-only evidence and preservation checks; stdlib only."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
BASE = Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031')
PACK = BASE/'live-next-wave-20261101/bounded-PSD-reach'
EXPECTED = 'fd16cfdf6682b85687969dc4503f5f8ddb48c6ce95bdcbc902969cc40f645608'
TASK = '7b12c0887f1eec9c41e401998d670a4010506c749bb0db25506ae8a49522a951'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def read(p):
    return json.loads(p.read_bytes())

def git(p, *args):
    return subprocess.check_output(['git', '-C', str(p), *args], env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'})

def dump(name, obj):
    with (OUT/name).open('x') as f:
        json.dump(obj, f, indent=2)
        f.write('\n')

def preservation():
    p = Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
    m = read(p)
    records = []
    for rel, expected in m['files'].items():
        b = (Path(m['root'])/rel).read_bytes()
        assert sha(b) == expected, rel
        records.append(dict(path=rel, bytes=len(b), sha256=sha(b)))
    staged = {os.fsdecode(s) for s in git(m['root'], 'diff', '--cached', '--name-only', '-z').split(b'\0') if s}
    overlap = sorted(staged & m['files'].keys())
    assert len(records) == 476 and not overlap
    harness = '/home/sgusev/repo/minlp-bench'
    head = git(harness, 'rev-parse', 'HEAD').decode().strip()
    runner = git(harness, 'rev-parse', 'refs/remotes/origin/bench/measurement-25583189').decode().strip()
    assert head == runner == '255831890a6a446257916e8f9e2df039976a9456'
    return dict(utc=datetime.now(timezone.utc).isoformat(), manifest_path=str(p), manifest_sha256=sha(p.read_bytes()), protected_count=476, protected_staged=overlap, files=records, harness_head=head, runner_cached_remote_ref=runner, live_remote_read=False)

def manifest(root, expected=None):
    b = (root/'MANIFEST.json').read_bytes()
    if expected:
        assert sha(b) == expected
    m = json.loads(b)
    rows = m['files']
    names = set()
    for r in rows:
        rel = Path(r['path'])
        assert not rel.is_absolute() and '..' not in rel.parts and str(rel) not in names
        names.add(str(rel))
        b1 = (root/rel).read_bytes()
        assert len(b1) == r['bytes'] and sha(b1) == r['sha256'], root/rel
    seal = read(root/'SEAL.json') if (root/'SEAL.json').exists() else None
    if seal:
        assert seal['manifest_sha256'] == sha(b)
    actual = {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    assert actual == names | {'MANIFEST.json'} | ({'SEAL.json'} if seal else set()), root
    return dict(root=str(root), manifest_sha256=sha(b), seal_sha256=sha((root/'SEAL.json').read_bytes()) if seal else None, payload_files=len(rows), payload_bytes=sum(r['bytes'] for r in rows), files=rows)

def main():
    phase = sys.argv[1]
    assert phase in ['before', 'final']
    assert sha((OUT/'TASK.md').read_bytes()) == TASK
    dump('preservation-'+phase+'.json', preservation())
    results = [manifest(PACK, EXPECTED), manifest(PACK/'inputs/DD', 'ee9139076c1f0bec490af84be771b9b2c44bd02e81f60c4bfd38c601c5d44c96'), manifest(PACK/'inputs/accepted-DD-theory', 'cc5ade68296f8dc38509a217001f9a175a53df2e42c5978a34c820f8c2a5584c')]
    reuse = []
    for suffix in ['a', 'b']:
        root = BASE/('live-next-wave-20261101/DD-reach-review-'+suffix)
        checked = manifest(root)
        receipt = read(root/'receipt.json')
        assert receipt['verdict'] == 'PASS' and receipt['full_scope']
        assert receipt['packet_manifest_sha256'] == results[1]['manifest_sha256']
        reuse.append(dict(root=str(root), manifest_sha256=checked['manifest_sha256'], seal_sha256=checked['seal_sha256'], receipt_sha256=sha((root/'receipt.json').read_bytes()), review_sha256=sha((root/'review.md').read_bytes()), verdict='PASS', scope='Unchanged 40-source/39-decoded/33-form source, grammar, signed-Hessian and baseline coverage only'))
        results.append(checked)
    bindings = read(PACK/'input-bindings.json')
    for row in bindings['files']:
        saved = (PACK/row['retained']).read_bytes()
        assert saved == Path(row['source']).read_bytes()
        assert len(saved) == row['bytes'] and sha(saved) == row['sha256']
    assert len(bindings['files']) == 243
    old = read(PACK/'inputs/DD/input-bindings.json')
    originals = []
    for r in old['sources']:
        b = (PACK/'inputs/DD/originals'/(r['name']+'.nl')).read_bytes()
        assert sha(b) == r['original']['sha256'] and len(b) == r['original']['bytes']
        originals.append(dict(name=r['name'], bytes=len(b), sha256=sha(b)))
    assert len(originals) == 40 and sum(r['bytes'] for r in originals) == 413287
    sources = []
    repo = read(PACK/'inputs/context/28-source-bindings.json')['workspace']
    for r in old['owner_source_data']:
        b = (PACK/'inputs/DD/source-data'/Path(r['git_path']).name).read_bytes()
        obj = git(repo, 'show', r['git_commit']+':'+r['git_path'])
        assert b == obj and sha(b) == r['sha256'] and len(b) == r['bytes']
        sources.append(r)
    decision = PACK/'inputs/context/01-ROOT-decision.json'
    assert sha(decision.read_bytes()) == 'edc4061cf98a6b7b21650e5e290eb3c9a0d6b1b680988d92e629801c604118e6'
    dump('integrity-'+phase+'.json', dict(status='PASS', phase=phase, task_sha256=TASK, candidate_manifest_sha256=EXPECTED, manifest_checks=results, retained_bindings=bindings['files'], raw_originals=originals, reused_DD_reviews=reuse, source_git_blob_checks=sources, archive_reopened=False, external_corpus_read=False, historical_programs_executed=0))
    print(json.dumps(dict(status='PASS', phase=phase, candidate_files=267, bound_files=243, original_files=40, DD_reviews_bound=2, source_blobs=5, protected_exact_unstaged=476)))

if __name__ == '__main__':
    main()
