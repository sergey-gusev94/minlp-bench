"""New stdlib acyclic custody envelopes; no project/native imports."""
from pathlib import Path
import hashlib,json,sys
D=Path(__file__).resolve().parent
ENVELOPES={'SUBJECT.json','MANIFEST.json','SEAL.json','ready.json','closeout.json'}
def rec(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(D)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,v):(D/n).write_text(json.dumps(v,sort_keys=True,indent=2)+'\n')
def files():
 result=[]
 for p in sorted(D.rglob('*')):
  if p.is_symlink():raise AssertionError('No symlinks in sealed packet')
  if p.is_file():result.append(p)
 return result
if sys.argv[1]=='subject':
 payload=[rec(p) for p in files() if p.relative_to(D).parts[0]!='reviews' and str(p.relative_to(D)) not in ENVELOPES]
 write('SUBJECT.json',dict(schema=1,scope='NEW bounded exact-affine theory, source-owner contract, exact evidence and implementation/test plan only; unchanged antecedents by hash',ready_for_code=False,files=payload))
 print('SUBJECT',rec(D/'SUBJECT.json')['sha256'],len(payload))
elif sys.argv[1]=='final':
 subject=json.loads((D/'SUBJECT.json').read_text());sr=rec(D/'SUBJECT.json')
 for row in subject['files']:assert rec(D/row['path'])==row,row['path']
 payload_names={r['path'] for r in subject['files']}
 actual={str(p.relative_to(D)) for p in files() if p.relative_to(D).parts[0]!='reviews' and str(p.relative_to(D)) not in ENVELOPES}
 assert payload_names==actual,(payload_names^actual)
 reviews=[]
 for label in ('a','b'):
  receipt=D/'reviews'/label/'receipt.json';j=json.loads(receipt.read_text())
  assert j['subject_sha256']==sr['sha256'] and j['verdict']=='PASS' and not j['required_findings'] and j['ready_for_code'] is False
  reviews.append(dict(receipt=rec(receipt),review=rec(receipt.with_name('review.md'))))
 write('closeout.json',dict(schema=1,write_scope=str(D),new_native_processes=0,new_solves=0,new_numerical_operations=0,new_structural_native_accesses=0,production_code_changes=False,protected_expected_count=476,protected_current_hash_and_unstaged_check='ROOT pending: mutable checkout inspection forbidden',data_or_count_changes=False,report_integration_pending=True,ready_for_code=False))
 payload=[rec(p) for p in files() if str(p.relative_to(D)) not in {'MANIFEST.json','SEAL.json','ready.json'}]
 write('MANIFEST.json',dict(schema=1,files=payload,exclusions=['MANIFEST.json','SEAL.json','ready.json']))
 write('SEAL.json',dict(schema=1,subject=sr,manifest=rec(D/'MANIFEST.json'),ready_for_code=False))
 write('ready.json',dict(schema=1,status='SEALED_SCOPED_THEORY_AND_IMPLEMENTATION_PLAN',theory_ready=True,ready_for_code=False,actual_report_integration_pending=True,production_release_pending=True,root_source_acceptance_pending=True,scope='Bounded correction/refusal design only; suspended consumer/availability limits retained',subject=sr,seal=rec(D/'SEAL.json'),manifest=rec(D/'MANIFEST.json'),reviews=reviews,new_native_usage=dict(processes=0,solves=0,numerical_operations=0,structural_accesses=0),protected_current_check='ROOT pending under explicit no mutable checkout inspection',scientific_checks=dict(distinct=28,projection_points=10800),solver_speed_claim=False,official_activation_qualified=False))
 # Exhaustive membership and reference check after sealing.
 man=json.loads((D/'MANIFEST.json').read_text())
 assert {r['path'] for r in man['files']}=={str(p.relative_to(D)) for p in files()}-{'MANIFEST.json','SEAL.json','ready.json'}
 for row in man['files']:assert rec(D/row['path'])==row
 print('SEALED',rec(D/'SEAL.json')['sha256'],len(man['files']),'payloads')
else:raise SystemExit('subject or final')
