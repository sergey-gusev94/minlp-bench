import hashlib,json,pathlib,subprocess,os,datetime
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report'); O=pathlib.Path(__file__).parent;N=R/'report/data/ot02-jc04-followup-integration-b883'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while b:=f.read(1048576):h.update(b)
 return h.hexdigest()
d=json.loads((N/'publication-inputs.json').read_text()); bindings={};fail=[]
for section in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 for p,h in d[section].items():
  if p in bindings and bindings[p]!=h:fail.append(['inconsistent',p])
  bindings[p]=h
s=json.loads((R/d['staged_active_checker']['path']).read_text())
for p,h in s['staged_report_reads'].items():
 if p in bindings and bindings[p]!=h:fail.append(['checker inconsistent',p])
 bindings[p]=h
for key in ['planning','staged_active_checker','preliminary_actual_readback','prior_publication']:
 v=d[key];p=v.get('path',v.get('gate_path'));h=v.get('sha256',v.get('gate_sha256'));bindings[p]=h
bindings[d['private_originals']['transport_path']]=d['private_originals']['transport_sha256']
protected=json.loads(pathlib.Path(d['protected_files']['inventory_path']).read_text())
assert sha(pathlib.Path(d['protected_files']['inventory_path']))==d['protected_files']['inventory_sha256']
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0')
def git(*a):return subprocess.check_output(['git','-C',str(R),*a],env=env)
idx={}
for line in git('ls-files','--stage','-z').split(b'\0'):
 if line:
  lhs,p=line.split(b'\t');mode,oid,stage=lhs.split();idx[os.fsdecode(p)]=(mode.decode(),oid.decode(),stage.decode())
rows=[]
for p,h in sorted(bindings.items()):
 q=R/p
 try:
  data=q.read_bytes();actual=hashlib.sha256(data).hexdigest();oid=hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest();index=idx.get(p)
  valid=actual==h and index is not None and index[1]==oid and index[2]=='0'
  if not valid:fail.append(['working/index',p,actual,h,index,oid])
  rows.append({'path':p,'bytes':len(data),'sha256':actual,'expected':h,'index_oid':index[1] if index else None,'working_blob_oid':oid,'pass':valid})
 except Exception as e:fail.append(['exception',p,str(e)])
t=json.loads((N/'private-originals-transport.json').read_text());custody=[]
for v in t['files']:
 q=R/v['destination'];ok=q.stat().st_size==v['bytes'] and sha(q)==v['sha256'];custody.append(dict(v,verified=ok))
 if not ok:fail.append(['custody',v])
changed=set(os.fsdecode(x) for x in git('diff','--cached','--name-only','-z').split(b'\0') if x)
pchecks=[]
for p,h in protected['files'].items():
 ok=sha(R/p)==h and p not in changed;pchecks.append({'path':p,'sha256':h,'unchanged_unstaged':ok})
 if not ok:fail.append(['protected',p])
pdf=R/d['PDF']['path'];pdfsha=sha(pdf)
if pdfsha!=d['PDF']['sha256']:fail.append(['PDF',pdfsha])
result={'status':'PASS' if not fail else 'FAIL','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'subject_sha256':sha(N/'publication-inputs.json'),'task_sha256':sha(N/'ROOT-checks/WHOLE-actual-review-task.txt'),'sections':{k:len(d[k]) for k in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']},'unique_bindings':len(rows),'bindings':rows,'custody':custody,'protected':pchecks,'pdf_sha256':pdfsha,'failures':fail}
(O/'bindings.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['bindings','custody','protected']},indent=2))
