import pathlib,json,hashlib,os,subprocess,datetime
O=pathlib.Path.cwd();P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');H=pathlib.Path('/home/sgusev/repo/minlp-bench');env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';results=[]
for label,root in [('R',R),('H',H)]:
 for name,args in [('head',['rev-parse','HEAD']),('status',['status','--porcelain','--untracked-files=all']),('index',['diff','--cached','--name-only'])]:
  command=['git','-C',str(root),*args];r=subprocess.run(command,env=env,capture_output=True);prefix=O/'streams'/f'final48-{label}-{name}';prefix.with_suffix('.stdout').write_bytes(r.stdout);prefix.with_suffix('.stderr').write_bytes(r.stderr);assert r.returncode==0
  assert r.stdout==(O/'streams'/f'initial-{label}-{name}.stdout').read_bytes(),(label,name,'snapshot changed')
  if label=='H' and name=='head':assert r.stdout.strip()==b'255831890a6a446257916e8f9e2df039976a9456'
  if name=='index' or (label=='H' and name=='status'):assert not r.stdout
  results.append({'repository':label,'operation':name,'argv':command,'returncode':r.returncode,'stdout_sha256':hashlib.sha256(r.stdout).hexdigest(),'unchanged_from_entry':True})
protected=json.loads((Q/'sidecars/ROOT/preserved-worktree.json').read_text())['files'];assert len(protected)==476
for n,h in protected.items():assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
sub=json.loads((P/'bt11audit-actual-review-subject-01.json').read_text());assert len(sub['files'])==557
for n,x in sub['files'].items():
 p=R/n
 for a in [p,*p.parents]:assert not a.is_symlink(),a
 b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==x['sha256'] and len(b)==x['bytes'],n
inputs=json.loads((O/'exact-input-map.json').read_text())['inputs']
for x in inputs:
 p=pathlib.Path(x['path']);b=p.read_bytes();assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'],p
result={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'git_environment':'all inherited GIT_* removed; GIT_OPTIONAL_LOCKS=0','snapshots':results,'protected_476_exact_and_unstaged':True,'empty_index_R_and_H':True,'H_clean_pinned':True,'R_HEAD_status_subject_unchanged':True,'R_HEAD':sub['HEAD'],'subject_files_exact':557,'distinct_input_paths_rechecked':len(inputs),'current_target_ancestors_no_symlinks':True,'own_writes':'only assigned fresh output; no children, repair, cleanup, network, native/scientific execution, test suite, experiment or saved program execution/import','outside_energy7byte_DO_NOT_CREATE':'not opened, changed or removed; left intact for ROOT','scope_limit':'No strict parent permission/full-retention/global-clean/zero-parent-deletion/net-saving claim.','status_diagnostic':'attempt46 used default untracked grouping and failed exact-string comparison. attempt47 full enumeration equals initial. This attempt uses identical all-untracked scope, full exact equality; no worktree drift.'}
(O/'terminal-guards.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='snapshots'},indent=2))
