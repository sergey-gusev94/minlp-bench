"""Integrity plus finite targeted scientific replays. No solver execution.
New replay outputs live only in a temporary directory inside this packet.
"""
from pathlib import Path
import hashlib,json,subprocess,sys,tempfile,os
O=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def scientific(obj):
 if isinstance(obj,dict):return {k:scientific(v) for k,v in obj.items() if k not in {'seconds_observed','acquisition'}}
 if isinstance(obj,list):return [scientific(v) for v in obj]
 return obj
checks=[]
manifest=O/'payload-manifest.json'
if manifest.exists():
 m=json.loads(manifest.read_text())
 for rel,h in m['files'].items():assert sha(O/rel)==h,rel
 checks.append({'check':'payload hashes','files':len(m['files']),'manifest_sha256':sha(manifest)})
for item in json.loads((O/'source-manifest.json').read_text()):assert sha(O/item['copy'])==item['sha256'],item['copy']
sel=json.loads((O/'source-gate/official-selection.json').read_text())
assert sel['full_set_count']==1609
for r in sel['rows']:assert sha(O/'source-gate/inputs'/(r['name']+'.nl'))==r['sha256']
assert sha(O/'source-gate/harness/sets/full.txt')==sel['full_set_sha256']
assert sha(O/'source-gate/harness/data/minlplib.sha256')==sel['pin_sha256']
checks.append({'check':'source snapshot and selected inputs','pass':True})
N=O/'antecedents/notes';D=N/'research-20261026-bound-tightening/directions'
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
def run(script,*args):
 r=subprocess.run([sys.executable,'-B',str(script),*map(str,args)],cwd=O,env=env,capture_output=True,text=True,timeout=90)
 assert r.returncode==0,(script,r.stdout,r.stderr)
 checks.append({'check':str(script.relative_to(O)),'exit_code':r.returncode})
 return r.stdout
with tempfile.TemporaryDirectory(prefix='replay-',dir=O/'reviews') as td:
 t=Path(td)
 run(D/'retained-certificate-acquisition/derive.py','--output',t/'acquisition.json','--matrix-output',t/'relaxation.json')
 for k in ['acquisition','relaxation']:
  assert json.loads((t/(k+'.json')).read_text())==json.loads((O/f'checks/reconstructed-{k}.json').read_text())
  assert json.loads((t/(k+'.json')).read_text())==json.loads((D/f'retained-certificate-acquisition/{k}.json').read_text())
 run(D/'shared-affine-repair/check_retained.py','--repo-root',N,'--package',D/'retained-certificate-acquisition','--output',t/'sr.json')
 assert json.loads((t/'sr.json').read_text())==json.loads((O/'checks/shared-affine-replay.json').read_text())
 for k,log in [('pq-repair-bridge','pb-fixtures.log'),('pq-native-repair','pr-fixtures.log')]:
  assert run(D/k/'check_exact.py')==(O/'checks'/log).read_text()
 run(D/'pq-repair-bridge/check_retained.py','--output',t/'fit.json')
 assert json.loads((t/'fit.json').read_text())==json.loads((O/'checks/five-source-fit.json').read_text())
 native=json.loads(run(O/'checks/check_native_rebase.py'))
 assert scientific(native)==scientific(json.loads((O/'checks/native-rebase.json').read_text()))
 assert scientific(native)==scientific(json.loads((O/'checks/native-rebase-dense.json').read_text()))
checks.append({'check':'current native and adverse scientific outputs equal retained results','pass':True})
seal=O/'seal.json'
if seal.exists():
 sealed=json.loads(seal.read_text());assert sealed['payload_manifest_sha256']==sha(manifest)
 assert sealed['ready_for_code'] is False and sealed['mathematics_accepted'] is True
 assert len(sealed['final_whole_reviews'])==2
 assert len({r['identity'] for r in sealed['final_whole_reviews']})==2
 assert any(r['model']=='gpt-6.1-sol' for r in sealed['final_whole_reviews'])
 for r in sealed['final_whole_reviews']:
  assert r['whole_packet_pass'] is True and r['payload_manifest_sha256']==sha(manifest)
  for rel,h in r['files'].items():assert sha(O/rel)==h,rel
 checks.append({'check':'final independent whole-review seal','pass':True})
packet=json.loads((O/'packet.json').read_text());assert packet['ready_for_code'] is False
assert not packet['discopt_native_ready'] and not packet['scip_native_ready']
print(json.dumps({'status':'PASS','checks':checks,'scope':'targeted exact checks and hash integrity; no native solver reruns or speed evidence'},indent=2))
