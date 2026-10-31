from pathlib import Path
import json,re,math,collections
B=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');I=R/'report/data/ot02-results-41097288193-b883/evidence/intake/intake';C=I.parent/'canonical'
load=lambda p:json.loads(p.read_bytes())
pairs=load(I/'paired-all1609.json');raw=[json.loads(s) for s in (C/'results.jsonl').read_text().splitlines()];rd={(x['arm'],x['name']):x for x in raw};assert len(rd)==3218
F=lambda s: None if s is None or str(s) in ['unknown',''] or not math.isfinite(float(s)) else float(s)
tol=lambda v:1e-6+1e-4*max(1,abs(v))
def classify(x,r):
 s=x['status'];k=x['killed'];sg=-1 if r['objsense']=='max' else 1;p=F(r['primalbound']);d=F(r['dualbound']);o=x['objective'];b=x['bound'];inf=sg*float(r['dualbound'])==math.inf if r['dualbound'] not in ['unknown',''] else False
 if s=='error' or (s is None and not k):return 'error'
 if (s=='infeasible' and p is not None) or (inf and o is not None) or (p is not None and b is not None and sg*b>sg*p+tol(p)) or (d is not None and o is not None and sg*o<sg*d-tol(d)):return 'wrong'
 if s=='optimal':
  if p is None:return 'limit' if k else 'unverified'
  if o is None or sg*o>sg*p+tol(p):return 'wrong'
  return 'limit' if k else 'solved'
 if s=='infeasible':return 'limit' if k else 'solved' if inf else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def compare(a,b):return (a is None)-(b is None) if a is None or b is None else 1 if b<a-tol(a) else -1 if b>a+tol(a) else 0
src=(R/'report/chapters/evidence/ot02-results-41097288193-b883.tex').read_text();allrows=[x for x in src.splitlines() if x.startswith('\\texttt{\\seqsplit{') and ' & ' in x]
untex=lambda s:s.replace('\\_','_')
cost={};quality={}
for line in allrows:
 name=untex(re.match(r'\\texttt\{\\seqsplit\{(.*?)\}\}',line)[1]);cols=line.split(' & ');cols[-1]=cols[-1].removesuffix(' \\\\')
 if len(cols)==6:cost[name]=cols[1:]
 if len(cols)==10:quality[name]=cols[1:]
fmt=lambda x,n:'--' if x is None else f'{x:.{n}f}'
counts={a:collections.Counter() for a in ['base','cand']};ad=collections.Counter();fav=collections.Counter();quality_checks=0
for x in pairs:
 name=x['instance'];sg=-1 if x['reference']['objsense']=='max' else 1
 for a in ['base','cand']:
  rr=rd[a,name];assert {k:v for k,v in x[a].items() if k!='class'}==rr;assert classify(rr,x['reference'])==x[a]['class'];counts[a][x[a]['class']]+=1
 q=x['quality'];base=x['base'];cand=x['cand']
 for a in ['base','cand']:
  y=x[a];o=None if y['objective'] is None else sg*y['objective'];d=None if y['bound'] is None else sg*y['bound'];ref=F(x['reference']['primalbound']);ref=None if ref is None else ref*sg
  assert q['objective_normalized'][a]==o and q['bound_normalized'][a]==d
  assert q['final_gap'][a]==gap(o,d)
  if ref is not None:
   assert q['primal_gap'][a]==gap(o,ref) and q['dual_gap'][a]==gap(d,ref)
 assert q['incumbent_change']==compare(q['objective_normalized']['base'],q['objective_normalized']['cand'])
 assert q['bound_change']==compare(None if q['bound_normalized']['base'] is None else -q['bound_normalized']['base'],None if q['bound_normalized']['cand'] is None else -q['bound_normalized']['cand'])
 cc={'solved':'S','limit':'L','wrong':'W','error':'E','unverified':'U'};ss={'optimal':'o','time_limit':'t','infeasible':'i',None:'x'}
 expected=[f"{cc[base['class']]}/{ss[base['status']]} / {cc[cand['class']]}/{ss[cand['status']]}",fmt(base['wall'],6)+' / '+fmt(cand['wall'],6),fmt(base['solver_time'],2)+' / '+fmt(cand['solver_time'],2),fmt(base['nodes'],0)+' / '+fmt(cand['nodes'],0),fmt(cand['wall']-base['wall'],6)]
 assert cost[name]==expected,(name,cost[name],expected)
 if q['any_limit']:
  change=lambda k:'?' if all(q[k+'_presence'][a]==False for a in ['base','cand']) else {1:'+',-1:'-',0:'='}[q[k+'_change']]
  expected=['B' if q['both_limit'] else 'A','F' if q['reference_primal_normalized'] is not None else 'X',''.join(str(int(q['incumbent_presence'][a])) for a in ['base','cand']),''.join(str(int(q['bound_presence'][a])) for a in ['base','cand']),change('incumbent'),change('bound')]+[fmt(q[k]['base'],6)+' / '+fmt(q[k]['cand'],6) for k in ['final_gap','primal_gap','dual_gap']]
  assert quality[name]==expected,(name,quality[name],expected);quality_checks+=1
 ad.update(x['adverse_reasons']);fav.update(x['favorable_reasons'])
assert len(cost)==1609 and len(quality)==802
# Check every display token appears in the extracted actual PDF tables, ignoring TeX breaks and page headers.
pages=(B/'actual-report.txt').read_text().split('\f');joined=''.join(''.join(p.split()) for p in pages[458:485]);qjoined=''.join(''.join(p.split()) for p in pages[488:513])
# A row may have name wrapped into continuation lines, so compare values separately in their actual page region.
for name,cols in cost.items():
 assert ''.join(name.split()) in joined
 for c in cols[1:]:assert ''.join(c.replace('--','–').split()) in joined or ''.join(c.replace('--','−').split()) in joined or ''.join(c.replace('--','–').replace('-','−').split()) in joined,(name,c)
# Compare numeric strings per row via source above; visual audit checks grouping, actual PDF numerical tokens all checked below.
for name,cols in quality.items():
 assert name in qjoined
 for c in cols[-3:]:
  for n in c.split(' / '):assert n in qjoined or n=='--'
sgm=lambda v:math.expm1(sum(math.log1p(x) for x in v)/len(v))
metrics={}
for scope,pop in [('full',pairs),('common',[x for x in pairs if all(x[a]['class']=='solved' for a in ['base','cand'])])]:
 for mode in ['csv','raw']:
  v={a:[float(x['csv'][a+'_time']) if mode=='csv' else x[a]['wall'] for x in pop] for a in ['base','cand']}
  if scope=='full':v={a:[t if x[a]['class']=='solved' else 60 for x,t in zip(pop,v[a])] for a in v}
  z={a:sgm(v[a]) for a in v};z['ratio']=z['cand']/z['base'];metrics[scope+'_'+mode]=z
(B/'data-results.json').write_text(json.dumps({'raw_records':len(raw),'cost_display_rows':len(cost),'quality_display_rows':quality_checks,'class_counts':counts,'SGM':metrics,'adverse_memberships':ad,'favorable_memberships':fav,'adverse_distinct':sum(bool(x['adverse_reasons']) for x in pairs),'favorable_distinct':sum(bool(x['favorable_reasons']) for x in pairs)},indent=2)+'\n');print('PASS 3218 raw,1609 costs,802 quality; complete field-level source fidelity and PDF token checks')
