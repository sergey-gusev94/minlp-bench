import json,hashlib,subprocess,re,tarfile
from pathlib import Path
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/scip-lp-allocation-atomicity'); O=P/'reviews/b2'; S=Path('/home/sgusev/repo/scip-dev'); A=P.parent/'scip-row-allocation-atomicity'
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def js(p):return json.loads(Path(p).read_text())
def git(*a):return subprocess.check_output(['git',*a],cwd=S)
def checkmap(d):
 for n,h in d.items():assert sha(n)==h,n
head='b4a481d944097755c652877421d4d40ba043f3fa'; base='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'; out={}
z=js(P/'source-identity.json');assert hashlib.sha256(git('archive',head)).hexdigest()==sha(P/'source-final.tar')==z['archive_sha256'];assert hashlib.sha256(git('diff',base,head)).hexdigest()==sha(P/'from-ab5.patch')==z['patch_sha256'];out['source_archive_and_full_diff']=True
b=js(P/'build-attempt8/before-build.json'); c=js(P/'build-attempt8/compile-results.json')
for k in ['sources','headers','config','direct_libraries','compiler_sha256']:checkmap(b[k])
assert b['commands']==[e['command'] for e in c];assert len(c)==435
for e in c:
 assert e['returncode']==0 and sha(e['command'][-1])==e['object_sha256']
 assert '-O3' in e['command'] and '-DNDEBUG' in e['command'] and '-ffp-contract=off' in e['command']
checkmap(js(P/'build-attempt8/runtime-identities.json'));out['complete_owned_rebuild']={'objects':435,'sources':len(b['sources']),'headers':len(b['headers']),'configs':len(b['config']),'runtime':len(js(P/'build-attempt8/runtime-identities.json'))}
cm=js(P/'cmake-current-final2/before.json')
for k in ['objects','libraries','sources','all_configured_headers']:checkmap(cm[k])
for e in cm['executables'].values():assert sha(e['path'])==e['sha256']
out['actual_shared_cmake_final_graph']={k:len(cm[k]) for k in ['objects','libraries','executables','sources','all_configured_headers']}
q=js(P/'qualification.json');n=0
for p,h in q['required_run_results'].items():
 assert sha(P/p)==h and js(P/p)['returncode']==0
 for stage in ['compile','link','run']:
  pre=P/p.replace('-run-result.json','-'+stage+'-before.json');d=js(pre);checkmap(d['inputs']);n+=1
out['native_command_input_manifests_verified']=n
release=js(P/'governing-inputs/ROOT-release.json');assert sha(P/'governing-inputs/TASK.md')==release['task_sha256']
for x in release['independent_scope_findings']:assert sha(x['path'])==x['sha256']
for k in ['antecedent_ready','antecedent_seal']:assert sha(release[k]['path'])==release[k]['sha256']
out['governing_independent_designs_and_antecedents_bound']=True
# Historic programs remain evidence only. Authenticate the rejected subject as archive bytes, never execute it.
manifest=js(P/'history/rejected-round1/subject-manifest.json'); members=manifest['files']
with tarfile.open(P/'history/rejected-round1/subject.tar') as t:
 regular=[e for e in t.getmembers() if e.isfile()];assert len(regular)==len(members)
 for e in members:
  f=t.extractfile(e['path']);data=f.read();assert len(data)==e['bytes'] and hashlib.sha256(data).hexdigest()==e['sha256'],e['path']
out['first_combined_rejected_subject_archive_members']=len(members)
# Preserve every historical field, identifying only current action/exposure additions.
x=js(P/'impact.json');old=js(A/'impact.json');assert len(x['instances'])==1609 and len(x['ports'])==23 and len(x['late_historical_events'])==17
assert x['late_historical_events']==old['late_historical_events'] and x['full_set_sha256']==old['full_set_sha256'] and x['antecedent_route_sources']==old['route_sources']
for a,e in zip(old['instances'],x['instances']):
 for k,v in a.items():
  if k not in ['action','static_shared_semantic_exposure']:assert e[k]==v,(e['instance'],k)
 assert e['antecedent_action']==a['action'] and e['correction_candidate']==head
for a,e in zip(old['ports'],x['ports']):
 for k,v in a.items():
  if k not in ['action','correction_candidate']:assert e[k]==v,(e['feature'],k)
 for path,v in e['shared_owner_sources'].items():
  data=git('show',e['recorded_candidate']+':'+path);assert hashlib.sha256(data).hexdigest()==v['sha256'] and git('rev-parse',e['recorded_candidate']+':'+path).decode().strip()==v['blob']
for path,v in x['route_sources'].items():
 data=git('show',head+':'+path);assert v['candidate_head']==head and hashlib.sha256(data).hexdigest()==v['candidate_sha256'] and git('rev-parse',head+':'+path).decode().strip()==v['candidate_blob'];assert git('rev-parse',base+':'+path).decode().strip()==v['base_blob']
out['impact']={'instances':len(x['instances']),'ports':len(x['ports']),'historical_events':len(x['late_historical_events']),'current_route_sources':len(x['route_sources']),'all_old_fields_retained':True}
# Independently parse status, bounds and all LP rows, including at-root and printed zero-iteration counts.
def fields(text):
 def get(k):return re.findall(r'^'+k+r'\s*:\s*(.*)$',text,re.M)[-1].strip()
 section=re.search(r'^LP\s*:\s*Time\s+Calls[^\n]*\n(.*?)(?=^\S)',text,re.S|re.M).group(1);rows=[]
 for line in section.splitlines():
  if ':' not in line:continue
  key,val=line.split(':',1);w=val.split(); assert len(w)>=3
  rows.append([key.strip(),w[1:3],w[6:] if len(w)>6 else []])
 assert len(rows)>=8,rows
 return {'status':get('SCIP Status'),'primal':get('Primal Bound'),'dual':get('Dual Bound'),'nodes':get('Solving Nodes'),'LP':rows}
auth=js(A/'baseline-authentication.json');
for e in auth:assert sha(e['snapshot'])==e['sha256']
bases=js(P/'controls-round2-final/baseline-reuse-authentication.json')['observations'];candidates=js(P/'controls-round2-final/observations.json');controls=[]
assert len(bases)==len(candidates)==6
for a,e in zip(bases,candidates):
 for v in [a,e]:
  assert sha(v['command'][0])==v['binary_sha256'] and sha(v['model'])==v['model_sha256'] and sha(v['command'][2])==v['settings_sha256'] and sha(v['log'])==v['log_sha256']
  assert v['returncode']==0 and v['wall_seconds']<v['watchdog_seconds']==3600
  assert v['thread_caps']=={k:'1' for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS']}
  settings=Path(v['command'][2]).read_text();assert settings== 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1e20\n'
 fa=fields(Path(a['log']).read_text());fe=fields(Path(e['log']).read_text());assert fa==fe and 'time limit' not in fe['status']
 controls.append({'model':e['model'],'repeat':e['repeat'],'fields':fe,'equal':True})
out['controls']={'baseline_authentication_members':len(auth),'candidate_arms':6,'base_arms':6,'all_equal':True,'observations':controls,'fresh_solver_controls_executed_by_b2':False}
(O/'evidence-checks3.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',json.dumps({k:v for k,v in out.items() if k!='controls'}))
