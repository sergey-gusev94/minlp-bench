from pathlib import Path
import csv,json,math,collections,gzip
from fractions import Fraction as F
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path(__file__).parent;D=R/'report/data';out={}
def require(x,m):
 if not x:raise ValueError(m)
def finite(v):
 try:a=float(v);return a if math.isfinite(a) else None
 except (ValueError,TypeError):return None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def classify(a,ref):
 status=a.get('status');killed=a.get('killed',False)
 if status=='error' or status is None and not killed:return 'error'
 s=-1 if ref['objsense']=='max' else 1;pb,db=finite(ref['primalbound']),finite(ref['dualbound']);obj,bnd=a.get('objective'),a.get('bound');inf=s*float(ref['dualbound'] or 'nan')==math.inf
 if status=='infeasible' and pb is not None or inf and obj is not None or pb is not None and bnd is not None and s*bnd>s*pb+tol(pb) or db is not None and obj is not None and s*obj<s*db-tol(db):return 'wrong'
 if status=='optimal':
  if pb is None:return 'limit' if killed else 'unverified'
  if obj is None or s*obj>s*pb+tol(pb):return 'wrong'
  return 'limit' if killed else 'solved'
 if status=='infeasible':return 'limit' if killed else 'solved' if inf else 'unverified'
 return 'limit'
def direction(x,y,s):
 if x is None or y is None:return (1 if x is None else -1) if (x is None)!=(y is None) else 0
 return 1 if s*y<s*x-tol(x) else -1 if s*y>s*x+tol(x) else 0
def gap(x,y):
 if x is None or y is None:return 1.
 if abs(x-y)<=tol(y):return 0.
 return 1. if x*y<0 else abs(x-y)/max(abs(x),abs(y))
