"""New read-only stdlib custody, metadata and rational arithmetic audit."""
from pathlib import Path
from fractions import Fraction as F
from datetime import datetime, timezone
import hashlib, json, subprocess, os

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
P=B/'native-pilots/discopt-jc01-fallback-result-repair'
O=B/'jc01-repair-root-predispatch/independent'
OLD=B/'native-pilots/discopt-jc01-source-certificate'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path('/home/sgusev/repo/discopt-dev')
HEAD='ef302b5661f42f420ff1c9c74d3448ab164ecce5'
BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
checks={}; failures=[]; inputs={}
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'bytes':len(b),'sha256':sha(b)};return b
def js(p):return json.loads(read(p))
def check(name,ok,detail=None):
 checks[name]={'pass':bool(ok),'detail':detail}
 if not ok:failures.append(name)
def run(*argv):return subprocess.check_output(argv).decode()
def git(*a):return run('git','--no-optional-locks','-C',str(D),*a)
def manifest(p):
 j=js(p);bad=[]
 for e in j['files']:
  b=read(Path(p).parent/e['path'])
  if sha(b)!=e['sha256'] or ('bytes'in e and len(b)!=e['bytes']):bad.append(e['path'])
 check('manifest:'+str(p),not bad,{'entries':len(j['files']),'bad':bad});return j

O.mkdir(parents=True,exist_ok=True)
ready=js(P/'ready.json')
check('supplied_ready_hash',inputs[str(P/'ready.json')]['sha256']=='c562cdd165d981fa8db57f0756817c9022dfd6708cce60b879fee123e135d0df')
content=manifest(P/'CONTENT.json'); seal=manifest(P/'SEAL.json')
actual={str(f.relative_to(P)) for f in P.rglob('*')if f.is_file()}
check('seal_exhaustive',actual=={e['path']for e in seal['files']}|{'SEAL.json','verify-final.json'},sorted(actual-({e['path']for e in seal['files']}|{'SEAL.json','verify-final.json'})))
auth=js(P/'authentication.json')
for k in ['release','old_seal','old_subject','round1','round2']:
 a=auth[k];check('external_manifest_hash:'+k,sha(read(a['manifest']))==a['sha256']);manifest(a['manifest'])
dep=js(OLD/'test-dependency-inventory.json');bad=[]
for e in dep:
 b=read(OLD/e['path'])
 if sha(b)!=e['sha256']or len(b)!=e['bytes']:bad.append(e['path'])
check('all_optional_dependencies',not bad,{'entries':len(dep),'bad':bad})
ip=B/'benchmarks/discopt-jc01-41125218340/intake/independent-20261030'
for name,e in auth['intake'].items():
 b=read(ip/name);check('intake:'+name,sha(b)==e['sha256']and len(b)==e['bytes'])
check('supplied_intake_receipt',sha(read(ip/'receipt.json'))=='64935d50f38eaf28b366029fc0e0cdbe51c6b63137d4309dab33c7e5262af843')
check('supplied_intake_manifest',sha(read(ip/'output-manifest.json'))=='6a3b9e15b1df8cb731f8baefb31e0d55befb9c4f3b4240715f6865cce712f445')
external=js(P/'external-final.json')
for e in external['canonical_old_measurement_unchanged']+[external['zip_unchanged']]:
 b=read(e['path']);check('canonical:'+e['path'],sha(b)==e['sha256']and len(b)==e['bytes'])
src=js(P/'source.json');bad=[]
for key,name in [('source_subject_sha256','CONTENT.json'),('source_manifest_sha256','source.json'),('qualification_sha256','qualification.json'),('publication_sha256','publication.json'),('restoration_sha256','restoration.json')]:check('ready_binding:'+key,ready[key]==sha(read(P/name)))
installed=Path(src['extension']['target']).parent.parent
basepy=js(OLD/'baseline-authentication.json')
for e in basepy:
 b=read(installed/Path(e['path']).relative_to('python'));obj=subprocess.check_output(['git','--no-optional-locks','-C',str(D),'show',BASE+':'+e['path']]);check('installed_baseline:'+e['path'],b==obj and sha(b)==e['sha256'])
