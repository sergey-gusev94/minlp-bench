"""Bounded improvement: distinct-leaf proposals on scalar/edge-screened queries.
No directed physical row export, solver activation or completeness claim.
"""
from pathlib import Path
from fractions import Fraction as R
import importlib.util,json,itertools,hashlib
P=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('closure',P/'closure.py');cl=importlib.util.module_from_spec(sp);sp.loader.exec_module(cl);m=cl.m

def norm(hub,roles,lits,emb,x,gamma,flip,constant):
 def add(a,b):
  o=a.copy()
  for k,v in b.items():o[k]=o.get(k,R(0))+v
  return o
 def mul(a,b):
  o={}
  for k,v in a.items():
   for l,w in b.items():
    key=tuple(sorted(k+l));o[key]=o.get(key,R(0))+v*w
  return o
 def scale(a,v):return {k:w*v for k,w in a.items()}
 t={():R(1),(0,):R(-1)} if flip else {(0,):R(1)}
 r={():1-x} if constant else scale(add({():R(1)},scale(t,-1)),1-x)
 s=scale(t,x);a,b,c=hub
 q=add(add(scale(mul(r,r),a),scale(mul(r,s),2*b)),scale(mul(s,s),c))
 for (d,e,f),idx,g in zip(roles,emb,gamma):
  i,comp=lits[idx][:2];z=scale({():R(1),(i+1,):R(-1)} if comp else {(i+1,):R(1)},g)
  q=add(q,add(scale(mul(z,z),d),scale(mul(add(scale(r,e),scale(s,f)),z),2)))
 return sum(abs(v) for v in q.values())

def run():
 out=[];count=0
 for folder,names in [('strict-native',(P/'strict-native-structural.txt').read_text().split())]:
  for name in names:
   instance_priced=0;instance_queries=0
   for pt in list(m.points(P/folder/(name+'.log')))[-2:]:
    for center,p,u,leaves in m.queries(pt):
     leaves=[leaf for leaf in leaves if all(v >= -cl.TOL for v in cl.screen(p,u,[leaf]).values())]
     if len(leaves)<4:continue
     if instance_queries>=8 or instance_priced>=512:continue
     instance_queries+=1
     count+=1;record={'folder':folder,'name':name,'point':pt['number'],'center':center,'repriced':0,'negative':[],'cap_reached':False};stop=False
     for flip,constant,th in itertools.product(range(2),range(2),m.MENU):
      pp=1-p if flip else p;uu=1-2*p+u if flip else u;H=(R(1),pp,uu) if constant else (1-2*pp+uu,pp-uu,uu);lits=[]
      for i,mean,Q,V in leaves:
       VV=mean-V if flip else V
       for comp in range(2):
        A=(1-mean if comp else mean) if constant else (1-pp-mean+VV if comp else mean-VV)
        B=pp-VV if comp else VV;D=1-2*mean+Q if comp else Q
        if D>0:lits.append((i,comp,A,B,D))
      if len({l[0] for l in lits})<4:continue
      hub,roles=m.form(th);proposals=set()
      for k in range(33):
       x=k/32;tops=[]
       for d,e,f in roles:
        gains=[max(0.,-float(e*A)*(1-x)-float(f*B)*x)**2/float(d*D) for _,_,A,B,D in lits]
        best={}
        for idx,l in enumerate(lits):
         if l[0] not in best or gains[idx]>gains[best[l[0]]]:best[l[0]]=idx
        tops.append(sorted(best.values(),key=lambda j:(-gains[j],j))[:4])
       possibilities=[emb for emb in itertools.product(*tops) if len({lits[j][0] for j in emb})==4]
       def score(emb):return sum(max(0.,-float(e*lits[idx][2])*(1-x)-float(f*lits[idx][3])*x)**2/float(d*lits[idx][4]) for (d,e,f),idx in zip(roles,emb))
       if possibilities:proposals.add(max(possibilities,key=score))
      for emb in sorted(proposals):
       if record['repriced']>=512 or instance_priced>=512:record['cap_reached']=True;stop=True;break
       record['repriced']+=1;instance_priced+=1;v,x,gamma=m.reprice(hub,roles,H,lits,emb)
       if v<0:
        l1=norm(hub,roles,lits,emb,x,gamma,flip,constant)
        record['negative'].append({'value':str(v),'normalized_L1':str(l1),'relative_reserve':float(-v/l1),'active_physical_leaves':sum(g>0 for g in gamma),'thresholds':th,'flip':flip,'constant':constant,'embedding':[(lits[j][0],lits[j][1]) for j in emb],'x':str(x),'gamma':list(map(str,gamma))})
      if stop:break
     out.append(record)
     print(folder,name,pt['number'],center,record['repriced'],len(record['negative']),flush=True)
 (P/'strict-distinct-pricing.json').write_text(json.dumps({'scope':'strict variable-child observation; filter per-leaf necessary scalar/edge/covariance screens before bounded distinct proposals; not global absence or physical exported activation','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'eligible_queries':count,'forms':m.MENU,'samples':33,'max_repriced_per_query':512,'max_repriced_per_instance':512,'max_queries_per_instance':8,'last_points':2,'screen_tolerance':str(cl.TOL),'records':out},indent=2)+'\n')
if __name__=='__main__':run()
