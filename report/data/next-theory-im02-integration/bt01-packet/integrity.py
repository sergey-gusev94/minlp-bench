#!/usr/bin/env python3
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parent
def check(r):
 p=P/r['path'];assert p.stat().st_size==r['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],r['path']
def check_inputs():
 inventory=json.loads((P/'input-inventory.json').read_text())
 for r in inventory['files']:check(r)
 expected={r['path'] for r in inventory['files']}
 actual={str(p.relative_to(P)) for p in (P/'inputs').rglob('*') if p.is_file()}
 assert expected==actual,'input inventory file set mismatch'
 return len(expected)
def run():
 m=json.loads((P/'content-manifest.json').read_text())
 for r in m['files']:check(r)
 n=check_inputs();sealed=False
 if (P/'ready.json').exists():
  ready=json.loads((P/'ready.json').read_text());assert not ready['ready_for_code'];sealed=ready.get('sealed',False)
  if sealed:
   assert ready['theory_ready'];check(ready['seal'])
   seal=json.loads((P/'sealed-manifest.json').read_text());check(seal['content_manifest']);check(seal['review_launches'])
   for r in seal['review_receipts']:check(r)
   assert ready['review_subject_sha256']==seal['content_manifest']['sha256']
   for k in ['A','B']:
    r=json.loads((P/'reviews/final'/k/'receipt.json').read_text());assert r['reviewer']==k and r['verdict']=='PASS' and r['whole_final_packet'] and not r['unresolved_findings'] and r['content_manifest_sha256']==ready['review_subject_sha256']
  else:assert not ready['theory_ready']
 return dict(status='PASS',content_files=len(m['files']),input_snapshots=n,sealed=sealed)
if __name__=='__main__':print(json.dumps(run(),indent=2))
