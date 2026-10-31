from pathlib import Path
import hashlib,json,subprocess,tarfile,stat
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/scip-lp-allocation-atomicity');B=P.parents[1];O=Path('/home/sgusev/work/minlp-theory-speed-20261030/scip-allocation-correction-dispatch-20261031/independent');R=Path('/home/sgusev/worktrees/minlp-campaign-report');G=Path('/home/sgusev/repo/scip-dev/.git');HEAD='b4a481d944097755c652877421d4d40ba043f3fa';BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
checks=[];cache={}
def ck(ok,label,details=None):
 checks.append({'check':label,'passed':bool(ok),'details':details})
 if not ok:raise AssertionError(label)
def sha(p):
 p=Path(p);res=p.resolve()
 ck(not res.is_relative_to(Path('/home/sgusev/repo/scip-dev')),'no mutable solver file read '+str(p))
 s=p.stat();key=(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)
 if key not in cache:
  z=hashlib.sha256()
  with p.open('rb') as f:
   while data:=f.read(1024*1024):z.update(data)
  cache[key]=z.hexdigest()
 return cache[key]
def recfile(root,item,label):
 n=Path(item['path']);ck(not n.is_absolute() and '..' not in n.parts,'relative safe '+label)
 p=root/n;ck(p.stat().st_size==item['bytes'],'length '+label);ck(sha(p)==item['sha256'],'SHA '+label)
