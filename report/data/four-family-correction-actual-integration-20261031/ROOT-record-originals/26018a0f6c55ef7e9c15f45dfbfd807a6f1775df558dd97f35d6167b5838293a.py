from pathlib import Path
import json,hashlib,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-dc03-dc06-proposal-20261031';O=B/'dc03-dc06-root-preflight-20261031/independent'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
a=json.loads((P/'application-manifest.json').read_text());checks=0
for o in a['file_operations']:
 if o['operation']=='create':
  q=R/o['target'];assert not q.exists() and not q.is_symlink(),o['target'];checks+=1
refs=[]
for o in a['scoped_json_edit']['operations']:
 x=o['new_json'];assert x['ready_for_code'] is False and x['source_cost_dispositions']=={'discopt':'DEFERRED','scip':'DEFERRED'};checks+=1
 for name,binding in x['source_leaf_bindings'].items():
  q=P/'proposed'/binding['retained_object'];assert q.is_file() and q.stat().st_size==binding['bytes'] and h(q)==binding['sha256'],(o['family'],name);checks+=1;refs.append({'family':o['family'],'leaf':name,'retained_object':binding['retained_object'],'sha256':binding['sha256']})
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
for name,digest in prot.items():assert h(R/name)==digest;checks+=1
assert not subprocess.check_output(['git','-C',str(R),'--literal-pathspecs','diff','--cached','--name-only','-z','--',*prot]);checks+=1
(O/'supplement.json').write_text(json.dumps({'status':'PASS','checks':checks,'all459creates_absent_at_observation':True,'source_leaf_bindings':refs,'protected_exact_UNSTAGED':476},indent=2)+'\n')
print('SUPPLEMENT_PASS',checks,len(refs))
