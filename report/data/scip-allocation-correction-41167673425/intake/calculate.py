"""Independent stdlib-only reconstruction. Does not import/execute harness or solver code."""
from pathlib import Path
import collections,csv,hashlib,io,json,math,re
O=Path(__file__).resolve().parent
I=O/'inputs';B=I/'J/extracted/bench-41167673425'
T=O/'tables';T.mkdir(exist_ok=True)
checks=[]
def dump(p,v):
 p=O/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2,sort_keys=True,allow_nan=False)+'\n')
def check(k,ok,detail=None):checks.append({'check':k,'pass':bool(ok),'detail':detail})
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def hashb(b):return hashlib.sha256(b).hexdigest()
def num(x):
 try:v=float(x)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
def tol(x):return 0.000001+0.0001*max(1,abs(x))
def gap(x,y):
 if x is None or y is None:return 1.0
 if abs(x-y)<=tol(y):return 0.0
 return 1.0 if x*y<0 else abs(x-y)/max(abs(x),abs(y))
def compare(b,c):
 if b is None or c is None:return (b is None)-(c is None)
 return 1 if c<b-tol(b) else -1 if c>b+tol(b) else 0
def sgm(v):return math.exp(sum(math.log(1+x) for x in v)/len(v))-1
FIN={'solved','unverified'}
def classify(r,f):
 s=-1 if f.get('objsense')=='max' else 1
 p,d=num(f.get('primalbound')),num(f.get('dualbound'));o,b=num(r.get('objective')),num(r.get('bound'));st=r.get('status');kill=r.get('killed',False)
 try:inf=s*float(f.get('dualbound'))==math.inf
 except (ValueError,TypeError):inf=False
 flags=[]
 if st=='infeasible' and p is not None:flags.append('infeasible_despite_reference_feasible')
 if inf and o is not None:flags.append('objective_despite_reference_infeasible')
 if p is not None and b is not None and s*b>s*p+tol(p):flags.append('bound_beyond_reference_primal')
 if d is not None and o is not None and s*o<s*d-tol(d):flags.append('objective_beyond_reference_dual')
 if st=='optimal' and p is not None and (o is None or s*o>s*p+tol(p)):flags.append('optimal_objective_worse_than_reference_primal')
 if st=='error' or (st is None and not kill):return 'error',flags
 if flags:return 'wrong',flags
 if st=='optimal':return ('limit' if kill else 'unverified' if p is None else 'solved'),flags
 if st=='infeasible':return ('limit' if kill else 'solved' if inf else 'unverified'),flags
 return 'limit',flags

def parse_tail(t):
 def val(t):
  v=num(t);return v if v is not None and abs(v)<1e20 else None
 def label(s):
  m=re.search(r'^'+s+r'\s*:\s*([-+]?[\d.]+(?:e[-+]?\d+)?|[-+]?infinity)',t,re.M|re.I)
  return val(m[1]) if m else None
 m=re.search(r'^SCIP Status\s*:\s*.*\[(.*)\]',t,re.M)
 st=None if not m else {'optimal solution found':'optimal','infeasible':'infeasible','unbounded':'unbounded','infeasible or unbounded':'inf_or_unbd','time limit reached':'time_limit','memory limit reached':'memory_limit'}.get(m[1],m[1])
 a={'status':st,'objective':label('Primal Bound'),'bound':label('Dual Bound'),'nodes':label('Solving Nodes'),'solver_time':label(r'Solving Time \(sec\)')}
 if st is None:
  head=None;last=None
  for l in t.split('\n')[:-1]:
   cells=[c.strip() for c in l.split('|')]
   if 'primalbound' in cells and 'dualbound' in cells:head=cells
   elif head and len(cells)==len(head):last=[cells[head.index('primalbound')],cells[head.index('dualbound')]]
  if last:a['objective'],a['bound']=map(val,last)
 return a

