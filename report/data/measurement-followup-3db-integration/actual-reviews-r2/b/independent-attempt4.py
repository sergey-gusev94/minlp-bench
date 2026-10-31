from pathlib import Path
from fractions import Fraction as F
import json,gzip,hashlib,subprocess,collections,math,csv,itertools,xml.etree.ElementTree as ET,re
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path(__file__).parent;D=R/'report/data'; out={}
def require(x,m):
 if not x:raise ValueError(m)
def digest(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text())
# Independently verify reversible transports, not producer verification programs.
trans=[]
for rel in ['im08-bt02-bt10-theory/transport-inventory.json','ot05-calibration/transport-inventory.json','im02-compact-threshold-followup/transport.json','measurement-followup-3db-integration/review-history-r1/transport.json']:
 x=load(D/rel);rows=x.get('records',x.get('files'));n=0
 for a in rows:
  dst=a.get('destination',a.get('transport_path',a.get('published_path')))
  if dst is None:
   ref=a['reference'];raw=subprocess.check_output(['git','-C',ref['repository'],'show',ref['commit']+':'+ref['path']]);require(digest(gzip.decompress(raw) if ref.get('encoding')=='gzip' else raw)==a['sha256'],'immutable transport');n+=1;continue
  raw=(R/dst).read_bytes();enc=a.get('encoding',a.get('method',a.get('transport','')))
  stored=a.get('stored_sha256',a.get('encoded_sha256',a.get('transport_sha256')))
  if stored:require(digest(raw)==stored,('stored',dst))
  dec=gzip.decompress(raw) if 'gzip' in enc else raw
  sha=a.get('source_sha256',a.get('original_sha256',a.get('sha256')))
  require(digest(dec)==sha,('decoded',dst,enc));n+=1
 trans.append({'path':rel,'verified':n})
out['transports']=trans
# All 45 families and exact owning leaves; accepted first IDs from actual tranche.
p=load(D/'measurement-followup-3db-integration/work-remaining.json');t=load(D/'measured-topic-extension/tranche.json');require(p['accepted_first_admissions']==[a['feature'] for a in t['admissions']],'accepted list')
ports=collections.Counter();families=[]
for a in p['families']:
 for solver,status in a['ports'].items():ports[solver+':'+status]+=1
 if a['full_report_theory_packet']:
  ref=a['report_leaf'];require(digest((R/ref['path']).read_bytes())==ref['sha256'],'family leaf');families.append(a['family'])
require(len(p['families'])==45 and len(families)==25,'families')
out['planning']={'completed':families,'remaining':[a['family'] for a in p['families'] if not a['full_report_theory_packet']],'ports':dict(ports),'accepted':[a['feature'] for a in t['admissions']]}
# Immutable source provenance for all compact captures; original notes are byte snapshots.
p=D/'im02-compact-threshold-followup/packet';manifest=load(p/'source-manifest.json');verified=0;gitn=0
for a in manifest:
 raw=(p/a['path']).read_bytes() if (p/a['path']).exists() else gzip.decompress((p/(a['path']+'.gz')).read_bytes())
 require(digest(raw)==a['sha256'],('compact origin',a['path']))
 if a.get('commit'):
  orig=subprocess.check_output(['git','-C',a['origin'],'show',a['commit']+':'+a['git_path']]);require(orig==raw,('immutable',a['path']));gitn+=1
 verified+=1
out['compact_origins']={'all':verified,'immutable_Git':gitn}
# Exact full original NL independently decoded into polynomial and Jacobian.
raw=(p/'inputs/antecedent/inputs/corpus/crossdock_15x7/crossdock_15x7.nl').read_bytes();lines=[a.split('#')[0].strip() for a in raw.decode().splitlines()];it=iter(lines[10:]);rows={};obj={};bounds=[];sides=[];jac={};grad={};offsets=[]
def expression():
 s=next(it)
 if s[0]=='n':return {():F(s[1:])} if F(s[1:]) else {}
 if s[0]=='v':return {(int(s[1:]),):F(1)}
 if s=='o54':
  z={}
  for _ in range(int(next(it))):
   for k,v in expression().items():z[k]=z.get(k,F(0))+v
  return {k:v for k,v in z.items() if v}
 require(s=='o2',('unexpected op',s));a=expression();b=expression();z={}
 for u,v in a.items():
  for w,c in b.items():k=tuple(sorted(u+w));z[k]=z.get(k,F(0))+v*c
 return {k:v for k,v in z.items() if v}
