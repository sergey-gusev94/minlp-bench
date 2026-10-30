"""Read-only transport and source sealing checks; no scientific code execution."""
from pathlib import Path
import json,gzip,hashlib,subprocess,collections
O=Path(__file__).resolve().parents[1]
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(b):return hashlib.sha256(b).hexdigest()
def need(b,msg):
 if not b:raise ValueError(msg)
def get(ref):return subprocess.check_output(['git','show',ref['commit']+':'+ref['path']],cwd=ref['repository'])
def run():
 inv=json.loads((O/'proposed/report/data/im08-bt02-bt10-theory/transport-inventory.json').read_text())
 n=collections.Counter();transported=[]
 for x in inv['records']:
  if x['disposition']=='immutable_published_git_ref':
   z=x['reference'];b=get(z)
   if z['encoding']=='gzip':
    need(sha(b)==z['encoded_sha256'],'published gzip encoded identity');b=gzip.decompress(b)
  else:
   b=(O/'proposed'/x['destination']).read_bytes()
   if x.get('encoding')=='gzip':
    need(sha(b)==x['encoded_sha256'],'transport gzip encoded identity');b=gzip.decompress(b)
  need(len(b)==x['bytes'] and sha(b)==x['sha256'],'decoded source bytes '+x['id'])
  n[x['disposition']]+=1;transported.append(x['id'])
 seal=json.loads((O/'controls/source-seal.json').read_text())
 for x in seal['packet_snapshots']:
  root=Path(x['packet_root']);files=sorted(str(p.relative_to(root)) for p in root.rglob('*') if p.is_file())
  need(files==sorted(z['path'] for z in x['files']),'packet inventory changed '+x['family'])
  for z in x['files']:
   b=(root/z['path']).read_bytes();need(sha(b)==z['sha256'] and len(b)==z['bytes'],'packet source changed')
 for x in seal['external_sources']:
  if x['kind']=='native_frozen_blob':
   z=x['native_reference'];b=subprocess.check_output(['git','show',z['commit']+':'+z['path']],cwd=z['repository'])
  else:b=Path(x['origin']).read_bytes()
  need(sha(b)==x['sha256'] and len(b)==x['bytes'],'external source changed '+x['id'])
 # Enforce all new destinations, never a global worktree-status condition.
 paths=sorted(str(p.relative_to(O/'proposed')) for p in (O/'proposed').rglob('*') if p.is_file())
 collisions=[p for p in paths if (R/p).exists() or (R/p).is_symlink()]
 need(not collisions,'exclusive destination collision '+repr(collisions))
 # Exact authored body identity and six distinct chapter/author labels.
 labels=[]
 import re
 for p in sorted((O/'proposed/report/chapters').rglob('*.tex')):
  labels+=re.findall(r'\\label\{([^}]+)\}',p.read_text())
 need(len(labels)==len(set(labels)),'proposal label collision')
 existing=[]
 for d in ['chapters','topics','features']:
  for p in (R/'report'/d).rglob('*.tex'):
   existing+=re.findall(r'\\label\{([^}]+)\}',p.read_text())
 need(not set(labels)&set(existing),'current report label collision')
 # Check final ready manifests and final review/receipt objects without importing a checker.
 review_bindings=[]; native_binding_count=0; source_review_pairs=[]
 for x in seal['packet_snapshots']:
  root=Path(x['packet_root']);d=json.loads((root/'ready.json').read_text())
  need(d['ready_for_code'] is False and d['report_integration_pending'] is True,'source gates changed')
  pairs=d.get('two_fresh_independent_whole_final_reviews',d.get('reviews',d.get('final_whole_reviews',[])))
  need(len(pairs)==2 and all(y['verdict']=='PASS' and y['full_scope'] for y in pairs),'two whole final source reviews')
  source_review_pairs.append({'family':x['family'],'identities':[y['identity'] for y in pairs]})
  sm=json.loads((root/'source-manifest.json').read_text())
  for z in sm.get('records',sm.get('files',[])):
   if 'commit' not in z:continue
   if 'repository' in z:
    repo=z['repository'];srcpath=z['path'];snapshot=z['snapshot'];oid=z.get('blob_oid')
   else:
    repo,srcpath=z['origin'].split(':',1);snapshot=z['path'];oid=z.get('blob')
   b=subprocess.check_output(['git','show',z['commit']+':'+srcpath],cwd=repo)
   need(b==(root/snapshot).read_bytes(),'native/report frozen source mismatch')
   if oid:need(hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()==oid,'native blob identity')
   native_binding_count+=1
  def walk(v):
   if isinstance(v,dict):
    if 'path' in v and 'sha256' in v and isinstance(v['path'],str):
     p=Path(v['path']);p=p if p.is_absolute() else root/p
     if p.is_file():
      need(sha(p.read_bytes())==v['sha256'],'ready binding changed '+str(p));review_bindings.append(str(p))
    for z in v.values():walk(z)
   elif isinstance(v,list):
    for z in v:walk(z)
  walk(d)
 return {'schema':1,'status':'PASS','records_verified':len(transported),'dispositions':dict(n),'all_gzip_decoded_identities_checked':True,'packet_files_resealed':sum(len(x['files']) for x in seal['packet_snapshots']),'external_sources_resealed':len(seal['external_sources']),'ready_binding_objects_checked':len(review_bindings),'frozen_packet_git_bindings_checked':native_binding_count,'source_review_pairs':source_review_pairs,'new_destinations_checked_absent':len(paths),'new_labels':labels,'source_programs_executed':0,'root_writes':0,'actual_report_integration_reviewed':False}
if __name__=='__main__':print(json.dumps(run(),indent=2))
