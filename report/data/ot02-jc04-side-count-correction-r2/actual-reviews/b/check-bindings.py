import json,hashlib,subprocess,pathlib,datetime
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report'); B=pathlib.Path(__file__).parent;N=R/'report/data/ot02-jc04-side-count-correction-r2'
sha=lambda b:hashlib.sha256(b).hexdigest()
d=json.loads((N/'publication-inputs.json').read_bytes());m={}
for k in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 for p,h in d[k].items():
  assert p not in m or m[p]==h;m[p]=h
m[d['PDF']['path']]=d['PDF']['sha256']
rows=[]
# One batch cat-file process avoids any mutation or running frozen code.
git=subprocess.run(['git','ls-files','-s','-z'],cwd=R,check=True,stdout=subprocess.PIPE).stdout
idx={}
for x in git.split(b'\0'):
 if x:
  a,p=x.split(b'\t',1);mode,h,stage=a.split();idx[p.decode()]=(mode.decode(),h.decode(),stage.decode())
proc=subprocess.Popen(['git','cat-file','--batch'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for p,h in sorted(m.items()):
 b=(R/p).read_bytes(); v={'path':p,'sha256':sha(b),'expected':h,'working_match':sha(b)==h}
 if p in idx:
  proc.stdin.write((idx[p][1]+'\n').encode());proc.stdin.flush();head=proc.stdout.readline().split();n=int(head[2]);z=proc.stdout.read(n);assert proc.stdout.read(1)==b'\n';v['index_match']=sha(z)==h
 else:v['index_match']=False
 rows.append(v)
proc.stdin.close();proc.wait()
trans=json.loads((R/d['private_originals']['transport_path']).read_bytes());tr=[]
for e in trans['files']:
 p=R/e['destination'];b=p.read_bytes();tr.append({'original':e['original'],'packet':e['packet'],'destination':e['destination'],'match':len(b)==e['bytes'] and sha(b)==e['sha256']})
prot=json.loads(pathlib.Path(d['protected_files']['inventory_path']).read_bytes());(B/'protected-inventory-schema.txt').write_text(str(prot)[:3000])
res={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'subject_sha256':sha((N/'publication-inputs.json').read_bytes()),'bindings':rows,'working_failures':[x for x in rows if not x['working_match']],'index_failures':[x for x in rows if not x['index_match']],'private_originals':tr,'private_failures':[x for x in tr if not x['match']],'git_status':subprocess.run(['git','status','--porcelain=v1','-uno'],cwd=R,stdout=subprocess.PIPE,check=True).stdout.decode()}
(B/'bindings.json').write_text(json.dumps(res,indent=2)+'\n');print({k:len(v) if isinstance(v,list) else v for k,v in res.items() if k not in ['bindings','private_originals','git_status']})
