"""Independent saved-record audit. No solver, native test, build, fetch, or remote call."""
from common import *
import collections,contextlib,csv,importlib.util,math,sys,tarfile
from fractions import Fraction
O=P/'audit';O.mkdir(exist_ok=True)
def rows(p):return list(csv.DictReader(p.open()))
def module(n,p):
 s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
A=B/'download/bench-41048856763';run=read(A/'run.json');csvrows=rows(A/'instances.csv');bycsv={r['instance']:r for r in csvrows};names=sorted(bycsv)
records=[json.loads(x) for x in (A/'results.jsonl').read_bytes().splitlines()];raw={(r['name'],r['arm']):r for r in records};assert len(records)==len(raw)==3218 and len(csvrows)==len(names)==1609
hroot=B/'intake/harness'/H
full=[x.split('#')[0].strip() for x in (hroot/'sets/full.txt').read_text().splitlines()];assert set(names)==set(x for x in full if x)
reference={r['name']:r for r in csv.DictReader((B/'intake/reference/instancedata.csv').open(),delimiter=';')}
# Independent implementation of the pinned numerical/classification rules.
def finite(x):
 try:v=float(x)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def classify(r,ref):
 st=r['status'];k=r['killed'];s=-1 if ref.get('objsense')=='max' else 1;p=finite(ref.get('primalbound'));d=finite(ref.get('dualbound'));o=finite(r['objective']);b=finite(r['bound'])
 try:infeas=s*float(ref.get('dualbound'))==math.inf
 except (ValueError,TypeError):infeas=False
 if st=='error' or st is None and not k:return 'error'
 if st=='infeasible' and p is not None or infeas and o is not None or p is not None and b is not None and s*b>s*p+tol(p) or d is not None and o is not None and s*o<s*d-tol(d):return 'wrong'
 if st=='optimal':
  if p is None:return 'limit' if k else 'unverified'
  if o is None or s*o>s*p+tol(p):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if infeas else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def change(b,c):
 if b is None and c is None:return 'missing'
 if b is None:return 'better'
 if c is None:return 'worse'
 return 'better' if c<b-tol(b) else 'worse' if c>b+tol(b) else 'same'
