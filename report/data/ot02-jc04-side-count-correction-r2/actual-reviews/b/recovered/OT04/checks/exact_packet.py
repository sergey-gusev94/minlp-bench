"""Independent OT04 stdlib corroboration on retained binary64 values.
No project import, solver, or floating-point root evaluation. Not a native validator.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import gzip,json,hashlib,math,time
O=Path(__file__).resolve().parents[1]; start=time.monotonic()
def dump(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def qstr(x):return str(x)
def sgn(x):return (x>0)-(x<0)
def pow2(k):return F(2)**k
def radical_sign(a,r,b):
 # exact sign of a sqrt(r)+b; r>=0
 if r<0:return None
 if a==0 or r==0:return sgn(b)
 if b==0:return sgn(a)
 if sgn(a)==sgn(b):return sgn(a)
 return sgn(a)*sgn(a*a*r-b*b)
def phi(c,t):
 a,b,c0,d,e=c;return radical_sign(F(1),a*t*t+b*t+c0,-(d*t+e))
def cond(c,h,t):return radical_sign(h[0],c[0]*t*t+c[1]*t+c[2],h[1]*t+h[2])
def ratio(c):
 v=[abs(x) for x in c[:3] if x!=0];return max(v)/min(v) if v else F(1)
def scale(c,k):
 l=pow2(k);a,b,c0,d,e=c;return [l*l*a,l*b,c0,l*d,e]
def bracket(c):
 a,b,c0,d,e=c
 out={'radicand_global_nonnegative': a>=0 and c0>=0 and (a==0 and b==0 or a>0 and b*b<=4*a*c0),'phi0_sign':phi(c,F(0))}
 if not out['radicand_global_nonnegative'] or out['phi0_sign']!=-1:
  out['disposition']='REFUSE_non_norm_or_noninterior_dump';return out
 # sqrt(norm quadratic)-affine convex, negative at zero; asymptotic slope <=0 implies nonexit
 if d>=0 and d*d>=a:
  out['disposition']='NONEXIT_exact_dump_piece';return out
 lo=F(0);hi=F(1)
 for j in range(129):
  if phi(c,hi)>=0:break
  hi*=2
 else:
  out['disposition']='REFUSE_root_range';return out
 for j in range(192):
  mid=(lo+hi)/2
  if phi(c,mid)<=0:lo=mid
  else:hi=mid
  if lo>0 and hi-lo<=lo*pow2(-120):break
 assert phi(c,lo)<=0 and phi(c,hi)>=0 and lo>0
 out.update(disposition='FINITE_exact_dump_piece',lo=str(lo),hi=str(hi),bisections=j+1,
  lo_phi_sign=phi(c,lo),hi_phi_sign=phi(c,hi),coefficient_upper=str(1/lo),coefficient_lower=str(1/hi))
 return out
# predeclaration executed before reading any raw stream; selectors are seven task seeds plus first generated nvs14.
declaration={'models':['nvs14','carton7','blend029','ex5_2_5','sssd22-08persp','space25a','tln12'],
 'selectors':['first fail=numerics per model','first gen=1 nvs14'],
 'k_range':[-64,64],'huge_threshold':10**15,'expanded_byte_cap':128*1024**2,'line_cap':250000,
 'selected_perray_cap':2000,'quadratic_dimension_cap':128,'root_max_step':str(2**128),'root_bisections':192,'relative_width_target':'2^-120',
 'wall_deadline_seconds':180,'scope':'formal dumped pieces and metadata only; no recovered/native cut or solve-time inference'}
dump(O/'checks/declaration.json',declaration)
observations=[]; selected=[]; expanded=0; lines=0
for name in declaration['models']:
 path=O/'evidence/raw'/f'{name}.jsonl.gz';counts=Counter();records=0;other=[];picked=False;control=False;mb=0
 with gzip.open(path,'rb') as f:
  for physical,line in enumerate(f,1):
   lines+=1;expanded+=len(line);mb+=len(line)
   assert expanded<=declaration['expanded_byte_cap'] and lines<=declaration['line_cap']
   assert time.monotonic()-start<180
   d=json.loads(line)
   if d.get('v')!=1:other.append(d);continue
   records+=1;counts[str(d.get('fail'))]+=1
   roles=[]
   if not picked and d.get('fail')=='numerics':picked=True;roles.append('first-numerics')
   if name=='nvs14' and not control and d.get('gen')==1:control=True;roles.append('first-generated-control')
   if roles:
    ident=f'{name}-line{physical}';(O/'evidence'/f'{ident}.json').write_bytes(line)
    selected.append((ident,d));observations.append({'id':ident,'roles':roles,'physical_line':physical,'model':name,'lp':d['lp'],'depth':d['depth'],'cons':d['cons']})
 observations.append({'model':name,'records':records,'fail_labels':dict(counts),'expanded_bytes':mb,'other_records':other})
dump(O/'checks/raw-observations.json',observations)
results=[]
for ident,d in selected:
 n=d['nquad'];assert n<=128 and len(d.get('perray',[]))<=2000
 z=list(map(F,d['zlp'])); Q=[[F(0) for _ in range(n)] for _ in range(n)]
 for i,x in enumerate(d['qsqr']):Q[i][i]=F(x)
 for i,j,a in d['bilin']:Q[i][j]+=F(a)/2;Q[j][i]+=F(a)/2
 V=[list(map(F,d['eigvec'][i*n:(i+1)*n])) for i in range(n)];eig=list(map(F,d['eigval']))
 eigenres=max(abs(sum(Q[j][k]*V[i][k] for k in range(n))-eig[i]*V[i][j]) for i in range(n) for j in range(n))
 orthres=max(abs(sum(V[i][k]*V[j][k] for k in range(n))-(i==j)) for i in range(n) for j in range(n))
 rows=[]
 for r in d.get('perray',[]):
  if 'c1234a' not in r:rows.append({'i':r['i'],'REFUSE':'no retained coefficients'});continue
  pieces=[list(map(F,r['c1234a']))]
  if d['case4']:pieces.append(list(map(F,r['c4b'])))
  trials=[]
  for k in range(-64,65):
   cs=[scale(c,k) for c in pieces];risk=[]
   for c in cs:
    for v in c:
     if v and (abs(v)<F.from_float(float.fromhex('0x1.0p-1022')) or abs(v)>F.from_float(float.fromhex('0x1.fffffffffffffp1023'))):risk.append('range')
   trials.append((max(ratio(c) for c in cs),abs(k),k,bool(risk)))
  feasible=[t for t in trials if not t[3]];best=min(feasible)
  k=best[2];l=pow2(k)
  a0,_,c0=pieces[0][:3]
  if a0 and c0:
   # floor(log2(|C/A|)) exactly by integer bit lengths and comparisons.
   v=abs(c0/a0); e=v.numerator.bit_length()-v.denominator.bit_length()
   while pow2(e)>v:e-=1
   while pow2(e+1)<=v:e+=1
   k0=max(-64,min(64,e//2))
  else:k0=0
  policyks=sorted({0,max(-64,k0-1),k0,min(64,k0+1)})
  policy=min(t for t in feasible if t[2] in policyks)
  irreducible=[]
  for c in pieces:
   aa,bb,cc=map(abs,c[:3])
   irreducible.append(bool(aa and bb and cc and (aa*cc>=10**30*bb*bb or bb*bb>=10**30*aa*cc)))
  # Exact polynomial/switch identity checked at independent rational probes; coefficient identities structural too.
  for c in pieces:
   sc=scale(c,k)
   for t in [F(0),F(1,3),F(7,2)]:
    assert sc[0]*t*t+sc[1]*t+sc[2]==c[0]*(l*t)**2+c[1]*l*t+c[2]
    assert sc[3]*t+sc[4]==c[3]*l*t+c[4]
  rr={'i':r['i'],'recorded_fail':r.get('fail',0),'piece_ratios_before':[str(ratio(c)) for c in pieces],
   'best_k':k,'all_piece_minimax_ratio':str(best[0]),'all_piece_dynamism_pass':best[0]<10**15,
   'candidate_ratios':[{'k':t[2],'ratio':str(t[0]),'range_refused':t[3]} for t in trials],
   'pieces':[bracket(c) for c in pieces], 'four_candidate_ks':policyks,'four_candidate_best_k':policy[2], 'four_candidate_pass':policy[0]<10**15,'irreducible_real_ratio_at_least_1e15':irreducible}
  if 't' in r:
   t=F(r['t']);rr['recorded_t']=str(t);rr['sentinel']=t>=10**20
   if not rr['sentinel']:
    rr['phi_signs_at_recorded_t']=[phi(c,t) for c in pieces]
    if d['case4']:rr['switch_sign_at_recorded_t']=cond(pieces[0],list(map(F,r['cond'])),t)
    if 'coef' in r:rr['reciprocal_product_residual']=str(F(r['coef'])*t-1)
    # Check signed original dumped quadratic at recorded endpoint; not a feasible-model witness.
    p=dict((i,F(v)) for i,v in d['rays'][r['i']]);zz=[v+t*p.get(i,0) for i,v in enumerate(z)]
    lin=list(map(F,d['qlin']+d['lincoefs']))+([F(-1)] if d['auxvar'] else [])
    q=F(d['constant'])+sum(a*x for a,x in zip(lin,zz))+sum(F(a)*zz[i]**2 for i,a in enumerate(d['qsqr']))+sum(F(a)*zz[i]*zz[j] for i,j,a in d['bilin'])
    if not d['auxvar']:q-=F(d['rhs'] if d['sidefactor']==1 else d['lhs'])
    rr['signed_original_dump_q_at_recorded_endpoint']=str(F(d['sidefactor'])*q)
  if d['case4'] and 'cond' not in r:rr['switch_refusal']='missing retained switching coefficients on failing ray'
  if d['case4'] and 'cond' in r:
   h=list(map(F,r['cond']));hs=[h[0],l*h[1],h[2]]
   for t in [F(0),F(1,3),F(7,2)]:assert cond(scale(pieces[0],k),hs,t)==cond(pieces[0],h,l*t)
   rr['switch_at_piece_brackets']=[{'piece':i,'lo_sign':cond(pieces[0],h,F(b['lo'])),'hi_sign':cond(pieces[0],h,F(b['hi']))} for i,b in enumerate(rr['pieces']) if 'lo' in b]
  for c,b in zip(pieces,rr['pieces']):
   if 'lo' in b:
    sl=F(b['lo'])/l
    assert phi(scale(c,k),sl)==phi(c,F(b['lo']))
    assert (1/sl)/l==1/F(b['lo'])
  rows.append(rr)
 fullids=set(range(d.get('nrays',0)));got={r['i'] for r in d.get('perray',[]) if 't' in r}
 export={'native_validity':'REFUSE_missing_full_LP_basis_slack_rows_unsuppressed_rays_and_transform_authority','all_recorded_ray_steps_present':got==fullids,'uncomputed_ray_ids':sorted(fullids-got)}
 for key in ['rowraw','row']:
  v=d.get(key);export[key+'_present']=v is not None
  if isinstance(v,dict):export[key+'_unknown_value_names']=sorted(set(v['vars'])-set(d['vars']))
 if isinstance(d.get('rowraw'),dict) and isinstance(d.get('row'),dict):
  def rowmap(r):
   m={}
   for nm,c in zip(r['vars'],r['coefs']):m[nm]=m.get(nm,F(0))+F(c)
   return {nm:str(v) for nm,v in m.items() if v}
  export['raw_cleaned_exact_same_named_row']=rowmap(d['rowraw'])==rowmap(d['row']) and d['rowraw']['side']==d['row']['side'] and d['rowraw']['sidetype']==d['row']['sidetype']
 results.append({'id':ident,'nrays':d.get('nrays'),'perray_entries':len(rows),'eig_residual_max_exact':str(eigenres),'orth_residual_max_exact':str(orthres),'rays':rows,'export':export})
 assert time.monotonic()-start<180
dump(O/'checks/exact-results.json',results)
summary={'selected_records':len(results),'perray_entries':sum(len(r['rays']) for r in results),'expanded_bytes':expanded,'physical_lines':lines,'seconds':time.monotonic()-start,'native_rows_certified':0,'recovered_rows_claimed':0,'solve_time_measured':False,
 'records':[{'id':r['id'],'nrays':r['nrays'],'perray_entries':r['perray_entries'],'dynamism_passes':sum(x.get('all_piece_dynamism_pass',False) for x in r['rays']),'piece_dispositions':dict(Counter(b['disposition'] for x in r['rays'] for b in x.get('pieces',[]))),'export':r['export']} for r in results]}
dump(O/'checks/summary.json',summary);print(json.dumps(summary,indent=2))
