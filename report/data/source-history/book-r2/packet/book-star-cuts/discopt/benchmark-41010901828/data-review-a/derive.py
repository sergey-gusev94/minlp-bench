import pathlib,json,csv,math,collections,hashlib,shutil,contextlib,io,zipfile,sys,datetime
O=pathlib.Path(__file__).resolve().parent
W=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
D=O.parent/'download/bench-41010901828'
def save(n,x): (O/n).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def read(p):return json.loads(pathlib.Path(p).read_text())
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def finite(v):
 try: x=float(v); return x if math.isfinite(x) else None
 except (TypeError,ValueError): return None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def cmp(b,c):
 if b is None or c is None:return int(b is None)-int(c is None)
 return 1 if c<b-tol(b) else -1 if c>b+tol(b) else 0
def classify(q,r):
 st=q.get('status'); k=q.get('killed'); s=-1 if r.get('objsense')=='max' else 1
 p,d=finite(r.get('primalbound')),finite(r.get('dualbound'));o,b=finite(q.get('objective')),finite(q.get('bound'))
 if st=='error' or (st is None and not k):return 'error'
 try: infeas=s*float(r.get('dualbound'))==math.inf
 except (TypeError,ValueError):infeas=False
 if (st=='infeasible' and p is not None) or (infeas and o is not None):return 'wrong'
 if p is not None and b is not None and s*b>s*p+tol(p):return 'wrong'
 if d is not None and o is not None and s*o<s*d-tol(d):return 'wrong'
 if st=='optimal':
  if p is None:return 'limit' if k else 'unverified'
  if o is None or s*o>s*p+tol(p):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if infeas else 'unverified'
 return 'limit'
def sgm(xs):return math.expm1(sum(math.log1p(v) for v in xs)/len(xs)) if xs else None
def mean(xs):return sum(xs)/len(xs) if xs else None
refs={r['name']:r for r in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),delimiter=';')}
rows=list(csv.DictReader(open(D/'instances.csv'))); names=[r['instance'] for r in rows]; csvs={r['instance']:r for r in rows}
raw=[json.loads(l) for l in (D/'results.jsonl').read_text().splitlines()]; rec={(r['name'],r['arm']):r for r in raw}
assert len(rec)==len(raw)==3218 and len(set(names))==len(names)==1609
full=[l.strip() for l in (O/'immutable/6').read_text().splitlines() if l.strip() and not l.startswith('#')];assert set(names)==set(full)
errors=[]; flagged=[]
for q in raw:
 n,a=q['name'],q['arm'];r=refs[n];q['class']=classify(q,r); c=csvs[n]
 expected={'class':q['class'],'status':q['status'],'time':round(q['wall'],2),'objective':q['objective'],'bound':q['bound'],'nodes':q['nodes'],'gap':round(gap(finite(q['objective']),finite(q['bound'])),6) if q['class']=='limit' else None}
 for f,v in expected.items():
  if c[a+'_'+f]!=('' if v is None else str(v)):errors.append((n,a,f,c[a+'_'+f],v))
 for f,k in [('primal','primalbound'),('dual','dualbound')]:
  if c['ref_'+f]!=r[k]:errors.append((n,f))
 if q['class'] in ('wrong','error','unverified') or q['status']=='infeasible':flagged.append({'name':n,'arm':a,'class':q['class'],'status':q['status'],'reference':r,'record':q})