published=js(OLD/'published-inputs.json')
for e in published['files']:
 b=subprocess.check_output(['git','--no-optional-locks','-C',str(R),'show',published['commit']+':'+e['path']]);check('published_original:'+e['path'],sha(b)==e['sha256']and len(b)==e['bytes'])
full=subprocess.check_output(['git','--no-optional-locks','-C',str(R),'show','255831890a6a446257916e8f9e2df039976a9456:sets/full.txt'])
check('full1609_unchanged',len(full.splitlines())==1609 and sha(full)=='db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a')
for e in src['package']:
 b=subprocess.check_output(['git','--no-optional-locks','-C',str(D),'show',HEAD+':'+e['path']])
 r=read(P/'runtime-final'/Path(e['path']).relative_to('python'))
 if sha(b)!=e['sha256']or r!=b:bad.append(e['path'])
check('entire_exact_Git_runtime_package',not bad,{'entries':len(src['package']),'bad':bad})
for e in src['changed']:
 b=subprocess.check_output(['git','--no-optional-locks','-C',str(D),'show',HEAD+':'+e['path']])
 check('changed:'+e['path'],sha(b)==e['sha256']and read(P/'final-source'/e['path'])==b)
check('full_patch_matches',read(P/'full-feature.patch')==subprocess.check_output(['git','--no-optional-locks','-C',str(D),'diff',BASE,HEAD]))
check('repair_patch_matches',read(P/'repair.patch')==subprocess.check_output(['git','--no-optional-locks','-C',str(D),'diff','bd5948afd2051bf44833dd07fbbbf405dbbea83c',HEAD]))
native_inputs=[]
for name in git('ls-tree','-r','--name-only',BASE).splitlines():
 if name.startswith(('src/','crates/','.cargo/'))or name in ['Cargo.toml','Cargo.lock','pyproject.toml','build.rs','rust-toolchain.toml']:
  a=subprocess.check_output(['git','--no-optional-locks','-C',str(D),'show',BASE+':'+name]);b=subprocess.check_output(['git','--no-optional-locks','-C',str(D),'show',HEAD+':'+name]);native_inputs.append(name);check('native_build_input:'+name,a==b)
check('baseline_not_ancestor_repair28',git('merge-base',BASE,HEAD).strip()==BASE)
for w in ['a','b']:
 rec=js(P/f'reviews/round1/{w}/receipt.json');vote=ready['reviews'][0 if w=='a'else 1]
 check('new_whole_review:'+w,sha(read(P/vote['receipt']))==vote['sha256']and sha(read(P/f'reviews/round1/{w}/review.md'))==vote['review_sha256']and rec['verdict']=='PASS'and rec['whole_scope']and rec['full_scope']and rec['unconditional']and rec['independent']and rec['conditions']==[]and rec['required_findings']==[]and rec['subject']['sha256']==sha(read(P/'CONTENT.json'))and rec['subject']['head']==HEAD)
for w in ['a','b']:js(OLD/f'reviews/round3/{w}/receipt.json');read(OLD/f'reviews/round3/{w}/review.md')
controls=[]
for epoch in ['controls','controls-final']:
 procs=js(P/epoch/'processes.json');check('baseline_first:'+epoch,all(x['id'].startswith('baseline-')for x in procs[:4])and all(not x['id'].startswith('baseline-')for x in procs[4:]))
 fields={}
 for proc in procs:
  v=js(P/epoch/(proc['id']+'.json'));case=v['case'];fields.setdefault(case,[]).append(v['fields']);ev=v['events'];ok=all(v['checks'].values())and all(e['actual']>e['now']for e in ev['horizon'])and all(e['complete']and e['finished']<e['deadline']for e in ev['seeds'])and all(e['elapsed']<e['budget']for e in ev['nlp']+ev['native'])and proc['code']==0
  check('actual_nonbinding_control:'+epoch+'/'+proc['id'],ok)
  for name,m in v['modules'].items():
   if name.startswith('discopt')and m.get('path')and Path(m['path']).is_file():check('control_module:'+epoch+'/'+proc['id']+'/'+name,sha(read(m['path']))==m['sha256'])
 for case,fs in fields.items():check('six_field_identity:'+epoch+'/'+case,len(fs)==6 and all(f==fs[0]for f in fs))
 controls.append({'epoch':epoch,'observations':len(procs),'fields':fields})