for s in it:
 if not s:continue
 if s=='b':bounds=[next(it) for _ in range(210)]
 elif s=='r':sides=[next(it) for _ in range(44)]
 elif s.startswith('C'):rows[int(s[1:])]=expression()
 elif s.startswith('O'):require(s=='O0 0','sense');obj=expression()
 elif s.startswith('J'):
  k,n=map(int,s[1:].split());jac[k]={int(v[0]):F(v[1]) for v in (next(it).split() for _ in range(n))}
 elif s.startswith('G'):
  k,n=map(int,s[1:].split());grad={int(v[0]):F(v[1]) for v in (next(it).split() for _ in range(n))}
 elif s.startswith('k'):offsets=[int(next(it)) for _ in range(int(s[1:]))]
 else:raise ValueError(('NL record',s))
loaded=load(p/'inputs/pilot/results/loaded-source.json');require(all(s=='0 0 1' for s in bounds),'domains');require(all(not a for a in rows.values()) and len(rows)==44,'nonlinear rows');require(all(v==0 for v in grad.values()) and len(grad)==210,'gradient');require({tuple(k):F(v) for k,v in loaded['objective']}==obj,'raw objective');require(loaded['domains']==[['integer','0','1']]*210 and loaded['sense']=='minimize','loaded domains')
for i,(sense,terms,rhs) in enumerate(loaded['rows']):
 require(jac[i]=={k:F(v) for k,v in terms},'Jacobian');require(sides[i]==('4 1' if sense=='==' else '1 302'),'row sides')
require(sum(len(a) for a in jac.values())==420,'nnz');require(offsets==list(itertools.accumulate([sum(i in row for row in jac.values()) for i in range(209)])),'column offsets')
groups=[tuple(sorted(jac[i])) for i in range(30)];require(groups==[tuple(range(i*7,(i+1)*7)) for i in range(30)],'groups');edges={}
for (i,j),v in obj.items():
 gi,gj=i//7,j//7;w=v/F(8+abs(i%7-j%7));require(w.denominator==1 and w>0,'line coefficient');require(edges.get((gi,gj),w)==w,'block identity');edges[gi,gj]=w
require(len(obj)==2793 and len(edges)==57 and sum(edges.values())==1624,'edges');require(all(sum((F(v)*F(1,7) for _,v in a),F(0))==232 for _,a,_ in loaded['rows'][30:]),'capacity uniform')
# RLT all complete existing-product multipliers, no unknown squares.
products=set(obj);eqrlt=[];ineqrlt=[]
for i,a in jac.items():
 for j in range(210):
  if all(tuple(sorted((j,k))) in products for k in a):(eqrlt if i<30 else ineqrlt).append((i,j))
require(len(eqrlt)==798 and not ineqrlt,'RLT incidence')
cert=load(p/'results/deferred-cut-certificate.json');require(cert['source_edges']==[[i,j,int(v)] for (i,j),v in edges.items()],'certificate edge source');capacities={(i,j):int(v) for (i,j),v in edges.items()};flows=cert['all_sinks_exact_flow_certificates'];require({a['sink'] for a in flows}==set(range(1,30)),'all sinks');vals=[]
for a in flows:
 bal=[0]*30;require(len(a['flows'])==57,'flow completeness')
 for i,j,v in a['flows']:
  require(abs(v)<=capacities[i,j],'flow cap');bal[i]+=v;bal[j]-=v
 require(bal==[a['value'] if i==0 else -a['value'] if i==a['sink'] else 0 for i in range(30)],'conservation');cut=set(a['reachable']);require(0 in cut and a['sink'] not in cut,'cut orientation');require(sum(v for (i,j),v in capacities.items() if (i in cut)!=(j in cut))==a['value'],'matching cut');vals.append(a['value'])
