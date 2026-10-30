"""Exact, offline square/minor study. No solver imports, LPs, or timing claims."""
from fractions import Fraction as F
from pathlib import Path
import json,math
O=Path(__file__).resolve().parent
D=O/'inputs/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/improvement-investigation'
BIT=4096

def Q(x):
 if isinstance(x,float) and not math.isfinite(x):raise ValueError('nonfinite')
 v=F(x)
 if max(v.numerator.bit_length(),v.denominator.bit_length())>BIT:raise ValueError('bit_cap')
 return v

def direction(a,b,d):
 """Complete rational sign oracle; output normalized to infinity norm one."""
 if a<0:v=(F(1),F(0));why='negative_diagonal_i'
 elif d<0:v=(F(0),F(1));why='negative_diagonal_j'
 elif a*d-b*b>=0:return None,'PSD_including_singular'
 elif a>=d and a>0:v=(-b,a);why='positive_pivot_i'
 elif d>0:v=(d,-b);why='positive_pivot_j'
 else:v=(F(1),F(-1 if b>0 else 1));why='zero_diagonals'
 z=max(map(abs,v));v=tuple(Q(t/z) for t in v)
 assert a*v[0]**2+2*b*v[0]*v[1]+d*v[1]**2<0
 return v,why

def pair_proposal(a,b,d,normalize=True):
 """Additional pair direction even if a diagonal is negative; no completeness claim."""
 if a*d-b*b<0 and max(a,d)>0:
  v=(-b,a) if a>=d else (d,-b)
 elif a+d-2*abs(b)<0:v=(F(1),F(-1 if b>=0 else 1))
 else:return None
 if not normalize:return tuple(map(Q,v))
 z=max(map(abs,v));return tuple(Q(t/z) for t in v)

def maps(s):
 n,N=s['n_orig'],s['n_cols']
 if not 1<=n<=256 or N>1024:raise ValueError('size')
 if len(s['term_kind'])+len(s['blf_w'])>1024:raise ValueError('descriptors')
 sq={};edges={};outputs=[]
 # Inspect all owners, including unsupported ones, before selecting outputs.
 for kind,i,j,w,p in zip(s['term_kind'],s['term_i'],s['term_j'],s['term_out'],s['term_p'],strict=True):
  outputs.append(w)
  if kind==1 and p==2 and 0<=i<n:
   if i in sq:raise ValueError('ambiguous_square')
   sq[i]=w
  elif kind==0 and 0<=i<j<n:
   if (i,j) in edges:raise ValueError('ambiguous_edge')
   edges[i,j]=w
 for k,w in enumerate(s['blf_w']):
  outputs.append(w);ij=[];ok=True
  for side in ['a','b']:
   p=s['blf_'+side+'_ptr'];cols=s['blf_'+side+'_cols'][p[k]:p[k+1]];co=s['blf_'+side+'_coeffs'][p[k]:p[k+1]]
   if len(cols)!=1 or co!=[1.0] or s['blf_'+side+'_const'][k]!=0 or not 0<=cols[0]<n:ok=False
   else:ij.append(cols[0])
  if ok and ij[0]!=ij[1]:
   key=tuple(sorted(ij))
   if key in edges:raise ValueError('ambiguous_edge')
   edges[key]=w
 if len(outputs)!=len(set(outputs)) or any(not n<=w<N for w in outputs):raise ValueError('aliased_output')
 vertices=sorted(sq)
 bounds={}
 for i in vertices:
  l,h=Q(s['global_lo'][i]),Q(s['global_hi'][i])
  if not l<h or max(abs(l),abs(h))>=10**20:raise ValueError('nonfinite_fixed_or_sentinel_box')
  bounds[i]=(l,h)
 edges={ij:w for ij,w in edges.items() if all(i in sq for i in ij)}
 return sq,edges,bounds

def atom_ranges(sq,ed,bounds):
 r=dict(bounds)
 for i,w in sq.items():
  l,h=bounds[i];r[w]=(F(0) if l<=0<=h else min(l*l,h*h),max(l*l,h*h))
 for (i,j),w in ed.items():
  products=[a*b for a in bounds[i] for b in bounds[j]];r[w]=(min(products),max(products))
 return r

