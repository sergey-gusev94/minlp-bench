"""Independent certificate checker: expands square and pays stored coefficient errors."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,subprocess,math
O=Path(__file__).resolve().parent
D=O/'inputs/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/discopt/improvement-investigation'
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
 manifest=json.loads((O/'input-manifest.json').read_text());auth=0
 for section in ['inputs','objects']:
  for p,r in manifest[section].items():
   b=(O/p).read_bytes();assert sha(b)==r['sha256'] and len(b)==r['bytes'];auth+=1
   if section=='objects':
    b2=subprocess.check_output(['git','-C',r['repo'],'show',r['commit']+':'+r['path']]);assert b2==b
 results=json.loads((O/'results.json').read_text());checked=exported=non=0;cases=[]
 for state in results['states']:
  name=state['label'].split('-')[0];cap=json.loads((D/f'native/{name}-default.json').read_text());s=cap['calls'][0]['spec_and_options'];x=list(map(F,cap['calls'][0]['observations'][0]['x']))
  sq={int(i):w for i,w in state['squares'].items()};ed={(i,j):w for i,j,w in state['edges']};bd={int(i):tuple(map(F,b)) for i,b in state['bounds'].items()};ranges=dict(bd)
  assert sq=={i:w for kind,i,w,p in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p']) if kind==1 and p==2}
  for k,(i,j) in enumerate(ed):
   w=ed[i,j];q=s['blf_w'].index(w)
   for side,target in [('a',i),('b',j)]:
    pp=s['blf_'+side+'_ptr'];lo,hi=pp[q:q+2]
    assert hi-lo==1 and s['blf_'+side+'_coeffs'][lo]==1 and s['blf_'+side+'_const'][q]==0
   ai=s['blf_a_cols'][s['blf_a_ptr'][q]];bj=s['blf_b_cols'][s['blf_b_ptr'][q]];assert sorted([ai,bj])==[i,j]
  assert all(bd[i]==(F(s['global_lo'][i]),F(s['global_hi'][i])) for i in sq)
  for i,w in sq.items():
   l,h=bd[i];ranges[w]=(F(0) if l<=0<=h else min(l*l,h*h),max(l*l,h*h))
  for (i,j),w in ed.items():
   z=[a*b for a in bd[i] for b in bd[j]];ranges[w]=(min(z),max(z))
  for r in state['attempts']:
   if 'coeff' not in r:
    assert r['status']=='no_negative_pair_proposal';continue
   ids=r['ids'];v=list(map(F,r['v']));c=F(r['center']);scale=F(r['scale']);assert c==-sum(t*x[i] for i,t in zip(ids,v)) and scale>0
   poly={}
   def add(k,a):poly[k]=poly.get(k,F(0))+a/scale
   for i,t in zip(ids,v):add(i,2*c*t);add(sq[i],t*t)
   if len(ids)==2:add(ed[tuple(sorted(ids))],2*v[0]*v[1])
   poly={k:a for k,a in poly.items() if a};exact={int(k):F(a) for k,a in r['exact_coeff'].items()};final={int(k):F(a) for k,a in r['coeff'].items()}
   assert poly==exact;rhs=-c*c/scale;assert rhs==F(r['exact_rhs'])
   assert all(F(float(a))==final[k] for k,a in exact.items())
   reserve=sum(min((final[k]-a)*ranges[k][0],(final[k]-a)*ranges[k][1]) for k,a in exact.items())
   assert reserve==F(r['reserve']);out=F(r['rhs']);assert out<=rhs+reserve
   gap=out-sum(a*x[k] for k,a in final.items());assert gap==F(r['gap'])
   norm=sum(a*a for a in final.values());eff=gap*gap/norm if gap>0 else 0;assert eff==F(r['efficacy2'])
   assert all(final.get(sq[i],0)>=0 for i in ids)
   status='exported' if gap>F(1,10**9)*(1+abs(out)) else ('nonviolated' if rhs-sum(a*x[k] for k,a in exact.items())<=0 else 'insufficient_margin')
   assert status==r['status'];checked+=1;exported+=status=='exported';non+=status!='exported'
  # The Schur-complement classification is exact, not based on float eigenvalues.
  for r in state['classify']:
   i,j=r['ids'];a,b,d=map(F,[r['a'],r['b'],r['d']]);assert a==x[sq[i]]-x[i]*x[i] and d==x[sq[j]]-x[j]*x[j] and b==x[ed[i,j]]-x[i]*x[j];assert a*d-b*b==F(r['det'])
   neg=a<0 or d<0 or a*d-b*b<0
   assert (r['oracle'] is not None)==neg
   if neg:
    u,v=map(F,r['oracle']);assert a*u*u+2*b*u*v+d*v*v<0
  cases.append({'label':state['label'],'attempts':len(state['attempts']),'summary':state['summary']})
 # Confirm duplicate records' arithmetic, without counting them as independent states.
 for a,b in [(0,1),(2,3)]:
  aa=dict(results['states'][a]);bb=dict(results['states'][b]);aa.pop('label');bb.pop('label');assert aa==bb
 out={'status':'PASS','authenticated_files':auth,'certificates':checked,'exports':exported,'nonexports':non,'distinct_states':2,'retained_records':4,'cases':cases}
 (O/'check-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='cases'}))
if __name__=='__main__':main()
