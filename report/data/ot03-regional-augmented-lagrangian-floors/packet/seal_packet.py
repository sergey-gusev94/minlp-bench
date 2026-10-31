#!/usr/bin/env python3
"""Manifest and verify the local OT03 packet; never reads external paths."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
H=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
def check_index(name):
    data=json.loads((P/name).read_text())
    for row in data['files']:
        f=P/row['path']
        assert f.is_file() and f.stat().st_size==row['bytes'] and H(f)==row['sha256'],row['path']
    return len(data['files'])
def verify():
    s=json.loads((P/'seal.json').read_text())
    assert H(P/'manifest.json')==s['manifest_sha256']
    count=check_index('manifest.json')
    check_index('core-sha256.json');check_index('evidence-manifest.json')
    assert H(P/'core-sha256.json')==s['core_sha256']
    for r in s['reviews']:
        assert H(P/r['path'])==r['sha256']
    listed={r['path'] for r in json.loads((P/'manifest.json').read_text())['files']}
    actual={str(f.relative_to(P)) for f in P.rglob('*') if f.is_file()}-{'manifest.json','seal.json'}
    assert listed==actual,dict(unlisted=sorted(actual-listed),missing=sorted(listed-actual))
    print('PASS: sealed OT03 packet;',count,'physical files;',len(s['reviews']),'final review artifacts; core/evidence/outer hashes and file-set equality verified')
if len(sys.argv)==2 and sys.argv[1]=='--seal':
    check_index('core-sha256.json');check_index('evidence-manifest.json')
    review_names=['reviews/A/final-review.md','reviews/A/final-binding.json','reviews/B/final-review.md','reviews/B/final-binding.json']
    for name in review_names:assert (P/name).is_file(),name
    for label in ['A','B']:
        b=json.loads((P/f'reviews/{label}/final-binding.json').read_text())
        assert b['verdict']=='PASS'
        assert b.get('core_sha256',b.get('core_manifest_sha256'))==H(P/'core-sha256.json')
        for row in b['reviewed_core_files']+b.get('artifacts',[]):
            q=P/row['path']
            assert q.is_file() and H(q)==row['sha256'],row['path']
    files=[]
    for f in sorted(P.rglob('*')):
        if not f.is_file() or f.name in ('manifest.json','seal.json') and f.parent==P:continue
        files.append(dict(path=str(f.relative_to(P)),bytes=f.stat().st_size,sha256=H(f)))
    (P/'manifest.json').write_text(json.dumps(dict(family='OT03',algorithm='SHA256',exclusions=['manifest.json','seal.json'],files=files),indent=2)+'\n')
    seal=dict(family='OT03',status='sealed',ready_for_code=False,report_integration_pending=True,native_speed_established=False,manifest_sha256=H(P/'manifest.json'),core_sha256=H(P/'core-sha256.json'),reviews=[dict(path=n,sha256=H(P/n)) for n in review_names],self_reference='seal.json is the outer hash record; its hash is reported at handoff')
    (P/'seal.json').write_text(json.dumps(seal,indent=2)+'\n')
    verify()
else:verify()
