from pathlib import Path
from fractions import Fraction as Q
import csv,json,math,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-shared-scalar-graphs/41048856763');A=Path(__file__).resolve().parent
ref={e['name']:e for e in csv.DictReader((R/'evidence/intake/reference/instancedata.csv').open(),delimiter=';')};raw=[json.loads(s) for s in (R/'results.jsonl').read_text().splitlines()];csvrows=list(csv.DictReader((R/'instances.csv').open()));names=[e['instance'] for e in csvrows];assert len(raw)==3218 and len(names)==len(set(names))==1609
pairs={n:{} for n in names}
for e in raw:assert e['arm'] not in pairs[e['name']];pairs[e['name']][e['arm']]=e
pinned=set((R/'evidence/intake/harness/255831890a6a446257916e8f9e2df039976a9456/sets/full.txt').read_text().split());assert pinned==set(names)
def num(v):
 try:x=float(v);return x if math.isfinite(x) else None
 except (TypeError,ValueError):return None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def cls(e,r):
 st=e.get('status');k=e['killed'];sgn=-1 if r['objsense']=='max' else 1;p=num(r['primalbound']);d=num(r['dualbound']);o=num(e.get('objective'));b=num(e.get('bound'))
 if st=='error' or (st is None and not k):return 'error'
 try:infeas=sgn*float(r['dualbound'])==math.inf
 except (ValueError,TypeError):infeas=False
 if (st=='infeasible' and p is not None) or (infeas and o is not None) or (p is not None and b is not None and sgn*b>sgn*p+tol(p)) or (d is not None and o is not None and sgn*o<sgn*d-tol(d)):return 'wrong'
 if st=='optimal':
  if p is None:return 'limit' if k else 'unverified'
  if o is None or sgn*o>sgn*p+tol(p):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if infeas else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def direction(b,c,sgn):
 b=num(b);c=num(c)
 if b is None and c is None:return 'missing'
 if b is None:return 'better'
 if c is None:return 'worse'
 return 'better' if sgn*c<sgn*b-tol(b) else 'worse' if sgn*c>sgn*b+tol(b) else 'same'
classes={};fieldchecks=0
for row in csvrows:
 n=row['instance'];r=ref[n];assert row['ref_primal']==r['primalbound'] and row['ref_dual']==r['dualbound'];fieldchecks+=2;classes[n]={}
 for arm in ['base','cand']:
  e=pairs[n][arm];c=cls(e,r);classes[n][arm]=c;assert row[arm+'_class']==c and row[arm+'_status']==(e.get('status') or '');fieldchecks+=2
  for col,key in [('time','wall'),('objective','objective'),('bound','bound'),('nodes','nodes')]:
   v=e.get(key);v=round(v,2) if key=='wall' else v;assert row[arm+'_'+col]==('' if v is None else str(v)),(n,arm,col);fieldchecks+=1
  v=gap(num(e.get('objective')),num(e.get('bound')));assert row[arm+'_gap']==(str(round(v,6)) if c=='limit' else '');fieldchecks+=1
finish=lambda n,a:classes[n][a] in ['solved','unverified']
loss=[n for n in names if finish(n,'base') and not finish(n,'cand')];gain=[n for n in names if finish(n,'cand') and not finish(n,'base')];assert loss==['blend480','ex8_4_5','fo8','waterno2_03'] and not gain
summary={};nines=['waterno2_'+x for x in ['01','02','03','04','06','09','12','18','24']]
for tag,ns in [('full',names),('prospective9',nines),('target',['waterno2_06'])]:
 score={}
 for arm in ['base','cand']:
  times=[float(next(e[arm+'_time'] for e in csvrows if e['instance']==n)) if finish(n,arm) else 60 for n in ns];score[arm]=math.expm1(sum(math.log1p(v) for v in times)/len(times))
 summary[tag]={'finishes':{a:sum(finish(n,a) for n in ns) for a in ['base','cand']},'sgm':score,'ratio':score['cand']/score['base']}
