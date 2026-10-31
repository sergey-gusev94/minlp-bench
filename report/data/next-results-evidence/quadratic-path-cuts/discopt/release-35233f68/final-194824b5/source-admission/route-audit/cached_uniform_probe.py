"""Read-only cached-data lead probe; no live source/activation qualification."""
from fractions import Fraction as F
from itertools import permutations,product
import hashlib,json,pathlib,time
P=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/diagnostic-points/nvs13-default.json')
r=json.loads(P.read_text());s=r['calls'][0]['spec_and_options'];x=list(map(F,r['calls'][0]['observations'][0]['x']))
n=s['n_orig'];sq={};edge={}
for k,i,w,p in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p']):
 if k==1 and p==2 and i<n:sq[i]=w
for z,w in enumerate(s['blf_w']):
 ap=s['blf_a_ptr'];bp=s['blf_b_ptr'];aa=s['blf_a_cols'][ap[z]:ap[z+1]];bb=s['blf_b_cols'][bp[z]:bp[z+1]]
 if len(aa)==len(bb)==1 and max(aa[0],bb[0])<n and aa[0]!=bb[0] and s['blf_a_coeffs'][ap[z]]==s['blf_b_coeffs'][bp[z]]==1 and s['blf_a_const'][z]==s['blf_b_const'][z]==0:edge[tuple(sorted((aa[0],bb[0])))]=w
lo=list(map(F,s['global_lo']));hi=list(map(F,s['global_hi']));width={i:hi[i]-lo[i] for i in sq};means={i:(x[i]-lo[i])/width[i] for i in sq};sec={i:(x[sq[i]]-2*lo[i]*x[i]+lo[i]**2)/width[i]**2 for i in sq};cross={ij:(x[w]-lo[ij[0]]*x[ij[1]]-lo[ij[1]]*x[ij[0]]+lo[ij[0]]*lo[ij[1]])/(width[ij[0]]*width[ij[1]]) for ij,w in edge.items()};best=None;u3best=None;count=0;t=time.monotonic()
for path in permutations(sq,4):
 if any(tuple(sorted((a,b))) not in cross for a,b in zip(path,path[1:])):continue
 for ref in product((False,True),repeat=4):
  count+=1;c=list(map(int,ref));tt=[-1 if z else 1 for z in ref]
  m=[c[k]+tt[k]*means[i] for k,i in enumerate(path)];q=[c[k]**2+2*c[k]*tt[k]*means[i]+sec[i] for k,i in enumerate(path)];v=[c[k]*c[k+1]+c[k]*tt[k+1]*means[path[k+1]]+tt[k]*c[k+1]*means[path[k]]+tt[k]*tt[k+1]*cross[tuple(sorted((path[k],path[k+1])))] for k in range(3)]
  A=sum(q)-2*v[0]+2*v[1]-2*v[2];D=m[0]-m[1]-m[2]+m[3]
  choices=[F(0),F(16)]
  if A>0 and 0<=-D/A<=16:choices.append(-D/A)
  u=min(choices,key=lambda u:1+A*u*u+2*D*u);val=1+A*u*u+2*D*u;val3=1+9*A+6*D
  e={'path':path,'reflection':ref,'value':str(val),'value_float':float(val),'U':str(u)}
  if best is None or val<F(best['value']):best=e
  if u3best is None or val3<F(u3best['value']):u3best={**e,'value':str(val3),'value_float':float(val3),'U':'3'}
out={'role':'cached source lead only; not fresh live qualification or final exported row','input':str(P),'input_sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'input_diagnostic_scope':r['diagnostic_only'],'n_originals':n,'square_count':len(sq),'edge_count':len(edge),'embeddings_tested':count,'capped_interval':'[0,16]','u3_best':u3best,'capped_uniform_best':best,'elapsed_s':time.monotonic()-t}
print(json.dumps(out,indent=2))
