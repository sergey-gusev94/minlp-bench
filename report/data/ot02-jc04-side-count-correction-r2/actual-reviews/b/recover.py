import pathlib,json,hashlib,tarfile,io,gzip,subprocess
B=pathlib.Path(__file__).parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');A=R/'report/data/three-component-ot02-ot04-jc04-b883';J=R/'report/data/jc04-authentic-post-fixed-b883'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda p:json.loads(p.read_bytes())
objs=load(A/'objects.json');phy=load(A/'physical-files.json')['files'];bundle=load(A/'bundle.json');jo=load(J/'objects.json');jp=load(J/'physical-recovery-map.json')['files']
want={}
for e in phy:
 root,p=e['root'],e['path']
 yes=(root=='OT04' and (p.startswith(('checks/','evidence/paper/','evidence/ab5/','evidence/selected/','evidence/raw/')) or p.endswith(('.md','.tex')))) or (root=='JC04' and (p in ['results.json','source-map.json','summary.json','policy.json','raw-audit.json','inputs/index.json'] or p.endswith('review.md'))) or (root=='OT02' and (p in ['source/src/scip/presol_nuclear.c','source/src/scip/scip_solve.c','review-target.json','ready.json'] or p in ['reviews/'+x+'/'+f for x in ['a','b','c','d'] for f in ['review.md','receipt.json']] ))
 if yes:want.setdefault(e['sha256'],[]).append(f"{root}/{p}")
for e in jp:
 p=e['path'];root=e['root']
 if (root=='P' and (p in ['results.json','source-map.json','raw-audit.json','assessment.json','fixed-controls.json','controls.json','invocations.json','ordinary-controls.json','offline-policies.json','observer.c','observer.diff','seal.json','content-manifest.json','waterno2_06.nl'] or p.startswith('source8cb/src/scip/') or p.endswith(('review.md','report.md','CONDITIONAL-TASK.md')) or (p.startswith('native/') and p.endswith(('observer.txt','stdout.log','profile.set'))))) or root!='P':
  want.setdefault(e['sha256'],[]).append(f"post/{root}/{p}")
def save(h,b):
 if h in want:
  for name in want[h]:
   p=B/'recovered'/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
verified={};parts=[]
for e in bundle['parts']:
 p=A/e['path'];b=p.read_bytes();assert len(b)==e['bytes'] and sha(b)==e['sha256'];parts.append(b)
raw=b''.join(parts);assert sha(raw)==bundle['concatenated_tar_sha256'];tar=tarfile.open(fileobj=io.BytesIO(raw));by={v['member']:(h,v) for h,v in objs.items() if v['storage']=='bundle'}
for t in tar:
 assert t.isfile() and t.name in by and '..' not in pathlib.PurePosixPath(t.name).parts
 h,v=by[t.name];b=tar.extractfile(t).read();assert len(b)==v['stored_bytes'] and sha(b)==v['stored_sha256'];z=gzip.decompress(b) if v['encoding']=='gzip' else b;assert sha(z)==h and len(z)==v['bytes'];verified[h]=len(z);save(h,z)
for h,v in objs.items():
 if v['storage']!='bundle':
  # schema recorded below if unknown
  if 'git' in v: spec=v['git']['blob']
  elif 'git_object' in v:spec=v['git_object']
  else:
   print('GIT_SCHEMA',v);continue
  z=subprocess.run(['git','show',spec],cwd=R,stdout=subprocess.PIPE,check=True).stdout;assert sha(z)==h;verified[h]=len(z);save(h,z)
for h,v in jo.items():
 if v['storage']=='prior':assert h in verified;continue
 b=b''.join((J/x['path']).read_bytes() for x in v['parts']);assert sha(b)==v['stored_sha256'];z=gzip.decompress(b);assert sha(z)==h and len(z)==v['bytes'];verified[h]=len(z);save(h,z)
missing=[x for x in want if x not in verified];(B/'recovery-results.json').write_text(json.dumps({'prior_objects':len(objs),'post_objects':len(jo),'verified_objects':len(verified),'wanted':want,'missing':missing},indent=2));print('DONE',len(verified),'missing',len(missing))