assert abs(summary['full']['ratio']-1.0151595067531387)<1e-13 and abs(summary['prospective9']['ratio']-1.0750921237372948)<1e-13
reasons={};counts=collections.Counter();quality={k:collections.Counter() for k in ['objective','bound']};wrong={a:[] for a in ['base','cand']};errors={a:[] for a in ['base','cand']};wall6=[];strict=[];newkills=[];tails=0
for n,p in pairs.items():
 b,c=p['base'],p['cand'];cs=classes[n];rr=[];sgn=-1 if ref[n]['objsense']=='max' else 1
 for a in ['base','cand']:
  if cs[a]=='wrong':wrong[a].append(n)
  if cs[a]=='error':errors[a].append(n)
  if p[a].get('output_tail') is not None:tails+=1
 if cs['cand']=='error':rr.append('candidate_error')
 if cs['cand']=='wrong':rr.append('candidate_wrong')
 if 'limit' in cs.values():
  for key,code in [('objective','final_limit_incumbent_worse'),('bound','final_limit_bound_worse')]:
   dr=direction(b.get(key),c.get(key),sgn if key=='objective' else -sgn)
   if dr=='worse':rr.append(code)
   if cs['base']==cs['cand']=='limit':quality[key][dr]+=1
 if n in loss:rr.append('lost_finish')
 if c['killed'] and not b['killed']:rr.append('new_hard_kill');newkills.append(n)
 if num(b.get('nodes')) is not None and num(c.get('nodes')) is not None and c['nodes']>b['nodes']:rr.append('nodes_increase')
 if any(e['killed'] or e['rc']!=0 or e.get('output_tail') for e in [b,c]):rr.append('process_risk_in_either_arm')
 if b.get('status')!=c.get('status'):rr.append('status_change_requires_review')
 if Q(str(c['wall']))-Q(str(b['wall']))>5:rr.append('uncapped_raw_wall_increase_over5s');wall6.append(n)
 if Q(str(c['wall']))>2*Q(str(b['wall'])) and Q(str(c['wall']))-Q(str(b['wall']))>5:strict.append(n)
 if rr:reasons[n]=set(rr);counts.update(rr)
published=list(csv.DictReader((R/'evidence/analysis/all-adverse-union.csv').open()));assert len(published)==len(reasons)==331
for row in published:assert set(row['reasons'].split(';'))==reasons[row['instance']]
assert counts==json.loads((R/'evidence/analysis/adverse-summary.json').read_text())['adverse_reason_counts'];assert wrong['base']==wrong['cand'] and errors['base']==errors['cand'];assert not strict and len(wall6)==6
base_lines=[s for s in (R/'results.jsonl').read_bytes().splitlines() if json.loads(s)['arm']=='base'];origin_lines=[s for s in (R/'evidence/intake/origin40779254550/results.jsonl').read_bytes().splitlines() if json.loads(s)['arm']=='base'];assert base_lines==origin_lines
for n in names:
 for arm in ['base','cand']:
  e=pairs[n][arm]
  if e.get('output_tail') is not None:assert (R/'tails'/(n+'-'+arm+'.txt')).read_text()==e['output_tail']
output={'status':'PASS','raw_records':len(raw),'CSV_pairs':len(names),'raw_reference_CSV_field_checks':fieldchecks,'summary':summary,'classes':{a:dict(collections.Counter(cs[a] for cs in classes.values())) for a in ['base','cand']},'losses':loss,'gains':gain,'quality':{k:dict(v) for k,v in quality.items()},'adverse_union':len(reasons),'adverse_counts':dict(counts),'wrong':wrong,'errors':errors,'uncapped_added_wall_over5':wall6,'strict_slowdowns':strict,'new_kills':newkills,'tails':tails,'BASE_raw_exact_origin':True,'saved_scientific_or_native_execution':False}
(A/'data-results.json').write_text(json.dumps(output,indent=2)+'\n');print(json.dumps(output,indent=2))
