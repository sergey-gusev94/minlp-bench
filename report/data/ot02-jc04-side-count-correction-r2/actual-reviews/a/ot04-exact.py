import pathlib,json,gzip,collections
from fractions import Fraction as F
O=pathlib.Path(__file__).parent;D=O/'recovered/old/OT04';load=lambda p:json.loads(p.read_text());res=load(D/'checks/exact-results.json');counts=collections.Counter();rawstreams={}
def sgn(x):return (x>0)-(x<0)
def radical(a,r,b):
 assert r>=0
 if a==0 or r==0:return sgn(b)
 if b==0 or sgn(a)==sgn(b):return sgn(a)
 z=a*a*r-b*b
 return sgn(a)*sgn(z)
def phi(co,t):
 A,B,C,d,e=co;return radical(F(1),A*t*t+B*t+C,-d*t-e)
def ratio(co,k):
 v=[abs(co[0]*2**max(2*k,0)/F(2**max(-2*k,0))),abs(co[1]*2**max(k,0)/F(2**max(-k,0))),abs(co[2])];v=[x for x in v if x];return max(v)/min(v) if v else F(1)
for p in sorted((D/'evidence/raw').glob('*.gz')):
 data=gzip.decompress(p.read_bytes());ll=data.splitlines();counts['expanded_bytes']+=len(data);counts['physical_lines']+=len(ll);rr=[]
 for line in ll:
  j=json.loads(line);rr.append(j);counts['version1_attempts']+=j.get('v')==1
 rawstreams[p.name.split('.')[0]]=rr
summary=[]
for r in res:
 model,number=r['id'].rsplit('-line',1);raw=load(D/f'evidence/{r["id"]}.json');assert raw==rawstreams[model][int(number)-1];assert len(raw['perray'])==r['perray_entries'];counts['selected_records']+=1
 n=raw['nquad'];eig=list(map(F,raw['eigval']));ev=list(map(F,raw['eigvec']));Q=[[F(0) for _ in range(n)] for _ in range(n)]
 for i,v in enumerate(raw['qsqr']):Q[i][i]=F(v)
 for i,j,v in raw['bilin']:Q[i][j]+=F(v)/2;Q[j][i]+=F(v)/2
 err=max(abs(sum(Q[i][k]*ev[j*n+k] for k in range(n))-eig[j]*ev[j*n+i]) for i in range(n) for j in range(n));orth=max(abs(sum(ev[i*n+k]*ev[j*n+k] for k in range(n))-(i==j)) for i in range(n) for j in range(n));assert err==F(r['eig_residual_max_exact']) and orth==F(r['orth_residual_max_exact'])
 for ray,saved in zip(raw['perray'],r['rays']):
  assert ray['i']==saved['i'];pieces=[list(map(F,ray['c1234a']))]+([list(map(F,ray['c4b']))] if 'c4b' in ray else []);counts['rays']+=1
  rr=[]
  for c in saved['candidate_ratios']:
   k=c['k'];v=max(ratio(p,k) for p in pieces);assert v==F(c['ratio']) and not c['range_refused'];rr.append((v,abs(k),k));counts['scores']+=1
  best=min(rr);assert best[2]==saved['best_k'] and best[0]==F(saved['all_piece_minimax_ratio']);assert (best[0]<10**15)==saved['all_piece_dynamism_pass']
  for p,s in zip(pieces,saved['pieces']):
   A,B,C,d,e=p;norm=(A>=0 and C>=0 and (B*B<=4*A*C if A>0 else B==0));sign0=phi(p,F(0)) if C>=0 else None
   assert norm==s['radicand_global_nonnegative'] and sign0==s['phi0_sign'];disp=s['disposition'];counts[disp]+=1
   if disp.startswith('FINITE'):
    lo,hi=F(s['lo']),F(s['hi']);assert 0<lo<hi and phi(p,lo)<=0 and phi(p,hi)>=0;assert hi-lo<=hi/F(2**120);assert F(s['coefficient_lower'])==1/hi and F(s['coefficient_upper'])==1/lo
   elif disp.startswith('NONEXIT'):assert norm and sign0<0 and d>=0 and A<=d*d
   else:assert not norm or sign0>=0
  for p,flag in zip(pieces,saved['irreducible_real_ratio_at_least_1e15']):
   A,B,C=p[:3];proof=bool(A and B and C and (abs(A*C)>=10**30*B*B or B*B>=10**30*abs(A*C)));assert proof==flag
  if 't' in ray and F(ray['t'])<10**20:
   t=F(ray['t']);assert [phi(p,t) for p in pieces]==saved['phi_signs_at_recorded_t'];assert F(ray['coef'])*t-1==F(saved['reciprocal_product_residual']);counts['finite_recorded_steps']+=1
  if 'cond' in ray and 't' in ray and F(ray['t'])<10**20:
   h0,h1,h2=map(F,ray['cond']);A,B,C,_,_=pieces[0];t=F(ray['t']);assert radical(h0,A*t*t+B*t+C,h1*t+h2)==saved['switch_sign_at_recorded_t']
 summary.append({'id':r['id'],'rays':len(r['rays']),'native_export':r['export']['native_validity']})
assert counts['rays']==371 and counts['scores']==47859
(O/'ot04-exact.json').write_text(json.dumps({'counts':dict(counts),'records':summary,'errors':[]},indent=2)+'\n');print(dict(counts))
