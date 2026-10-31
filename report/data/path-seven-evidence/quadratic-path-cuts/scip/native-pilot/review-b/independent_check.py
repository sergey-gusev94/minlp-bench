from pathlib import Path
from fractions import Fraction as F
from itertools import product
import hashlib,json,re,math,subprocess,csv
P=Path(__file__).resolve().parent.parent;D=Path(__file__).resolve().parent;S=Path('/home/sgusev/repo/scip-dev');O=P.parent/'release-35233f68'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
f=lambda s:F(float.fromhex(s))
ZERO=(0,0,0,0)
def add(a,b):
 out=dict(a)
 for m,c in b.items():out[m]=out.get(m,F(0))+c
 return {m:c for m,c in out.items() if c}
def mul(a,b):
 out={}
 for m,c in a.items():
  for n,d in b.items():
   key=tuple(x+y for x,y in zip(m,n));out[key]=out.get(key,F(0))+c*d
 return {m:c for m,c in out.items() if c}
def scale(a,k):return {m:c*k for m,c in a.items() if c*k}
def constant(c):return {ZERO:F(c)} if c else {}
def expansion(v,mask,s):
 ell=[]
 for i,x in enumerate(v):
  l,u=x['l'],x['u'];t=1-2*((mask>>i)&1);m=list(ZERO);m[i]=1;ell.append({ZERO:F((mask>>i)&1)-t*l/(u-l),tuple(m):F(t)/(u-l)})
 a,b,d,e=[scale(z,k) for z,k in zip(ell,[s[0],s[1],s[3],s[4]])];g=constant(s[2]);terms=[a,b,g,d,e];poly={}
 for z in terms:poly=add(poly,mul(z,z))
 for i,j,k in [(0,1,-2),(1,2,-2),(2,3,-2),(3,4,-2),(0,2,2),(1,3,2),(2,4,2)]:poly=add(poly,scale(mul(terms[i],terms[j]),k))
 return poly
results=[]
for name in ['nvs17','nvs19','nvs24','nvs13']:
 logname=name+('-limited-on.log' if name=='nvs13' else '-on.log');txt=(P/logname).read_text();src=re.search(r'pathcuts: source mask (\d+) scale (\d+) paths (\d+)',txt);mask,choice,paths=map(int,src.groups());s=[[3,3,1,3,3],[7,8,2,2,0]][choice]
 verts=[]
 for line in txt.splitlines():
  t=line.split()
  if t[:2]==['pathcuts:','vertex']:
   verts.append(dict(zip(['name','qname','l','u','mean','square','best'],[t[2],t[3],*map(f,t[4:])])) )
 ps=[(t[2],f(t[3])) for line in txt.splitlines() if (t:=line.split())[:2]==['pathcuts:','product']]
 output={t[2]:f(t[3]) for line in txt.splitlines() if (t:=line.split())[:2]==['pathcuts:','term']}
 lhs=f(re.search(r'pending before 0, lhs (\S+)',txt).group(1));poly=expansion(verts,mask,s);co={};ranges={};live={};best={}
 for i,v in enumerate(verts):
  m=list(ZERO);m[i]=1;m=tuple(m);q=tuple(2*x for x in m)
  co[v['name']]=poly.get(m,F(0));co[v['qname']]=poly.get(q,F(0));ranges[v['name']]=(v['l'],v['u']);qs=[v['l']**2,v['u']**2];ranges[v['qname']]=(0 if v['l']<=0<=v['u'] else min(qs),max(qs));live[v['name']]=v['mean'];live[v['qname']]=v['square'];best[v['name']]=v['best'];best[v['qname']]=v['best']**2
 for i,(n,val) in enumerate(ps):
  m=list(ZERO);m[i]=m[i+1]=1;co[n]=poly.get(tuple(m),F(0));rr=[x*y for x in [verts[i]['l'],verts[i]['u']] for y in [verts[i+1]['l'],verts[i+1]['u']]];ranges[n]=min(rr),max(rr);live[n]=val;best[n]=verts[i]['best']*verts[i+1]['best']
 first=next(n for n in co if co[n] and n in output);raw=float(output[first]/co[first]);factor=F(2)**round(math.log2(raw));assert factor>0
 for n,c in co.items():assert abs(float(output.get(n,F(0))-c*factor))<1e-12,(n,c,factor)
 reserve=sum(min((output.get(n,F(0))-factor*c)*L,(output.get(n,F(0))-factor*c)*U) for n,c in co.items() for L,U in [ranges[n]])
 safe=-poly.get(ZERO,F(0))*factor+reserve;assert lhs<=safe
 margin=sum(c*live[n] for n,c in output.items())-lhs;bm=sum(c*best[n] for n,c in output.items())-lhs
 assert margin<F(-1,100000);assert bm>=0;assert all(output.get(v['qname'],F(0))>=0 for v in verts)
 checked=0
 for atom in product([F(0),F(1,3),F(1,2),F(1)],repeat=4):
  w=[v['l']+(v['u']-v['l'])*z for v,z in zip(verts,atom)];z=[1-a if mask>>i&1 else a for i,a in enumerate(atom)];a,b,g,d,e=[s[0]*z[0],s[1]*z[1],s[2],s[3]*z[2],s[4]*z[3]];fan=a*a+b*b+g*g+d*d+e*e-2*a*b-2*b*g-2*g*d-2*d*e+2*a*g+2*b*d+2*g*e;formal=sum(c*math.prod(x**k for x,k in zip(w,m)) for m,c in poly.items());assert fan==formal>=0
  values={}
  for i,v in enumerate(verts):values[v['name']]=w[i];values[v['qname']]=w[i]**2
  for i,(n,_) in enumerate(ps):values[n]=w[i]*w[i+1]
  assert sum(c*values[n] for n,c in output.items())>=lhs;checked+=1
 assert 'solution is feasible in original problem' in txt
 # Header gives the separator's applied-cut count independently of the log message.
 header=next(l for l in txt.splitlines() if l.startswith('Separators'))
 stats=next(l for l in txt.splitlines() if l.startswith('  pathcuts'))
 results.append({'name':name,'mask':mask,'scale':s,'paths':paths,'factor':str(factor),'lhs':str(lhs),'safe_exact_rhs':str(safe),'exported_query_margin':float(margin),'incumbent_graph_margin':float(bm),'atoms':checked,'stats_header':header,'stats':stats,'source_log_sha256':sha(P/logname)})
old=json.loads((O/'evidence-manifest.json').read_text());oldchecked=0
for n,r in old['files'].items():assert sha(O/n)==r['sha256'],n;oldchecked+=1
# Rehash entire frozen input census and current structural declaration.
census=json.loads((O/'census.json').read_text());inputs=0
for r in census['instances']:assert sha(Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(r['name']+'.nl'))==r['nl_sha256'];inputs+=1
assert (P/'prospective.txt').read_bytes()==(O/'prospective.txt').read_bytes()
# Check the test executable without touching author output.
r=subprocess.run([str(P/'debug/test-pathcuts'),'--verbose','--jobs=1'],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(D/'test-rerun.log').write_text(r.stdout);assert r.returncode==0
out={'PASS':True,'live_rows':results,'preserved_frozen_packet_entries':oldchecked,'corpus_inputs_rehashed':inputs,'test_exit':r.returncode,'checker_sha256':sha(__file__)};(D/'independent_check.results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
