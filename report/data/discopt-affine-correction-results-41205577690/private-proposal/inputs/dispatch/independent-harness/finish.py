from pathlib import Path
import hashlib,json,subprocess,datetime
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(b):return hashlib.sha256(b).hexdigest()
def write_new(name,obj):
 p=O/name;assert not p.exists();p.write_text(json.dumps(obj,indent=2)+'\n')
protected=json.loads((O/'inputs/preserved-worktree.json').read_text())['files'];rows=[]
for name,h in protected.items():
 p=R/name;got=sha(p.read_bytes()) if p.exists() else None;rows.append({'path':name,'expected_sha256':h,'actual_sha256':got,'matches':got==h})
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'));staged.discard('');bad=sorted(set(protected)&staged)
assert len(rows)==476 and all(x['matches'] for x in rows) and not bad
write_new('protected-file-check-final.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':rows,'protected_staged':bad,'other_ROOT_changes_outside_scope':True})
rechecked=[]
for label in ['input-bindings.json','extra-input-bindings.json','route-input-bindings.json']:
 for x in json.loads((O/label).read_text())['files']:
  local=x.get('local') or ('inputs/'+x.get('scope','candidate')+'/'+x['path']);b=(O/local).read_bytes();assert sha(b)==x['sha256'] and len(b)==x['bytes'];rechecked.append(local)
r=json.loads((O/'receipt.json').read_text());assert sha((O/'report.md').read_bytes())==r['report_sha256']
assert json.loads((O/'static-checks.json').read_text())['all_pass']
assert not any(p.is_symlink() for p in O.rglob('*'))
write_new('finish-result.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'protected_files':476,'protected_exact':True,'protected_UNSTAGED':True,'input_bindings_rechecked':len(rechecked),'report_binding_verified':True,'all_12_static_checks_pass':True,'native_or_solver_execution':False,'remote_queries':False,'shared_writes':False,'new_SOURCE_DATA_votes':False,'status':'PASS_STATIC_DISPATCH_COMPATIBILITY'})
files=[]
for p in sorted(O.rglob('*')):
 if p.is_file() and str(p.relative_to(O)) not in {'output-manifest.json','SEAL.json'}:
  b=p.read_bytes();files.append({'path':str(p.relative_to(O)),'bytes':len(b),'sha256':sha(b)})
write_new('output-manifest.json',{'schema':1,'scope':'Every regular file in output except this manifest and its parent seal. No self-reference or symlink.','files':files})
m=(O/'output-manifest.json').read_bytes()
write_new('SEAL.json',{'schema':1,'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS_STATIC_DISPATCH_COMPATIBILITY','payload_manifest':{'path':'output-manifest.json','bytes':len(m),'sha256':sha(m),'file_count':len(files)},'graph':'SEAL -> output-manifest -> payload files; neither terminal file is a payload entry.','new_SOURCE_or_DATA_vote':False,'ROOT_dispatch_authority':True,'postseal_readonly_verifier':'verify-seal.py'})
print(json.dumps({'status':'SEALED','files':len(files),'manifest_sha256':sha(m),'seal_sha256':sha((O/'SEAL.json').read_bytes()),'protected_files':476,'protected_staged':bad}))
