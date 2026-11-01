"""Fresh task-local administrative reader. Historical programs are copied as data."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
from datetime import datetime, timezone

OUT = Path(__file__).resolve().parent
BASE = OUT.parents[1]
DD = BASE / 'remaining-preparation-reviews-20261031/quadratic-DD-reach'
THEORY = BASE / 'discopt-followup-parallel-20261031/quadratic-theory'
EXPECTED = 'b39dc0d3af6acbb041f268880038d174ab1e334d225b04b038ba536456b1b38e'

def digest(b):
    return hashlib.sha256(b).hexdigest()

def write(name, value):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')

def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args],
                                   env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'})

def preservation():
    p = Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
    b = p.read_bytes()
    data = json.loads(b)
    root = Path(data['root'])
    errors = [s for s, h in data['files'].items()
              if not (root/s).is_file() or digest((root/s).read_bytes()) != h]
    staged = set(os.fsdecode(s) for s in git(root, 'diff', '--cached', '--name-only', '-z').split(b'\0') if s)
    affected = sorted(staged.intersection(data['files']))
    harness = Path('/home/sgusev/repo/minlp-bench')
    head = git(harness, 'rev-parse', 'HEAD').decode().strip()
    runner = git(harness, 'rev-parse', 'refs/heads/bench/measurement-25583189').decode().strip()
    assert not errors and not affected and len(data['files']) == 476
    assert head == runner == '255831890a6a446257916e8f9e2df039976a9456'
    return dict(utc=datetime.now(timezone.utc).isoformat(), manifest_path=str(p),
                manifest_sha256=digest(b), protected_count=476, hash_errors=errors,
                protected_staged=affected, harness_head=head, measured_runner=runner)

def main():
    assert digest((OUT/'TASK.md').read_bytes()) == EXPECTED
    write('preservation-before.json', preservation())
    records = []
    copied = {}

    def retain(src, dest, expected=None, size=None):
        src = Path(src)
        assert src.is_file() and not src.is_symlink(), src
        b = src.read_bytes()
        h = digest(b)
        assert expected is None or h == expected, src
        assert size is None or len(b) == size, src
        dst = OUT / dest
        assert dst.is_relative_to(OUT)
        if str(src) in copied:
            assert copied[str(src)]['sha256'] == h
            return copied[str(src)]
        dst.parent.mkdir(parents=True, exist_ok=True)
        with dst.open('xb') as f:
            f.write(b)
        rec = dict(source=str(src), retained=dest, bytes=len(b), sha256=h)
        copied[str(src)] = rec
        records.append(rec)
        return rec

    def packet(root, dest, expected_manifest):
        b = (root/'MANIFEST.json').read_bytes()
        assert digest(b) == expected_manifest
        manifest = json.loads(b)
        for row in manifest['files']:
            rel = row['path']
            assert not Path(rel).is_absolute() and '..' not in Path(rel).parts
            retain(root/rel, dest+'/'+rel, row['sha256'], row['bytes'])
        retain(root/'MANIFEST.json', dest+'/MANIFEST.json', expected_manifest)
        extras = sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()
                        and str(p.relative_to(root)) not in {r['path'] for r in manifest['files']} | {'MANIFEST.json'})
        for rel in extras:
            retain(root/rel, dest+'/'+rel)
        return dict(root=str(root), payload_files=len(manifest['files']), extra_files=extras,
                    manifest_sha256=expected_manifest)

    ddseal = json.loads((DD/'SEAL.json').read_text())
    assert ddseal['manifest_sha256'] == 'ee9139076c1f0bec490af84be771b9b2c44bd02e81f60c4bfd38c601c5d44c96'
    packets = [packet(DD, 'inputs/DD', ddseal['manifest_sha256']),
               packet(THEORY, 'inputs/accepted-DD-theory',
                      'cc5ade68296f8dc38509a217001f9a175a53df2e42c5978a34c820f8c2a5584c')]
    # Direct, finite input lists; no transitive walk of historical script instructions.
    authority = json.loads((DD/'input-bindings.json').read_text())['authority_files']
    antecedents = json.loads((THEORY/'input-bindings.json').read_text())['files']
    for i, row in enumerate(authority + antecedents):
        retain(row['path'], f'inputs/context/{i:02d}-{Path(row["path"]).name}', row['sha256'], row['bytes'])
    decision_path = BASE/'discopt-sparse-quadratic-ROOT-adoption-20261031/ROOT-decision.json'
    decision = json.loads(decision_path.read_text())
    for key in ['review_A', 'review_B']:
        row = decision[key]
        rec = retain(row['receipt_path'], 'inputs/accepted-reviews/'+key+'/receipt.json', row['receipt_sha256'])
        receipt = json.loads((OUT/rec['retained']).read_text())
        review = receipt['review']
        src = Path(review['path'])
        if not src.is_absolute():
            src = Path(row['receipt_path']).parent/src
        retain(src, 'inputs/accepted-reviews/'+key+'/review.md', review['sha256'])
        # Preserve recorded reviewer failures/checks as data, with their recorded bindings.
        evidence = receipt.get('evidence', [])
        evidence += [v for k,v in receipt.items() if k in ['independent_results','independent_checker','integrity_checker','before','after','cleanup'] and isinstance(v,dict)]
        for item in evidence:
            if 'path' in item and 'sha256' in item:
                s = Path(item['path'])
                if not s.is_absolute():
                    s = Path(row['receipt_path']).parent/s
                retain(s, 'inputs/accepted-reviews/'+key+'/'+item['path'], item['sha256'], item.get('bytes'))
    bindings = json.loads((DD/'input-bindings.json').read_text())
    originals = []
    for row in bindings['sources']:
        r = row['original']
        b = (OUT/'inputs/DD/originals'/ (row['name']+'.nl')).read_bytes()
        assert len(b) == r['bytes'] and digest(b) == r['sha256']
        originals.append(dict(name=row['name'], bytes=len(b), sha256=digest(b),
                              archive_member=r['archive_member'], history=row['history']))
    write('input-bindings.json', dict(task_sha256=EXPECTED, packets=packets, files=records,
          original_bindings=originals, archive_pin_inherited=bindings['archive_inherited_pin'],
          archive_reopened=False, new_raw_corpus_reads=False,
          programs_in_inputs='INERT DATA: never execute or import',
          current_executables=['bind_inputs.py', 'screen_psd.py', 'finish.py']))
    print(json.dumps(dict(bound_files=len(records), bound_bytes=sum(r['bytes'] for r in records),
                          originals=len(originals), original_bytes=sum(r['bytes'] for r in originals),
                          original_hash_errors=0, preserved=476)))

if __name__ == '__main__':
    main()