q=js(P/'qualification.json')
for suite,e in q['suites'].items():
 r=js(P/e['command_receipt']);log=read(P/('final-'+suite+'.log'));check('final_suite:'+suite,sha(read(P/e['command_receipt']))==e['receipt_sha256']and sha(log)==e['log_sha256']and e['summary']in log.decode()and r['returncode']==0 and r['source_manifest_sha256']==sha(read(P/'source.json')))
N=js(P/'native-final.json');s=N['source'];nodes=s['native_nodes'];du=js(P/'dual-final.json');hs={int(k):F(v)for k,v in du['h'].items()}
costs={nodes[n['right']]['index']:F(n['value']) for n in []}
costs={}
for idx in nodes[s['objective_id']]['terms']:
 n=nodes[idx];costs[nodes[n['right']]['index']]=F(nodes[n['left']]['value'])
def affine(i):
 n=nodes[i];t=n['type']
 if t=='variable':return {n['index']:F(1)},F(0)
 if t=='constant':return {},F(n['value'])
 if t=='sum_over':
  aa={};cc=F(0)
  for z in n['terms']:
   a,c=affine(z);cc+=c
   for k,v in a.items():aa[k]=aa.get(k,F(0))+v
  return {k:v for k,v in aa.items()if v},cc
 if t=='unary_op':
  a,c=affine(n['arg']);return {k:-v for k,v in a.items()},-c
 a,c=affine(n['left']);b,d=affine(n['right']);op=n['op']
 if op in ['+','-']:
  sign=1 if op=='+'else -1
  for k,v in b.items():a[k]=a.get(k,F(0))+sign*v
  return {k:v for k,v in a.items()if v},c+sign*d
 if op=='*':
  if a:a,c,b,d=b,d,a,c
  assert not a
  return {k:c*v for k,v in b.items()},c*d
 if op=='/':assert not b;return {k:v/d for k,v in a.items()},c/d
 raise ValueError(n)
links={}
for i,sense,rhs in s['native_rows']:
 a,c=affine(i);ls=set(a)&set(costs)
 if sense=='=='and len(ls)==1 and len(a)>1:
  k=next(iter(ls));links[k]={j:-v/a[k]for j,v in a.items()if j!=k}
ineq=0
for k,ds in links.items():
 for j,d in ds.items():ineq+=1;check('dual:'+str(k)+'/'+str(j),hs[k]<=costs[k]/d+455*d)
floor=sum(hs.values())-455*F(du['budget']);check('all_original_duals',len(links)==48 and ineq==432 and floor==F(du['floor']))
for a in N['activation']:
 pt=list(map(F,a['point']));vals=[]
 for n in nodes:
  t=n['type']
  if t=='variable':v=pt[n['index']]
  elif t=='constant':v=F(n['value'])
  elif t=='sum_over':v=sum(vals[x]for x in n['terms'])
  elif t=='unary_op':v=-vals[n['arg']]
  else:
   x,y=vals[n['left']],vals[n['right']];op=n['op'];v=x+y if op=='+'else x-y if op=='-'else x*y if op=='*'else x/y
  vals.append(v)
 ok=len(pt)==480 and len(vals)==1164 and all(str(v)==raw for v,raw in zip(vals,a['native_exact_nodes']))
 for i,v in enumerate(pt):
  meta=s['variables'][i];ok=ok and F(meta['lb'])<=v<=F(meta['ub'])and(meta['type']=='continuous'or v.denominator==1)
 for i,sense,rhs in s['native_rows']:
  x,y=vals[i],F(rhs);ok=ok and(x==y if sense=='=='else x<=y if sense=='<='else x>=y)
 f=a['fields'];ok=ok and vals[s['objective_id']]==floor==F(a['exact_objective'])and F(f['bound'])<=floor<=F(f['objective'])and f['gap_certified']and a['primal_gate']['ok']and f['node_count']==0
 check('complete_native_activation:'+str(a['repeat']),ok,{'coordinates':len(pt),'nodes':len(vals),'rows':len(s['native_rows']),'objective':str(floor),'lower':f['bound'],'upper':f['objective']})
