"""Independent offline R2 analysis. No solver/build/import of solver source.
Standard library only. Protocol scalar tolerance and measured-harness semantics
are reimplemented here before comparison with original calculator outputs.
"""
from pathlib import Path
from collections import Counter
from fractions import Fraction
import ast,csv,io,json,math,hashlib,subprocess,contextlib
P=Path(__file__).resolve().parent; B=P.parent; R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'download/bench-41010901828'; H='255831890a6a446257916e8f9e2df039976a9456'
S=P/'inputs/git'/H
O=Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')
N=R/'report/data/discopt-baseline/40441271447'; decl=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072')
OUT=P/'derived';OUT.mkdir(exist_ok=True)
def dump(name,x): (OUT/name).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def fn(x):
 try:v=float(x)
 except (TypeError,ValueError):return None
 return v if math.isfinite(v) else None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def classify(x,r):
 st=x.get('status'); killed=x.get('killed');sgn=-1 if r.get('objsense')=='max' else 1
 pb=fn(r.get('primalbound'));db=fn(r.get('dualbound'));ob=fn(x.get('objective'));bd=fn(x.get('bound'))
 try: infeas=sgn*float(r.get('dualbound'))==math.inf
 except (TypeError,ValueError):infeas=False
 if st=='error' or st is None and not killed:return 'error'
 if st=='infeasible' and pb is not None or infeas and ob is not None:return 'wrong'
 if pb is not None and bd is not None and sgn*bd>sgn*pb+tol(pb):return 'wrong'
 if db is not None and ob is not None and sgn*ob<sgn*db-tol(db):return 'wrong'
 if st=='optimal':
  if pb is None:return 'limit' if killed else 'unverified'
  if ob is None or sgn*ob>sgn*pb+tol(pb):return 'wrong'
  return 'limit' if killed else 'solved'
 if st=='infeasible':return 'limit' if killed else 'solved' if infeas else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def cmp(a,b):
 if a is None or b is None:return (a is None)-(b is None)
 return 1 if b<a-tol(a) else -1 if b>a+tol(a) else 0
def sgm(v):return math.exp(sum(math.log(1+x) for x in v)/len(v))-1 if v else None
def mean(v):return sum(v)/len(v) if v else None
refs={x['name']:x for x in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),delimiter=';')}
raw=[json.loads(s) for s in (D/'results.jsonl').read_text().splitlines()]
recs={(x['name'],x['arm']):x for x in raw};assert len(recs)==len(raw)==3218
rows=list(csv.DictReader((D/'instances.csv').open()));csvs={x['instance']:x for x in rows};assert len(csvs)==len(rows)==1609
names=sorted(csvs);official=[x.strip() for x in (S/'sets/full.txt').read_text().splitlines() if x.strip() and not x.startswith('#')]
assert names==sorted(official)==sorted((decl/'affected.txt').read_text().splitlines())
assert set(recs)=={(n,a) for n in names for a in ['base','cand']}
leads=(decl/'raw-source-leads.txt').read_text().splitlines();assert len(set(leads))==len(leads)==41
run=json.loads((D/'run.json').read_text());summary=json.loads((D/'summary.json').read_text())
# Independent full raw-to-CSV reconstruction, including exact serialized cells.
errors=[];classes={}
for n in names:
 r=refs[n];row={'instance':n,'ref_primal':r.get('primalbound'),'ref_dual':r.get('dualbound')}
 for a in ['base','cand']:
  x=recs[n,a];c=classify(x,r);classes[n,a]=c
  vals={'class':c,'status':x['status'],'time':round(x['wall'],2),'objective':x['objective'],'bound':x['bound'],'nodes':x['nodes'],'gap':round(gap(fn(x['objective']),fn(x['bound'])),6) if c=='limit' else None}
  row.update({a+'_'+k:v for k,v in vals.items()})
 for k,v in row.items():
  if csvs[n][k] != ('' if v is None else str(v)):errors.append([n,k,csvs[n][k],v])
assert not errors,errors[:5]
finished=lambda n,a:classes[n,a] in ('solved','unverified')
flips={k:[] for k in ['gained','lost']}
for n in names:
 b=finished(n,'base');c=finished(n,'cand')
 if b!=c:flips['lost' if b else 'gained'].append({'name':n,'base':recs[n,'base'],'cand':recs[n,'cand'],'csv':csvs[n],'reference':refs[n],'borderline_raw':(b and recs[n,'base']['wall']>55) or (c and recs[n,'cand']['wall']>55),'borderline_csv':(b and float(csvs[n]['base_time'])>55) or (c and float(csvs[n]['cand_time'])>55),'explanation':'Unresolved. Scalar timing/status/node/bound observations and prospective scout do not establish cause.'})
