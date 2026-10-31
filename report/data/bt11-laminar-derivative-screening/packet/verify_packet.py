"""Read-only integrity verification; no scientific execution."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify_records(rows):
 for r in rows:
  p=P/r['path'];assert p.is_file() and p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],r['path']
def verify_core():
 core=P/'core-manifest.json';m=json.loads(core.read_text());verify_records(m['files']);return sha(core)
def verify_reviews(h):
 for name in ['A','B']:
  b=json.loads((P/f'reviews/{name}/binding.json').read_text())
  assert b['core_manifest_sha256']==h and b['disposition']=='PASS',name
  assert b['coverage']==['T'+str(i) for i in range(10)],name
  assert sha(P/f'reviews/{name}/final.md')==b['review_sha256'],name
if __name__=='__main__':
 h=verify_core();verify_reviews(h);s=json.loads((P/'seal.json').read_text());verify_records(s['files'])
 actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() and p.name!='seal.json'}
 assert actual=={r['path'] for r in s['files']}
 assert s['core_manifest_sha256']==h
 assert s['ready_for_code'] is False and s['report_integration_pending'] is True and s['native_speed_established'] is False
 print(json.dumps(dict(all_files_verified=len(actual),core_manifest_sha256=h,independent_reviews=2,status='SEALED PASS',ready_for_code=False,report_integration_pending=True,native_speed_established=False),indent=2))