require(min(vals)==25 and sum(v for (i,j),v in capacities.items() if i==10 or j==10)==25,'mincut')
out['IM02']={'raw_sha256':digest(raw),'original_rows':len(jac),'objective_cells':len(obj),'groups':len(groups),'edges':len(edges),'f_sum':int(sum(edges.values())),'equality_RLT':len(eqrlt),'capacity_RLT':len(ineqrlt),'flow_certificates':len(flows),'global_mincut':25,'floor':12992+5*25,'inline_absolute_nnz':2*57*sum(1+2*r for r in range(1,7)),'inline_hypograph_nnz':2*57*sum(1+r for r in range(1,7))}
# Entire literal OT05 original XML, separately read from gzip; no retained checker imports.
p=D/'ot05-calibration';raw=gzip.decompress((p/'packet/inputs/original/optcdeg2.osil.gz').read_bytes());ns='{os.optimizationservices.org}';xml=ET.fromstring(raw);d=xml.find(ns+'instanceData');N=50000;h,a,b,w=F(1,2500),F(1,125000),F(1,12500),F(1,5000)
require([q.tag.removeprefix(ns) for q in d]==['variables','objectives','constraints','linearConstraintCoefficients','quadraticCoefficients'],'sections');Y=lambda t:50001+t;V=lambda t:100002+t if t<N else 49999;U=lambda t:t if t<N-1 else 50000
expect={}
for t in range(N+1):expect[Y(t)]=('-INF','INF') if t else ('10','10');expect[V(t)]=('-1','INF') if 0<t<N else ('0','0')
for t in range(N):expect[U(t)]=('-.2','.2')
require(len(expect)==150002,'map')
for i,q in enumerate(d.find(ns+'variables')):
 lo,hi=expect[i];actual=(q.get('lb','0'),q.get('ub','INF'));require(tuple(F(v) if 'INF' not in v else v for v in actual)==tuple(F(v) if 'INF' not in v else v for v in (lo,hi)),('XML bounds',i,actual,lo,hi));require(q.get('type','C')=='C','continuous')
for q in d.find(ns+'constraints'):require(F(q.get('lb','0'))==F(q.get('ub','INF'))==0,'XML side')
def expand(q,cast):
 z=[]
 for e in q:
  x=cast(e.text);inc=cast(e.get('incr','0'));z.extend(x+j*inc for j in range(int(e.get('mult','1'))))
 return z
lin=d.find(ns+'linearConstraintCoefficients');start=expand(lin.find(ns+'start'),int);col=expand(lin.find(ns+'colIdx'),int);value=expand(lin.find(ns+'value'),F);require(len(value)==len(col)==350000 and len(start)==100001,'linear dimensions')
for i in range(2*N):
 t=i%N;actual=dict(zip(col[start[i]:start[i+1]],value[start[i]:start[i+1]]));expected={Y(t):F(1),Y(t+1):F(-1),V(t):h} if i<N else {V(t):F(1),V(t+1):F(-1),U(t):h,Y(t):-a};require(actual==expected,('dynamics',i))
qs={(int(q.get('idx')),int(q.get('idxOne')),int(q.get('idxTwo'))):F(q.get('coef')) for q in d.find(ns+'quadraticCoefficients')};expected={(-1,Y(t),Y(t)):w for t in range(N+1)};expected.update({(N+t,V(t),V(t)):-b for t in range(N)});require(qs==expected,'quadratics');o=d.find(ns+'objectives');require(len(o)==1 and o[0].get('maxOrMin')=='min' and len(o[0])==0 and F(o[0].get('constant','0'))==0,'objective')
body=(R/'report/chapters/evidence/ot05-calibration-body.tex').read_bytes();src=(p/'packet/report.tex').read_bytes();require(body==src[420:40118],'exact body');require(len(re.findall(rb'\\begin\{align\}',body))==4 and not re.search(rb'\\begin\{(?:array|cases|[pbvVB]?matrix)\}',body),'layout grammar')
k=25000;elementary=w*h*h*k*(k+1)*(2*k+1)/6+w*(100-(10-h)**2);require(elementary==F(5208645887499,31250000000),'elementary')
# Direct residual vs completed square at deterministic rational points.
for i in range(200):
 py,pv,q,c,ry,rv,r,dd=[F(((i+3)*(j+5))%23-11,7) for j in range(8)];yy,v,u=F(i%9-4,3),F(i%7-3,5),F(i%5-2,10);A=w+r*a*a/2;g=v-b*v*v;e=g+h*u-dd;DD=ry-py-a*rv
 direct=w*yy*yy+ry*(yy+h*v)+rv*(v+h*u-a*yy-b*v*v)+r*(v+h*u-a*yy-b*v*v-dd)**2/2-(py*yy+pv*v+q*(v-c)**2/2)
 C=(h*ry-pv)*v-q*(v-c)**2/2+rv*dd+rv*e+r*e*e/2;require(direct==A*yy*yy+(DD-r*a*e)*yy+C,'expansion')
 if A>0:
  FF=(h*ry-pv)*v-q*(v-c)**2/2+rv*dd-DD*DD/(4*A);K=r*w/(2*A);L=rv+DD*r*a/(2*A);require(direct==A*(yy+(DD-r*a*e)/(2*A))**2+FF+K*e*e+L*e,'completion')
out['OT05']={'source_sha256':digest(raw),'variables':len(expect),'rows':2*N,'linear_terms':len(value),'quadratic_terms':len(qs),'elementary':str(elementary),'stage_algebra_cases':200,'body_bytes':len(body)}
(B/'independent-source-math.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['planning']},indent=2))