def cohort(ns,source='csv'):
 common=[n for n in ns if finished(n,'base') and finished(n,'cand')]
 def t(n,a):return float(csvs[n][a+'_time']) if source=='csv' else recs[n,a]['wall']
 allsg=[sgm([t(n,a) if finished(n,a) else 60 for n in ns]) for a in ['base','cand']]
 csg=[sgm([t(n,a) for n in common]) for a in ['base','cand']]
 return {'n':len(ns),'finished':[sum(finished(n,a) for n in ns) for a in ['base','cand']],'classes':{k:[sum(classes[n,a]==k for n in ns) for a in ['base','cand']] for k in ['solved','unverified','limit','wrong','error']},'common_finished':len(common),'sgm':allsg,'ratio':allsg[1]/allsg[0],'common_sgm':csg,'common_ratio':csg[1]/csg[0] if csg[0] else None,'gained':[x['name'] for x in flips['gained'] if x['name'] in ns],'lost':[x['name'] for x in flips['lost'] if x['name'] in ns]}
# All paired-limit scalar qualities, exact gap deltas and explicit missingness.
quality=[]
for n in names:
 if any(classes[n,a]!='limit' for a in ['base','cand']):continue
 r=refs[n];sgn=-1 if r.get('objsense')=='max' else 1;pb=fn(r['primalbound'])
 ob=[fn(recs[n,a]['objective']) for a in ['base','cand']];bd=[fn(recs[n,a]['bound']) for a in ['base','cand']]
 orient=lambda v:None if v is None else v*sgn
 inc=cmp(*map(orient,ob));bnd=cmp(*[None if v is None else -sgn*v for v in bd])
 gs={'final':[gap(ob[i],bd[i]) for i in [0,1]],'primal':[gap(ob[i],pb) for i in [0,1]] if pb is not None else None,'dual':[gap(bd[i],pb) for i in [0,1]] if pb is not None else None}
 quality.append({'name':n,'sense':r['objsense'],'ref_primal':r['primalbound'],'ref_dual':r['dualbound'],'base':recs[n,'base'],'cand':recs[n,'cand'],'incumbent_change':inc,'bound_change':bnd,'incumbent_both_missing':all(v is None for v in ob),'bound_both_missing':all(v is None for v in bd),'incumbent_lost':ob[0] is not None and ob[1] is None,'incumbent_gained':ob[0] is None and ob[1] is not None,'bound_lost':bd[0] is not None and bd[1] is None,'bound_gained':bd[0] is None and bd[1] is not None,'gaps':gs,'exact_gap_increase':[k for k,v in gs.items() if v is not None and v[1]>v[0]],'material_adverse':inc==-1 or bnd==-1,'csv':csvs[n]})
def qualstats(qs):
 def changes(key):return {k:sum(x[key]==v and not x[key.replace('_change','_both_missing')] for x in qs) for k,v in [('better',1),('worse',-1),('same',0)]}|{'missing':sum(x[key.replace('_change','_both_missing')] for x in qs)}
 return {'instances':len(qs),'with_reference':sum(fn(x['ref_primal']) is not None for x in qs),'incumbents':[sum(fn(x[a]['objective']) is not None for x in qs) for a in ['base','cand']],'incumbent_change':changes('incumbent_change'),'bound_change':changes('bound_change'),**{k+'_gap':[mean([x['gaps'][k][i] for x in qs if x['gaps'][k] is not None]) for i in [0,1]] for k in ['final','primal','dual']},'material_adverse_union':sum(x['material_adverse'] for x in qs),'exact_gap_increase_union':sum(bool(x['exact_gap_increase']) for x in qs),**{k:[x['name'] for x in qs if x[k]] for k in ['incumbent_lost','incumbent_gained','bound_lost','bound_gained']}}
