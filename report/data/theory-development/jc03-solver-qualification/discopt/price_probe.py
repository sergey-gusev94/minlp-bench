"""Bounded source-admission probe, not production code or a global no-cut oracle."""
from fractions import Fraction as F
from itertools import product
import json,sys,time

def form(bands):
 A,B,C,D=map(F,bands);mu=(B*D-A*C)/(B-A+D-C)
 w1=(C-mu)/(C-A);w2=(mu-A)/(C-A);v1=(D-mu)/(D-B);v2=(mu-B)/(D-B)
 return ((A+C)*mu-A*C,-mu,F(1)),((w1,-w1*A,w1),(w2,-w2*C,w2),(v1,v1*B,-v1),(v2,v2*D,-v2))

def clip(hub,roles,lit,assignment):
 # hub is coefficients c0,c1,c2 on normalized hub parameter [0,1].
 lines=[];knots={F(0),F(1)}
 for (d,e,f),idx in zip(roles,assignment):
  A,B,D=lit[idx];a=e*A;b=f*B-a
  if D<=0:return None
  lines.append((a,b,d*D))
  if b and 0<-a/b<1:knots.add(-a/b)
 knots=sorted(knots);xs=set(knots)
 for lo,hi in zip(knots,knots[1:]):
  c0,c1,c2=hub;mid=(lo+hi)/2
  for a,b,D in lines:
   if a+b*mid<0:c0-=a*a/D;c1-=2*a*b/D;c2-=b*b/D
  if c2>0 and lo<-c1/(2*c2)<hi:xs.add(-c1/(2*c2))
 def val(x):return hub[0]+hub[1]*x+hub[2]*x*x-sum(min(F(0),a+b*x)**2/D for a,b,D in lines)
 x=min(xs,key=val);return val(x),x

def carriers(s):
 n=s['n_orig'];sq={};edges={}
 for k,i,w,p in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p']):
  if k==1 and p==2 and i<n:sq[i]=w
 for z,w in enumerate(s['blf_w']):
  ap=s['blf_a_ptr'];bp=s['blf_b_ptr'];a=s['blf_a_cols'][ap[z]:ap[z+1]];b=s['blf_b_cols'][bp[z]:bp[z+1]]
  if len(a)==len(b)==1 and s['blf_a_coeffs'][ap[z]]==s['blf_b_coeffs'][bp[z]]==1 and s['blf_a_const'][z]==s['blf_b_const'][z]==0 and a[0]!=b[0] and max(a[0],b[0])<n:edges[tuple(sorted((a[0],b[0])))]=w
 return sq,edges

def scan(s,x,bands_list=((1,2,3,4),(1,2,4,6),(1,3,4,6),(1,2,3,6)),grid=17):
 sq,edges=carriers(s);v=list(map(F,x));lo=list(map(F,s['global_lo']));hi=list(map(F,s['global_hi']));means={i:(v[i]-lo[i])/(hi[i]-lo[i]) for i in sq if hi[i]>lo[i]};seconds={i:(v[sq[i]]-2*lo[i]*v[i]+lo[i]**2)/(hi[i]-lo[i])**2 for i in means};best=None;attempts=0
 for center in means:
  leaves=[i for i in means if i!=center and tuple(sorted((i,center))) in edges]
  if len(leaves)<4:continue
  p,u=means[center],seconds[center]
  products={i:(v[edges[tuple(sorted((i,center)))]]-lo[center]*v[i]-lo[i]*v[center]+lo[i]*lo[center])/((hi[i]-lo[i])*(hi[center]-lo[center])) for i in leaves}
  for reverse in (False,True):
   pp,uu=(1-p,1-2*p+u) if reverse else (p,u)
   for const in (False,True):
    lit=[];names=[]
    for i in leaves:
     m,Q=means[i],seconds[i];V=m-products[i] if reverse else products[i]
     for neg in (False,True):
      A,B,D=((1-pp-m+V,pp-V,1-2*m+Q) if neg else (m-V,V,Q))
      if const:A=1-m if neg else m
      if D>0:lit.append((A,B,D));names.append((i,neg))
    if not lit:continue
    for bands in bands_list:
     (a,b,c),roles=form(bands)
     hrr,hrs,hss=(F(1),pp,uu) if const else (1-2*pp+uu,pp-uu,uu)
     hub=(a*hrr,-2*a*hrr+2*b*hrs,a*hrr-2*b*hrs+c*hss)
     seen=set()
     for gx in range(grid):
      xx=F(gx,grid-1);ass=tuple(max(range(len(lit)),key=lambda k:max(F(0),-e*(1-xx)*lit[k][0]-f*xx*lit[k][1])**2/(d*lit[k][2])) for d,e,f in roles)
      if ass in seen:continue
      seen.add(ass);attempts+=1;r=clip(hub,roles,lit,ass)
      if r and (best is None or r[0]<best['exact_value']):best=dict(exact_value=r[0],parameter=r[1],center=center,reverse=reverse,const=const,bands=bands,assignment=[names[k] for k in ass])
 return dict(attempts=attempts,best=None if best is None else {**best,'value_float':float(best['exact_value']),'exact_value':str(best['exact_value']),'parameter':str(best['parameter'])})
if __name__=='__main__':
 r=json.load(open(sys.argv[1]));out=[]
 for ci,call in enumerate(r['calls']):
  for oi,o in enumerate(call['observations']):
   if o.get('x') and o['id']==1 and o['status']=='optimal':out.append(dict(call=ci,observation=oi,**scan(call['spec_and_options'],o['x'])))
 print(json.dumps(out,indent=2))
