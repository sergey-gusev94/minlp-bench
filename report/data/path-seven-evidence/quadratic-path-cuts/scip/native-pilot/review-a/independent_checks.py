from pathlib import Path
from fractions import Fraction as F
import hashlib,json,re,subprocess,random,math
P=Path(__file__).resolve().parent.parent;S=Path('/home/sgusev/repo/scip-dev');O=P/'review-a';sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ZERO=(0,0,0,0)
def add(a,b):
 r=dict(a)
 for e,c in b.items():r[e]=r.get(e,F(0))+c
 return {e:c for e,c in r.items() if c}
def mul(a,b):
 r={}
 for e,c in a.items():
  for f,d in b.items():
   g=tuple(x+y for x,y in zip(e,f));r[g]=r.get(g,F(0))+c*d
 return {e:c for e,c in r.items() if c}
def sc(a,v):return {e:c*v for e,c in a.items() if c*v}
def ev(p,x):return sum(c*math.prod(x[i]**e[i] for i in range(4)) for e,c in p.items())
rows=[]
for name in ['nvs17','nvs19','nvs24','nvs13']:
 file=P/(f'{name}-limited-on.log' if name=='nvs13' else f'{name}-on.log');log=file.read_text();head=re.search(r'round (\d+), pending before 0, lhs (\S+)',log);assert head
 lhs=F(float.fromhex(head[2]));mask,k,paths=map(int,re.search(r'pathcuts: source mask (\d+) scale (\d+) paths (\d+)',log).groups());ss=([3,3,1,3,3],[7,8,2,2,0])[k]
 vv=[x.split() for x in re.findall(r'^pathcuts: vertex (.*)$',log,re.M)];assert len(vv)==4
 pp=re.findall(r'^pathcuts: product (\S+) (\S+)$',log,re.M);assert len(pp)==3
 exp={n:F(float.fromhex(v)) for n,v in re.findall(r'^pathcuts: term (\S+) (\S+)$',log,re.M)};bounds={};values={};inc={};polys=[]
 for i,(n,q,l,u,m,sq,best) in enumerate(vv):
  l,u,m,sq,best=map(lambda z:F(float.fromhex(z)),[l,u,m,sq,best]);assert l<u
  bounds[n]=(l,u);bounds[q]=(0 if l<=0<=u else min(l*l,u*u),max(l*l,u*u));values[n]=m;values[q]=sq;inc[n]=best;inc[q]=best*best
  e=tuple(int(j==i) for j in range(4));a={ZERO:-l/(u-l),e:F(1)/(u-l)}
  if (mask>>i)&1:a=add({ZERO:F(1)},sc(a,-1))
  polys.append(a)
 for i,(n,v) in enumerate(pp):
  l,u=bounds[vv[i][0]];a,b=bounds[vv[i+1][0]];bounds[n]=(min(l*a,l*b,u*a,u*b),max(l*a,l*b,u*a,u*b));values[n]=F(float.fromhex(v));inc[n]=inc[vv[i][0]]*inc[vv[i+1][0]]
 arguments=[sc(polys[0],ss[0]),sc(polys[1],ss[1]),{ZERO:F(ss[2])},sc(polys[2],ss[3]),sc(polys[3],ss[4])]
 formal={}
 for a in arguments:formal=add(formal,mul(a,a))
 for i,j,c in [(0,1,-2),(1,2,-2),(2,3,-2),(3,4,-2),(0,2,2),(1,3,2),(2,4,2)]:formal=add(formal,sc(mul(arguments[i],arguments[j]),c))
 ideal={}
 for e,c in formal.items():
  if e==ZERO:continue
  role=[i for i,v in enumerate(e) if v]
  if len(role)==1: n=vv[role[0]][int(e[role[0]]==2)]
  else:
   assert len(role)==2 and role[1]==role[0]+1;n=pp[role[0]][0]
  ideal[n]=c
 assert set(exp)<=set(ideal)
 sqname=vv[0][1];ratio=exp[sqname]/ideal[sqname];factor=min((F(2)**i for i in range(-100,101)),key=lambda x:abs(x-ratio));assert factor>0
 rhs=-formal.get(ZERO,F(0))*factor
 reserve=sum(min((exp.get(n,F(0))-c*factor)*l,(exp.get(n,F(0))-c*factor)*u) for n,c in ideal.items() for l,u in [bounds[n]])
 assert lhs<=rhs+reserve
 assert all(exp.get(q,0)>=0 for _,q,*_ in vv)
 margin=sum(c*values[n] for n,c in exp.items())-lhs;imargin=sum(c*inc[n] for n,c in exp.items())-lhs
 assert margin<F(-1,100000) and imargin>=0
 # Exact formal polynomial and published row checks at additional atoms.
 rng=random.Random(3021)
 for z in [[F((a//(3**i))%3,2) for i in range(4)] for a in range(81)]+[[F(rng.randrange(2049),2048) for i in range(4)] for j in range(200)]:
  x=[l+(u-l)*zz for (n,q,*_),zz in zip(vv,z) for l,u in [bounds[n]]]
  av=[ev(a,x) for a in arguments];A,B,G,D,E=av;direct=A*A+B*B+G*G+D*D+E*E-2*A*B-2*B*G-2*G*D-2*D*E+2*A*G+2*B*D+2*G*E
  assert direct==ev(formal,x)>=0
  graph={}
  for i,(n,q,*_) in enumerate(vv):graph[n]=x[i];graph[q]=x[i]*x[i]
  for i,(n,v) in enumerate(pp):graph[n]=x[i]*x[i+1]
  assert sum(c*graph[n] for n,c in exp.items())>=lhs
 stats=re.findall(r'^  pathcuts\s*:\s*(.*)$',log,re.M);assert len(stats)==1
 fields=stats[0].split();assert int(fields[9])==1 and int(fields[11])==1
 assert 'solution is feasible in original problem' in log
 rows.append({'name':name,'round':int(head[1]),'mask':mask,'scale':ss,'paths':paths,'factor':str(factor),'native_margin':str(margin),'native_margin_float':float(margin),'incumbent_graph_margin':str(imargin),'reserve':str(reserve),'rhs_weakening':str(rhs+reserve-lhs),'extra_exact_atoms':281,'applied':int(fields[9]),'direct_applied':int(fields[11]),'exec_time_display':fields[0],'log_sha256':sha(file)})
# Independent signature extraction (including every LP row's calls and iterations).
off=[]
for name in ['nvs17','nvs19','nvs24','ex4_1_1']:
 signatures=[]
 for arm in ['baseline','off','default']:
  for rep in range(2):
   file=P/f'off-{name}-{arm}-{rep}.log';t=file.read_text();assert 'time limit reached' not in t and 'pathcuts: certified' not in t
   sig={}
   for lab in ['SCIP Status','Solving Nodes']:
    sig[lab]=re.findall(r'^'+lab+r'\s*:\s*(.*)$',t,re.M)[-1]
   for lab in ['Primal Bound','Dual Bound']:
    sig[lab]=re.findall(r'^  '+lab+r'\s*:\s*(\S+)',t,re.M)[-1]
   lp=t.split('LP                 :')[-1].split('Solution           :')[0]
   sig['lp_components']={lab:rest.split()[1:3] for lab,rest in re.findall(r'^  (primal LP|dual LP|lex dual LP|barrier LP|diving/probing LP|strong branching)\s*:\s*(.*)$',lp,re.M)}
   assert sig['lp_components'];signatures.append(sig)
 assert all(s==signatures[0] for s in signatures)
 off.append({'name':name,'six_signatures_equal':True,'signature':signatures[0]})
builds=[]
for mode in ['release','debug']:
 rec=json.loads((P/mode/'receipt.json').read_text());assert sha(P/mode/'scip')==rec['binary_sha256']
 for n,h in rec['source'].items():assert sha(n)==h
 for n,h in rec['reused_objects'].items():assert sha(n)==h
 # Count objects in actual final link, ignoring previous-mode receipt accumulation.
 command=rec['commands'][-1];objects=[x for x in command if x.endswith('.o')];assert len(objects)==436
 builds.append({'mode':mode,'binary_sha256':rec['binary_sha256'],'actual_link_objects':len(objects),'verified_recorded_reused_objects':len(rec['reused_objects'])})
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=S,text=True).strip()
(O/'independent-results.json').write_text(json.dumps({'head':head,'native_rows':rows,'OFF_checks':off,'builds':builds},indent=2)+'\n');print('PASS: formal-polynomial native certificates, 1124 additional exact atoms, 24 recorded repeated OFF signatures and current build identities')
