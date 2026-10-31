from pathlib import Path
import csv,json,math,re,hashlib,collections
O=Path(__file__).parent;P=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-allocation-correction-41167673425'); I=P/'intake';N=P/'41167673425';R=P.parents[2]
def load(p):return json.loads(p.read_text())
def save(n,x):
 with (O/n).open('x') as f:json.dump(x,f,indent=2,allow_nan=False);f.write('\n')
def num(x):
 try:v=float(x)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def comparison(b,c):
 if b is None and c is None:return 'missing'
 if b is None:return 'better'
 if c is None:return 'worse'
 return 'better' if c<b-tol(b) else 'worse' if c>b+tol(b) else 'same'
def sgm(ts):return math.exp(sum(math.log(t+1) for t in ts)/len(ts))-1
def classify(r,ref):
 st=r['status'];pb=num(ref['primalbound']);db=num(ref['dualbound']);o=num(r['objective']);b=num(r['bound']);sgn=-1 if ref['objsense']=='max' else 1
 if st=='error' or st is None and not r['killed']:return 'error',[]
 infeasible=sgn*float(ref['dualbound'] or 'nan')==math.inf
 reasons=[]
 if st=='infeasible' and pb is not None:reasons.append('infeasible_with_reference_point')
 if infeasible and o is not None:reasons.append('incumbent_on_reference_infeasible')
 if pb is not None and b is not None and sgn*(b-pb)>tol(pb):reasons.append('bound_beyond_reference_primal')
 if db is not None and o is not None and sgn*(db-o)>tol(db):reasons.append('objective_beyond_reference_dual')
 if st=='optimal' and pb is not None and (o is None or sgn*(o-pb)>tol(pb)):reasons.append('optimal_objective_worse_than_reference_primal')
 if reasons:return 'wrong',reasons
 if st=='optimal':return ('limit' if r['killed'] else 'solved' if pb is not None else 'unverified'),[]
 if st=='infeasible':return ('limit' if r['killed'] else 'solved' if infeasible else 'unverified'),[]
 return 'limit',[]