assert not errors, errors[:3]
fin=lambda q:q['class'] in ('solved','unverified')
leads=(W/'book-star-cuts/discopt/release-87540072/raw-source-leads.txt').read_text().splitlines(); affected=(W/'book-star-cuts/discopt/release-87540072/affected.txt').read_text().splitlines()
assert len(leads)==41 and set(affected)==set(full)
def metrics(ns,rr=rec,rounded=False):
 counts={k:[sum(rr[n,a]['class']==k for n in ns) for a in ('base','cand')] for k in ('solved','unverified','limit','wrong','error')}
 both=[n for n in ns if all(fin(rr[n,a]) for a in ('base','cand'))]; gains=[n for n in ns if not fin(rr[n,'base']) and fin(rr[n,'cand'])]; losses=[n for n in ns if fin(rr[n,'base']) and not fin(rr[n,'cand'])]
 def t(n,a):return round(rr[n,a]['wall'],2) if rounded else rr[n,a]['wall']
 gm=[sgm([t(n,a) if fin(rr[n,a]) else 60 for n in ns]) for a in ('base','cand')];gm2=[sgm([t(n,a) for n in both]) for a in ('base','cand')]
 flips=[{'name':n,'kind':'gain' if n in gains else 'loss','borderline':any(fin(rr[n,a]) and t(n,a)>55 for a in ('base','cand')),'base':rr[n,'base'],'cand':rr[n,'cand']} for n in gains+losses]
 return dict(n=len(ns),classes=counts,finished=[sum(counts[c][i] for c in ('solved','unverified')) for i in (0,1)],both=len(both),gains=gains,losses=losses,net=len(gains)-len(losses),flips=flips,sgm=gm,ratio=gm[1]/gm[0],common_sgm=gm2,common_ratio=gm2[1]/gm2[0] if both else None)
M={k:metrics(ns,rounded=rounding) for k,ns,rounding in [('full_raw',names,False),('full_csv',names,True),('primary_csv',affected,True),('leads_raw',leads,False),('leads_csv',leads,True)]}
def quality(ns):
 qs=[]
 for n in ns:
  b,c=rec[n,'base'],rec[n,'cand']
  if b['class']!='limit' or c['class']!='limit':continue
  r=refs[n];s=-1 if r['objsense']=='max' else 1
  def v(q,k):x=finite(q.get(k));return s*x if x is not None else None
  bo,co,bb,cb=v(b,'objective'),v(c,'objective'),v(b,'bound'),v(c,'bound');p=finite(r['primalbound']);p=None if p is None else s*p
  neg=lambda x:None if x is None else -x
  q=dict(name=n,sense=r['objsense'],reference_primal=p,reference_dual=finite(r['dualbound']),base_objective=bo,cand_objective=co,base_bound=bb,cand_bound=cb,incumbent_change=cmp(bo,co),bound_change=cmp(neg(bb),neg(cb)),lost_incumbent=bo is not None and co is None,gained_incumbent=bo is None and co is not None,lost_bound=bb is not None and cb is None,gained_bound=bb is None and cb is not None)
  for k,x,y,z in [('final',bo,co,None),('primal',bo,co,p),('dual',bb,cb,p)]:
   q[k+'_gaps']=[gap(bo,bb),gap(co,cb)] if k=='final' else [gap(x,z),gap(y,z)] if p is not None else [None,None]
   q[k+'_worse_exact']=q[k+'_gaps'][0] is not None and q[k+'_gaps'][1]>q[k+'_gaps'][0]
  q['adverse_scalar']=q['incumbent_change']==-1 or q['bound_change']==-1
  q['adverse_any']=q['adverse_scalar'] or any(q[k+'_worse_exact'] for k in ('final','primal','dual'))
  qs.append(q)
 known=[q for q in qs if q['reference_primal'] is not None]
 stats={'instances':len(qs),'with_reference':len(known),'incumbents':[sum(q[a+'_objective'] is not None for q in qs) for a in ('base','cand')], 'bounds':[sum(q[a+'_bound'] is not None for q in qs) for a in ('base','cand')]}
 for k in ('incumbent','bound'):
  vals=[q[k+'_change'] for q in qs if q['base_'+('objective' if k=='incumbent' else k)] is not None or q['cand_'+('objective' if k=='incumbent' else k)] is not None]
  stats[k+'_change']={key:vals.count(v) for key,v in [('better',1),('worse',-1),('same',0)]};stats[k+'_change']['missing']=len(qs)-len(vals)
 for k in ('final','primal','dual'):
  stats[k+'_gap']=[mean([q[k+'_gaps'][i] for q in qs if q[k+'_gaps'][i] is not None]) for i in (0,1)];stats[k+'_worse_exact']=sum(q[k+'_worse_exact'] for q in qs)
 for k in ('lost_incumbent','gained_incumbent','lost_bound','gained_bound','adverse_scalar','adverse_any'):stats[k]=sum(q[k] for q in qs)
 return stats,qs
