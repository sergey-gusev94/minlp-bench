from pathlib import Path
from fractions import Fraction as F
import gzip,json,collections,math
B=Path(__file__).parent;P=B/'recovered/OT04';data=json.loads((P/'checks/exact-results.json').read_bytes());raws={};lines=expanded=attempts=0
for p in (P/'evidence/raw').glob('*.gz'):
 z=gzip.decompress(p.read_bytes());expanded+=len(z);ls=z.splitlines();lines+=len(ls);abort=False
 for i,line in enumerate(ls,1):
  x=json.loads(line)
  if x.get('v')!=1:continue
  attempts+=1
  if (p.name.startswith('nvs14') and i==1) or (not abort and x.get('fail')=='numerics'):raws[p.name.removesuffix('.jsonl.gz')+'-line'+str(i)]=x
  if x.get('fail')=='numerics':abort=True
assert len(raws)==8 and lines==9995 and expanded==45409638 and attempts==9981
sign=lambda x:(x>0)-(x<0)
def surd(a,r,b):
 assert r>=0
 if a==0 or r==0:return sign(b)
 if b==0:return sign(a)
 if sign(a)==sign(b):return sign(a)
 return sign(a)*sign(a*a*r-b*b)
def phi(c,t):
 A,Bb,C,D,E=map(F,c);return surd(F(1),A*t*t+Bb*t+C,-D*t-E)
ratio=lambda c:max([abs(x) for x in c[:3] if x] or [F(1)])/min([abs(x) for x in c[:3] if x] or [F(1)])
cnt=collections.Counter();scores=0;summary=[]
for out in data:
 d=raws[out['id']];assert len(d['perray'])==len(out['rays']);raymap={x['i']:x for x in d['perray']}
 n=d['nquad'];Q=[[F(0) for j in range(n)] for i in range(n)]
 for i,x in enumerate(d['qsqr']):Q[i][i]=F(x)
 for i,j,v in d['bilin']:Q[i][j]+=F(v)/2;Q[j][i]+=F(v)/2
 V=[list(map(F,d['eigvec'][i*n:(i+1)*n])) for i in range(n)];eig=list(map(F,d['eigval']))
 er=max(abs(sum(Q[j][k]*V[i][k] for k in range(n))-eig[i]*V[i][j]) for i in range(n) for j in range(n));orth=max(abs(sum(V[i][k]*V[j][k] for k in range(n))-(i==j)) for i in range(n) for j in range(n));assert er==F(out['eig_residual_max_exact']) and orth==F(out['orth_residual_max_exact'])
 for r in out['rays']:
  cnt['rays']+=1;rr=raymap[r['i']];pieces=[list(map(F,rr['c1234a']))]+([list(map(F,rr['c4b']))] if 'c4b'in rr else [])
  candidates=[]
  for s in r['candidate_ratios']:
   k=s['k'];scale=F(2)**k;scaled=[[c[0]*scale*scale,c[1]*scale,c[2],c[3]*scale,c[4]] for c in pieces];score=max(map(ratio,scaled));assert score==F(s['ratio']);scores+=1
   vals=[v for c in scaled for v in c]
   if 'cond'in rr:vals += [F(rr['cond'][0]),F(rr['cond'][1])*scale,F(rr['cond'][2])]
   risk=any(v and (abs(v)<F.from_float(float.fromhex('0x1p-1022')) or abs(v)>F.from_float(float.fromhex('0x1.fffffffffffffp1023'))) for v in vals);assert risk==s['range_refused'];candidates.append((score,abs(k),k,risk))
  best=min(x for x in candidates if not x[3]);assert r['best_k']==best[2] and F(r['all_piece_minimax_ratio'])==best[0]
  assert r['all_piece_dynamism_pass']==(best[0]<10**15)
  for i,(c,p) in enumerate(zip(pieces,r['pieces'])):
   A,Bb,C,D,E=c;norm=(A>=0 and C>=0 and ((A>0 and Bb*Bb<=4*A*C) or (A==Bb==0)));p0=phi(c,F(0)) if C>=0 else None
   if p['disposition'].startswith('FINITE'):
    lo,hi=F(p['lo']),F(p['hi']);assert norm and p0==-1 and 0<lo<hi and phi(c,lo)==-1 and phi(c,hi)==1 and (hi-lo)<=hi*F(2)**-120
    assert F(p['coefficient_lower'])==1/hi and F(p['coefficient_upper'])==1/lo;cnt['finite']+=1
   elif p['disposition'].startswith('NONEXIT'):
    assert norm and p0==-1 and D>=0 and A<=D*D;cnt['nonexit']+=1
   else:assert not norm or p0!=-1;cnt['refusal']+=1
  irr=[bool(A and Bb and C and (abs(A*C)>=10**30*Bb*Bb or Bb*Bb>=10**30*abs(A*C))) for A,Bb,C,D,E in pieces];assert irr==r['irreducible_real_ratio_at_least_1e15']
  if 't'in rr:
   t=F(rr['t']);assert t==F(r['recorded_t']);
   if 'phi_signs_at_recorded_t'in r:assert [phi(c,t) for c in pieces]==r['phi_signs_at_recorded_t']
   if rr.get('coef') is not None and not r.get('sentinel'):assert F(rr['coef'])*t-1==F(r['reciprocal_product_residual'])
 summary.append({'id':out['id'],'rays':len(out['rays']),'export':out['export'],'eig_residual':str(er),'orth_residual':str(orth)})
assert cnt=={'rays':371,'finite':336,'nonexit':12,'refusal':106};assert scores==47859
(B/'ot04-results.json').write_text(json.dumps({'stream_lines':lines,'expanded_bytes':expanded,'attempts':attempts,'counts':cnt,'scores':scores,'records':summary},indent=2)+'\n');print('PASS',cnt,scores)
