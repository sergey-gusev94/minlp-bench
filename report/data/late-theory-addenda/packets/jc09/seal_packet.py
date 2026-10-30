"""Freeze content once; seal only after two fresh entire-packet PASS receipts."""
from pathlib import Path
import hashlib
import json
import sys

ROOT=Path(__file__).resolve().parent

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    manifest=ROOT/'MANIFEST.json'
    if sys.argv[1:] == ['freeze']:
        assert not manifest.exists(), 'Preserve existing review bindings; explicitly version any correction.'
        files=[p for p in ROOT.rglob('*') if p.is_file() and 'reviews' not in p.relative_to(ROOT).parts
               and p.name not in ['MANIFEST.json','FINAL-SEAL.json']]
        data=dict(schema='JC09-final-content-v1',files=[dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(files)])
        manifest.write_text(json.dumps(data,indent=2)+'\n')
        print(json.dumps(dict(status='FROZEN',files=len(files),manifest_sha256=sha(manifest))))
        return
    data=json.loads(manifest.read_text())
    for f in data['files']:
        p=ROOT/f['path']
        assert p.stat().st_size==f['bytes'] and sha(p)==f['sha256'], f['path']
    if sys.argv[1:]==['verify']:
        print(json.dumps(dict(status='PASS',files=len(data['files']),manifest_sha256=sha(manifest))))
        return
    assert sys.argv[1:]==['seal']
    reviews=[]
    for name in ['fresh-final-a','fresh-final-b']:
        p=ROOT/'reviews'/name/'receipt.json'
        r=json.loads(p.read_text())
        assert r['decision']=='PASS'
        assert r['manifest_sha256']==sha(manifest)
        assert r['entire_packet_review'] is True
        report=ROOT/'reviews'/name/'review.md'
        assert r['review_sha256']==sha(report)
        reviews.append(dict(path=str(p.relative_to(ROOT)),sha256=sha(p),identity=r['identity'],model=r['model']))
    assert len({r['identity'] for r in reviews})==2
    assert any(r['model']=='gpt-6.1-sol' for r in reviews)
    seal=dict(schema='JC09-reviewed-source-deferral-v1',manifest_sha256=sha(manifest),
              content_files=len(data['files']),reviews=reviews,
              mathematics='ACCEPTED for the stated special family; no new result group',
              source_cost='DEFERRED: no literal consequential official consumer authenticated',
              ready_for_code=False,ready_for_implementation=False,
              production_implementation='NOT STARTED',measurements='NOT STARTED',
              joint_decision='No solver PR or dispatch; root report integration and separate release required.',
              jc09_spec_copy='JC09-final.json',jc09_spec_sha256=sha(ROOT/'JC09-final.json'))
    (ROOT/'FINAL-SEAL.json').write_text(json.dumps(seal,indent=2)+'\n')
    print(json.dumps(dict(status='SEALED',reviews=2,manifest_sha256=sha(manifest))))

if __name__=='__main__':main()
