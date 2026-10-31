"""Read-only bounded native-source JC03 gap search. No solver row is exported.
Floating winner proposals have no authority; all selected embeddings are repriced
with Fraction from the actual binary64 hex records and exact affine maps.
"""
from pathlib import Path
from fractions import Fraction as R
import json,sys,itertools,hashlib
P=Path(__file__).resolve().parent
MENU=[(1,2,3,4),(1,2,4,5),(1,3,4,6)]
def form(th):
 A,B,C,D=map(R,th);mu=(B*D-A*C)/(B-A+D-C);w1=(C-mu)/(C-A);w2=(mu-A)/(C-A);v1=(D-mu)/(D-B);v2=(mu-B)/(D-B)
 return ((A+C)*mu-A*C,-mu,R(1)),[(w1,-w1*A,w1),(w2,-w2*C,w2),(v1,v1*B,-v1),(v2,v2*D,-v2)]
def points(path):
 data={};vs={};squares={};edges={};number=0
 def finish():return {'vars':vs.copy(),'squares':squares.copy(),'edges':edges.copy(),'number':number}
 for line in path.read_text(errors='replace').splitlines():
  t=line.split('\t')
  if t[0]=='POINT':
   if number:yield finish()
   number=int(t[1]);vs={};squares={};edges={}
  elif t[0]=='VAR':vs[int(t[1])]=(t[2],int(t[3]),R(float.fromhex(t[4])),R(float.fromhex(t[5])),R(float.fromhex(t[6])))
  elif t[0] in ('SQUARE','PRODUCT'):
   a,b,q,pos,neg=map(int,t[1:6]);v=R(float.fromhex(t[6]));z=(q,pos,neg,v)
   if t[0]=='SQUARE':squares[a]=z
   else:edges[tuple(sorted((a,b)))]=z
 if number:yield finish()
def queries(p):
 vs=p['vars'];sq=p['squares'];ed=p['edges']
 good=lambda v:abs(vs[v][2])<10**20 and abs(vs[v][3])<10**20 and vs[v][2]<vs[v][3]
 diag=lambda v:vs[v][1]==0 or v in sq and sq[v][0]>=0 and sq[v][1]>0
 def moment(v):
  _,_,l,u,m=vs[v];q=m if vs[v][1]==0 else sq[v][3];w=u-l
  return (m-l)/w,(q-2*l*m+l*l)/(w*w)
 for c in sorted(vs):
  if not good(c) or not diag(c):continue
  leaves=[];mp,up=moment(c);lc,uc=vs[c][2:4];wc=uc-lc;mc=vs[c][4]
  for (a,b),z in sorted(ed.items()):
   if c not in (a,b) or z[0]<0 or z[1]<=0 or z[2]<=0:continue
   i=b if a==c else a
   if i==c or not good(i) or not diag(i):continue
   m,Q=moment(i);li,ui=vs[i][2:4];mi=vs[i][4];V=(z[3]-lc*mi-li*mc+lc*li)/(wc*(ui-li));leaves.append((i,m,Q,V))
  if len(leaves)>=4 and not(vs[c][1]==0 and all(vs[i][1]==0 for i,*_ in leaves)):yield c,mp,up,leaves[:64]
def reprice(hub,roles,H,lits,emb):
 # F and recovered gamma at all exact rational clipping boundaries/vertices.
 a,b,c=hub;hr,hs,ht=H
 base=[a*hr,-2*a*hr+2*b*hs,a*hr-2*b*hs+c*ht]
 lines=[];knots={R(0),R(1)}
 for (d,e,f),i in zip(roles,emb):
  A,B,D=lits[i][2:];l=e*A;k=f*B-e*A;lines.append((d,l,k,D))
  if k and 0<-l/k<1:knots.add(-l/k)
 knots=sorted(knots);xs=set(knots)
 for lo,hi in zip(knots,knots[1:]):
  coeff=base.copy();mid=(lo+hi)/2
  for d,l,k,D in lines:
   if l+k*mid<0:
    coeff[0]-=l*l/(d*D);coeff[1]-=2*l*k/(d*D);coeff[2]-=k*k/(d*D)
  if coeff[2]>0:
   x=-coeff[1]/(2*coeff[2])
   if lo<x<hi:xs.add(x)
 best=None
 for x in sorted(xs):
  val=base[0]+base[1]*x+base[2]*x*x
  gam=[]
  for d,l,k,D in lines:
   L=l+k*x;g=max(R(0),-L)/(d*D);gam.append(g);val+=d*D*g*g+2*L*g
  if best is None or val<best[0]:best=(val,x,gam)
 return best
def run(name,folder="native"):
 seen=0;embeddings=0;negative=[];best=None;eligible_points=0
 for point in list(points(P/folder/(name+'.log')))[-2:]:
  for center,p,u,leaves in queries(point):
   eligible_points+=1
   for flip,constant,th in itertools.product(range(2),range(2),MENU):
    pp=1-p if flip else p;uu=1-2*p+u if flip else u;H=(R(1),pp,uu) if constant else (1-2*pp+uu,pp-uu,uu)
    lits=[]
    for i,m,Q,V in leaves:
     VV=m-V if flip else V
     for comp in range(2):
      A=(1-m if comp else m) if constant else (1-pp-m+VV if comp else m-VV)
      B=pp-VV if comp else VV;D=1-2*m+Q if comp else Q
      if D>0:lits.append((i,comp,A,B,D))
    if not lits:continue
    hub,roles=form(th);proposals=set()
    for k in range(33):
     x=k/32;emb=[]
     for d,e,f in roles:
      gains=[max(0.,-float(e*A)*(1-x)-float(f*B)*x)**2/float(d*D) for _,_,A,B,D in lits]
      emb.append(max(range(len(lits)),key=lambda j:(gains[j],-j)))
     proposals.add(tuple(emb))
    for emb in sorted(proposals):
     if embeddings>=512:
      return {'name':name,'log_sha256':hashlib.sha256((P/folder/(name+'.log')).read_bytes()).hexdigest(),'eligible_center_points':eligible_points,'repriced_embeddings':embeddings,'best_exact':str(best),'negative':negative,'cap_reached':True}
     embeddings+=1;v,x,gam=reprice(hub,roles,H,lits,emb)
     if best is None or v<best:best=v
     if v < -R(1,10**8):
      physical={lits[i][0] for i,g in zip(emb,gam) if g>0}
      item={'point':point['number'],'center':center,'center_flip':flip,'constant_hub':constant,'thresholds':th,'embedding':[(lits[i][0],lits[i][1]) for i in emb],'active_physical_leaves':len(physical),'x':str(x),'gamma':list(map(str,gam)),'exact_value':str(v),'float_value':float(v)}
      negative.append(item)
 return {'name':name,'log_sha256':hashlib.sha256((P/folder/(name+'.log')).read_bytes()).hexdigest(),'eligible_center_points':eligible_points,'repriced_embeddings':embeddings,'best_exact':str(best),'negative':negative}
if __name__=='__main__':
 names=Path(sys.argv[1]).read_text().split();out=[]
 for name in names:
  r=run(name);out.append(r);print(name,r['eligible_center_points'],r['repriced_embeddings'],len(r['negative']),flush=True)
 (P/'pricing.json').write_text(json.dumps({'scope':'bounded source-admission search; not production activation, not global absence proof','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'forms':MENU,'samples':33,'max_leaves':64,'last_points_only':2,'max_repriced_embeddings_per_instance':512,'product_contract':'explicit two-sided locks; positive-lock square or binary identity','results':out},indent=2)+'\n')