def row(sq,ed,bounds,x,ids,v):
 # Physical square (c+sum v_i*x_i)^2 >=0; center is exact saved query.
 v=[Q(t) for t in v];c=Q(-sum(t*x[i] for i,t in zip(ids,v)))
 coeff={}
 def add(k,a):coeff[k]=Q(coeff.get(k,F(0))+a)
 for i,t in zip(ids,v):add(i,2*c*t);add(sq[i],t*t)
 if len(ids)==2:add(ed[tuple(sorted(ids))],2*v[0]*v[1])
 coeff={k:a for k,a in coeff.items() if a};rhs=-c*c
 magnitude=max([F(1),abs(rhs)]+list(map(abs,coeff.values())))
 exponent=max(0,magnitude.numerator.bit_length()-magnitude.denominator.bit_length())
 scale=F(2)**exponent
 if scale<magnitude:scale*=2
 coeff={k:Q(a/scale) for k,a in coeff.items()};rhs=Q(rhs/scale)
 exact_gap=rhs-sum(a*x[k] for k,a in coeff.items())
 rr=atom_ranges(sq,ed,bounds)
 final={k:Q(float(a)) for k,a in coeff.items()}
 reserve=sum(min((final[k]-a)*rr[k][0],(final[k]-a)*rr[k][1]) for k,a in coeff.items())
 target=rhs+reserve
 f=float(target)
 if not math.isfinite(f):raise ValueError('rhs_nonfinite')
 if Q(f)>target:f=math.nextafter(f,-math.inf)
 out_rhs=Q(f)
 assert out_rhs<=target
 assert all(final.get(sq[i],F(0))>=0 for i in ids)
 gap=out_rhs-sum(a*x[k] for k,a in final.items())
 norm=sum(a*a for a in final.values())
 status='exported' if gap>F(1,10**9)*(1+abs(out_rhs)) else ('nonviolated' if exact_gap<=0 else 'insufficient_margin')
 return dict(ids=ids,v=list(v),center=c,scale=scale,exact_coeff=coeff,exact_rhs=rhs,coeff=final,rhs=out_rhs,reserve=reserve,exact_gap=exact_gap,gap=gap,status=status,efficacy2=gap*gap/norm if gap>0 and norm else F(0))

def one(s,x,label):
 sq,ed,bd=maps(s);x=list(map(Q,x[:s['n_cols']]))
 C={i:Q(x[w]-x[i]**2) for i,w in sq.items()};attempts=[];classify=[]
 for i in sorted(sq):
  for family,v in [('physical_unit',[F(1)])]:attempts.append(dict(family=family,**row(sq,ed,bd,x,[i],v)))
 for (i,j),w in sorted(ed.items()):
  a,b,d=C[i],Q(x[w]-x[i]*x[j]),C[j]
  oracle,why=direction(a,b,d)
  classify.append(dict(ids=[i,j],a=a,b=b,d=d,det=a*d-b*b,oracle=oracle,reason=why))
  wi,wj=(bd[k][1]-bd[k][0] for k in [i,j])
  for sign in [-1,1]:attempts.append(dict(family='normalized_pm',**row(sq,ed,bd,x,[i,j],[1/wi,sign/wj])))
  for family,aa,bb,dd,units in [('physical_rational',a,b,d,[F(1),F(1)]),('normalized_rational',a/wi**2,b/(wi*wj),d/wj**2,[wi,wj])]:
   v=pair_proposal(aa,bb,dd)
   if v is None:
    attempts.append(dict(family=family,ids=[i,j],status='no_negative_pair_proposal'));continue
   attempts.append(dict(family=family,**row(sq,ed,bd,x,[i,j],[v[k]/units[k] for k in range(2)])))
  raw=pair_proposal(a,b,d,normalize=False)
  if raw is None:attempts.append(dict(family='physical_unscaled_pivot',ids=[i,j],status='no_negative_pair_proposal'))
  else:attempts.append(dict(family='physical_unscaled_pivot',**row(sq,ed,bd,x,[i,j],raw)))
  v=pair_proposal(a,b,d)
  if v is None:attempts.append(dict(family='physical_dyadic16',ids=[i,j],status='no_negative_pair_proposal'))
  else:
   dyadic=[F(round(t*65536),65536) for t in v]
   attempts.append(dict(family='physical_dyadic16',**row(sq,ed,bd,x,[i,j],dyadic)))
 summary={}
 for fam in ['physical_unit','normalized_pm','physical_rational','normalized_rational','physical_dyadic16','physical_unscaled_pivot']:
  z=[r for r in attempts if r['family']==fam];sep=[r for r in z if r['status']=='exported']
  summary[fam]=dict(attempts=len(z),exports=len(sep),best_efficacy=math.sqrt(float(max((r['efficacy2'] for r in sep),default=0))))
 return dict(label=label,squares=sq,edges=[[*ij,w] for ij,w in ed.items()],bounds=bd,variances=C,classify=classify,attempts=attempts,summary=summary)

def encode(v):
 if isinstance(v,F):return str(v)
 raise TypeError(type(v).__name__)

def main():
 results=[]
 for name in ['nvs13','nvs18']:
  cap=json.loads((D/f'native/{name}-default.json').read_text());call=cap['calls'][0];s=call['spec_and_options']
  x=call['observations'][0]['x'];results.append(one(s,x,name+'-baseline'))
  act=json.loads((D/f'native/activation-{name}.json').read_text())
  assert len(act['path'])==1
  assert len(act['path'][0]['calls'])==1
  y=act['path'][0]['calls'][0]['query']
  assert y[:s['n_cols']]==x[:s['n_cols']]
  results.append(one(s,y,name+'-activation-duplicate'))
 (O/'results.json').write_text(json.dumps({'schema':1,'states':results,'native_processes':0,'new_observations':0},default=encode,indent=2)+'\n')
 print(json.dumps([{'label':r['label'],'summary':r['summary']} for r in results],indent=2))
if __name__=='__main__':main()