run=json.loads((B/'run.json').read_text());summary=json.loads((B/'summary.json').read_text())
refs={r['name']:r for r in csv.DictReader((I/'reference/instancedata.csv').open(),delimiter=';')}
names=sorted(l.strip() for l in (I/'harness/sets/full.txt').read_text().splitlines() if l.strip() and not l.startswith('#'))
rawlines=(B/'results.jsonl').read_text().splitlines();rows=[json.loads(l) for l in rawlines];R={}
for i,r in enumerate(rows,1):
 k=(r['name'],r['arm']);check('unique raw key '+str(k),k not in R);R[k]=dict(r,raw_line=i)
check('requested full unique',len(names)==len(set(names))==1609)
check('exact raw arm closure',set(R)=={(n,a) for n in names for a in ['base','cand']} and len(rows)==3218)
CSV=list(csv.DictReader((B/'instances.csv').open()));CV={r['instance']:r for r in CSV}
check('CSV unique/full/sorted',len(CSV)==1609 and list(CV)==names)
P=[];warnings=[];tailparses=[];exceptions=[]
for n in names:
 f=refs[n];p={'instance':n,'reference':f,'csv':CV[n]};s=-1 if f['objsense']=='max' else 1
 for a in ['base','cand']:
  r=R[n,a];cl,flags=classify(r,f);r=dict(r,**{'class':cl,'wrong_reasons':flags});p[a]=r
  check(n+' '+a+' cpu',r['cpu'] is None)
  check(n+' '+a+' wall nonnegative',num(r['wall']) is not None and r['wall']>=0)
  check(n+' '+a+' kill rc',(r['rc']==-9) if r['killed'] else True)
  vals={'class':cl,'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'nodes':r['nodes'],'gap':round(gap(num(r['objective']),num(r['bound'])),6) if cl=='limit' else None}
  for k,v in vals.items():check(n+' '+a+' CSV '+k,CV[n][a+'_'+k]==('' if v is None else str(v)),{'actual':CV[n][a+'_'+k],'expected':v} if CV[n][a+'_'+k]!=('' if v is None else str(v)) else None)
  for k,key in [('ref_primal','primalbound'),('ref_dual','dualbound')]:check(n+' reference '+k,CV[n][k]==f[key])
  if 'output_tail' in r:
   tail=r['output_tail'];path=T/'tails'/(n+'.'+a+'.txt');path.parent.mkdir(exist_ok=True);path.write_text(tail)
   parsed=parse_tail(tail);tailparses.append({'instance':n,'arm':a,'parsed':parsed,'recorded':{k:r.get(k) for k in parsed},'all_fields_equal':all(parsed[k]==r.get(k) for k in parsed),'tail_bytes':len(tail.encode()),'truncated_possible':len(tail)>=3000})
   check(n+' '+a+' tail parser',tailparses[-1]['all_fields_equal'])
   for i,l in enumerate(tail.splitlines(),1):
    if re.search(r'warning|error|violation|infeasible|unresolved|numerical|unsupported|invalid',l,re.I):warnings.append({'instance':n,'arm':a,'class':cl,'tail_line':i,'line':l,'raw_line':r['raw_line']})
  if cl in {'wrong','error'} or r['killed']:exceptions.append({'instance':n,'arm':a,'record':r,'reference':f})
 p['finished_both']=all(p[a]['class'] in FIN for a in ['base','cand'])
 p['gain']=p['cand']['class'] in FIN and p['base']['class'] not in FIN;p['loss']=p['base']['class'] in FIN and p['cand']['class'] not in FIN
 p['borderline']=any(p[a]['class'] in FIN and p[a]['wall']>55 for a in ['base','cand'])
 p['shifted_time_ratio']=(p['cand']['wall']+1)/(p['base']['wall']+1)
 p['unshifted_time_ratio']=p['cand']['wall']/p['base']['wall'] if p['base']['wall'] else None
 p['wall_delta']=p['cand']['wall']-p['base']['wall']
 p['report_speedup']=p['finished_both'] and p['shifted_time_ratio']<.9
 p['report_slowdown']=p['finished_both'] and p['shifted_time_ratio']>1.1
 p['protocol_large_slowdown']=p['finished_both'] and p['unshifted_time_ratio']>2 and p['wall_delta']>5
 p['node_delta']=None if any(p[a]['nodes'] is None for a in ['base','cand']) else p['cand']['nodes']-p['base']['nodes']
 p['nonclock_differences']={k:[p['base'].get(k),p['cand'].get(k)] for k in ['status','objective','bound','nodes','rc','killed'] if p['base'].get(k)!=p['cand'].get(k)}
 if p['base']['class']==p['cand']['class']=='limit':
  for k in ['objective','bound']:
   b=num(p['base'][k]);c=num(p['cand'][k]);p[k+'_change']=compare(None if b is None else s*b*(1 if k=='objective' else -1),None if c is None else s*c*(1 if k=='objective' else -1))
  pref=num(f['primalbound']);pref=None if pref is None else s*pref
  p['quality']={a:{'final_gap':gap(num(p[a]['objective']),num(p[a]['bound'])),'primal_gap':gap(None if p[a]['objective'] is None else s*p[a]['objective'],pref) if pref is not None else None,'dual_gap':gap(None if p[a]['bound'] is None else s*p[a]['bound'],pref) if pref is not None else None} for a in ['base','cand']}
 P.append(p)
lim=[p for p in P if 'quality' in p];known=[p for p in lim if num(p['reference']['primalbound']) is not None];both=[p for p in P if p['finished_both']]
counts={cl:[sum(p[a]['class']==cl for p in P) for a in ['base','cand']] for cl in ['solved','unverified','limit','wrong','error']}
mean=lambda v:sum(v)/len(v)
quality={'instances':len(lim),'with_reference':len(known),'incumbents':[sum(p[a]['objective'] is not None for p in lim) for a in ['base','cand']]}
for k in ['final_gap','primal_gap','dual_gap']:quality[k]=[mean([p['quality'][a][k] for p in (lim if k=='final_gap' else known)]) for a in ['base','cand']]
for k,target in [('objective','incumbent_change'),('bound','bound_change')]:quality[target]={label:sum(p[k+'_change']==v and (p['base'][k] is not None or p['cand'][k] is not None) for p in lim) for label,v in [('better',1),('worse',-1),('same',0)]};quality[target]['missing']=sum(p['base'][k] is None and p['cand'][k] is None for p in lim)
rawsgm=[sgm([p[a]['wall'] if p[a]['class'] in FIN else 60 for p in P]) for a in ['base','cand']]
csvsgm=[sgm([float(p['csv'][a+'_time']) if p[a]['class'] in FIN else 60 for p in P]) for a in ['base','cand']]
bothsgm=[sgm([p[a]['wall'] for p in both]) for a in ['base','cand']]
calc={'names':len(P),'wrong':[p['instance'] for p in P if 'wrong' in (p['base']['class'],p['cand']['class'])],'gained':[p['instance'] for p in P if p['gain']],'lost':[p['instance'] for p in P if p['loss']],'classes':counts,'killed':[sum(p[a]['killed'] for p in P) for a in ['base','cand']],'sgm':rawsgm,'limits':quality}
check('summary every field exact',calc==summary,{'recalculated':calc,'recorded':summary} if calc!=summary else None)
report=(B/'report.md').read_text()
for p in P:
 v=p['csv'];line=f"| {p['instance']} | {v['base_class']} | {v['cand_class']} | {float(v['base_time'])} | {float(v['cand_time'])} | {p['base']['objective']} | {p['cand']['objective']} |"
 check(p['instance']+' report table',line in report)
for a,b in [('solved',798),('limit',800),('wrong',4),('error',7),('unverified',0)]:check('report class '+a,f'| {a} | {b} | {b} |' in report)
check('report raw SGM rounding',f'{rawsgm[0]:.2f} s → {rawsgm[1]:.2f} s, ratio **{rawsgm[1]/rawsgm[0]:.3f}**' in report)
check('report both SGM rounding',f'{bothsgm[0]:.2f} s → {bothsgm[1]:.2f} s, ratio **{bothsgm[1]/bothsgm[0]:.3f}**' in report)
# All completed candidate progress lines, not duplicate aggregate log copies.
log=(O/'zip-members/workflow-logs/bench/3_Run benchmark.txt').read_text(encoding='utf-8-sig')
progress=[]
for l in log.splitlines():
 m=re.search(r'\[(\d+)/1609\] (\S+) (base|cand): (.*?) ([\d.]+)s$',l)
 if m:progress.append({'counter':int(m[1]),'name':m[2],'arm':m[3],'status':m[4],'wall_rounded':m[5],'line':l})
check('workflow candidate full progress',len(progress)==1609 and [x['counter'] for x in progress]==list(range(1,1610)) and {x['name'] for x in progress}==set(names) and all(x['arm']=='cand' for x in progress))
for x in progress:
 r=R[x['name'],'cand'];check('workflow progress '+x['name'],x['status']==str(r['status']) and x['wall_rounded']==f"{r['wall']:.1f}")
# Physical observation identity against original source-run BASE, not metadata alone.
oldlines=(I/'AB5-self/results.jsonl').read_text().splitlines();old=[json.loads(x) for x in oldlines];oldmap={(x['name'],x['arm']):x for x in old}
base=[r for r in rows if r['arm']=='base'];ob=[r for r in old if r['arm']=='base'];desc=json.loads((I/'AB5-authority/authority/52f64e9fcc81c046-actual-own-BASE-reference-v1.json').read_text())
canonical=hashb(canon(sorted(base,key=lambda x:x['name'])))
check('BASE canonical old descriptor',canonical==desc['BASE_canonical_raw_objects_sha256'])
check('BASE original raw line identity',[l for l in rawlines if json.loads(l)['arm']=='base']==[l for l in oldlines if json.loads(l)['arm']=='base'])
for n in names:check('BASE raw object identity '+n,rows[R[n,'base']['raw_line']-1]==oldmap[n,'base'])
oldrun=json.loads((I/'AB5-self/run.json').read_text());check('BASE source tuple',run['base_reused_from']=={'run':oldrun['dir'],'measured':oldrun['finished']})
for k in ['solver','set','time_limit','memory_mb','workers','cpus','host','shift','results_recipe','bench_commit','platform']:check('BASE profile '+k,run[k]==oldrun[k])
key={'solver':'scip','sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':{},'instances':names,'time_limit':60.0,'workers':24,'memory_mb':16000,'cpus':None,'host':run['host'],'parse':2}
cache={'key':key,'derived_cache_id':hashb(json.dumps(key,sort_keys=True).encode())[:16],'BASE_canonical_raw_sha256':canonical,'BASE_original_order_lines_final_newline_sha256':hashb(('\n'.join(l for l in rawlines if json.loads(l)['arm']=='base')+'\n').encode()),'exact_old_BASE_equal':base==ob,'server_cache_file_read':False,'server_build_binary_hash_available':False,'remote_lock_available':False,'recipe_reported':'ec76801e5129','physical_binary_sameness_proven':False,'old_self_scope':'AB5 historical source-bound context, not fixed-source self/noise'}
metrics={'raw_sgm':rawsgm,'raw_sgm_ratio':rawsgm[1]/rawsgm[0],'csv_sgm':csvsgm,'csv_sgm_ratio':csvsgm[1]/csvsgm[0],'both_sgm':bothsgm,'both_sgm_ratio':bothsgm[1]/bothsgm[0],'both':len(both),'borderline':[p['instance'] for p in P if p['borderline']],'borderline_flips':[p['instance'] for p in P if p['borderline'] and (p['gain'] or p['loss'])],'large_slowdowns':[p['instance'] for p in P if p['protocol_large_slowdown']],'report_speedups':[p['instance'] for p in P if p['report_speedup']],'report_slowdowns':[p['instance'] for p in P if p['report_slowdown']],'actual_wall_sum':[sum(p[a]['wall'] for p in P) for a in ['base','cand']],'status_counts':{a:dict(collections.Counter(str(p[a]['status']) for p in P)) for a in ['base','cand']},'rc_counts':{a:dict(collections.Counter(str(p[a]['rc']) for p in P)) for a in ['base','cand']},'node_changes':dict(collections.Counter('missing' if p['node_delta'] is None else 'more' if p['node_delta']>0 else 'fewer' if p['node_delta']<0 else 'same' for p in P)),'numeric_feature_thresholds_context_only':{'net_finished':len(calc['gained'])-len(calc['lost']),'all_ratio_le_1_01':rawsgm[1]/rawsgm[0]<=1.01,'all_ratio_le_0_98':rawsgm[1]/rawsgm[0]<=.98,'feature_ON_OFF_decision_applicable':False},'old_self_raw_sgm':[sgm([r['wall'] if classify(r,refs[r['name']])[0] in FIN else 60 for r in old if r['arm']==a]) for a in ['base','cand']]}
wrong=[]
for p in P:
 if p['base']['class']=='wrong' or p['cand']['class']=='wrong':
  f=p['reference'];wrong.append({'instance':p['instance'],'reference':f,'override_applied':False,'arms':{a:{'record':p[a],'primal_tolerance':tol(num(f['primalbound'])),'dual_tolerance':tol(num(f['dualbound'])),'objective_minus_reference_dual':p[a]['objective']-num(f['dualbound']),'bound_minus_reference_primal':p[a]['bound']-num(f['primalbound']),'old_AB5_same_nonclock_fields':all(p[a].get(k)==oldmap[p['instance'],'base'].get(k) for k in ['status','objective','bound','nodes','rc','killed'])} for a in ['base','cand']},'current_original_point_or_full_native_log_retained':False})
(T/'pairs.jsonl').write_text(''.join(json.dumps(p,sort_keys=True,allow_nan=False)+'\n' for p in P))
flat=[]
for p in P:
 f={'instance':p['instance'],'sense':p['reference']['objsense'],**p['csv']}
 for a in ['base','cand']:
  for k in ['wall','solver_time','cpu','rc','killed','raw_line']:f[a+'_'+k]=p[a].get(k)
 for k in ['finished_both','gain','loss','borderline','shifted_time_ratio','unshifted_time_ratio','wall_delta','report_speedup','report_slowdown','protocol_large_slowdown','node_delta','objective_change','bound_change']:f[k]=p.get(k)
 flat.append(f)
cols=list(dict.fromkeys(k for f in flat for k in f))
with (T/'complete.csv').open('w',newline='') as out:
 w=csv.DictWriter(out,fieldnames=cols);w.writeheader();w.writerows(flat)
for name,obj in [('summary-recalculated.json',calc),('metrics.json',metrics),('cache-identity.json',cache),('wrong-investigations.json',wrong),('exceptions-full.json',exceptions),('warnings-full.json',warnings),('tail-parser-reconstruction.json',tailparses),('workflow-progress.json',progress),('checks.json',checks)]:dump(Path('tables')/name,obj)
for name,selected in [('both-limit',lim),('borderline',[p for p in P if p['borderline']]),('all-wall-increases',[p for p in P if p['wall_delta']>0]),('all-wall-decreases',[p for p in P if p['wall_delta']<0]),('nonclock-changes',[p for p in P if p['nonclock_differences']]),('report-speedups',[p for p in P if p['report_speedup']]),('report-slowdowns',[p for p in P if p['report_slowdown']])]:dump(Path('tables')/(name+'.json'),selected)
dump(Path('tables/result.json'),{'checks':len(checks),'failures':[c for c in checks if not c['pass']],'pairs':len(P),'summary_exact':calc==summary,'no_solver_or_saved_program_execution':True})
print(json.dumps({'checks':len(checks),'failures':sum(not c['pass'] for c in checks),'metrics':metrics,'cache':cache},indent=2))
