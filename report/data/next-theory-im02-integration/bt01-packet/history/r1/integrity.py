#!/usr/bin/env python3
from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parent
def check(r):
 p=P/r['path'];assert p.stat().st_size==r['bytes'] and hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'],r['path']
def run():
 m=json.loads((P/'content-manifest.json').read_text())
 for r in m['files']:check(r)
 if (P/'ready.json').exists():
  ready=json.loads((P/'ready.json').read_text());assert ready['theory_ready'] and not ready['ready_for_code'];check(ready['seal'])
  seal=json.loads((P/'sealed-manifest.json').read_text());check(seal['content_manifest']);check(seal['review_launches'])
  for r in seal['review_receipts']:check(r)
  assert ready['review_subject_sha256']==seal['content_manifest']['sha256']
  for k in ['A','B']:
   r=json.loads((P/'reviews'/k/'receipt.json').read_text());assert r['reviewer']==k and r['verdict']=='PASS' and r['whole_final_packet'] and not r['unresolved_findings'] and r['content_manifest_sha256']==ready['review_subject_sha256']
 return dict(status='PASS',content_files=len(m['files']),sealed=(P/'ready.json').exists())
if __name__=='__main__':print(json.dumps(run(),indent=2))
