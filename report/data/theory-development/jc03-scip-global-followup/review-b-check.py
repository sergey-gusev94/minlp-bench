"""Independent reviewer B checks; writes only reviewer B evidence."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as R
from itertools import product
from collections import Counter
from time import monotonic
from math import isfinite
import json,hashlib,random
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
import diagnostic as d
import cached as c
import validate as v
import tolerant_envelope as te
OUT={}

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
manifest=json.loads((P/'candidate-manifest.json').read_text());assert sha(P/'candidate-manifest.json')=='26907e4d5bcc0f2b2d2ab76835cb90e0b68c59faa857cd94ab4430815477bcf9'
for rel,h in manifest['files'].items():assert sha(P/rel)==h,rel
OUT['bound_hashes']=len(manifest['files'])
old=P.parent/'release-87540072';frozen=json.loads((P/'frozen-before.json').read_text())
for rel,h in frozen.items():assert sha(old/rel)==h,rel
OUT['original_frozen_hashes']=len(frozen)
source=json.loads((P/'inputs/original-source-receipts.json').read_text())
for s in source['sources']:assert sha(Path(s['path']))==s['sha256'],s['path']
for s in source['acceptances']:assert sha(Path(s['receipt']))==s['sha256'],s['receipt']
OUT['original_source_hashes']=len(source['sources']);OUT['original_acceptance_hashes']=len(source['acceptances'])
assert (P/'inputs/accepted-theory.tex').read_bytes()==Path('/home/sgusev/worktrees/minlp-campaign-report/report/topics/theory/book-star-cuts.tex').read_bytes()
# Independent log decoding and original-record correspondence.
def frac(s):
 x=float.fromhex(s);assert isfinite(x);a,b=x.as_integer_ratio();return R(a,b)

def parse(path):
 points={};cur=None
 for line in path.read_text().splitlines():
  t=line.split('\t')
  if t[0]=='POINT':
   n=int(t[1]);assert n not in points;cur={'vars':{},'sq':{},'ed':{},'conflicts':0,'line':t};points[n]=cur
  elif cur is not None and t[0]=='VAR':
   i=int(t[1]);data=(t[2],int(t[3]),*map(frac,t[4:7]));assert i not in cur['vars'] or cur['vars'][i]==data;cur['vars'][i]=data
  elif cur is not None and t[0] in ('SQUARE','PRODUCT'):
   a,b,q,pos,neg=map(int,t[1:6]);dest=cur['sq'] if t[0]=='SQUARE' else cur['ed'];key=a if t[0]=='SQUARE' else tuple(sorted((a,b)));val=(q,pos,neg,frac(t[6]))
   if key in dest and dest[key]!=val:cur['conflicts']+=1
   dest[key]=val
 return points

qs=json.loads((P/'queries.json').read_text());logs={};census=json.loads((P/'inputs/source-gate/strict-native-census.json').read_text());ci={r['name']:r for r in census['instances']}
old_records={mode:json.loads((P/'inputs/source-gate'/filename).read_text())['records'] for mode,filename in [('strict','strict-exact-distinct-pricing.json'),('tolerant','strict-distinct-pricing.json')]}
assert [q['original_record'] for q in qs if q['mode']=='strict']==old_records['strict']
assert [q['original_record'] for q in qs if q['mode']=='tolerant']==old_records['tolerant']
for qr in qs:
 name=qr['name'];path=P/'inputs/logs'/f'{name}.log'
 assert sha(path)==ci[name]['log_sha256']==qr['log_sha256'];assert path.read_bytes()==(old/'source-gate/strict-native'/path.name).read_bytes()
 if name not in logs:logs[name]=parse(path)
 pt=logs[name][qr['point']];vs,sq,ed=pt['vars'],pt['sq'],pt['ed'];center=qr['center']
 assert not pt['conflicts'];assert not qr['carrier_selection_conflicts'];assert pt['line']==qr['point_record']
 def eligible(i):
  typ,lo,hi=vs[i][1:4]
  return abs(lo)<10**20 and abs(hi)<10**20 and lo<hi and (typ==0 or i in sq and sq[i][0]>=0 and sq[i][1]>0)
 def moments(i):
  _,typ,lo,hi,mean=vs[i];square=mean if typ==0 else sq[i][3]
  return (mean-lo)/(hi-lo),(square-2*lo*mean+lo*lo)/(hi-lo)**2
 assert eligible(center);p,u=moments(center);assert [str(p),str(u)]==[qr['p'],qr['u']]
 leaves=[]
 for edge,carrier in sorted(ed.items()):
  if center not in edge or carrier[0]<0 or carrier[1]<=0 or carrier[2]<=0:continue
  i=edge[1] if edge[0]==center else edge[0]
  if i==center or not eligible(i):continue
  m,Q=moments(i);lc=vs[center][2];li=vs[i][2];wc=vs[center][3]-lc;wi=vs[i][3]-li
  V=(carrier[3]-lc*vs[i][4]-li*vs[center][4]+lc*li)/(wc*wi);leaves.append((i,m,Q,V))
 assert len(leaves)==qr['available_before_64_cap'];assert min(64,len(leaves))==qr['before_screen'];tol=R(qr['screen_tolerance']);accepted=[];slacks=[]
 for leaf in leaves[:64]:
  i,m,Q,V=leaf;sc=min(u-p*p,Q-m*m);ec=min(V,p-V,m-V,1-p-m+V);pc=(u-p*p)*(Q-m*m)-(V-p*m)**2
  if min(sc,ec,pc)>=-tol:accepted.append([i,*map(str,(m,Q,V))]);slacks.append({'scalar':str(sc),'edge':str(ec),'covariance':str(pc)})
 assert accepted==qr['leaves'];assert slacks==qr['slacks'];assert len(accepted)==qr['after_screen']
OUT['query_authentication']=len(qs);OUT['copied_logs']=len(logs)
# Full finite primary decision replay, then exact returned-row checks.
rs=json.loads((P/'results.json').read_text())['results'];assert len(rs)==len(qs)*16
start=monotonic();decision=Counter();rows=0;roundings=0

def query(qr,constant):return d.Query(R(qr['p']),R(qr['u']),tuple(tuple(map(R,l[1:])) for l in qr['leaves']),constant)

def validate_row(rec,qr,assignments):
 global rows,roundings
 book=c.form(rec['thresholds']);constant=rec['constant'];flip=rec['flipped'];q=query(qr,constant);target=q.center_flip() if flip else q
 alpha,beta=R(rec['alpha']),R(rec['beta']);gam=tuple(map(R,rec['gamma']));assert min(alpha,beta,*gam)>=0
 # Independently compute homogeneous moment evaluation.
 pp=1-q.p if flip else q.p;uu=1-2*q.p+q.u if flip else q.u
 rr=R(1) if constant else 1-2*pp+uu;rs=pp if constant else pp-uu
 value=book.a*alpha*alpha*rr+2*book.b*alpha*beta*rs+book.c*beta*beta*uu
 for (dd,e,f),lit,g in zip(book.roles,assignments,gam):
  if lit is None:assert not g;continue
  i,comp=lit;m,Q,V=q.leaves[i];V=m-V if flip else V
  A=(1-m if comp else m) if constant else (1-pp-m+V if comp else m-V)
  B=pp-V if comp else V;D=1-2*m+Q if comp else Q
  value+=dd*D*g*g+2*(e*alpha*A+f*beta*B)*g
 assert value==R(rec['value'])<0
 row={k:R(z) for k,z in rec['row'].items()};moments={'constant':R(1),'p':q.p,'u':q.u}
 for i,(m,Q,V) in enumerate(q.leaves):moments.update({f'm{i}':m,f'Q{i}':Q,f'V{i}':V})
 assert sum(co*moments[k] for k,co in row.items())==value;assert row.get('u',0)>=0 and all(co>=0 for k,co in row.items() if k.startswith('Q'))
 assert sum(abs(co) for co in row.values())==R(rec['monomial_L1']);assert -value/R(rec['monomial_L1'])==R(rec['relative_reserve'])
 # Every saved physical query value and rounding correction can be re-evaluated
 # independently without publishing a solver row.
 pt=logs[qr['name']][qr['point']];values={i:data[4] for i,data in pt['vars'].items()}
 for data in list(pt['sq'].values())+list(pt['ed'].values()):
  qid,_,_,x=data
  if qid>=0:
   if qid in values:assert values[qid]==x
   values[qid]=x
 phys=rec['physical'];prow={None if k=='None' else int(k):R(z) for k,z in phys['row'].items()}
 assert prow.get(None,0)+sum(co*values[k] for k,co in prow.items() if k is not None)==value==R(phys['value'])
 assert sum(abs(co) for co in prow.values())==R(phys['L1'])
 probe=phys['binary64_graph_rounding_probe']
 if probe.get('status')!='REFUSED':
  coeff={int(k):frac(z) for k,z in probe['coefficients'].items()};bounds={int(k):tuple(map(R,z)) for k,z in phys['graph_bounds'].items()}
  delta=sum(min((coeff[k]-co)*bounds[k][0],(coeff[k]-co)*bounds[k][1]) for k,co in prow.items() if k is not None)
  rhs=frac(probe['rhs']);assert delta==R(probe['delta']);assert rhs<=-prow.get(None,0)+delta
  reserve=rhs-sum(co*values[k] for k,co in coeff.items());assert reserve==R(probe['reserve'])
  assert probe['solver_tolerance_checked'] is False;roundings+=1
 rows+=1

for rec in rs:
 qr=qs[rec['query_id']];book=c.form(rec['thresholds']);q=query(qr,rec['constant']);target=q.center_flip() if rec['flipped'] else q;cut=d.separate(book,target,True,False)
 expected=rec['status']=='NEGATIVE_EXACT_VALID_FAMILY_ROW';assert (cut is not None)==expected
 decision[(qr['mode'],expected)]+=1
 if expected:
  aa=[None if l is None else (l['leaf_index'],bool(l['complement'])) for l in rec['assignments']];validate_row(rec,qr,aa)
OUT['primary_replay']={str(k):n for k,n in decision.items()};OUT['primary_replay_seconds']=monotonic()-start
# All historical and supplementary saved rows, with their own identities.
for rec in json.loads((P/'historical-repriced.json').read_text())['records']:
 qr=qs[rec['query_id']];ids={l[0]:i for i,l in enumerate(qr['leaves'])};aa=[(ids[i],bool(comp)) for i,comp in rec['embedding']];validate_row(rec,qr,aa)
ss=json.loads((P/'tolerant-envelope-results.json').read_text())['records'];replays=0
for rec in ss:
 qr=qs[rec['query_id']];book=c.form(rec['thresholds']);q=query(qr,rec['constant']);target=q.center_flip() if rec['flipped'] else q
 nonpositive=any(l.Q<=0 for l in target.literals(True))
 assert nonpositive==(rec['status']=='UNKNOWN')
 if not nonpositive:
  aa=te.assignments(book,target);assert len(aa)==rec['winner_assignments']==rec['repriced'];minimum=min(c.fixed_min(book,target,a)[0] for a in aa);assert minimum==R(rec['minimum']);replays+=1
 for record in rec['best_by_support'].values():
  item=record.copy();item.update(thresholds=rec['thresholds'],constant=rec['constant'],flipped=rec['flipped']);aa=[None if l is None else (l[0],bool(l[2])) for l in record['assignments']];validate_row(item,qr,aa)
OUT['supplementary_complete_minimum_replays']=replays;OUT['exact_saved_rows_checked']=rows;OUT['rounding_probes_checked']=roundings
# Re-execute author independent finite and full witness check suites read-only.
captured={};original=Path.write_text
try:
 def capture(path,text,*a,**kw):captured[str(path)]=text;return len(text)
 Path.write_text=capture
 v.main();te.verify()
finally:Path.write_text=original
vv=json.loads(captured[str(P/'validation.json')]);ee=json.loads(captured[str(P/'envelope-validation.json')]);assert vv['counts']==json.loads((P/'validation.json').read_text())['counts'];assert ee==json.loads((P/'envelope-validation.json').read_text())
OUT['author_validation_replay_counts']=vv['counts'];OUT['full_witness_certificate_replay']=vv['certificate_replay'];OUT['extra_envelope_minimum_oracle']=ee
# Independent polynomial interpolation oracle: no core or author's cell formulas.
def interp_min(book,q,assignment):
 def direct(x):
  rr=R(1) if q.constant else 1-2*q.p+q.u;rs=q.p if q.constant else q.p-q.u
  ans=book.a*rr*(1-x)**2+2*book.b*rs*x*(1-x)+book.c*q.u*x*x
  for (dd,e,f),lit in zip(book.roles,assignment):
   if lit is None:continue
   A,B,D=lit;L=e*(1-x)*A+f*x*B;g=max(R(0),-L)/(dd*D);ans+=dd*D*g*g+2*L*g
  return ans
 cuts={R(0),R(1)}
 for (_,e,f),lit in zip(book.roles,assignment):
  if lit is None:continue
  A,B,D=lit;l=e*A;k=f*B-l
  if k and 0<-l/k<1:cuts.add(-l/k)
 best=min(map(direct,cuts));cuts=sorted(cuts)
 for lo,hi in zip(cuts,cuts[1:]):
  # Three equally spaced strictly interior samples give the exact quadratic.
  s=(hi-lo)/4;x0=lo+s;f0=direct(x0);f1=direct(x0+s);f2=direct(x0+2*s)
  aa=(f2-2*f1+f0)/(2*s*s);bb=(f1-f0)/s-aa*(2*x0+s)
  if aa>0:
   vertex=-bb/(2*aa)
   if lo<vertex<hi:best=min(best,direct(vertex))
 return best
rng=random.Random(789012);fixture_count=0;assignment_count=0
for th,constant,flip in product(c.MENU,(False,True),(False,True)):
 # Arbitrary rational queries with two leaves, both complement squares positive.
 for fixture in range(3):
  q=d.Query(R(rng.randrange(-2,10),8),R(rng.randrange(-1,10),8),tuple((R(rng.randrange(0,9),8),R(3,2),R(rng.randrange(-3,12),8)) for _ in range(2)),constant)
  target=q.center_flip() if flip else q;ls=[None]+[(l.A,l.V,l.Q) for l in target.literals(True)]
  minimum=min(interp_min(c.form(th),target,a) for a in product(ls,repeat=4));assignment_count+=len(ls)**4
  result=d.separate(c.form(th),target,True,False);assert (result is not None)==(minimum<0);fixture_count+=1
OUT['reviewer_interpolation_exhaustive']={'queries':fixture_count,'assignments':assignment_count,'both_hubs_center_leaf_reflections':True}
# Check all candidate hashes remain unmodified.
for rel,h in manifest['files'].items():assert sha(P/rel)==h,rel
OUT['status']='PASS';(P/'review-b-evidence.json').write_text(json.dumps(OUT,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:OUT[k] for k in ['status','primary_replay','supplementary_complete_minimum_replays','exact_saved_rows_checked','rounding_probes_checked','reviewer_interpolation_exhaustive']},indent=2))
