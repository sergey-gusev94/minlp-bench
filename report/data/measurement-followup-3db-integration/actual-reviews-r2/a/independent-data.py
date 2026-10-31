from pathlib import Path
from fractions import Fraction as Q
from collections import Counter,defaultdict
import json,math,csv,hashlib,gzip,xml.etree.ElementTree as ET
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent
h=lambda b:hashlib.sha256(b).hexdigest()
def req(c,m):
 if not c:raise ValueError(m)
def num(v):
 try:x=float(v);return x if math.isfinite(x) else None
 except (ValueError,TypeError):return None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
ref={r['name']:r for r in csv.DictReader((R/'report/data/scip-shared-scalar-graphs/41048856763/evidence/intake/reference/instancedata.csv').open(),delimiter=';')}
def classify(r,f):
 st=r.get('status');k=r.get('killed',False);sg=-1 if f['objsense']=='max' else 1
 if st=='error' or st is None and not k:return 'error'
 pb,db,obj,bnd=map(num,[f['primalbound'],f['dualbound'],r.get('objective'),r.get('bound')])
 infeas=f['dualbound']!='' and sg*float(f['dualbound'])==math.inf
 if st=='infeasible' and pb is not None or infeas and obj is not None:return 'wrong'
 if pb is not None and bnd is not None and sg*bnd>sg*pb+tol(pb):return 'wrong'
 if db is not None and obj is not None and sg*obj<sg*db-tol(db):return 'wrong'
 if st=='optimal':
  if pb is None:return 'limit' if k else 'unverified'
  if obj is None or sg*obj>sg*pb+tol(pb):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if infeas else 'unverified'
 return 'limit'
def direction(b,c,sg):
 if b is None or c is None:return (b is None)-(c is None)
 return 1 if sg*c<sg*b-tol(b) else -1 if sg*c>sg*b+tol(b) else 0
finished={'solved','unverified'}
results={}
for name in ['discopt-onehot-transport-floor/41036228871','scip-shared-scalar-graphs/41048856763']:
 p=R/'report/data'/name; rows=list(csv.DictReader((p/'instances.csv').open()));raw=[json.loads(s) for s in (p/'results.jsonl').read_text().splitlines()];rawmap={(r['name'],r['arm']):r for r in raw};req(len(raw)==len(rawmap)==3218,'raw unique');req(len(rows)==1609,'csv count')
 classes=Counter(); qual=Counter();union=[];adverse=[];jcadverse={};loss=[];gains=[];strict=[];wall5=[]
 for row in rows:
  n=row['instance'];req(row['ref_primal']==ref[n]['primalbound'] and row['ref_dual']==ref[n]['dualbound'],'both reference cells');sg=-1 if ref[n]['objsense']=='max' else 1;b,c=(rawmap[n,a] for a in ('base','cand'))
  for a,rr in [('base',b),('cand',c)]:
   cl=classify(rr,ref[n]);req(cl==row[a+'_class'],f'class:{n}/{a}');classes[a,cl]+=1
   req((rr.get('status') or '')==row[a+'_status'],f'status:{n}/{a}')
   req(float(row[a+'_time'])==round(rr['wall'],2),f'time:{n}/{a}')
   aa,bb=num(rr.get('objective')),num(rr.get('bound'))
   gg=1.0 if aa is None or bb is None else 0.0 if abs(aa-bb)<=tol(bb) else 1.0 if aa*bb<0 else abs(aa-bb)/max(abs(aa),abs(bb))
   req(num(row[a+'_gap'])==(round(gg,6) if cl=='limit' else None),f'gap:{n}/{a}')
   for k in ['objective','bound','nodes']:req(num(row[a+'_'+k])==num(rr.get(k)),f'raw/csv {n}:{k}')
  bf=row['base_class'] in finished;cf=row['cand_class'] in finished
  if bf and not cf:loss.append(n)
  if cf and not bf:gains.append(n)
  dt=c['wall']-b['wall']
  if Q(str(c['wall']))>2*Q(str(b['wall'])) and Q(str(dt))>5:strict.append(n)
  if dt>5:wall5.append(n)
  dirs={k:direction(num(b.get(k)),num(c.get(k)),sg*(1 if k=='objective' else -1)) for k in ('objective','bound')}
  if row['base_class']==row['cand_class']=='limit':
   for k,d in dirs.items():qual[k,str(d)]+=1
   if any(dirs.values()):union.append(n)
   if -1 in dirs.values():adverse.append(n)
  rs=[]
  if bf and not cf:rs.append('lost_finish')
  if dt>5:rs.append('uncapped_raw_wall_increase_over5s')
  if 'limit' in [row['base_class'],row['cand_class']]:
   if dirs['objective']==-1:rs.append('final_limit_incumbent_worse')
   if dirs['bound']==-1:rs.append('final_limit_bound_worse')
  if num(b.get('nodes')) is not None and num(c.get('nodes')) is not None and c['nodes']>b['nodes']:rs.append('nodes_increase')
  if b.get('status')!=c.get('status'):rs.append('status_change_requires_review')
  if c.get('killed') and not b.get('killed'):rs.append('new_hard_kill')
  if row['cand_class']=='wrong':rs.append('candidate_wrong')
  if row['cand_class']=='error':rs.append('candidate_error')
  if any(rr.get('rc',0)!=0 or rr.get('killed') or rr.get('status') in [None,'error'] for rr in [b,c]):rs.append('process_risk_in_either_arm')
  if rs:jcadverse[n]=sorted(rs)
 def ratio(sub):
  gm=[]
  for a in ['base','cand']:
   gm.append(math.exp(math.fsum(math.log1p(float(r[a+'_time']) if r[a+'_class'] in finished else 60) for r in sub)/len(sub))-1)
  return gm+[gm[1]/gm[0]]
 if name.startswith('scip'):
  cohort={x.removesuffix('.nl') for x in (p/'evidence/intake/prospective9.txt').read_text().split()}
  expected=json.loads((p/'evidence/analysis/all-adverse-union.json').read_text());print('adverse keys',expected[0].keys())
  e={v.get('name',v.get('instance')): sorted(v['reasons']) for v in expected};req(e==jcadverse,'all 331 names/reasons')
 else:cohort={s.removesuffix('.nl') for s in (R/'report/data/discopt-im02-local-pilot/packet/affected.txt').read_text().split()}
 results[name]={'raw_reference_CSV_cells_checked':25744,'classes':{f'{a}/{k}':v for (a,k),v in classes.items()},'full_sgm':ratio(rows),'cohort_count':len(cohort),'cohort_sgm':ratio([r for r in rows if r['instance'] in cohort]),'loss':loss,'gains':gains,'paired_quality':{f'{k}/{d}':v for (k,d),v in qual.items()},'directional_union':len(union),'adverse_directional_union':len(adverse),'strict_slowdowns':strict,'raw_wall5':wall5,'all_adverse_reason_count':len(jcadverse),'kill_count':dict(Counter(r['arm'] for r in raw if r.get('killed')))}
(O/'independent-data.json').write_text(json.dumps(results,indent=2));print(json.dumps(results,indent=2))