def sgm(a):return math.exp(sum(math.log1p(v) for v in a)/len(a))-1
refs={a['name']:a for a in csv.DictReader((D/'scip-shared-scalar-graphs/41048856763/evidence/intake/reference/instancedata.csv').open(),delimiter=';')}
for tag,rel,cohort,origin in [('IM02','discopt-onehot-transport-floor/41036228871','discopt-im02-local-pilot/packet/affected.txt','discopt-onehot-transport-floor/41036228871/packet/intake/origin40616068911'),('JC04','scip-shared-scalar-graphs/41048856763','scip-shared-scalar-graphs/41048856763/evidence/intake/prospective9.txt','scip-shared-scalar-graphs/41048856763/evidence/intake/origin40779254550')]:
 p=D/rel;raw=[json.loads(s) for s in (p/'results.jsonl').read_text().splitlines()];r={(a['name'],a['arm']):a for a in raw};csvrows=list(csv.DictReader((p/'instances.csv').open()));names=[a['instance'] for a in csvrows];require(len(names)==len(set(names))==1609 and len(raw)==len(r)==3218,'complete pairs');classes={};bad=[];fields=0
 for row in csvrows:
  name=row['instance'];ref=refs[name]
  for arm in ['base','cand']:
   a=r[name,arm];cl=classify(a,ref);classes[name,arm]=cl;require(cl==row[arm+'_class'],('class',name,arm));require((a.get('status') or '')==row[arm+'_status'],('status',name));require(float(row[arm+'_time'])==float(f'{a["wall"]:.2f}'),('wall',name));fields+=3
   for key in ['objective','bound','nodes']:
    require(finite(row[arm+'_'+key])==a.get(key),('numeric',name,key));fields+=1
   expected=f'{gap(a.get("objective"),a.get("bound")):.6f}' if cl=='limit' else ''
   require((float(row[arm+'_gap'])==float(expected)) if expected else row[arm+'_gap']=='',('gap',name));fields+=1
  for key,k in [('primal','primalbound'),('dual','dualbound')]:require(row['ref_'+key]==ref[k],('reference',name,key,row['ref_'+key],ref[k]));fields+=1
 fin=lambda n,a:classes[n,a] in ('solved','unverified')
 gained=[n for n in names if fin(n,'cand') and not fin(n,'base')];lost=[n for n in names if fin(n,'base') and not fin(n,'cand')]
 cohortnames={n.removesuffix('.nl') for n in (D/cohort).read_text().split()};require(cohortnames<=set(names),'cohort membership')
 scopes={}
 for scope,selected in [('full',names),('prospective',[n for n in names if n in cohortnames])]:
  rows={a['instance']:a for a in csvrows};means={a:sgm([float(rows[n][a+'_time']) if fin(n,a) else 60 for n in selected]) for a in ['base','cand']};scopes[scope]={'n':len(selected),'finished':{a:sum(fin(n,a) for n in selected) for a in ['base','cand']},'SGM':means,'ratio':means['cand']/means['base']}
 strict=[];wall5=[];kills={};quality=collections.Counter();directional=[];adverse_quality=[];all_adverse=[]
 for n in names:
  a,c=r[n,'base'],r[n,'cand'];inc=bound=0;s=-1 if refs[n]['objsense']=='max' else 1
  if classes[n,'base']=='limit' and classes[n,'cand']=='limit':
   inc=direction(a.get('objective'),c.get('objective'),s);bound=direction(a.get('bound'),c.get('bound'),-s);quality['inc_'+str(inc)]+=1;quality['bound_'+str(bound)]+=1
   if inc or bound:directional.append(n)
   if inc<0 or bound<0:adverse_quality.append(n)
  if F(str(c['wall']))>2*F(str(a['wall'])) and F(str(c['wall']))-F(str(a['wall']))>5:strict.append(n)
  if F(str(c['wall']))-F(str(a['wall']))>5:wall5.append(n)
  if tag=='JC04':
   reasons=[]
   if n in lost:reasons.append('L')
   if n in wall5:reasons.append('W')
   if 'limit' in (classes[n,'base'],classes[n,'cand']):
    if direction(a.get('objective'),c.get('objective'),s)<0:reasons.append('I')
    if direction(a.get('bound'),c.get('bound'),-s)<0:reasons.append('D')
   if a.get('nodes') is not None and c.get('nodes') is not None and c['nodes']>a['nodes']:reasons.append('N')
   if a.get('status')!=c.get('status'):reasons.append('S')
   if c.get('killed') and not a.get('killed'):reasons.append('K')
   if classes[n,'cand']=='wrong':reasons.append('X')
   if classes[n,'cand']=='error':reasons.append('E')
   if any(v.get('rc')!=0 or v.get('killed') or v.get('status') in (None,'error') for v in [a,c]):reasons.append('P')
   if reasons:all_adverse.append(n)
 for arm in ['base','cand']:kills[arm]=[n for n in names if r[n,arm].get('killed')]
 orig=D/origin
 if orig.exists():
  origlines=[s for s in ((orig/'results.jsonl').read_text() if (orig/'results.jsonl').exists() else gzip.decompress((orig/'results.jsonl.gz').read_bytes()).decode()).splitlines() if json.loads(s)['arm']=='base'];baselines=[s for s in (p/'results.jsonl').read_text().splitlines() if json.loads(s)['arm']=='base'];require(origlines==baselines,'BASE exact raw reuse')
 if tag=='JC04':require(set(all_adverse)=={a['instance'] for a in json.loads((p/'independent-audit/all-adverse-observations.json').read_text())},'331 adverse membership')
 out[tag]={'CSV_raw_reference_fields':fields,'classes':{a:dict(collections.Counter(classes[n,a] for n in names)) for a in ['base','cand']},'gains':gained,'losses':lost,'scopes':scopes,'quality':dict(quality),'directional':len(directional),'adverse_quality':len(adverse_quality),'all_adverse':len(all_adverse) if tag=='JC04' else None,'strict_slowdowns':strict,'wall_added_over5':wall5,'kills':kills,'wrong':{a:[n for n in names if classes[n,a]=='wrong'] for a in ['base','cand']},'errors':{a:[n for n in names if classes[n,a]=='error'] for a in ['base','cand']}}
(B/'data-checks.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