# Strict slowdown uses exact decimal CSV fractions and independent raw float check.
slow=[];delta5=[];threshold_diffs=[]
for n in names:
 rb,rc=(recs[n,a]['wall'] for a in ['base','cand']);cb,cc=(Fraction(csvs[n][a+'_time']) for a in ['base','cand'])
 sr=rc>2*rb and rc-rb>5;sc=cc>2*cb and cc-cb>5
 x={'name':n,'base':recs[n,'base'],'cand':recs[n,'cand'],'csv':csvs[n],'raw_delta':rc-rb,'csv_delta':str(cc-cb),'strict_raw':sr,'strict_csv':sc}
 if sr or sc:slow.append(x)
 if rc-rb>5 or cc-cb>5:delta5.append(x)
 if (sr,rc-rb>5,rc>2*rb,rb>60,rc>60)!=(sc,cc-cb>5,cc>2*cb,cb>60,cc>60):threshold_diffs.append(x)
process={a:[x for x in raw if x['arm']==a and (x['killed'] or x['rc']!=0 or x['status'] not in ('optimal','feasible','time_limit','infeasible'))] for a in ['base','cand']}
cost={}
for a in ['base','cand']:
 xs=[recs[n,a] for n in names];v={}
 for k in ['wall','load_time','solver_time']:
  vs=[x[k] for x in xs if fn(x.get(k)) is not None]
  v[k]={'n':len(vs),'sum':sum(vs),'max':max(vs),'over60':sum(t>60 for t in vs),'over120':sum(t>120 for t in vs)}
 residual=[{'name':x['name'],'value':x['wall']-x['solver_time']-x['load_time']} for x in xs if all(fn(x.get(k)) is not None for k in ['solver_time','load_time'])]
 v['residual']={'n':len(residual),'sum':sum(x['value'] for x in residual),'negative':[x for x in residual if x['value']<0]}
 v['statuses']=dict(Counter(x['status'] for x in xs));v['rc']=dict(Counter(x['rc'] for x in xs));v['version']=dict(Counter(x.get('discopt_version') for x in xs));v['cross']=dict(Counter(x.get('milp_concurrent_cross') for x in xs));v['cpu']=dict(Counter(x['cpu'] for x in xs));v['killed']=[x['name'] for x in xs if x['killed']];cost[a]=v
common=[n for n in names if all(finished(n,a) for a in ['base','cand'])]
cost['common_finished_deltas']={k:{'paired_n':sum(all(fn(recs[n,a].get(k)) is not None for a in ['base','cand']) for n in common),'delta':sum(recs[n,'cand'][k]-recs[n,'base'][k] for n in common if all(fn(recs[n,a].get(k)) is not None for a in ['base','cand']))} for k in ['wall','load_time','solver_time']}
overruns=[{'name':n,'base':recs[n,'base'],'cand':recs[n,'cand']} for n in names if any(recs[n,a]['wall']>60 or fn(recs[n,a].get('solver_time')) is not None and recs[n,a]['solver_time']>60 for a in ['base','cand'])]
# Verify origin raw bytes and objects plus BASE/reference CSV cells.
originraw=[json.loads(s) for s in (O/'results.jsonl').read_text().splitlines()];origin={(x['name'],x['arm']):x for x in originraw}
assert all(recs[n,'base']==origin[n,'base'] for n in names)
base_lines=lambda p:[s for s in p.read_bytes().splitlines(keepends=True) if json.loads(s)['arm']=='base']
assert base_lines(D/'results.jsonl')==base_lines(O/'results.jsonl')
ors={r['instance']:r for r in csv.DictReader((O/'instances.csv').open())}
assert all(csvs[n][k]==ors[n][k] for n in names for k in csvs[n] if k.startswith(('base_','ref_')))
base_run=json.loads((O/'run.json').read_text());key=lambda r:{'solver':r['solver'],'sha':r['arms']['base']['sha'],'recipe':r['results_recipe'],'opts':r['arms']['base']['opts'],'instances':names,'time_limit':r['time_limit'],'workers':r['workers'],'cpus':r['cpus'],'memory_mb':r['memory_mb'],'host':r['host']}
assert key(run)==key(base_run);assert base_run['base_reused_from'] is None
historical=list(csv.DictReader((N/'instances.csv').open()));hs={x['instance']:x for x in historical};assert sorted(hs)==names
hist={}
for label,ns in [('full',names),('leads',leads)]:
 ss=[sgm([float(hs[n][a+'_time']) if hs[n][a+'_class'] in ('solved','unverified') else 60 for n in ns]) for a in ['base','cand']]
 hist[label]={'sgm':ss,'ratio':ss[1]/ss[0],'classes':{k:[sum(hs[n][a+'_class']==k for n in ns) for a in ['base','cand']] for k in ['solved','unverified','limit','wrong','error']}}
