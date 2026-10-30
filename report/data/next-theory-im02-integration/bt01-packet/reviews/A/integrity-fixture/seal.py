#!/usr/bin/env python3
"""Freeze candidate, then seal only after manually judged identical-byte PASS receipts."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
SKIP={'content-manifest.json','sealed-manifest.json','ready.json','review-launches.json'}
AUX={'.aux','.log','.out'}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p):return dict(path=str(p.relative_to(P)),bytes=p.stat().st_size,sha256=digest(p))
def write(n,v):(P/n).write_text(json.dumps(v,indent=2)+'\n')
def content_files():
 return sorted(p for p in P.rglob('*') if p.is_file() and p.name not in SKIP and not (p.parent==P and p.suffix in AUX) and not any(x in p.relative_to(P).parts for x in ['reviews','scratch','__pycache__']))
def check(m):
 for f in m['files']:
  p=P/f['path'];assert rec(p)==f,f['path']
if __name__=='__main__':
 if sys.argv[1]=='freeze':
  assert not (P/'content-manifest.json').exists(),'never overwrite a frozen candidate'
  write('content-manifest.json',dict(schema=1,topic='BT01',files=[rec(p) for p in content_files()],excluded='Only reviews, launch metadata, seal/ready, disposable root TeX aux/log/out and scratch. No proof/checker/source/PDF excluded.'))
 else:
  assert sys.argv[1]=='seal';m=json.loads((P/'content-manifest.json').read_text());check(m)
  assert [f['path'] for f in m['files']]==[str(p.relative_to(P)) for p in content_files()],'content set changed'
  h=digest(P/'content-manifest.json');receipts=[];launch=json.loads((P/'review-launches.json').read_text())
  assert len(launch)==2 and len({v['taskId'] for v in launch.values()})==2
  for k in ['A','B']:
   q=P/'reviews'/k/'receipt.json';r=json.loads(q.read_text())
   assert r['reviewer']==k and r['verdict']=='PASS' and r['content_manifest_sha256']==h
   assert r['whole_final_packet'] is True and not r['unresolved_findings']
   receipts.extend(rec(p) for p in sorted(q.parent.rglob('*')) if p.is_file())
  write('sealed-manifest.json',dict(schema=1,topic='BT01',content_manifest=rec(P/'content-manifest.json'),review_launches=rec(P/'review-launches.json'),review_receipts=receipts,theory_ready=True,ready_for_code=False,gate='ROOT actual-report gate and separate source/cost release pending; no speed claim',seal_rule='No reviewed content changed after both independent identical-byte PASS reviews; failed receipts, if any, retained. ready.json authenticates this outer manifest.'))
  write('ready.json',dict(schema=1,topic='BT01',status='SEALED_THEORY_SOURCE_COST_DEFERRED',theory_ready=True,ready_for_code=False,native_speed_established=False,actual_report_gate_passed_for_this_packet=False,source_cost_release=False,seal=rec(P/'sealed-manifest.json'),entry_replacement='entry-replacement.json',review_subject_sha256=h,reviewers=['A','B']))
  print('SEALED',h)
