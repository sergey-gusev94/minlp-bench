"""Fresh data-only Git/history identity verification; no scientific computation/replay."""
from pathlib import Path
import hashlib,json
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im09-ot03-proposal-20261031');D=O/'proposed/report/data';I=D/'im09-affine-norm-cycle-shortcut/packet';T=D/'ot03-regional-augmented-lagrangian-floors/packet'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def oid(kind,data):return hashlib.sha1(kind.encode()+b' '+str(len(data)).encode()+b'\0'+data).hexdigest()
def ensure(v,n):
 if not v:raise ValueError(n)
def inventory(data):
 root={};flat={}
 for line in data.splitlines():
  meta,path=line.split(b'\t',1);mode,kind,ident=meta.split();flat[path.decode()]=ident.decode();node=root;parts=path.split(b'/')
  for part in parts[:-1]:node=node.setdefault(part,{})
  ensure(parts[-1] not in node,'unique tree name');node[parts[-1]]=(mode,ident)
 def rebuild(node):
  entries=[]
  for name,value in node.items():
   if isinstance(value,dict):mode=b'40000';ident=rebuild(value);key=name+b'/'
   else:mode,ident=value;ident=ident.decode();key=name
   entries.append((key,mode+b' '+name+b'\0'+bytes.fromhex(ident)))
  return oid('tree',b''.join(e for _,e in sorted(entries)))
 return flat,rebuild(root)
trees={};summary={}
for solver,commit in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
 p=I/'inputs/source'/solver;data=(p/'commit.txt').read_bytes();flat,tree=inventory((p/'tree.txt').read_bytes());ensure(oid('commit',data)==commit,'commit hash');ensure(data.splitlines()[0]==b'tree '+tree.encode(),'root tree');trees[solver]=flat;summary[solver]={'commit':commit,'root_tree':tree,'recursive_entries':len(flat)}
selected=[]
for e in json.loads((I/'inputs/source-index.json').read_text()):
 if not e.get('path'):continue
 p=I/e['path'];parts=e['path'].split('/');solver=parts[2];path='/'.join(parts[3:]);ensure(sha(p)==e['sha256'] and oid('blob',p.read_bytes())==e['git_blob']==trees[solver][path],'IM09 blob');selected.append({'family':'IM09','path':e['path'],'sha256':sha(p)})
for e in json.loads((T/'inputs/source-map.json').read_text()):
 solver=e['solver'];p=T/'inputs/source'/solver/e['path'];ensure(sha(p)==e['sha256'] and p.stat().st_size==e['bytes'] and oid('blob',p.read_bytes())==e['blob']==trees[solver][e['path']],'OT03 root blob');selected.append({'family':'OT03-root','path':str(p.relative_to(T)),'sha256':sha(p)})
for e in json.loads((T/'reviews/B/capture-log.json').read_text()):
 if e.get('returncode')==0 and e.get('stdout'):
  p=T/'reviews/B'/e['stdout'];ensure(sha(p)==e['sha256'],'reviewer capture bytes')
  if e.get('blob'):
   solver='discopt' if 'discopt' in e['argv'][1] else 'scip';path=e['argv'][-1].split(':',1)[1];ensure(oid('blob',p.read_bytes())==e['blob']==trees[solver][path],'reviewer blob');selected.append({'family':'OT03-B','path':str(p.relative_to(T)),'sha256':sha(p)})
for n in ['inputs/capture-index.json','inputs/report-index.json','inputs/originals-index.json','inputs/source-index.json']:
 for e in json.loads((I/n).read_text()):
  if e.get('path') and e.get('sha256'):ensure(sha(I/e['path'])==e['sha256'],'IM09 index member '+e['path'])
j=json.loads((T/'history-map.json').read_text());dispatch=0;armnames={}
for e in j['records']:
 p=T/e['retained'];ensure(sha(p)==e['sha256'],'historical identity');record=json.loads(p.read_text());ensure(all(record.get(k)==e[k] for k in ['discopt_file','solve_opts','env']),'historical options/build/env');ensure(record.get('name',p.stem)==e['name'],'historical name');armnames.setdefault(e['arm'],set()).add(e['name']);dispatch+=p.name=='dispatch.json'
ensure(len(j['records'])==3848 and dispatch==10,'historical count with dispatch')
for off,e in j['pair_maps'].items():
 on=off[:-3]+'on';ensure(armnames[off]==armnames[on] and len(armnames[off])==e['off_count'] and len(armnames[on])==e['on_count'],'pair identity')
output={'status':'PASS','scope':'fresh data-only identity checks, not semantic source review, model authentication, classification/rescore or program replay','trees':summary,'selected_capture_records_with_overlap':selected,'historical_identity_records':3848,'dispatch_metadata_records_included':dispatch,'pair_maps':j['pair_maps'],'new_SOURCE_DATA_vote':False}
(O/'guards/source-history-identities.json').write_text(json.dumps(output,indent=2)+'\n');print(json.dumps({'status':'PASS','selected_capture_records_with_overlap':len(selected),'history_records':3848,'dispatch_records':dispatch}))