Q,qs=quality(names);QL,ql=quality(leads)
save('quality-all.json',qs);save('quality-adverse.json',[q for q in qs if q['adverse_any']]);save('quality-leads.json',ql)
slow={}
for rounding in (False,True):
 ns=[n for n in names if (round(rec[n,'cand']['wall'],2) if rounding else rec[n,'cand']['wall'])>2*(round(rec[n,'base']['wall'],2) if rounding else rec[n,'base']['wall']) and (round(rec[n,'cand']['wall'],2) if rounding else rec[n,'cand']['wall'])-(round(rec[n,'base']['wall'],2) if rounding else rec[n,'base']['wall'])>5]
 slow['csv' if rounding else 'raw']=[dict(name=n,base=rec[n,'base'],cand=rec[n,'cand'],delta=rec[n,'cand']['wall']-rec[n,'base']['wall'],ratio=rec[n,'cand']['wall']/rec[n,'base']['wall']) for n in ns]
save('losses-and-slowdowns.json',dict(losses=M['full_raw']['flips'],strict_slowdowns=slow))
cost={};costrows=[]
for a in ('base','cand'):
 rr=[rec[n,a] for n in names]
 c=dict(wall_sum=sum(q['wall'] for q in rr),status=dict(collections.Counter(str(q['status']) for q in rr)),rc=dict(collections.Counter(str(q['rc']) for q in rr)),cpu=dict(collections.Counter(str(q['cpu']) for q in rr)),version=dict(collections.Counter(str(q.get('discopt_version')) for q in rr)),milp_concurrent_cross=dict(collections.Counter(str(q.get('milp_concurrent_cross')) for q in rr)),killed=[q for q in rr if q['killed']],unknown_status=[q for q in rr if q['status'] not in ('optimal','infeasible','feasible','time_limit')],process_anomalies=[q for q in rr if q['rc']!=0 or q['killed'] or q.get('error') or q['status'] is None])
 for k in ('load_time','solver_time'):
  xx=[q[k] for q in rr if finite(q.get(k)) is not None];c[k]=dict(available=len(xx),missing=len(rr)-len(xx),sum=sum(xx),mean=mean(xx))
 residual=[q['wall']-q['load_time']-q['solver_time'] for q in rr if finite(q.get('load_time')) is not None and finite(q.get('solver_time')) is not None];c['residual']=dict(available=len(residual),sum=sum(residual),mean=mean(residual),min=min(residual),max=max(residual))
 for t in (60,120):c['wall_over_'+str(t)]=[{'name':q['name'],'wall':q['wall'],'class':q['class'],'status':q['status']} for q in rr if q['wall']>t]
 c['finished_over60']=[q for q in rr if q['wall']>60 and fin(q)]
 cost[a]=c
for n in names:
 b,c=rec[n,'base'],rec[n,'cand'];x={'name':n,'base':b,'cand':c,'wall_delta':c['wall']-b['wall']}
 for k in ('load_time','solver_time'):x[k+'_delta']=c[k]-b[k] if finite(c.get(k)) is not None and finite(b.get(k)) is not None else None
 x['residual_delta']=x['wall_delta']-x['load_time_delta']-x['solver_time_delta'] if x['load_time_delta'] is not None and x['solver_time_delta'] is not None else None
 costrows.append(x)
save('cost-all.json',costrows);save('process-cost.json',cost);save('largest-wall-deltas.json',sorted(costrows,key=lambda x:x['wall_delta'],reverse=True)[:30])
# Actual BASE origin: full objects, serialized lines, and all base/reference CSV cells.
origin=pathlib.Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')
base_lines=lambda p:[l for l in (p/'results.jsonl').read_text().splitlines(keepends=True) if json.loads(l)['arm']=='base']
b1,b2=base_lines(D),base_lines(origin);assert b1==b2
ors={r['instance']:r for r in csv.DictReader(open(origin/'instances.csv'))};assert set(ors)==set(names)
assert all(v==ors[n][k] for n,c in csvs.items() for k,v in c.items() if k.startswith('base_') or k.startswith('ref_'))
run=read(D/'run.json');orr=read(origin/'run.json');fields=['solver','set','time_limit','memory_mb','workers','cpus','host','results_recipe'];assert all(run[k]==orr[k] for k in fields);assert not orr['base_reused_from'] and run['arms']['base']['sha']==orr['arms']['base']['sha'] and run['arms']['base']['opts']==orr['arms']['base']['opts']=={}
basecheck=dict(serialized_lines_identical=True,objects_identical=True,count=len(b1),base_reference_csv_identical=True,origin_run=orr,key_fields={k:run[k] for k in fields},origin_finish_matches=orr['finished']==run['base_reused_from']['measured'])
# Historical context is CSV only; do not invent raw observations.
H=R/'report/data/discopt-baseline/40441271447'; hs=list(csv.DictReader(open(H/'instances.csv')));hrec={}
for h in hs:
 for a in ('base','cand'):hrec[h['instance'],a]={'class':h[a+'_class'],'wall':float(h[a+'_time'])}
