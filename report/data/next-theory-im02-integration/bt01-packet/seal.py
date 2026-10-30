#!/usr/bin/env python3
"""Freeze candidate, then seal only after two independently judged final-byte PASS receipts."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
SKIP={'content-manifest.json','sealed-manifest.json','ready.json','review-launches.json'}
AUX={'.aux','.log','.out'}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p):return dict(path=str(p.relative_to(P)),bytes=p.stat().st_size,sha256=digest(p))
def write(n,v):(P/n).write_text(json.dumps(v,indent=2)+'\n')
def content_files():
 return sorted(p for p in P.rglob('*') if p.is_file() and not (p.parent==P and (p.name in SKIP or p.suffix in AUX)) and p.relative_to(P).parts[0] not in ['reviews','scratch','__pycache__'])
def check(m):
 for f in m['files']:
  p=P/f['path'];assert rec(p)==f,f['path']
 # Verify the input inventory independently as well as its direct manifest binding.
 inventory=json.loads((P/'input-inventory.json').read_text())
 for f in inventory['files']:
  p=P/f['path'];assert rec(p)=={k:f[k] for k in ['path','bytes','sha256']},f['path']
 assert {f['path'] for f in inventory['files']}=={str(p.relative_to(P)) for p in (P/'inputs').rglob('*') if p.is_file()}
if __name__=='__main__':
 if sys.argv[1]=='freeze':
  assert not (P/'content-manifest.json').exists(),'never overwrite a frozen candidate'
  write('content-manifest.json',dict(schema=2,topic='BT01',files=[rec(p) for p in content_files()],excluded='Only root reviews/scratch, root launch/seal/ready/manifests and disposable root TeX aux/log/out. Nested input reviews and all preserved R1 candidate files are directly bound.'))
 else:
  assert sys.argv[1]=='seal';m=json.loads((P/'content-manifest.json').read_text());check(m)
  assert [f['path'] for f in m['files']]==[str(p.relative_to(P)) for p in content_files()],'content set changed'
  h=digest(P/'content-manifest.json');receipts=[];launch=json.loads((P/'review-launches.json').read_text())
  accepted=[]
  for k in ['A','B']:
   q=P/'reviews/final'/k/'receipt.json';r=json.loads(q.read_text())
   assert r['reviewer']==k and r['verdict']=='PASS' and r['content_manifest_sha256']==h
   assert r['whole_final_packet'] is True and not r['unresolved_findings']
   assert 'final-'+k in launch;accepted.append(launch['final-'+k]['taskId'])
  assert len(set(accepted))==2
  # Preserve/bind failed R1 reviews as well as accepted final receipts.
  for p in sorted((P/'reviews').rglob('*')):
   if p.is_file():receipts.append(rec(p))
  write('sealed-manifest.json',dict(schema=2,sealed=True,topic='BT01',content_manifest=rec(P/'content-manifest.json'),review_launches=rec(P/'review-launches.json'),review_receipts=receipts,theory_ready=True,ready_for_code=False,gate='ROOT actual-report gate and separate source/cost release pending; no speed claim'))
  write('ready.json',dict(schema=2,sealed=True,topic='BT01',status='SEALED_THEORY_SOURCE_COST_DEFERRED',theory_ready=True,ready_for_code=False,native_speed_established=False,actual_report_gate_passed_for_this_packet=False,source_cost_release=False,seal=rec(P/'sealed-manifest.json'),entry_replacement='entry-replacement.json',review_subject_sha256=h,reviewers=accepted))
  print('SEALED',h)
