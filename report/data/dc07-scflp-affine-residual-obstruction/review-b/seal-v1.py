"""Terminal private review packaging; no scientific program is executed."""
import sys, json, hashlib, traceback
from pathlib import Path
from datetime import datetime, timezone
O=Path(__file__).resolve().parent

def identity(p):
 b=p.read_bytes(); return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(name,b):
 with (O/name).open('xb') as f: f.write(b)
def encoded(d): return (json.dumps(d,indent=2)+'\n').encode()
def load(name): return json.loads((O/name).read_bytes())
def check(r):
 v=identity(Path(r['path'])); assert all(v[k]==r[k] for k in ['bytes','sha256']), (v,r)
def main():
 assert identity(O/'TASK.md')['sha256']=='8a35378e4aa2abbfedda507c4dfdea2e7c5ee3a54fe2511e2be5788eda6062f2'
 assert identity(O.parent/'REVIEW-COMMON.md')['sha256']=='b91e6a0ae1690b37c5baa83254710c1c8d25633ae60892370b1708efe55759bc'
 auth=load('authenticated-inputs-v2.json'); verdict=load('verdict.json'); replay=load('replay-v3.stdout.json')
 assert verdict['verdict']=='PASS' and verdict['full_scope'] is True and replay['passed'] is True
 assert replay['distinct_fixed_Q_cases']==16 and replay['tensor']=='-4825/2'
 assert len(load('replay-expanded-v3.json')['simultaneous_original_completions'])==4
 for key in ['ready_for_code','native_numeric_transfer_qualified','actual_report_integration_reviewed','performance_qualified']: assert verdict[key] is False
 for name in ['guard-before-v1','guard-after-v1']:
  g=load(name+'.stdout.json'); assert g['pass'] is True and g['protected_count']==476
  assert all(r['hash_matches'] and not r['staged'] for r in g['protected'])
  assert g['H']['head']=='255831890a6a446257916e8f9e2df039976a9456' and g['H']['status']==''
 for name,code in [('guard-before-v1',0),('guard-after-v1',0),('authenticate-v1',0),('authenticate-v2',0),('replay-v1',1),('replay-v2',1),('replay-v3',0),('final-input-audit-v1',0)]:
  assert (O/(name+'.status.txt')).read_text()==str(code)+'\n'
 ext={r['path']:r for r in auth['external']+auth['review_inputs']+[auth['author_manifest'],auth['author_seal']]}
 A=Path(auth['author_manifest']['path']).parent
 for r in auth['payload']:
  ext[r['path']]=r
 for r in ext.values(): check(r)
 stdout=encoded({'status':'SEALED_PRIVATE_REVIEW_STOP','verdict':'PASS','full_scope':True,'tensor':'-4825/2','ready_for_code':False,'native_numeric_transfer_qualified':False,'actual_report_integration_reviewed':False,'performance_qualified':False})
 # These terminal receipt bytes are sealed and then emitted unchanged; external tool exit corroborates status.
 write('seal-v1.stdout.json',stdout); write('seal-v1.stderr.txt',b''); write('seal-v1.status.txt',b'0\n')
 files=[]
 for p in sorted(O.iterdir()):
  assert p.is_file() and not p.is_symlink()
  if p.name in ['MANIFEST.json','seal.json']: continue
  r=identity(p); r['path']=p.name; files.append(r)
 manifest={'scope':verdict['full_scope_for'],'convention':'Every regular review-b file except MANIFEST.json and seal.json; seal binds manifest; no circular self-hash','files':files,'payload_files':len(files),'payload_bytes':sum(r['bytes'] for r in files),'external_exact_references':list(ext.values()),'immutable_source_objects':auth['sources'],'recovery':'execution-and-recovery.md; all unique attempts and partial outputs retained; no deletion; zero bytes freed'}
 write('MANIFEST.json',encoded(manifest)); mr=identity(O/'MANIFEST.json'); mr['path']='MANIFEST.json'
 seal={'status':'SEALED_INDEPENDENT_REVIEW_STOP','created_utc':datetime.now(timezone.utc).isoformat(),'verdict':'PASS','independent':True,'full_scope':True,'scope':verdict['full_scope_for'],'manifest':mr,'payload_files':len(files),'payload_bytes':sum(r['bytes'] for r in files),'external_reference_count':len(ext),'review_task_sha256':identity(O/'TASK.md')['sha256'],'review_common_sha256':identity(O.parent/'REVIEW-COMMON.md')['sha256'],'author_manifest_sha256':auth['author_manifest']['sha256'],'author_seal_sha256':auth['author_seal']['sha256'],'distinct_fixed_Q_cases':16,'complete_original_completions':4,'source_template_tensor':'-4825/2','probability_scaled_tensor':'-4825/8','protected_originals_before_after':476,'protected_staged_files':0,'H_clean_at':'255831890a6a446257916e8f9e2df039976a9456','ready_for_code':False,'native_numeric_transfer_qualified':False,'actual_report_integration_reviewed':False,'performance_qualified':False,'ROOT_adoption':False,'new_SOURCE_DATA_native_or_universal_authority':False,'deleted_files':[],'actual_bytes_freed':0,'stop':'ROOT owns corrections, later affected closures, report adoption/publication; no released gates'}
 write('seal.json',encoded(seal))
 # Full terminal readback, including failed attempts and terminal receipt bytes.
 assert {p.name for p in O.iterdir()}=={r['path'] for r in files}|{'MANIFEST.json','seal.json'}
 for r in files:
  got=identity(O/r['path']); assert got['bytes']==r['bytes'] and got['sha256']==r['sha256']
 assert identity(O/'MANIFEST.json')['sha256']==seal['manifest']['sha256']
 assert load('seal.json')==seal
 sys.stdout.write(stdout.decode()); sys.stdout.flush()
try: main()
except BaseException:
 failure=traceback.format_exc()
 with (O/'seal-failure-v1.txt').open('x') as f: f.write(failure)
 sys.stderr.write(failure)
 raise SystemExit(1)