assert {h['instance'] for h in hs}==set(names)
historical=dict(run=read(H/'run.json'),full_csv=metrics(names,hrec,True),leads_csv=metrics(leads,hrec,True),individual_leads=[r for r in hs if r['instance'] in leads],available_files=sorted(p.name for p in H.iterdir() if p.is_file()))
save('historical-self.json',historical);save('source-lead-rows.json',[{'csv':csvs[n],'base_raw':rec[n,'base'],'cand_raw':rec[n,'cand']} for n in leads])
# Check census against the pinned original NL archive without parser/native imports.
census=read(W/'book-star-cuts/discopt/release-87540072/structural-census.json');assert set(r['name'] for r in census['rows'])==set(names)
z=zipfile.ZipFile('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip'); zm={pathlib.Path(p).stem:p for p in z.namelist() if p.endswith('.nl')};bad=[]
for r in census['rows']:
 bb=z.read(zm[r['name']]);
 if hashlib.sha256(bb).hexdigest()!=r['input_sha256'] or len(bb)!=r['bytes']:bad.append(r['name'])
assert not bad
structure=dict(rows=len(census['rows']),scanned=sum('scan_refusal' not in r and 'scan_error' not in r for r in census['rows']),refused=sum('scan_refusal' in r for r in census['rows']),errors=sum('scan_error' in r for r in census['rows']),leads=len(leads),all_source_hashes_verified=True,leads_from_centers=sorted(r['name'] for r in census['rows'] if r.get('raw_centers'))==sorted(leads),declared_hashes={f:sha(W/'book-star-cuts/discopt/release-87540072'/f) for f in ['affected.txt','raw-source-leads.txt']})
# Independent calculations sealed before consulting either author calculator.
save('independent-results.json',dict(derived_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),author_analysis_read=False,all_raw_csv_cells_match=True,metrics=M,quality=Q,quality_leads=QL,base_origin=basecheck,structure=structure,wrong_error_flags=[q for q in flagged if q['class'] in ('wrong','error')]))
save('classification-special.json',flagged)
# Reproduce complete measured reporting, using immutable measured module only.
mod={'__file__':str(O/'immutable/0'),'__name__':'pinned_bench'};exec(compile((O/'immutable/0').read_text(),str(O/'immutable/0'),'exec'),mod);mod['DATA']=pathlib.Path('/home/sgusev/minlp-bench-data/minlplib')
regen=O/'pinned-regeneration';regen.mkdir(exist_ok=True)
for f in ['run.json','results.jsonl']:shutil.copyfile(D/f,regen/f)
with contextlib.redirect_stdout(io.StringIO()):mod['report'](regen)
regencheck={f:dict(byte_equal=(D/f).read_bytes()==(regen/f).read_bytes(),original=sha(D/f),regenerated=sha(regen/f)) for f in ['instances.csv','summary.json','report.md']};save('regeneration.json',regencheck);assert all(q['byte_equal'] for q in regencheck.values())
print(json.dumps(dict(metrics={k:{kk:vv for kk,vv in v.items() if kk!='flips'} for k,v in M.items()},quality=Q,quality_leads=QL,slowdowns={k:[x['name'] for x in v] for k,v in slow.items()},cost={a:{k:v for k,v in c.items() if k not in ('killed','unknown_status','process_anomalies','wall_over_60','wall_over_120','finished_over60')} for a,c in cost.items()},structure=structure,regeneration=regencheck),indent=2))