checks=[]
def check(name,truth,detail=None):checks.append({'name':name,'pass':bool(truth),'detail':detail if not truth else None})
rawlines=(N/'results.jsonl').read_text().splitlines(); recs=[json.loads(l) for l in rawlines];raw={(r['name'],r['arm']):r for r in recs};lineidx={(r['name'],r['arm']):i+1 for i,r in enumerate(recs)}
rows=list(csv.DictReader((N/'instances.csv').open()));by={r['instance']:r for r in rows}
refs={r['name']:r for r in csv.DictReader((I/'inputs/reference/instancedata.csv').open(),delimiter=';')}
names=sorted(by); requested=(I/'inputs/harness/sets/full.txt').read_text().split();check('1609 unique requested and CSV names',len(names)==len(set(names))==len(rows)==len(set(requested))==1609 and set(names)==set(requested));check('3218 unique raw arm keys',len(raw)==len(recs)==3218 and set(raw)=={(n,a) for n in names for a in ['base','cand']})
classes={};reasons={};pairs=[];q=[];wrong=[];exceptions=[];changes=[]
for n in names:
 ref=refs[n];row=by[n];sgn=-1 if ref['objsense']=='max' else 1
 for fld,k in [('ref_primal','primalbound'),('ref_dual','dualbound')]:check(n+':'+fld,row[fld]==ref[k],[row[fld],ref[k]])
 for a in ['base','cand']:
  r=raw[n,a];cl,rs=classify(r,ref);classes[n,a]=cl;reasons[n,a]=rs
  values={'class':cl,'status':r['status'] or '', 'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'gap':round(gap(num(r['objective']),num(r['bound'])),6) if cl=='limit' else None,'nodes':r['nodes']}
  for fld,exp in values.items():
   val=row[a+'_'+fld]; actual=val if isinstance(exp,str) else num(val)
   check(n+':'+a+':'+fld,actual==exp,[actual,exp])
  if cl in ['wrong','error'] or r['killed']:exceptions.append({'name':n,'arm':a,'class':cl,'reasons':rs,'raw_line':lineidx[n,a],'raw':r,'reference':{'sense':ref['objsense'],'primal':ref['primalbound'],'dual':ref['dualbound']}})
 b=raw[n,'base'];c=raw[n,'cand'];tb=b['wall'];tc=c['wall'];delta=tc-tb
 changed={k:[b.get(k),c.get(k)] for k in set(b)|set(c) if k not in ('wall','arm','solver_time') and b.get(k)!=c.get(k)}
 if changed:changes.append({'name':n,'fields':changed})
 pr={'name':n,'base_raw_line':lineidx[n,'base'],'cand_raw_line':lineidx[n,'cand'],'sense':ref['objsense'],'reference_primal':num(ref['primalbound']),'reference_dual':num(ref['dualbound']),'base_class':classes[n,'base'],'cand_class':classes[n,'cand'],'base_wall':tb,'cand_wall':tc,'base_csv_wall':float(row['base_time']),'cand_csv_wall':float(row['cand_time']),'delta':delta,'unshifted_ratio':tc/tb,'shifted_ratio':(tc+1)/(tb+1),'csv_shifted_ratio':(float(row['cand_time'])+1)/(float(row['base_time'])+1),'margins':{'base55':tb-55,'cand55':tc-55,'shifted0.9':(tc+1)/(tb+1)-.9,'shifted1.1':(tc+1)/(tb+1)-1.1,'over2x_seconds':tc-2*tb,'over5s':delta-5,'csv_over2x_seconds':float(row['cand_time'])-2*float(row['base_time']),'csv_over5s':float(row['cand_time'])-float(row['base_time'])-5}}
 pairs.append(pr)
 if classes[n,'base']==classes[n,'cand']=='limit':
  vals={a:{k:(None if num(raw[n,a][k]) is None else sgn*num(raw[n,a][k])) for k in ['objective','bound']} for a in ['base','cand']}
  pref=num(ref['primalbound']);pref=None if pref is None else pref*sgn
  quality={'name':n,'sense':ref['objsense'],'reference_primal_original':num(ref['primalbound']),'reference_primal_normalized':pref,'original':{a:{k:raw[n,a][k] for k in ['objective','bound']} for a in ['base','cand']},'normalized':vals}
  quality['incumbent_change']=comparison(vals['base']['objective'],vals['cand']['objective'])
  quality['bound_change']=comparison(None if vals['base']['bound'] is None else -vals['base']['bound'],None if vals['cand']['bound'] is None else -vals['cand']['bound'])
  quality['gaps']={a:{'final':gap(vals[a]['objective'],vals[a]['bound']),'primal':gap(vals[a]['objective'],pref) if pref is not None else None,'dual':gap(vals[a]['bound'],pref) if pref is not None else None} for a in ['base','cand']}
  quality['tolerance_margins']={}
  for fld in ['objective','bound']:
   bv=vals['base'][fld];cv=vals['cand'][fld]
   quality['tolerance_margins'][fld]=None if bv is None or cv is None else {'delta':cv-bv,'base_tolerance':tol(bv),'absolute_delta_minus_tolerance':abs(cv-bv)-tol(bv)}
  q.append(quality)
 if classes[n,'base']=='wrong':
  pb=num(ref['primalbound']);db=num(ref['dualbound']);o=b['objective'];bound=b['bound']
  wrong.append({'name':n,'sense':ref['objsense'],'reasons':reasons[n,'base'],'base':b,'cand':c,'primal':pb,'dual':db,'bound_minus_primal':sgn*(bound-pb),'primal_tolerance':tol(pb),'bound_primal_violation_margin':sgn*(bound-pb)-tol(pb),'dual_minus_objective':sgn*(db-o),'dual_tolerance':tol(db),'dual_objective_violation_margin':sgn*(db-o)-tol(db)})
finished=[n for n in names if classes[n,'base'] in ('solved','unverified') and classes[n,'cand'] in ('solved','unverified')];limits=[v['name'] for v in q];known=[v for v in q if v['reference_primal_normalized'] is not None]
check('finished nonclock contract',all(all(raw[n,'base'].get(k)==raw[n,'cand'].get(k) for k in ('status','objective','bound','nodes','rc','killed')) for n in finished))
counts={cl:[sum(classes[n,a]==cl for n in names) for a in ['base','cand']] for cl in ('solved','unverified','limit','wrong','error')}
metrics={'classes':counts,'finished_count':len(finished),'finished_status':dict(collections.Counter(raw[n,'base']['status'] for n in finished)),'class_changes':[n for n in names if classes[n,'base']!=classes[n,'cand']],'wall_direction':dict(collections.Counter('increase' if v['delta']>0 else 'decrease' if v['delta']<0 else 'equal' for v in pairs)),'wall_sums':[sum(raw[n,a]['wall'] for n in names) for a in ['base','cand']],'timing':{}}
for clock in ['raw','csv']:
 for cohort,ns in [('full',names),('finished',finished)]:
  means=[sgm([raw[n,a]['wall'] if clock=='raw' else float(by[n][a+'_time']) for n in ns]) if cohort=='finished' else sgm([(raw[n,a]['wall'] if clock=='raw' else float(by[n][a+'_time'])) if classes[n,a] in ('solved','unverified') else 60. for n in ns]) for a in ['base','cand']]
  metrics['timing'][cohort+'_'+clock]={'n':len(ns),'base':means[0],'cand':means[1],'ratio':means[1]/means[0]}
metrics['raw_minus_csv']={cohort:{k:metrics['timing'][cohort+'_raw'][k]-metrics['timing'][cohort+'_csv'][k] for k in ('base','cand','ratio')} for cohort in ('full','finished')}
metrics['killed']=[sum(bool(raw[n,a]['killed']) for n in names) for a in ['base','cand']]
metrics['nodes']=dict(collections.Counter('missing' if raw[n,'base']['nodes'] is None or raw[n,'cand']['nodes'] is None else 'equal' if raw[n,'base']['nodes']==raw[n,'cand']['nodes'] else 'lower' if raw[n,'cand']['nodes']<raw[n,'base']['nodes'] else 'higher' for n in names))
metrics['limit_walls_over60']=[sum(raw[n,a]['wall']>60 for n in limits) for a in ['base','cand']]
quality={'instances':len(q),'with_reference':len(known),'incumbents':[sum(v['normalized'][a]['objective'] is not None for v in q) for a in ['base','cand']]}
for key,field,pop in [('final_gap','final',q),('primal_gap','primal',known),('dual_gap','dual',known)]:quality[key]=[sum(v['gaps'][a][field] for v in pop)/len(pop) for a in ['base','cand']]
for key in ['incumbent_change','bound_change']:quality[key]={k:sum(v[key]==k for v in q) for k in ['better','worse','same','missing']}
summary={'names':len(names),'wrong':[n for n in names if 'wrong' in (classes[n,'base'],classes[n,'cand'])],'gained':[n for n in names if classes[n,'cand'] in ('solved','unverified') and classes[n,'base'] not in ('solved','unverified')],'lost':[n for n in names if classes[n,'base'] in ('solved','unverified') and classes[n,'cand'] not in ('solved','unverified')],'classes':counts,'killed':metrics['killed'],'sgm':[metrics['timing']['full_raw'][k] for k in ('base','cand')],'limits':quality}
# Floating sum order is exactly name-sorted as in the frozen report.
check('entire reconstructed summary',summary==load(N/'summary.json'),{'own':summary,'published':load(N/'summary.json')})
report=(N/'report.md').read_text(); reportrows=[l.split('|')[1:-1] for l in report.splitlines() if l.startswith('| ') and len(l.split('|'))==9]
for n in names:
 row=by[n]; exp='| '+ ' | '.join([n,row['base_class'],row['cand_class'],str(float(row['base_time'])),str(float(row['cand_time'])),str(num(row['base_objective'])),str(num(row['cand_objective']))])+' |'
 check(n+':run report row',exp in report)
ranked=sorted(pairs,key=lambda v:v['shifted_ratio']);fp=[v for v in ranked if v['name'] in set(finished)]
thresholds={'all_shifted_ranking':ranked,'finished_shifted_ranking':fp,'finished_speedups_below0.9':[v for v in fp if v['shifted_ratio']<.9],'finished_slowdowns_above1.1':[v for v in reversed(fp) if v['shifted_ratio']>1.1],'finished_csv_above1.1':[v for v in sorted(fp,key=lambda v:-v['csv_shifted_ratio']) if v['csv_shifted_ratio']>1.1],'finished_after55':[v for v in pairs if v['name'] in set(finished) and max(v['base_wall'],v['cand_wall'])>55],'all_over2x':[v for v in pairs if v['cand_wall']>2*v['base_wall']],'all_over5s':[v for v in pairs if v['delta']>5],'all_over2x_and5s':[v for v in pairs if v['cand_wall']>2*v['base_wall'] and v['delta']>5],'all_over60':[v for v in pairs if max(v['base_wall'],v['cand_wall'])>60],'all_by_cost_increase':sorted(pairs,key=lambda v:-v['delta']),'closest_boundaries':{key:sorted(pairs,key=lambda v:abs(v['margins'][key]))[:20] for key in pairs[0]['margins']}}
# BASE is one measured old-source sample, not an additional run.
oldlines=(I/'inputs/AB5-self/results.jsonl').read_text().splitlines();old=[json.loads(l) for l in oldlines]; ob={r['name']:r for r in old if r['arm']=='base'};blines=[l for l in rawlines if json.loads(l)['arm']=='base'];oldblines=[l for l in oldlines if json.loads(l)['arm']=='base']
canonical=json.dumps([raw[n,'base'] for n in names],sort_keys=True,separators=(',',':'),allow_nan=False).encode(); sha=lambda x:hashlib.sha256(x).hexdigest();ownbase=load(I/'inputs/AB5-authority/authority/52f64e9fcc81c046-actual-own-BASE-reference-v1.json');run=load(N/'run.json');oldrun=load(I/'inputs/AB5-self/run.json')
check('all exact ordered BASE lines with old own BASE',blines==oldblines);check('canonical BASE own descriptor',sha(canonical)==ownbase['BASE_canonical_raw_objects_sha256']);check('ordered newline BASE own descriptor',sha(('\n'.join(blines)+'\n').encode())==ownbase['BASE_exact_original_order_lines_with_final_newline_sha256'])
for key in ownbase['profile']:check('BASE profile '+key,run[key]==ownbase['profile'][key])
check('BASE exact reuse role',run['base_reused_from']=={'run':oldrun['dir'],'measured':oldrun['finished']} and oldrun['base_reused_from'] is None)
cachekey={'solver':run['solver'],'sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':run['arms']['base']['opts'],'instances':names,'time_limit':run['time_limit'],'workers':run['workers'],'memory_mb':run['memory_mb'],'cpus':run['cpus'],'host':run['host'],'parse':2}
cache={'key':cachekey,'key_hash':sha(json.dumps(cachekey,sort_keys=True).encode())[:16],'base_canonical_sha256':sha(canonical),'base_orderedlines_sha256':sha(('\n'.join(blines)+'\n').encode()),'exact_objects':all(raw[n,'base']==ob[n] for n in names),'raw_old_self':{},'finished_nonclock_identity':True}
for a in ['base','cand']:
 rr={r['name']:r for r in old if r['arm']==a};cache['raw_old_self'][a]=sgm([rr[n]['wall'] if classify(rr[n],refs[n])[0] in ('solved','unverified') else 60. for n in names])
cache['raw_old_self']['ratio']=cache['raw_old_self']['cand']/cache['raw_old_self']['base']
# Independently reparse retained tails without importing the frozen parser.
def tail_parse(text):
 def val(s):
  v=num(s);return v if v is not None and abs(v)<1e20 else None
 def labeled(label):
  m=re.search(r'^'+label+r'\s*:\s*([-+]?[\d.]+(?:e[-+]?\d+)?|[-+]?infinity)',text,re.M|re.I);return val(m[1]) if m else None
 sm=re.search(r'^SCIP Status\s*:\s*.*\[(.*)\]',text,re.M); status=None
 if sm:
  s=sm[1];status={'optimal solution found':'optimal','infeasible':'infeasible','unbounded':'unbounded','infeasible or unbounded':'inf_or_unbd','time limit reached':'time_limit','memory limit reached':'memory_limit'}.get(s,s)
 d={'status':status,'objective':labeled('Primal Bound'),'bound':labeled('Dual Bound'),'nodes':labeled('Solving Nodes'),'solver_time':labeled(r'Solving Time \(sec\)')}
 if status is None:
  hdr=None;last=None
  for line in text.split('\n')[:-1]:
   cells=[s.strip() for s in line.split('|')]
   if 'primalbound' in cells and 'dualbound' in cells:hdr=cells
   elif hdr and len(cells)==len(hdr):last=(cells[hdr.index('primalbound')],cells[hdr.index('dualbound')])
  if last:d['objective'],d['bound']=map(val,last)
 return d
tails=[]
for r in recs:
 if 'output_tail' not in r:continue
 parsed=tail_parse(r['output_tail']);check('tail reparse '+r['name']+':'+r['arm'],all(r.get(k)==v for k,v in parsed.items()),{'parsed':parsed,'raw':r})
 diagnostic=[{'tail_line':j+1,'text':l} for j,l in enumerate(r['output_tail'].splitlines()) if re.search(r'error|warning|violation|infeasible|unsupported|numerical',l,re.I)]
 prev=ob[r['name']];tails.append({'name':r['name'],'arm':r['arm'],'raw_line':lineidx[r['name'],r['arm']],'length':len(r['output_tail']),'tail':r['output_tail'],'parsed':parsed,'diagnostics':diagnostic,'equals_old_base_tail':r['output_tail']==prev.get('output_tail'),'old_base_tail_available':'output_tail' in prev})
metrics['quality']=quality;metrics['tail_count']=len(tails);metrics['diagnostic_frames']=sum(bool(t['diagnostics']) for t in tails);metrics['diagnostic_lines']=sum(len(t['diagnostics']) for t in tails)
for name,value in [('pairs.json',pairs),('quality-all800.json',q),('exceptions.json',exceptions),('wrong-arithmetic.json',wrong),('nonclock-changes.json',changes),('thresholds-and-rankings.json',thresholds),('metrics.json',metrics),('summary-reconstructed.json',summary),('cache-and-lineage.json',cache),('tails-and-diagnostics.json',tails),('arithmetic-checks.json',checks)]:save(name,value)
print(json.dumps({'checks':len(checks),'failures':[c for c in checks if not c['pass']],'metrics':metrics,'threshold_counts':{k:len(v) for k,v in thresholds.items()},'cache':cache},indent=2))
