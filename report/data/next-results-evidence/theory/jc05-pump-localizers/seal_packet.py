#!/usr/bin/env python3
"""Bind reviewed content without a recursive self-hash or an approval shortcut."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def files():
 return sorted([f for f in P.rglob('*') if f.is_file() and not str(f.relative_to(P)).startswith('reviews/') and f.name not in {'CONTENT-MANIFEST.json','SEAL.json'} and '__pycache__' not in f.parts])
mode=sys.argv[1]
if mode=='prepare':
 assert not (P/'CONTENT-MANIFEST.json').exists(),'Keep prior manifests/reviews before any revision'
 items=[dict(path=str(f.relative_to(P)),bytes=f.stat().st_size,sha256=h(f)) for f in files()]
 (P/'CONTENT-MANIFEST.json').write_text(json.dumps(dict(schema=1,scope='All final theory/report/checker/fixture/captured-source bytes; excludes only reviews and seal to avoid circularity',files=items),indent=2)+'\n')
 print(h(P/'CONTENT-MANIFEST.json'))
elif mode=='seal':
 from check_packet import verify_content
 verify_content();mh=h(P/'CONTENT-MANIFEST.json');valid=[]
 for f in sorted((P/'reviews').glob('*/receipt.json')):
  r=json.loads(f.read_text())
  if r.get('verdict')=='PASS' and r.get('content_manifest_sha256')==mh:
   assert r['whole_packet'] is True and r['independent_of_authors'] is True
   valid.append((f,r))
 assert len(valid)>=2,'Two fresh whole passes required'
 assert len({r['reviewer'] for _,r in valid})==len(valid)
 assert any('gpt-6.1-sol' in r['model'] for _,r in valid)
 result=dict(schema=1,decision='DEFER_SOURCE_COST_EFFICACY',theory_review_status='PASS: independent whole-packet reviews of final content',ready_for_code=False,implementation='NOT STARTED',measurement='NOT STARTED',root_report_integration_build_readback='PENDING',content_manifest_sha256=mh,reviews=[dict(path=str(f.relative_to(P)),sha256=h(f),reviewer=r['reviewer']) for f,r in valid])
 (P/'SEAL.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
else:raise ValueError(mode)
