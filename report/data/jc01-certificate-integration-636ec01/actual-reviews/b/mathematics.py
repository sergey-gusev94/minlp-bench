from fractions import Fraction as F
import pathlib,json,gzip,hashlib,math,itertools,random
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report/report');P=R/'data/jc01-exact-resource-certificate/packet';O=pathlib.Path(__file__).parent
src=(P/'inputs/stockcycle.nl').read_bytes();lines=[s.split('#')[0].strip() for s in src.decode().splitlines()];ds=[3,6,9,12,18,36,52,78,156]
# Closed source comparison is independently constructed, covering every record.
head=['g3 0 1 0','480 97 1 0 96','0 1','0 0','0 48 0','0 0 0 1','432 0 0 0 0','960 48','3 4','0 0 0 0 0'];start=lines.index('O0 0');tokens=[lines[start+4+3*i][1:] for i in range(48)]
expected=head+['b']+['0 3 156']*48+['0 0 1']*432+['x48']+[f'{i} 3' for i in range(48)]+['r','1 300']+['4 0']*48+['4 1']*48
for i in range(97):expected += [f'C{i}','n0']
expected += ['O0 0','o54','48']
for i,t in enumerate(tokens):expected += ['o3','n'+t,f'v{i}']
expected += ['k479']+[str(2*i) for i in range(1,480)]+['J0 48']+[f'{i} 1' for i in range(48)]
for i in range(48):expected += [f'J{i+1} 10',f'{i} -1']+[f'{48+9*i+k} {d}' for k,d in enumerate(ds)]
for i in range(48):expected += [f'J{i+49} 9']+[f'{48+9*i+k} 1' for k in range(9)]
expected += ['G0 48']+[f'{i} 0' for i in range(48)]
assert lines==expected and len(lines)==2565 and len(src)==14155
out={'full_source_records':len(lines),'source_sha256':hashlib.sha256(src).hexdigest(),'models':{}}
def read(n):
 p=P/n;return json.loads(gzip.decompress(p.with_suffix(p.suffix+'.gz').read_bytes()) if not p.exists() else p.read_bytes())
opts=[]
for mode,cost in [('literal_decimal',list(map(F,tokens))),('conditional_binary64_coefficients',[F(float(t)) for t in tokens])]:
 q=[[c/d for d in ds] for c in cost];cert=read(mode+'-integer-price-certificate.json');point=cert['point'];S=cert['common_scale'];lam=F(cert['scaled_lambda'],S);assert lam==455 and len(point)==480
 picks=[];val=F(0);res=0;lo=F(0);hi=None
 for r,c in enumerate(cost):
  z=point[48+9*r:57+9*r];assert all(type(v)==int and v in [0,1] for v in z) and sum(z)==1
  k=z.index(1);picks.append(k);x=sum(d*v for d,v in zip(ds,z));assert x==point[r] and 3<=x<=156;res+=x;val+=c/x
  h=F(cert['scaled_reduced_minima'][r],S)
  assert all(h<=v+lam*d for d,v in zip(ds,q[r]));assert h==q[r][k]+lam*x
  for d,v in zip(ds,q[r]):
   if d>x:lo=max(lo,(q[r][k]-v)/(d-x))
   elif d<x:hi=min(hi,(q[r][k]-v)/(d-x)) if hi is not None else (q[r][k]-v)/(d-x)
 assert res==300 and val==F(sum(cert['scaled_reduced_minima'])-cert['scaled_lambda']*300,S)==F(cert['objective']);assert lo<lam<hi
 assert picks==[0]*27+[1]*9+[2]*5+[3]+[4]*6
 dp=read(mode+'-dp.json');layers=dp['layers'];pred=dp['predecessors'];Q=dp['scale'];scaled=[[int(v*Q) for v in row] for row in q];assert all(F(v,Q)==a for row,ar in zip(scaled,q) for v,a in zip(row,ar));assert dp['scaled_costs']==scaled
 assert layers[0]==[0]+[None]*300;edges=0;reach=1
 for r in range(48):
  assert len(layers[r+1])==301 and len(pred[r])==301
  for b in range(301):
   candidates=[(layers[r][b-d]+v,k) for k,(d,v) in enumerate(zip(ds,scaled[r])) if d<=b and layers[r][b-d] is not None];edges+=len(candidates)
   if not candidates:assert layers[r+1][b] is None and pred[r][b] is None
   else:
    reach+=1;assert layers[r+1][b]==min(v for v,k in candidates);assert (layers[r+1][b],pred[r][b]) in candidates
 assert F(min(v for v in layers[-1] if v is not None),Q)==val
 sweep=read(mode+'-sweep.json');weights=[[F(x) for x in row] for row in sweep['weights']];assert all(sum(row)==1 and all(x in [0,1] for x in row) for row in weights);sl=F(sweep['lambda']);hs=list(map(F,sweep['reduced_minima']));assert all(h<=v+sl*d for row,h in zip(q,hs) for v,d in zip(row,ds));assert sum(hs)-sl*300==val==sum(v*z for row,zr in zip(q,weights) for v,z in zip(row,zr))
 assert sum(d*z for zr in weights for d,z in zip(ds,zr))==300
 lower=F(float.fromhex('0x1.d48cb0369d036p+16'));upper=F(float.fromhex('0x1.d48cb0369d037p+16'));assert lower<val<upper
 opts.append(val);out['models'][mode]={'optimum':str(val),'resource':res,'point_coordinates':480,'original_rows':97,'dual_inequalities':432,'price_interval':[str(lo),str(hi)],'DP_edges':edges,'DP_reachable_cells':reach,'scale':S,'lower_error':str(val-lower),'upper_error':str(upper-val)}
assert opts[1]-opts[0]==F(11509,21110623253299200)
# Authored independent anchor/parameter and numerical reserve finite corroboration.
rng=random.Random(636455);checks=0
for n in range(3,8):
 for K in range(2,n):
  for square in [True,False]:
   for _ in range(5):
    rho=F(rng.randrange(9),8);s=F(rng.randrange(9),8)
    h=(lambda x:x*x) if square else (lambda x:1/(1+x));dh=(lambda x:2*x) if square else (lambda x:-1/(1+x)**2)
    p0,p1,p=dh(F(0)),dh(F(1)),dh(rho);c=h(rho)-rho*p;alpha=h(F(1))-p1;beta=c-alpha
    for bits in itertools.product([0,1],repeat=n):
     if sum(bits)>K:continue
     q=list(map(F,bits));v=[s*x for x in q];i,j,k=0,1,2;fill=range(3,K+1);L=K-2-sum(q[x] for x in fill);H=q[k]-v[k];A=-1+s+q[j]+H;RR=(h(F(0))-alpha)*q[i]+(p0-p1)*v[i];D=RR+alpha*(2-s-q[j]-H)+p1*(s-v[j]);assert D+A*c+v[j]*p-beta*L<=h(s);checks+=1
out['independent_anchor_vertex_checks']=checks
# Exact signed/cross-zero JC04 rows and cubic localizer necessary PSD.
checks=0
for a,b in [(F(-3),F(-1)),(F(-2),F(3)),(F(0),F(4)),(F(1),F(3))]:
 for i in range(21):
  x=a+(b-a)*F(i,20);assert a*x*x-x**3<=0 and x**3-b*x*x<=0;checks+=2
out['JC04_signed_interval_diagonal_checks']=checks
(O/'mathematics.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
