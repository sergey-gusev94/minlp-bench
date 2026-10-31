from pathlib import Path
import json,hashlib,subprocess,re
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/upstream-fixes/scip-lp-allocation-atomicity');O=P.parents[1]/'scip-allocation-correction-dispatch-20261031/independent';G='/home/sgusev/repo/scip-dev/.git';H='b4a481d944097755c652877421d4d40ba043f3fa';BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf';SUB='bfe8b9c8ef6baa992693732baa2ccd48b8f89110577bade8747508e149c1c7bf';checks=[];cache={}
def ck(ok,n):
 checks.append({'check':n,'passed':bool(ok)})
 if not ok:raise AssertionError(n)
def load(p):return json.loads(Path(p).read_text())
def sha(p):
 p=Path(p);ck(not p.resolve().is_relative_to('/home/sgusev/repo/scip-dev'),'no mutable solver read '+str(p));s=p.stat();k=(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns)
 if k not in cache:
  h=hashlib.sha256()
  with p.open('rb') as f:
   while b:=f.read(1048576):h.update(b)
  cache[k]=h.hexdigest()
 return cache[k]
def bind(path,h,label):
 p=Path(path)
 if p.is_relative_to('/home/sgusev/repo/scip-dev'):
  n=str(p.relative_to('/home/sgusev/repo/scip-dev'))
  if n=='src/scip/githash.c':
   ck(any(sha(q)==h for q in [P/'publication/cmake-generated-githash.c',P/'build-attempt8/generated-inputs/githash.c']),'captured generated source '+label)
  else:ck(hashlib.sha256(subprocess.check_output(['git','--git-dir='+G,'show',H+':'+n])).hexdigest()==h,'immutable source '+label)
 else:ck(sha(p)==h,label)
