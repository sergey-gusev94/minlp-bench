"""Independent exact reconstruction of the three actually published native rows."""
from pathlib import Path
from fractions import Fraction as F
import re,json,math,hashlib,csv,random
P=Path(__file__).resolve().parent;sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
with Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').open() as f:refs={r['name']:r for r in csv.DictReader(f,delimiter=';')}
results=[]
for name in ['nvs17','nvs19','nvs24','nvs13']:
 file=P/(name+('-limited-on.log' if name=='nvs13' else '-on.log'));out=file.read_text();row={n:F(float.fromhex(v)) for n,v in re.findall(r'^pathcuts: term (\S+) (\S+)$',out,re.M)}
 match=re.search(r'pathcuts: certified root row, round (\d+), pending before 0, lhs (\S+)',out);assert match
 lhs=F(float.fromhex(match[2]));mask,k,npaths=map(int,re.search(r'pathcuts: source mask (\d+) scale (\d+) paths (\d+)',out).groups())
 s=([3,3,1,3,3],[7,8,2,2,0])[k];r=[s[0],s[1],s[3],s[4]];lin=[2*s[2]*r[0],-2*s[2]*r[1],-2*s[2]*r[2],2*s[2]*r[3]];cross=[-2*r[0]*r[1],2*r[1]*r[2],-2*r[2]*r[3]]
 vertices=[];a=[];b=[];values={};bounds={};graph={};co={};constant=F(s[2]*s[2])
 def add(n,x):co[n]=co.get(n,F(0))+x
 for i,t in enumerate(re.findall(r'^pathcuts: vertex (.*)$',out,re.M)):
  n,q,lo,up,m,qq,inc=t.split();lo,up,m,qq,inc=map(lambda x:F(float.fromhex(x)),[lo,up,m,qq,inc]);assert lo<up
  vertices.append((n,q,lo,up,inc));values[n]=m;values[q]=qq;bounds[n]=(lo,up);bounds[q]=(F(0) if lo<=0<=up else min(lo*lo,up*up),max(lo*lo,up*up));graph[n]=inc;graph[q]=inc*inc
  t=1-2*((mask>>i)&1);b.append(F(t)/(up-lo));a.append(F((mask>>i)&1)-b[-1]*lo)
  constant+=r[i]**2*a[i]**2+lin[i]*a[i];add(n,2*r[i]**2*a[i]*b[i]+lin[i]*b[i]);add(q,r[i]**2*b[i]**2)
 assert len(vertices)==4
 for i,(n,pv) in enumerate(re.findall(r'^pathcuts: product (\S+) (\S+)$',out,re.M)):
  left,right=vertices[i],vertices[i+1];L,U=left[2:4];l,u=right[2:4];bounds[n]=(min(L*l,L*u,U*l,U*u),max(L*l,L*u,U*l,U*u));values[n]=F(float.fromhex(pv));graph[n]=left[4]*right[4]
  constant+=cross[i]*a[i]*a[i+1];add(left[0],cross[i]*b[i]*a[i+1]);add(right[0],cross[i]*a[i]*b[i+1]);add(n,cross[i]*b[i]*b[i+1])
 # Recover exact power-of-two normalization from a physical square coefficient.
 q=vertices[0][1];exponent=round(math.log2(float(row[q]/co[q])));factor=F(2)**exponent
 co={n:c*factor for n,c in co.items()};rhs=-constant*factor
 assert set(row)<=set(co)
 reserve=sum(min((row.get(n,F(0))-c)*bounds[n][0],(row.get(n,F(0))-c)*bounds[n][1]) for n,c in co.items())
 assert lhs<=rhs+reserve,'invalid directed physical row'
 assert all(row.get(v[1],0)>=0 for v in vertices),'negative square recession'
 native_margin=sum(c*values[n] for n,c in row.items())-lhs;inc_margin=sum(c*graph[n] for n,c in row.items())-lhs
 assert native_margin<F(-1,100000) and inc_margin>=0
 # Independently compare direct fan and exact expanded physical graph at box atoms.
 rng=random.Random(302);atoms=[[F((code//(3**i))%3,2) for i in range(4)] for code in range(81)]+[[F(rng.randrange(1001),1000) for _ in range(4)] for _ in range(128)]
 for z in atoms:
  gvals={};ls=[]
  for i,(n,q,lo,up,inc) in enumerate(vertices):
   w=lo+(up-lo)*z[i];gvals[n]=w;gvals[q]=w*w;ls.append(1-z[i] if (mask>>i)&1 else z[i])
  for i,(n,pv) in enumerate(re.findall(r'^pathcuts: product (\S+) (\S+)$',out,re.M)):gvals[n]=gvals[vertices[i][0]]*gvals[vertices[i+1][0]]
  A,B,G,D,E=s[0]*ls[0],s[1]*ls[1],F(s[2]),s[3]*ls[2],s[4]*ls[3]
  fan=A*A+B*B+G*G+D*D+E*E-2*A*B-2*B*G-2*G*D-2*D*E+2*A*G+2*B*D+2*G*E
  assert fan>=0 and sum(c*gvals[n] for n,c in co.items())-rhs==fan*factor
  assert sum(c*gvals[n] for n,c in row.items())>=lhs
 line=re.search(r'^  pathcuts\s*:\s*(.*)$',out,re.M).group(1).split();assert int(line[9])==1 and int(line[11])==1
 assert 'solution is feasible in original problem' in out
 dual=float(re.findall(r'^  Dual Bound\s*:\s*(\S+)',out,re.M)[-1]);assert dual<=float(refs[name]['dualbound'])+1e-6
 results.append({'name':name,'log_sha256':sha(file),'round':int(match[1]),'pending_before':0,'scale':s,'mask':mask,'paths':npaths,'physical_columns':len(row),'factor':str(factor),'directed_reserve_exact':str(reserve),'rhs_extra_weakening_exact':str(rhs+reserve-lhs),'exact_native_margin':str(native_margin),'native_margin':float(native_margin),'incumbent_graph_margin':float(inc_margin),'graph_atoms':len(atoms),'row_applied':1,'original_point_check':'SCIP floating original feasibility; exact graph row margin for stored incumbent values','dual_bound':dual,'reference_primal':refs[name]['primalbound'],'reference_dual':refs[name]['dualbound'],'separator_exec_seconds_displayed':line[0]})
result={'PASS':True,'source_sha256':sha(__file__),'reference_csv_sha256':sha('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),'results':results,'limitations':['No reference point is available. Exact arithmetic checks stored native row/source values; original-model feasibility is SCIP floating contract.','Rows need not improve immediate root objective; no speed claim.','Pending zero is ordinary policy strengthening, not exhaustive closure.','Prior six-row/joint no-objective-increment counterfactuals remain immutable.']}
(P/'native-certificate.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