result={'role':'REPORT_AUTHOR_DERIVATION_NOT_OFFICIAL_DATA_REVIEW','run':run,'full_csv':cohort(names),'full_raw':cohort(names,'raw'),'leads_csv':cohort(leads),'leads_raw':cohort(leads,'raw'),'flips':{k:[{'name':x['name'],'borderline_raw':x['borderline_raw'],'borderline_csv':x['borderline_csv']} for x in v] for k,v in flips.items()},'quality_full':qualstats(quality),'quality_leads':qualstats([x for x in quality if x['name'] in leads]),'strict_slowdowns':len(slow),'strict_slowdown_names':[x['name'] for x in slow],'delta_over5_count':len(delta5),'threshold_differences':len(threshold_diffs),'cost':cost,'historical_self':hist,'raw_csv_mismatches':errors,'numeric_default':'OFF','accepted_R2_judgment':None,'official_R2_DATA_reviews':[],'loss_causes':'unresolved','cache':{'origin_run':'40616068911','objects_equal':1609,'serialized_base_lines_equal':1609,'base_and_reference_csv_equal':1609,'key':key(run),'key_hash':hashlib.sha256(json.dumps(key(run),sort_keys=True).encode()).hexdigest()[:16],'server_cache_read':False}}
# Store derivation BEFORE opening previous calculator results.
dump('analysis.json',result);dump('losses.json',flips);dump('paired-limits.json',quality);dump('adverse-paired-limits.json',[x for x in quality if x['material_adverse']]);dump('strict-slowdowns.json',slow);dump('wall-increases-over5.json',sorted(delta5,key=lambda x:-x['raw_delta']));dump('threshold-differences.json',threshold_diffs);dump('process.json',process);dump('overruns.json',overruns);dump('lead-rows.json',[{'name':n,'csv':csvs[n],'base':recs[n,'base'],'cand':recs[n,'cand'],'historical_self':hs[n]} for n in leads]);dump('unverified.json',[{'name':n,'reference':refs[n],'base':recs[n,'base'],'cand':recs[n,'cand']} for n in names if any(classes[n,a]=='unverified' for a in ['base','cand'])])
# Independent derivation vs summary, then pinned read-only report replay.
assert summary['classes']==result['full_raw']['classes'];assert summary['sgm']==result['full_raw']['sgm'];assert summary['lost']==result['full_raw']['lost']
for k,v in summary['limits'].items():assert result['quality_full'][k]==v,(k,result['quality_full'][k],v)
# AST-limited execution allows only fnum/tol/classify/gap/compare/sgm/report, never run/build/fetch.
tree=ast.parse((S/'bench.py').read_text());allowed={'fnum','tol','classify','gap','compare','sgm','report'};ns={'Path':Path,'json':json,'math':math,'csv':csv,'ATOL':1e-6,'RTOL':1e-4,'SHIFT':1.,'FINISHED':('solved','unverified'),'reference':lambda:refs}
exec(compile(ast.Module(body=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in allowed],type_ignores=[]),'<pinned-report-only>','exec'),ns)
replay=P/'replay';replay.mkdir(exist_ok=True)
for f in ['run.json','results.jsonl']:(replay/f).write_bytes((D/f).read_bytes())
with contextlib.redirect_stdout(io.StringIO()):ns['report'](replay)
assert all((replay/f).read_bytes()==(D/f).read_bytes() for f in ['instances.csv','report.md','summary.json'])
# Existing calculators are inspected only after independent outputs exist.
comparisons={}
for label,p in [('full',B/'analysis-full/analysis.json'),('leads',B/'review-preparation/analysis-raw-leads/analysis.json')]:
 c=json.loads(p.read_text());comparisons[label]={'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'calculator':c}
dump('calculator-comparison.json',comparisons)
dump('reconstruction-receipt.json',{'all_3218_classes_and_1609_CSV_rows_exact':True,'pinned_report_replay_summary_csv_md_byte_exact':True,'independently_rederived_summary':True,'metadata_sha256':hashlib.sha256(Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').read_bytes()).hexdigest(),'computed_before_calculator_consultation':True})
print(json.dumps({k:v for k,v in result.items() if k not in ['run','cache']},indent=2))