def norm(n,v):return None if finite(v) is None else (-1 if reference[n].get('objsense')=='max' else 1)*finite(v)
def neg(v):return None if v is None else -v
cls={(n,a):classify(r,reference[n]) for (n,a),r in raw.items()}
for n in names:
 for a in ['base','cand']:
  r=raw[n,a];c=bycsv[n];assert cls[n,a]==c[a+'_class']
  expected={'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'nodes':r['nodes'],'gap':round(gap(finite(r['objective']),finite(r['bound'])),6) if cls[n,a]=='limit' else None}
  for k,v in expected.items():assert c[a+'_'+k]==('' if v is None else str(v)),(n,a,k)
 for k,s in [('ref_primal','primalbound'),('ref_dual','dualbound')]:assert bycsv[n][k]==reference[n][s]
F={'solved','unverified'};cohort=(B/'intake/prospective9.txt').read_text().splitlines()
scopes={'full1609':names,'prospective9':cohort,'target_waterno2_06':['waterno2_06']}
def sgm(v):return math.expm1(math.fsum(math.log1p(x) for x in v)/len(v)) if v else None
def metric(ns,mode):
 wall=lambda n,a:raw[n,a]['wall'] if mode=='raw' else float(bycsv[n][a+'_time']);both=[n for n in ns if all(cls[n,a] in F for a in ['base','cand'])];gain=[n for n in ns if cls[n,'base'] not in F and cls[n,'cand'] in F];loss=[n for n in ns if cls[n,'base'] in F and cls[n,'cand'] not in F]
 allsgm={a:sgm([wall(n,a) if cls[n,a] in F else 60 for n in ns]) for a in ['base','cand']};common={a:sgm([wall(n,a) for n in both]) for a in ['base','cand']}
 return {'instances':len(ns),'class_counts':{a:dict(collections.Counter(cls[n,a] for n in ns)) for a in ['base','cand']},'finished':{a:sum(cls[n,a] in F for n in ns) for a in ['base','cand']},'gained':gain,'lost':loss,'net_finished':len(gain)-len(loss),'borderline_flips':[n for n in gain+loss if any(cls[n,a] in F and wall(n,a)>55 for a in ['base','cand'])],'all_sgm':allsgm,'all_sgm_ratio':allsgm['cand']/allsgm['base'],'both_finished':len(both),'both_finished_sgm':common,'both_finished_sgm_ratio':common['cand']/common['base'] if common['base'] else None,'strict_large_slowdown_names':[n for n in ns if Fraction(str(wall(n,'cand')))>2*Fraction(str(wall(n,'base'))) and Fraction(str(wall(n,'cand')))-Fraction(str(wall(n,'base')))>5],'killed':{a:sum(raw[n,a]['killed'] for n in ns) for a in ['base','cand']}}
metrics={s:{mode:metric(ns,mode) for mode in ['raw','csv']} for s,ns in scopes.items()};assert metrics==read(B/'analysis/independent-metrics.json')
quality={};boundary=[];union=[];favorable=[];allpairs=[]
for n in names:
 b,c=raw[n,'base'],raw[n,'cand'];ob,oc=norm(n,b['objective']),norm(n,c['objective']);db,dc=norm(n,b['bound']),norm(n,c['bound']);ic,bc=change(ob,oc),change(neg(db),neg(dc));q={'incumbent_change':ic,'bound_change':bc}
 if 'limit' in [cls[n,'base'],cls[n,'cand']]:quality[n]=q
 reasons=[]
 if n in metrics['full1609']['raw']['lost']:reasons+=['lost_finish']
 if c['wall']-b['wall']>5:reasons+=['uncapped_raw_wall_increase_over5s']
 if n in quality and ic=='worse':reasons+=['final_limit_incumbent_worse']
 if n in quality and bc=='worse':reasons+=['final_limit_bound_worse']
 if b['nodes'] is not None and c['nodes'] is not None and c['nodes']>b['nodes']:reasons+=['nodes_increase']
 if b['status']!=c['status']:reasons+=['status_change_requires_review']
 if not b['killed'] and c['killed']:reasons+=['new_hard_kill']
 if cls[n,'cand'] in ['wrong','error']:reasons+=['candidate_'+cls[n,'cand']]
 if any(r['rc']!=0 or r['killed'] or r['status'] in [None,'error'] for r in [b,c]):reasons+=['process_risk_in_either_arm']
 pair={'instance':n,'csv':bycsv[n],'reference':reference[n],'base_raw':b,'cand_raw':c,'classes':{a:cls[n,a] for a in ['base','cand']},'any_limit_quality':quality.get(n),'reasons':reasons}
 allpairs.append(pair)
 if reasons:union.append(pair)
 if c['wall']<b['wall'] or n in quality and 'better' in q.values():favorable.append(pair)
 flags=[]
 if reference[n]['objsense']=='max':flags+=['maximization']
 if cls[n,'base']!=cls[n,'cand']:flags+=['cross_class']
 for a,r in [('base',b),('cand',c)]:
  if finite(r['objective']) is None:flags+=[a+'_no_incumbent']
  vals=[r['objective'],r['bound'],reference[n].get('primalbound'),reference[n].get('dualbound')];fv=[finite(v) for v in vals]
  if any(v is not None and abs(v)<=1e-6 for v in fv):flags+=[a+'_nearzero_1e-6']
  if any(v is not None and v<0 for v in fv):flags+=[a+'_negative_value']
  if any('inf' in str(v).lower() for v in vals):flags+=[a+'_reference_infinity']
  if cls[n,a]=='limit' and finite(r['objective']) is not None and finite(r['bound']) is not None:
   o,d=finite(r['objective']),finite(r['bound'])
   if o*d<0:flags+=[a+'_opposite_sign_gap']
   if gap(o,d)==0:flags+=[a+'_tolerance_zero_gap']
 if flags:boundary.append({**pair,'boundary_flags':flags})
old=read(B/'analysis/all-adverse-union.json');assert len(union)==331 and [r['instance'] for r in union]==[r['instance'] for r in old]
assert all(set(m['reasons'])==set(o['reasons']) for m,o in zip(union,old))
qcsv={r['instance']:r for r in rows(B/'analysis/final-quality-any-limit.csv')};assert len(quality)==804
for n,q in quality.items():assert all(q[k]==qcsv[n][k] for k in q)
paired={}
for s,ns in scopes.items():
 lim=[n for n in ns if cls[n,'base']==cls[n,'cand']=='limit'];known=[n for n in lim if norm(n,reference[n]['primalbound']) is not None];mean=lambda v:sum(v)/len(v) if v else None
 paired[s]={'instances':len(lim),'with_reference':len(known),'incumbents':[sum(norm(n,raw[n,a]['objective']) is not None for n in lim) for a in ['base','cand']],**{k:[mean([gap(norm(n,raw[n,a][field]),norm(n,raw[n,a]['bound']) if k=='final_gap' else norm(n,reference[n]['primalbound'])) for n in (lim if k=='final_gap' else known)]) for a in ['base','cand']] for k,field in [('final_gap','objective'),('primal_gap','objective'),('dual_gap','bound')]},**{k:dict(collections.Counter(quality[n][k] for n in lim)) for k in ['incumbent_change','bound_change']}}
 for k in ['incumbent_change','bound_change']:
  for v in ['better','worse','same','missing']:paired[s][k].setdefault(v,0)
 oldq=read(B/'analysis/paired-limit-metrics-exact-harness.json')['scopes'][s]
 for k in ['incumbent_change','bound_change']:
  for v in ['better','worse','same','missing']:oldq[k].setdefault(v,0)
 assert paired[s]==oldq
assert paired['full1609']==read(A/'summary.json')['limits']
# Exact original BASE line sequence, object, CSV origin and profile authentication.
orig=B/'intake/origin40779254550';oldrun=read(orig/'run.json');sel=lambda p:[l for l in p.read_bytes().splitlines(keepends=True) if json.loads(l)['arm']=='base'];assert sel(A/'results.jsonl')==sel(orig/'results.jsonl')
for k in ['solver','set','time_limit','workers','cpus','memory_mb','host','shift','results_recipe','bench_commit']:assert run[k]==oldrun[k]
assert oldrun['base_reused_from'] is None and run['base_reused_from']['measured']==oldrun['finished']
assert oldrun['arms']['base']['sha']==oldrun['arms']['cand']['sha']==run['arms']['base']['sha']==BASE and run['arms']['cand']['sha']==CAND
oldcsv={r['instance']:r for r in rows(orig/'instances.csv')}
assert all(v==oldcsv[n][k] for n,r in bycsv.items() for k,v in r.items() if k.startswith('base_') or k in ['instance','ref_primal','ref_dual'])
# Whole-source trees authenticate archives, not just changed files.
sourcechecks={}
for commit in [BASE,CAND]:
 root=B/'intake/solver-source'/commit;tree={line.split('\t')[1]:line.split('\t')[0].split()[2] for line in (root/'tree.txt').read_text().splitlines()};seen=set()
 with tarfile.open(root/'source.tar.gz') as archive:
  for m in archive:
   if m.isdir():continue
   data=m.linkname.encode() if m.issym() else archive.extractfile(m).read();assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==tree[m.name];seen.add(m.name)
 assert seen==set(tree);sourcechecks[commit]={'blobs':len(seen),'all_archive_git_blobs_authenticated':True}
source=(B/'intake/solver-source'/CAND/'changed/src/scip/sepa_sharedscalar.c').read_text()
assert 't-a*v=(x-a)*x^2>=0' in source and 'SCIPgetNCuts(scip) != 0' in source and 'FALSE, FALSE, NULL, NULL' in source
# Re-run the reviewed calculator into private outputs; preserve exact commands and logs.
commands=[]
for label,decl,summary in [('full1609',hroot/'sets/full.txt',True),('prospective9',B/'intake/prospective9.txt',True),('target-waterno2-06',B/'intake/target-waterno2_06.txt',False)]:
 cmd=[sys.executable,str(B/'intake/calculator/analyze_run.py'),str(A),'--affected',str(decl),'--self-comparison',str(orig),'--label','scip-jc04-'+label,'--out',str(O/'calculator'/label)]
 if summary:cmd+=['--summarize-affected']
 result=subprocess.run(cmd,capture_output=True);write(O/('calculator-'+label+'.log'),result.stdout+result.stderr);commands.append({'argv':cmd,'returncode':result.returncode});assert result.returncode==0
 calc=read(O/'calculator'/label/'analysis.json');oldcalc=read(B/'analysis/calculator'/label/'analysis.json');assert calc==oldcalc
# Replay only the measured report generator; every derived original byte must agree.
bench=module('measured_saved_report_only',hroot/'bench.py');bench.DATA=B/'intake/reference';replay=O/'measured-harness-report';replay.mkdir(exist_ok=True)
for f in ['run.json','results.jsonl']:write(replay/f,(A/f).read_bytes())
with (O/'measured-harness-report.log').open('w') as stream,contextlib.redirect_stdout(stream):bench.report(replay)
for f in ['summary.json','instances.csv','report.md']:assert (A/f).read_bytes()==(replay/f).read_bytes()
assert not any('lp' in k.lower() or 'activation' in k.lower() for r in records for k in r)
jw(O/'all-paired-observations.json',allpairs);jw(O/'all-adverse-observations.json',union);jw(O/'all-favorable-observations.json',favorable);jw(O/'numerical-boundary-cases.json',boundary);jw(O/'commands.json',commands)
wrong={a:sorted(n for n in names if cls[n,a]=='wrong') for a in ['base','cand']};errors={a:sorted(n for n in names if cls[n,a]=='error') for a in ['base','cand']}
result={'status':'PASS_SAVED_RECORD_AUTHOR_AUDIT_NOT_DATA_VOTE','full_inputs_read':True,'metrics':metrics,'paired_limit_metrics':paired,'adverse_count':len(union),'reason_counts':dict(collections.Counter(k for r in union for k in r['reasons'])),'all_favorable_observation_rows':len(favorable),'boundary_case_rows':len(boundary),'boundary_flags':dict(collections.Counter(k for r in boundary for k in r['boundary_flags'])),'wrong_names':wrong,'error_names':errors,'new_wrong_names':sorted(set(wrong['cand'])-set(wrong['base'])),'new_error_names':sorted(set(errors['cand'])-set(errors['base'])),'source_archives':sourcechecks,'source_classification':'Necessary global linear graph cuts from original cubic equalities. Fixed diagonal subset only; no heuristic attainer, isolated optimum, full hull, reciprocal star or new-column claim.','replayed_original_bytes_equal':['summary.json','instances.csv','report.md'],'raw_csv_fields_checked':25744,'BASE_raw_lines_identical':1609,'no_solver_execution':True,'new_official_review':False}
jw(O/'independent-audit.json',result)
# Publish the independently generated evidence as part of the finite proposal.
for f in O.rglob('*'):
 if f.is_file() and 'measured-harness-report/' not in str(f.relative_to(O)):
  write(P/'proposed'/D/'independent-audit'/f.relative_to(O),f.read_bytes())
print(json.dumps({k:v for k,v in result.items() if k not in ['metrics','paired_limit_metrics','boundary_flags','source_archives']}))
