"""Independent boundary, build binding, recipe and closeout checks."""
from pathlib import Path
import collections,hashlib,json,math
O=Path(__file__).resolve().parent;P=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/benchmark-41048856763');S=P/'intake/source-packet';D=O/'published636/report/data/scip-shared-scalar-graphs/41048856763'
def load(p):return json.loads(p.read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def f(x):
 try:v=float(x)
 except (TypeError,ValueError):return None
 return v if math.isfinite(v) else None
def gap(a,b):
 if a is None or b is None:return 1.0
 if abs(a-b)<=1e-6+1e-4*max(1,abs(b)):return 0.0
 return 1.0 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
pairs=load(O/'all-pairs.json');boundaries={};missing={a:collections.Counter() for a in ['base','cand']};statuses=collections.Counter();wall6=[];node3=[];process=[];wrong=[]
for p in pairs:
 n=p['instance'];ref=p['reference'];tags=[];b,c=p['base'],p['cand'];row=p['csv']
 if ref['objsense']=='max':tags.append('maximization')
 if row['base_class']!=row['cand_class']:tags.append('cross_class')
 statuses[str(b['status'])+' -> '+str(c['status'])]+=1
 if c['wall']-b['wall']>5:wall6.append({'instance':n,'base':b['wall'],'cand':c['wall'],'delta':c['wall']-b['wall']})
 if b['nodes'] is not None and c['nodes'] is not None and c['nodes']>b['nodes']:node3.append(n)
 if any(r['rc']!=0 or r['killed'] or r['status'] in (None,'error') for r in [b,c]):process.append(n)
 for a in ['base','cand']:
  r=p[a];vals=[f(v) for v in [r['objective'],r['bound'],ref['primalbound'],ref['dualbound']]]
  if vals[0] is None:tags.append(a+'_no_incumbent')
  if any(v is not None and v<0 for v in vals):tags.append(a+'_negative_value')
  if any(v is not None and abs(v)<=1e-6 for v in vals):tags.append(a+'_nearzero_1e-6')
  if any('inf' in ref[k].lower() for k in ['primalbound','dualbound']):tags.append(a+'_reference_infinity')
  if row[a+'_class']=='limit':
   if vals[0] is not None and vals[1] is not None and vals[0]*vals[1]<0:tags.append(a+'_opposite_sign_gap')
   if gap(vals[0],vals[1])==0:tags.append(a+'_tolerance_zero_gap')
  for k in ['objective','bound','nodes','solver_time']:missing[a][k]+=f(r.get(k)) is None
  missing[a]['status']+=r['status'] is None;missing[a]['tails']+='output_tail' in r
 if tags:boundaries[n]=sorted(tags)
 if row['base_class']=='wrong' or row['cand_class']=='wrong':
  sign=-1 if ref['objsense']=='max' else 1;pb,db=f(ref['primalbound']),f(ref['dualbound']);out={'instance':n,'same_objective_bound':b['objective']==c['objective'] and b['bound']==c['bound'],'reference':{k:ref[k] for k in ['objsense','primalbound','dualbound']},'trigger_values':{}}
  if pb is not None:out['trigger_values']['bound_minus_primal']=sign*(b['bound']-pb);out['trigger_values']['primal_tolerance']=1e-6+1e-4*max(1,abs(pb))
  if db is not None:out['trigger_values']['dual_minus_objective']=sign*(db-b['objective']);out['trigger_values']['dual_tolerance']=1e-6+1e-4*max(1,abs(db))
  wrong.append(out)
actual={p['instance']:sorted(p['boundary_flags']) for p in load(D/'independent-audit/numerical-boundary-cases.json')}
assert actual==boundaries and len(boundaries)==1032
archives=load(O/'full-source-archive-blobs.json');head='8cb2898625bb82136e9276f7037ace461912f7fb'
builds={}
for filename,binary in [('build.json','scip'),('test-build.json','native-test')]:
 j=load(S/filename);assert j['head']==head and j['binary_sha256']==sha((S/binary).read_bytes())
 for path,h in j['source_sha256'].items():assert archives[head][path.removeprefix('/home/sgusev/repo/scip-dev/')]['sha256']==h
 builds[filename]={'binary_sha256':j['binary_sha256'],'bound_source_files':len(j['source_sha256'])}
assert load(S/'build.json')['unchanged_objects']==434 and load(S/'build.json')['fresh_full_rebuild'] is False
assert load(S/'build.json')['config_sha256']==sha((P/'intake/qualified-local-build/release/scip/config.h').read_bytes())
H=P/'intake/harness/255831890a6a446257916e8f9e2df039976a9456';recipe=hashlib.sha256(b'v8.1.0 v3.0.2')
for name in ['solvers/build_scip.sh','solvers/build_soplex.sh','solvers/build_papilo.sh']:recipe.update(name.encode()+b'\0'+(H/name).read_bytes())
recipe.update(b''.join(s for s in (P/'intake/build-context/local-scip-deps.lock').read_bytes().splitlines(keepends=True) if not s.startswith((b'#',b'@'))))
assert recipe.hexdigest()[:12]=='3f62bdc1da4b' and recipe.hexdigest()[:12]!=load(P/'download/bench-41048856763/run.json')['results_recipe']
key={'solver':'scip','sha':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','recipe':'ec76801e5129','opts':{},'instances':sorted(p['instance'] for p in pairs),'time_limit':60.0,'workers':24,'memory_mb':16000,'cpus':None,'host':'dantzig.ecn.purdue.edu','parse':2}
assert sha(json.dumps(key,sort_keys=True).encode())[:16]=='65f85fdfa75de5ed'
task=Path('/home/sgusev/work/minlp-theory-speed-20261030/jc04-official-DATA-release-636ec01')
assert sha((task/'task.txt').read_bytes())=='13457f4ac63486317bf041cbd726fd334576d71f9cfc40426b529d18266c51a0'
assert sha((task/'ROOT-release.json').read_bytes())=='3575289ea9e654f8d41036380622a7a11ddd100f1abd49eaf9e37e42a0f83027'
for n in ['task.txt','ROOT-release.json']:(O/n).write_bytes((task/n).read_bytes())
pv=Path('/home/sgusev/work/minlp-theory-speed-20261030/final-actual-reviews-3db-r2/published-verification.json');assert sha(pv.read_bytes())=='158c6881c6779a15650c0def3aa49774d26b8d259a59b6c0be5dabd70e3ebeae';(O/'published-verification.json').write_bytes(pv.read_bytes())
stable={str(f.relative_to(P)):{'bytes':f.stat().st_size,'sha256':sha(f.read_bytes())} for f in sorted(P.rglob('*')) if f.is_file()}
assert stable==load(O/'initial-inputs.json') and len(stable)==372
(O/'final-inputs.json').write_text(json.dumps(stable,indent=2)+'\n')
result={'status':'PASS','boundary_instances':len(boundaries),'boundary_tag_counts':dict(collections.Counter(t for v in boundaries.values() for t in v)),'missing':missing,'status_transitions':statuses,'wall_increases_over5':wall6,'node_increases':node3,'process_risk_names':process,'wrong_canaries':wrong,'local_builds':builds,'reused_AB5_objects':434,'local_recipe':'3f62bdc1da4b','server_recipe':'ec76801e5129','cache_key_prefix':'65f85fdfa75de5ed','all_372_original_inputs_unchanged':True}
(O/'late-checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