pres=js(B/'preserved-worktree.json');bad=[k for k,v in pres['files'].items()if sha(read(R/k))!=v]
staged=run('git','--no-optional-locks','-C',str(R),'diff','--cached','--name-only').splitlines()
check('protected476_exact_unstaged',len(pres['files'])==476 and not bad and not set(staged)&set(pres['files']),{'bad':bad,'protected_staged':sorted(set(staged)&set(pres['files'])),'all_staged_count':len(staged)})
link=D/'python/discopt/_rust.abi3.so';ext=src['extension'];check('extension_restored',link.is_symlink()and str(link.resolve())==ext['target']and sha(read(link))==ext['sha256'])
check('checkout_restored',git('symbolic-ref','--short','HEAD').strip()=='feat/onehot-transport-floor'and git('rev-parse','HEAD').strip()=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'and not git('status','--porcelain','--untracked-files=all').strip())
before={line.split()[1]:line.split()[0]for line in auth['refs'].splitlines()};now={line.split()[1]:line.split()[0]for line in git('show-ref').splitlines()};diff={k:[before.get(k),now.get(k)]for k in before.keys()|now.keys()if before.get(k)!=now.get(k)}
allowed={'refs/heads/feat/reciprocal-resource-certificate','refs/remotes/origin/feat/reciprocal-resource-certificate'}
check('local_original_refs',all(k in allowed and v[1]==HEAD for k,v in diff.items()),diff)
for e,v in auth['report_anchors'].items():
 b=subprocess.check_output(['git','--no-optional-locks','-C',str(R),'show',e]);check('immutable_report_anchor:'+e,sha(b)==v['sha256'])
live={}
for key,endpoint in [('pr','repos/sergey-gusev94/discopt-dev/pulls/29'),('actions','repos/sergey-gusev94/discopt-dev/actions/permissions'),('checks',f'repos/sergey-gusev94/discopt-dev/commits/{HEAD}/check-runs'),('statuses',f'repos/sergey-gusev94/discopt-dev/commits/{HEAD}/status'),('harness','repos/sergey-gusev94/minlp-bench/git/ref/heads/main')]:
 live[key]=json.loads(run('gh','api',endpoint))
pr=live['pr'];check('live_PR29',pr['state']=='open'and not pr['merged']and pr['head']['sha']==HEAD and pr['head']['ref']=='feat/reciprocal-resource-certificate'and pr['base']['sha']==BASE and pr['base']['ref']=='main'and pr['body'].strip()==read(P/'pr-body.md').decode().strip())
check('hosted_checks_disabled',live['actions']['enabled']is False and live['checks']['total_count']==0 and live['statuses']['total_count']==0)
check('live_harness_main',live['harness']['object']['sha']=='255831890a6a446257916e8f9e2df039976a9456')
remote=git('ls-remote','--refs','origin');live['solver_refs']=remote
remote_now={line.split()[1]:line.split()[0]for line in remote.splitlines()}
check('live_solver_main_feature_tags',remote_now['refs/heads/main']==BASE and remote_now['refs/heads/feat/reciprocal-resource-certificate']==HEAD and remote_now['refs/tags/baseline']==before['refs/tags/baseline']and remote_now['refs/tags/official']==before['refs/tags/official'])
remote_other=[]
for k,v in remote_now.items():
 mapped='refs/remotes/origin/'+k[len('refs/heads/'):]if k.startswith('refs/heads/')else k
 if mapped in before and mapped not in allowed and before[mapped]!=v:remote_other.append([k,before[mapped],v])
check('remote_existing_other_refs',not remote_other,remote_other)
(O/'live-readback.json').write_text(json.dumps(live,indent=2)+'\n')
(O/'audit-results.json').write_text(json.dumps({'time_utc':datetime.now(timezone.utc).isoformat(),'checks':checks,'failures':failures,'controls':controls,'native_build_input_count':len(native_inputs)},indent=2)+'\n')
(O/'input-inventory.json').write_text(json.dumps(inputs,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'failures':failures,'inputs':len(inputs),'native_build_inputs':len(native_inputs),'ref_changes':diff,'protected_staged_count':len(staged)},indent=2))