try:
 cm=load(P/'cmake-current-final2/before.json');ck(cm['head']==H and cm['SHARED'] and len(cm['objects'])==434 and len(cm['executables'])==4,'CMake exact current shared test core')
 for cat in ['objects','libraries','sources','all_configured_headers']:
  for path,h in cm[cat].items():bind(path,h,'CMake '+cat+' '+path)
 for n,x in cm['executables'].items():ck(sha(x['path'])==x['sha256'],'CMake executable '+n)
 cr=load(P/'cmake-current-final2/result.json');ct=(P/'cmake-current-final2/ctest.log').read_text();ck(cr['returncode']==0 and sha(P/'cmake-current-final2/ctest.log')==cr['log_sha256'] and '100% tests passed, 0 tests failed out of 4' in ct,'actual four registered CTest passes')
 replay_counts={}
 for rev in ['a2','b2']:
  d=P/'reviews'/rev;items=load(d/('replay-results.json' if rev=='a2' else 'replay-final1/results.json'));items=items['results'] if isinstance(items,dict) else items;ck(len(items)==21,'21 explicit replay results '+rev);commands=set()
  for x in items:
   n=x.get('name',x.get('label'));bpath=d/('replay-'+n+'/before.json' if rev=='a2' else 'replay-final1/'+n+'-before.json');lp=d/('replay-'+n+'/stdout-stderr.log' if rev=='a2' else 'replay-final1/'+n+'.log');b=load(bpath);commands.add(tuple(b['command']));ck(x['returncode']==0 and sha(bpath)==x['before_sha256'] and sha(lp)==x['log_sha256'] and b['subject_sha256']==SUB,'pre/post execution records '+rev+' '+n);binary=Path(b['command'][0]);ck(sha(binary)==b['binary_sha256'],'replay executable '+rev+' '+n)
   if rev=='a2':ck(x['binary_sha256_after']==b['binary_sha256'],'same executable after '+n)
   for path,h in b['runtime'].items():bind(path,h,'replay runtime '+rev+' '+n+' '+path)
   for path,h in b.get('binding_files',{}).items():bind(path,h,'replay binding '+rev+' '+n+' '+path)
  ck(len(commands)==21,'21 distinct executed targets '+rev);replay_counts[rev]=len(items)
 focus=0
 for n,k in [('lp-farkas',5),('lp-objlimit',2),('cons-linear-parsing',8),('cons-linear-fixedvar',1)]:
  t=(P/('focused-round2-final/'+n+'-run.log')).read_text();m=re.search(r'Tested: (\d+) \| Passing: (\d+) \| Failing: (\d+) \| Crashing: (\d+)',t);ck(m and tuple(map(int,m.groups()))==(k,k,0,0),'focused count '+n);focus+=k
 auth=load(P/'controls-round2-final/baseline-reuse-authentication.json');orig=P.parent/'scip-row-allocation-atomicity/baseline-authentication.json';ck(sha(orig)==auth['original_authentication_sha256'] and auth['baseline_head']==BASE,'AB5 authenticated source/build record');entries=load(orig);ck(len(entries)==auth['authenticated_members']==439,'439 baseline snapshot bindings')
 for x in entries:ck(sha(x['snapshot'])==x['sha256'],'AB5 saved object/config/binary '+x['snapshot'])
 def fields(log):
  t=Path(log).read_text();out={}
  for key,label in [('status','SCIP Status'),('primal','Primal Bound'),('dual','Dual Bound'),('nodes','Solving Nodes')]:
   m=re.search(r'^'+label+r'\s*:\s*(.*)$',t,re.M);ck(m is not None,'control printed '+key);out[key]=m.group(1)
  section=re.search(r'^LP\s*:\s*.*\n(.*?)^NLP relaxation',t,re.M|re.S);ck(section is not None,'control complete LP section');rows=[]
  for line in section.group(1).splitlines():
   if ':' not in line:continue
   name,data=line.split(':',1);v=data.split();ck(len(v)>=3,'control LP counters');rows.append([name.strip(),v[1:3],v[6:] if len(v)>=7 else []])
  ck(len(rows)==9,'all nine meaningful LP rows including at-root');out['LP']=rows;return out
 controls=load(P/'controls-round2-final/observations.json');ck(len(controls)==len(auth['observations'])==6,'six candidate and six reused AB5 controls');pairs=[]
 for i,(a,b) in enumerate(zip(controls,auth['observations'])):
  for label,x in [('candidate',a),('baseline',b)]:
   cmd=x['command'];model=cmd[cmd.index('-c')+1].removeprefix('read ');ck(sha(cmd[0])==x['binary_sha256'] and sha(cmd[cmd.index('-s')+1])==x['settings_sha256'] and sha(model)==x['model_sha256'] and sha(x['log'])==x['log_sha256'],'control exact inputs '+label+str(i));ck(x['returncode']==0 and x['watchdog_seconds']==3600 and x['wall_seconds']<3600 and all(v=='1' for v in x['thread_caps'].values()),'control completion/profile '+label+str(i));ck(Path(cmd[cmd.index('-s')+1]).read_text()== 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1e20\n','nonbinding deterministic control settings '+label+str(i))
  fa,fb=fields(a['log']),fields(b['log']);ck(fa==fb,'raw nine-row counter/status/bound equality pair '+str(i));pairs.append(fa)
 for i in (0,2,4):ck(pairs[i]==pairs[i+1],'within repeat stability '+str(i))
 summary={'status':'PASS','checks':len(checks),'reviewer_explicit_replays':replay_counts,'cmake_core_objects':434,'registered_CTest_passes':4,'focused_tests':focus,'candidate_controls':6,'authenticated_AB5_controls':6,'AB5_snapshot_members':439,'raw_LP_rows_per_control':9,'times_nonbinding':True,'no_native_execution':True,'no_saved_program_execution':True}
 (O/'qualification-check-results.json').write_text(json.dumps({'summary':summary,'checks':checks},indent=2)+'\n');print(json.dumps(summary))
except Exception as e:
 (O/'qualification-check-failure.json').write_text(json.dumps({'status':'FAIL','error':repr(e),'checks':checks},indent=2)+'\n');raise
