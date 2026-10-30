"""Read-only cached strict-native JC02 source scout, no solver executions/export.
Floats only rank capped-U candidates; exact dyadic reconstruction independently
re-evaluates selected rows and necessary edge screens. Not a completeness test.
"""
from pathlib import Path
from fractions import Fraction as R
import itertools,json,hashlib,time
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/scip/release-87540072/source-gate')
O=Path(__file__).resolve().parent

def points(f):
 p=None
 for line in f.read_text().splitlines():
  t=line.split('\t')
  if t[0]=='POINT':
   if p:yield p
   p={'number':int(t[1]),'vs':{},'sq':{},'ed':{}}
  elif t[0]=='VAR':p['vs'][int(t[1])]=[t[2],int(t[3]),*[float.fromhex(s) for s in t[4:7]]]
  elif t[0] in ('SQUARE','PRODUCT'):
   a,b,q,pos,neg=map(int,t[1:6]);v=float.fromhex(t[6]);z=(q,pos,neg,v)
   if t[0]=='SQUARE':p['sq'][a]=z
   else:p['ed'][tuple(sorted((a,b)))]=z
 if p:yield p

def data(p,exact=False):
 vs,sq,ed=p['vs'],p['sq'],p['ed'];m={};Q={};V={};cast=R if exact else float
 for i,(_,typ,lo,hi,v) in vs.items():
  if not(-1e20<lo<hi<1e20):continue
  if typ!=0 and not(i in sq and sq[i][0]>=0 and sq[i][1]>0):continue
  l,u,z=map(cast,(lo,hi,v));w=u-l;q=z if typ==0 else cast(sq[i][3])
  m[i]=(z-l)/w;Q[i]=(q-2*l*z+l*l)/(w*w)
 for (i,j),z in ed.items():
  if i not in m or j not in m or z[0]<0 or z[1]<=0 or z[2]<=0:continue
  li,ui,xi=map(cast,vs[i][2:]);lj,uj,xj=map(cast,vs[j][2:]);V[i,j]=(cast(z[3])-li*xj-lj*xi+li*lj)/((ui-li)*(uj-lj))
 return m,Q,V

def reflected(path,mask,m,Q,V):
 mm=[];qq=[];ee=[]
 for k,i in enumerate(path):
  c=mask>>k&1;t=1-2*c;mm.append(c+t*m[i]);qq.append(c+2*c*t*m[i]+Q[i])
 for k,(i,j) in enumerate(zip(path,path[1:])):
  c=mask>>k&1;d=mask>>(k+1)&1;t=1-2*c;u=1-2*d
  ee.append(c*d+c*u*m[j]+t*d*m[i]+t*u*V[tuple(sorted((i,j)))])
 return mm,qq,ee

def value(path,mask,m,Q,V):
 mm,qq,ee=reflected(path,mask,m,Q,V);A=sum(qq)-2*ee[0]+2*ee[1]-2*ee[2];D=mm[0]-mm[1]-mm[2]+mm[3]
 cand=[R(1),R(16)] if isinstance(A,R) else [1.,16.]
 if A>0 and 1<-D/A<16:cand.append(-D/A)
 U=min(cand,key=lambda u:1+A*u*u+2*D*u);val=1+A*U*U+2*D*U;norm=1+10*U*U+8*U
 return val/norm,val,U

def screens(path,m,Q,V):
 bad=[]
 for i in path:
  if min(m[i],1-m[i],Q[i]-m[i]*m[i])<0:bad.append(('node',i))
 for i,j in zip(path,path[1:]):
  v=V[tuple(sorted((i,j)))];a=Q[i]-m[i]*m[i];b=Q[j]-m[j]*m[j];c=v-m[i]*m[j]
  if min(v,m[i]-v,m[j]-v,1-m[i]-m[j]+v)<0:bad.append(('rlt',(i,j)))
  if a*b-c*c<0:bad.append(('covariance',(i,j)))
 return bad

def run():
 start=time.monotonic();out=[]
 for f in sorted((B/'strict-native').glob('*.log')):
  records=[]
  for p in list(points(f))[-2:]:
   m,Q,V=data(p);ad={i:[] for i in m}
   for i,j in V:ad[i].append(j);ad[j].append(i)
   top=[];count=0;cap=False
   for b in sorted(ad):
    for d in sorted(ad[b]):
     for i in sorted(ad[b]):
      if i==d:continue
      for j in sorted(ad[d]):
       path=(i,b,d,j)
       if len(set(path))<4 or path>path[::-1] or all(p['vs'][v][1]==0 for v in path):continue
       if count>=10000:cap=True;break
       count+=1
       for mask in range(16):
        r,val,u=value(path,mask,m,Q,V)
        if r<0 and (len(top)<16 or r<top[-1][0]):
         top.append((r,path,mask));top.sort();del top[16:]
      if cap:break
     if cap:break
    if cap:break
   em,eQ,eV=data(p,True);rows=[]
   for _,path,mask in top:
    r,val,u=value(path,mask,em,eQ,eV)
    rows.append({'path':path,'mask':mask,'U':str(u),'value':str(val),'unreflected_NU_reference_reserve':-float(r),'necessary_screen_failures':screens(path,em,eQ,eV)})
   records.append({'point':p['number'],'eligible_nodes':len(m),'eligible_edges':len(V),'enumerated_paths':count,'path_cap_reached':cap,'top_exact_rows':rows})
  out.append({'name':f.stem,'log_sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'records':records})
 result={'scope':'independent cached strict native scout only; no original/full-corpus census, no production/export/activation; last2 queries, first10000 reversal-unique mixed/nonbinary paths, all16 reflections, cappedU[1,16], exact repricing top16 float candidates','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'wall_s':time.monotonic()-start,'results':out}
 (O/'independent-cached-path-scout.json').write_text(json.dumps(result,indent=2)+'\n')
 print('models',len(out),'structural',sum(any(r['enumerated_paths'] for r in x['records']) for x in out),'negative',sum(bool(r['top_exact_rows']) for x in out for r in x['records']),'seconds',result['wall_s'])
 for x in out:
  rows=[(r['point'],row) for r in x['records'] for row in r['top_exact_rows']]
  if rows:
   _,best=max(rows,key=lambda x:x[1]['unreflected_NU_reference_reserve']);print(x['name'],best)
if __name__=='__main__':run()
