"""Bind final IM07 packet and independent whole-final review receipts."""
from pathlib import Path
import hashlib,json,sys
OUT=Path(__file__).resolve().parent
def hashes():
 return {str(p.relative_to(OUT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.rglob('*')) if p.is_file() and p.relative_to(OUT).parts[0]!='reviews' and p.name not in ('final-hashes.json','final-seal.json') and '__pycache__' not in p.parts}
if '--seal' not in sys.argv:
 (OUT/'final-hashes.json').write_text(json.dumps(dict(schema='IM07-whole-final-v1',files=hashes()),indent=2,sort_keys=True)+'\n')
 print(hashlib.sha256((OUT/'final-hashes.json').read_bytes()).hexdigest())
else:
 manifest=OUT/'final-hashes.json';d=json.loads(manifest.read_text())
 if d['files']!=hashes():raise ValueError('packet changed after review binding')
 mh=hashlib.sha256(manifest.read_bytes()).hexdigest();rr=[]
 for name in ('whole-final-a.json','whole-final-b.json'):
  p=OUT/'reviews'/name;r=json.loads(p.read_text())
  if r['verdict']!='PASS' or r['reviewed_manifest_sha256']!=mh:raise ValueError('missing passing identical final review '+name)
  rr.append(dict(path=str(p.relative_to(OUT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),reviewer=r['reviewer'],model=r['model']))
 if rr[0]['reviewer']==rr[1]['reviewer']:raise ValueError('distinct independent reviewers required')
 if not any(r['model']=='gpt-6.1-sol' for r in rr):raise ValueError('required sol reviewer absent')
 result=dict(topic='IM07',packet_manifest_sha256=mh,mathematics_accepted=True,source_cost_decision='DEFERRED_NO_AUTHENTICATED_CONSEQUENTIAL_NATIVE_CONSUMER',ready_for_code=False,ready_for_implementation=False,production='NOT STARTED',measurements='NOT STARTED',shared_report_release=False,reviewers=rr,original_replay='Exact constructed fixtures only; official grammar screen failed; no native publication.',historical_limits='Source-reported changing-assignment/corner/core regressions retained; raw historical payloads remain unavailable.',scope='Assigned theory/product-category-endpoints only. Proposed shared-entry replacement saved locally.')
 (OUT/'final-seal.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