def git(*args):return subprocess.check_output(['git','--git-dir='+str(G),*args])
try:
 ready=json.loads((P/'ready.json').read_text());seal=json.loads((P/'SEAL.json').read_text());fm=json.loads((P/'final-manifest.json').read_text());sm=json.loads((P/'subject-manifest.json').read_text())
 ck(ready['candidate']==HEAD and ready['base']==BASE and ready['ready'] is True,'ready exact candidate/base/scope')
 ck(sha(P/'ready.json')==seal['ready_sha256'] and sha(P/'final-manifest.json')==seal['manifest_sha256'],'seal ready/finalmanifest')
 ck(sha(P/'subject-manifest.json')==ready['subject_manifest_sha256']==seal['subject_sha256'],'same frozen source subject')
 ck(len(fm['files'])==seal['members']==17084,'final closure count')
 for item in fm['files']:recfile(P,item,item['path'])
 expected={x['path'] for x in fm['files']}|{'SEAL.json','final-manifest.json'};physical={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}
 ck(physical==expected,'complete physical file set',{'physical':len(physical),'expected':len(expected)})
 for item in sm['files']:recfile(P,item,'subject/'+item['path'])
 ck(sm['head']==HEAD and sm['base']==BASE and len(sm['files'])==16911,'source subject identity')
 ident=json.loads((P/'source-identity.json').read_text());ck(ident['head']==HEAD and ident['base']==BASE,'source identity')
 ck(sha(P/'source-final.tar')==ident['archive_sha256'] and sha(P/'from-ab5.patch')==ident['patch_sha256'],'archive/patch hashes')
 ck(git('rev-parse',HEAD+'^{tree}').decode().strip()==ident['tree'],'immutable Git tree')
 ck(subprocess.run(['git','--git-dir='+str(G),'merge-base','--is-ancestor',BASE,HEAD]).returncode==0,'AB5 ancestor')
 changed=git('diff','--name-only',BASE,HEAD).decode().splitlines();ck(changed==ident['changed_files'],'exact changed source set')
 patch=git('diff','--binary',BASE,HEAD);ck(patch==(P/'from-ab5.patch').read_bytes(),'complete patch equals immutable diff')
 for n,h in ident['sources'].items():ck(hashlib.sha256(git('show',HEAD+':'+n)).hexdigest()==h,'committed changed source '+n)
 tree={}
 for entry in git('ls-tree','-rz',HEAD).split(b'\0'):
  if not entry:continue
  meta,n=entry.split(b'\t',1);mode,kind,oid=meta.decode().split()
  if kind=='blob':tree[n.decode()]=oid
 with tarfile.open(P/'source-final.tar','r:') as tar:
  members={t.name:t for t in tar.getmembers() if t.isfile() or t.issym()}
  ck(set(members)==set(tree),'archive covers complete committed tree')
  for n,t in members.items():
   data=t.linkname.encode() if t.issym() else tar.extractfile(t).read();oid=hashlib.sha1(('blob '+str(len(data))+'\0').encode()+data).hexdigest();ck(oid==tree[n],'archive Git blob '+n)
 qualification=json.loads((P/'qualification.json').read_text());ck(qualification['head']==HEAD and qualification['base']==BASE and qualification['production_objects']==435 and qualification['old_owned_objects_reused']==0 and qualification['all_passed'],'qualification scope/build')
 for n,h in qualification['required_run_results'].items():
  ck(sha(P/n)==h,'required run hash '+n);x=json.loads((P/n).read_text());ck(x.get('returncode',x.get('exit',x.get('exit_code')))==0,'required run success '+n)
 for n,x in qualification['binaries'].items():
  ck(sha(P/n)==x['sha256'],'qualified executable '+n)
  for path,h in x['runtime'].items():ck(sha(Path(path))==h,'qualified external runtime '+path)
 build=json.loads((P/'complete-build-binding.json').read_text());ck(build['all_owned_objects_rebuilt']==435 and build['old_owned_objects_reused']==0 and build['all_current_source_and_header_hashes_match'],'complete production rebuild claim')
 ck(sha(P/'build-attempt8/before-build.json')==build['before_build_sha256'],'prebuild receipt')
 # Locate the exact compile-results record by its declared hash without executing builders.
 candidates=[p for p in (P/'build-attempt8').iterdir() if p.is_file() and p.suffix in {'.json','.jsonl'}]
 compile_matches=[p.name for p in candidates if sha(p)==build['compile_results_sha256']];ck(len(compile_matches)==1,'compile-results receipt exact',compile_matches)
 ck(sha(P/'build-attempt8/scip')==build['production_binary_sha256']==ready['production_binary_sha256'],'production binary exact')
 before=json.loads((P/'build-attempt8/before-build.json').read_text());compiled=json.loads((P/'build-attempt8'/compile_matches[0]).read_text());ck(len(before['commands'])==len(compiled)==435,'435 explicit compile records')
 ck([x['command'] for x in compiled]==before['commands'],'435 compile commands bind prebuild')
 outputs=set()
 for i,x in enumerate(compiled):
  cmd=x['command'];output=Path(cmd[cmd.index('-o')+1]);outputs.add(str(output));ck(x['returncode']==0 and sha(output)==x['object_sha256'],'rebuilt object '+str(i))
 ck(len(outputs)==435,'435 distinct owned outputs')
 for category in ('sources','headers'):
  for path,h in before[category].items():
   rel=Path(path)
   if rel.is_relative_to(Path('/home/sgusev/repo/scip-dev')):
    n=str(rel.relative_to('/home/sgusev/repo/scip-dev'))
    if n=='src/scip/githash.c':ck(sha(P/'build-attempt8/generated-inputs/githash.c')==h,'captured generated input');continue
    ck(hashlib.sha256(git('show',HEAD+':'+n)).hexdigest()==h,'prebuild immutable '+n)
   else:ck(sha(rel)==h,'prebuild external '+path)
 for category in ('config','direct_libraries','compiler_sha256'):
  for path,h in before[category].items():ck(sha(path)==h,'prebuild '+category+' '+path)

 for path,h in build['actual_dependency_files'].items():
  rel=Path(path)
  if rel.is_relative_to(Path('/home/sgusev/repo/scip-dev')):
   n=str(rel.relative_to('/home/sgusev/repo/scip-dev'))
   if n=='src/scip/githash.c':
    ck(sha(P/'build-attempt8/generated-inputs/githash.c')==h,'captured generated githash dependency');continue
   ck(hashlib.sha256(git('show',HEAD+':'+n)).hexdigest()==h,'immutable dependency '+n)
  else:ck(sha(rel)==h,'external/generated dependency '+path)
 for path,h in build['direct_libraries'].items():ck(sha(Path(path))==h,'direct library '+path)
 for path,h in build['runtime'].items():ck(sha(Path(path))==h,'production runtime '+path)
 for rv in ready['reviews']:
  d=P/'reviews'/rv['label'];receipt=json.loads((d/'receipt.json').read_text());ck(sha(P/rv['receipt'])==rv['receipt_sha256'] and sha(P/rv['review'])==rv['review_sha256'],'review exact '+rv['label'])
  ck(receipt['unconditional'] and receipt.get('complete_declared_scope',receipt.get('independent_complete_scope')) and receipt['head']==HEAD and receipt['base']==BASE and receipt['subject_manifest_sha256']==ready['subject_manifest_sha256'],'whole changed-SOURCE review scope '+rv['label'])
  ck((receipt.get('new_native_replays',receipt.get('reviewer_execution',{}).get('released_current_final_test_executables_executed'))==21 and (receipt.get('all_replays_passed') is True or receipt.get('final_checks',{}).get('native_focused_replay_executables_passed')==17) and receipt.get('production_objects_verified',receipt.get('final_checks',{}).get('owned_production_objects_rebuilt_verified'))==435),'fresh reviewer replay/build evidence '+rv['label'])
  for n,info in receipt.get('files',receipt.get('evidence_files',{})).items():recfile(d,{'path':n,**info},'review/'+rv['label']+'/'+n)
 control=json.loads((P/'controls-round2-final/verdict.json').read_text());ck(control['status']=='PASS' and control['new_candidate_arms']==6 and control['reused_authenticated_AB5_arms']==6 and control['all_status_primal_dual_nodes_LP_counts_equal'] and control['all_times_nonbinding'],'final control verdict')
 impact=json.loads((P/'impact.json').read_text());ck(impact['candidate']==HEAD and impact['base']==BASE and len(impact['instances'])==1609 and len(impact['ports'])==23 and len(impact['late_historical_events'])==17,'complete impact quantities')
 for n,x in impact['route_sources'].items():ck(x['candidate_head']==HEAD and git('rev-parse',HEAD+':'+n).decode().strip()==x['candidate_blob'] and hashlib.sha256(git('show',HEAD+':'+n)).hexdigest()==x['candidate_sha256'],'final route source '+n)
 ck(impact['safe_exemption'] is False and impact['experiment_dispatch_released'] is False and ready['global_solver_allocation_safety'] is False,'no global safety/exemption/dispatch transfer')
 pro=json.loads((Path('/home/sgusev/work/minlp-theory-speed-20261030')/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
 for n,h in pro.items():ck(sha(R/n)==h and n not in staged,'protected exact UNSTAGED '+n)
 summary={'status':'PASS','checks':len(checks),'final_files':len(fm['files']),'subject_files':len(sm['files']),'committed_archive_files':len(tree),'reviewers':2,'reviewer_replays_each':21,'production_objects':435,'dependencies':len(build['actual_dependency_files']),'runtime_bindings':sum(len(x['runtime']) for x in qualification['binaries'].values()),'impact_instances':1609,'historical_ports':23,'historical_events':17,'protected':len(pro),'compile_record':compile_matches,'no_saved_program_execution':True,'no_native_execution':True,'mutable_solver_source_files_read':0}
 (O/'check-results.json').write_text(json.dumps({'summary':summary,'checks':checks},indent=2)+'\n');print(json.dumps(summary))
except Exception as e:
 (O/'check-failure.json').write_text(json.dumps({'status':'FAIL','error':repr(e),'checks':checks},indent=2)+'\n');raise
