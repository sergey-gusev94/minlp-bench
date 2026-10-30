"""Pure offline indexed F1 source authentication and exact cheap cap diagnostic.
No native solver imported. Only raw captures are proof authority.
"""
from pathlib import Path
from fractions import Fraction
from functools import lru_cache
from collections import defaultdict
import json,math,time,copy
P=Path(__file__).resolve().parent
MAX_BITS=4096
MAX_TERMS=20000
class Refuse(ValueError):pass
def need(ok,msg):
 if not ok:raise Refuse(msg)
# Meter every rational arithmetic result, including source products and cap sums.
METER={'operations':0,'max_bits':0}
class Q(Fraction):
 def __new__(cls,*args):
  z=super().__new__(cls,*args)
  bits=max(z.numerator.bit_length(),z.denominator.bit_length())
  METER['max_bits']=max(METER['max_bits'],bits)
  need(bits<=MAX_BITS,'exact arithmetic bit budget')
  return z
 def _result(self,z):
  METER['operations']+=1
  return Q(z)
 def __add__(self,x):return self._result(Fraction.__add__(self,x))
 def __radd__(self,x):return self._result(Fraction.__radd__(self,x))
 def __sub__(self,x):return self._result(Fraction.__sub__(self,x))
 def __rsub__(self,x):return self._result(Fraction.__rsub__(self,x))
 def __mul__(self,x):return self._result(Fraction.__mul__(self,x))
 def __rmul__(self,x):return self._result(Fraction.__rmul__(self,x))
 def __truediv__(self,x):return self._result(Fraction.__truediv__(self,x))
 def __rtruediv__(self,x):return self._result(Fraction.__rtruediv__(self,x))
 def __neg__(self):return self._result(Fraction.__neg__(self))
 def __abs__(self):return self._result(Fraction.__abs__(self))
def q(x):
 z=float.fromhex(x)
 return Q(z) if math.isfinite(z) else ('-inf' if z<0 else 'inf')
def clean(p):
 p={k:v for k,v in p.items() if v}
 need(len(p)<=MAX_TERMS,'polynomial term budget')
 need(all(max(v.numerator.bit_length(),v.denominator.bit_length())<=MAX_BITS for v in p.values()),'exact bit budget')
 return p
def add(a,b,scale=Q(1)):
 z=a.copy()
 for k,v in b.items():z[k]=z.get(k,Q(0))+scale*v
 return clean(z)
def mul(a,b):
 need(len(a)*len(b)<=MAX_TERMS,'product work budget')
 z={}
 for ka,va in a.items():
  for kb,vb in b.items():
   k=tuple(sorted(ka+kb));need(len(k)<=2,'polynomial degree exceeds narrow grammar');z[k]=z.get(k,Q(0))+va*vb
 return clean(z)
def from_raw(raw,solver):
 count=0
 def expand(n,child):
  nonlocal count
  count+=1;need(count<20000,'expression node budget')
  typ=n['type']
  if typ in ('constant','val'):return {():q(n['value'])} if q(n['value']) else {}
  if typ in ('variable','var'):
   need(n.get('size',1)==1,'vector source');return {(n['index'],):Q(1)}
  if typ=='sum_over':
   z={}
   for i in n['terms']:z=add(z,child(i))
   return z
  if typ=='unary_op':
   need(n['op']=='neg','unknown unary op');return {k:-v for k,v in child(n['arg']).items()}
  if typ=='binary_op':
   a,b=child(n['left']),child(n['right']);op=n['op']
   if op=='+':return add(a,b)
   if op=='-':return add(a,b,Q(-1))
   need(op=='*','unknown binary op');return mul(a,b)
  if typ=='sum':
   need(len(n['coefs'])==len(n['children']),'sum arity');z={():q(n['constant'])}
   for a,c in zip(n['children'],n['coefs']):z=add(z,child(a),q(c))
   return clean(z)
  if typ=='prod':
   z={():q(n['coef'])}
   for a in n['children']:z=mul(z,child(a))
   return z
  if typ=='pow':
   need(q(n['exponent'])==2 and len(n['children'])==1,'power grammar');a=child(n['children'][0]);return mul(a,a)
  raise Refuse('unsupported expression '+typ)
 if solver=='discopt':
  @lru_cache(None)
  def poly(i):return expand(raw['nodes'][str(i)],poly)
 else:
  def poly(n):return expand(n,poly)
 def bound(x):
  v=q(x)
  if solver=='scip' and isinstance(v,Q) and abs(v)>=q(raw['infinity']):return '-inf' if v<0 else 'inf'
  return v
 vs=[{'name':v['name'],'lb':bound(v['lb']),'ub':bound(v['ub']),'binary':(v['type'] in ('integer','binary') if solver=='discopt' else v['type'] in (0,1)) and bound(v['lb'])==0 and bound(v['ub'])==1} for v in raw['vars']]
 rows=[]
 for r in raw['rows']:
  if solver=='scip' and 'linear' in r:
   p={}
   for j,v in r['linear']:p=add(p,{(j,):q(v)})
  else:p=poly(r['expr'])
  if solver=='discopt':
   rhs=q(r['rhs']);need(r['sense'] in ('==','<=','>='),'row sense')
   lo=rhs if r['sense'] in ('==','>=') else '-inf';hi=rhs if r['sense'] in ('==','<=') else 'inf'
  else:lo,hi=bound(r['lb']),bound(r['ub'])
  const=p.get((),Q(0));lo=lo-const if isinstance(lo,Q) else lo;hi=hi-const if isinstance(hi,Q) else hi
  rows.append({'id':r['id'],'lb':lo,'ub':hi,'p':{k:v for k,v in p.items() if k}})
 if solver=='discopt':sense=raw['objective']['sense'];obj=poly(raw['objective']['expr'])
 else:
  sense='minimize' if raw['sense']==1 else 'maximize';obj={():q(raw['offset'])}
  for j,v in enumerate(raw['vars']):obj=add(obj,{(j,):q(v['obj'])})
 return vs,rows,clean(obj),sense,count

def recognize(vs,rows,obj,sense):
 need(sense=='minimize' and len(obj)==1,'complete objective must be one term, zero offset')
 (ot,oc),=obj.items();need(len(ot)==1 and oc==-1,'complete objective must be min(-lambda_T)');objective=ot[0]
 # Index all exact canonical rows once. No repeated scans by variable/node/time.
 signatures={};linear=defaultdict(list);eq0=[];quadonly=[];single=[]
 for r in rows:
  p=r['p'];r['lin']={k[0]:v for k,v in p.items() if len(k)==1};r['quad']={k:v for k,v in p.items() if len(k)==2}
  signatures[(r['lb'],r['ub'],tuple(sorted(p.items())))]=r['id']
  for j in r['lin']:linear[j].append(r)
  if r['lb']==r['ub']==0:eq0.append(r)
  if not r['lin'] and r['quad']:quadonly.append(r)
  if not r['lin'] and len(r['quad'])==1 and r['lb']=='-inf':single.append(r)
 used={}
 def witness(lo,hi,p,kind):
  key=(lo,hi,tuple(sorted(p.items())));need(key in signatures,'missing '+kind);rid=signatures[key];used[rid]=kind;return rid
 burn={};alpha=set()
 for r in eq0:
  if len(r['lin'])==2 and sorted(r['lin'].values())==[-1,1] and len(r['quad'])==1:
   k=next(j for j,v in r['lin'].items() if v==-1);nxt=next(j for j,v in r['lin'].items() if v==1)
   (a,b),co=next(iter(r['quad'].items()))
   if k not in (a,b) or co<=0:continue
   need(k not in burn,'duplicate burn head');burn[k]=(nxt,b if a==k else a,co);alpha.add(co);used[r['id']]='burn'
 need(burn and len(alpha)==1,'one positive common burn coefficient')
 heads=sorted(set(burn)-{n[0] for n in burn.values()});chains=[]
 for h in heads:
  ch=[h]
  while ch[-1] in burn:
   nxt=burn[ch[-1]][0];need(nxt not in ch,'burn cycle');ch.append(nxt)
  chains.append(ch)
 need(chains and len({len(c) for c in chains})==1,'complete equal-length chains')
 N=len(chains);T=len(chains[0]);need(N>1 and T>=2,'source dimensions')
 need(sum(len(c)-1 for c in chains)==len(burn),'uncovered burn or cycle')
 k={(i,t):j for i,ch in enumerate(chains) for t,j in enumerate(ch)};kp={j:it for it,j in k.items()}
 need(len(kp)==N*T,'overlapping chains')
 phi={it:burn[j][1] for it,j in k.items() if it[1]<T-1};peak={}
 for r in single:
  (a,b),co=next(iter(r['quad'].items()))
  if co!=1 or ((a in kp)==(b in kp)):continue
  kk,pp=(a,b) if a in kp else (b,a);it=kp[kk]
  need(it not in peak,'duplicate peaking');need(it not in phi or phi[it]==pp,'peaking/burn flux mismatch');need(isinstance(r['ub'],Q) and r['ub']>=0,'finite nonnegative peaking')
  phi[it]=pp;peak[it]=r['ub'];used[r['id']]='peaking'
 need(len(phi)==len(peak)==N*T,'complete peaking/flux map')
 pp={j:it for it,j in phi.items()};need(len(pp)==N*T and not(set(pp)&set(kp)),'flux/reactivity variables distinct')
 eig={};lam={};norm={};Gs={}
 def power(term):
  a,b=term
  if a in pp and b in kp and pp[a]==kp[b]:return pp[a]
  if b in pp and a in kp and pp[b]==kp[a]:return pp[b]
  return None
 for r in quadonly:
  terms=r['quad'];pt={term:power(term) for term in terms};other=[term for term,it in pt.items() if it is None]
  if not other and r['lb']==r['ub']==1:
   times={it[1] for it in pt.values()};need(len(times)==1,'mixed-time normalization');t=next(iter(times));need(t not in norm,'duplicate normalization')
   weights={it[0]:terms[term] for term,it in pt.items()};need(len(weights)==N and all(v>0 for v in weights.values()),'complete positive normalization');norm[t]=weights;used[r['id']]='normalization'
  if len(other)!=1:continue
  term=other[0];a,b=term
  if (a in pp)==(b in pp):continue
  ph,la=(a,b) if a in pp else (b,a)
  if la in kp or la in pp:continue
  need(terms[term]==-1 and r['lb']==r['ub']==0,'eigen row coefficient/side')
  it=pp[ph];i,t=it;need(it not in eig,'duplicate eigen row');eig[it]=r['id'];used[r['id']]='eigen'
  need(t not in lam or lam[t]==la,'lambda time map');lam[t]=la
  g={}
  for term,jt in pt.items():
   if jt is None:continue
   j,tt=jt;need(tt==t and terms[term]>0,'nonnegative same-time matrix');g[i,j]=terms[term]
  Gs.setdefault(t,{}).update(g)
 need(len(eig)==N*T and set(lam)==set(range(T)) and objective==lam[T-1],'complete eigen/objective map')
 need(set(norm)==set(range(T)),'complete normalization')
 G=Gs[T-1];V=norm[T-1]
 need(all(Gs[t]==G and norm[t]==V for t in range(T)),'matrix/weights invariant across times')
 for j in set(kp)|set(pp)|set(lam.values()):need(isinstance(vs[j]['lb'],Q) and vs[j]['lb']>=0,'nonnegative physical variable bounds')
 aliases={}
 for r in eq0:
  if not r['quad'] and len(r['lin'])==2 and sorted(r['lin'].values())==[-1,1]:
   a,b=r['lin']
   if vs[a]['binary']!=vs[b]['binary']:
    copy,bin=(b,a) if vs[a]['binary'] else (a,b)
    need(copy not in aliases or aliases[copy]==bin,'ambiguous binary alias');aliases[copy]=bin;used[r['id']]='binary copy'
 def canon(j):return aliases.get(j,j)
 def binary(j):return vs[canon(j)]['binary']
 ymap={};reloads={};kappas=set();Ks=set()
 for i in range(N):
  ki=k[i,0];rr=[r for r in linear[ki] if r['lin'].get(ki)==1 and r['lb']==r['ub']==0]
  need(len(rr)==1,'unique initial reload row');r=rr[0];reloads[i]=r['id'];used[r['id']]='F1 reload'
  rest={j:v for j,v in r['lin'].items() if j!=ki}
  need(rest and r['quad'],'narrow F1 only; no F2/F3 admission')
  selections=[]
  for fresh,co in rest.items():
   need(binary(fresh) and co<0,'positive fresh K with binary');Ks.add(-co);selections.append((canon(fresh),'fresh'))
  for (a,b),co in r['quad'].items():
   need(co==-1 and binary(a)!=binary(b),'F1 binary/kappa product')
   y,ka=(a,b) if binary(a) else (b,a);need(ka not in kp and ka not in pp and ka not in lam.values(),'kappa distinct')
   selections.append((canon(y),ka));kappas.add(ka)
  need(len({y for y,_ in selections})==len(selections),'selection multiplicity')
  for y,ty in selections:need(y not in ymap,'shared selection across nodes');ymap[y]=(i,ty)
  witness(Q(1),Q(1),{(y,):Q(1) for y,_ in selections},'one type per node')
 need(len(Ks)==1,'common fresh K');K=next(iter(Ks));need(K>0,'positive fresh K')
 # Actual type normalization rows distinguish several fresh types.
 groups={};types={};type_role={}
 for r in rows:
  if r['lb']!=1 or r['ub']!=1 or r['quad'] or len(r['lin'])!=N or not all(y in ymap for y in r['lin']):continue
  nodes=[ymap[y][0] for y in r['lin']];roles={ymap[y][1] for y in r['lin']}
  if len(set(nodes))!=N or len(roles)!=1:continue
  need(all(co==V[ymap[y][0]] for y,co in r['lin'].items()),'type weights match physical normalization')
  ty=r['id'];groups[ty]=dict(r['lin']);type_role[ty]=next(iter(roles));used[ty]='weighted type normalization'
  for y in r['lin']:need(y not in types,'selector in two type rows');types[y]=ty
 need(set(types)==set(ymap),'every selector in one complete type row')
 role_types=defaultdict(list)
 for ty,role in type_role.items():role_types[role].append(ty)
 pred={}
 for ka in kappas:
  rr=[r for r in linear[ka] if r['lin'].get(ka)==1 and r['lb']==r['ub']==0]
  need(len(rr)==1,'unique kappa average');r=rr[0];need(r['lin']=={ka:1} and len(r['quad'])==N,'complete kappa average')
  g=set();seen=set()
  for (a,b),co in r['quad'].items():
   ya,kj=(a,b) if canon(a) in ymap else (b,a);y=canon(ya)
   need(y in ymap and kj in kp,'kappa source selector/end state');i,t=kp[kj]
   need(t==T-1 and ymap[y][0]==i and co==-V[i] and i not in seen,'same-node exact weighted average');seen.add(i);g.add(types[y])
  need(len(g)==1,'one predecessor type')
  own=role_types[ka];need(len(own)==1,'unique kappa type')
  pred[own[0]]=next(iter(g));used[r['id']]='kappa average'
 ages={}
 for start in groups:
  trail=[];seen=set();ty=start
  while ty not in ages and type_role[ty]!='fresh':
   need(ty in pred and ty not in seen,'reload cycle/missing fresh predecessor');trail.append(ty);seen.add(ty);ty=pred[ty]
  depth=ages.get(ty,0);ages[ty]=depth
  for ty in reversed(trail):depth+=1;ages[ty]=depth
 return {'family':'F1','N':N,'T':T,'k':k,'phi':phi,'lambda':lam,'G':G,'V':V,'c':{i:peak[i,T-1] for i in range(N)},'K':K,'a':next(iter(alpha)),'ages':ages,'row_witnesses':used,'source_rows':len(rows),'linear_incidences':sum(len(r['lin']) for r in rows),'monomials':sum(len(r['p']) for r in rows),'indexed_row_count':len(signatures),'objective':objective,'aliases':aliases,'reload_rows':reloads,'type_selectors':groups,'type_role':type_role,'predecessor_types':pred}

def knapsack(d,V,c,maximum=True):
 need(len(d)==len(V)==len(c) and all(v>0 for v in V) and all(x>=0 for x in c),'knapsack domains')
 rem=Q(1);ans=Q(0)
 for i in sorted(range(len(d)),key=lambda i:d[i]/V[i],reverse=maximum):
  take=min(c[i],rem/V[i]);ans+=d[i]*take;rem-=V[i]*take
  if rem==0:break
 need(rem==0,'empty normalization');return ans

def caps(S,timing=None):
 start=time.perf_counter()
 N=S['N'];K=S['K'];G=S['G'];V=[S['V'][i] for i in range(N)];c=[S['c'][i] for i in range(N)]
 def cw(w):
  need(len(w)==N and all(x>0 for x in w),'CW positivity')
  z=[Q(0)]*N
  for (i,j),v in G.items():z[i]+=v*K*w[j]
  return max(z[i]/w[i] for i in range(N))
 rowsum=cw([Q(1)]*N)
 row_end=time.perf_counter()
 A=[Q(0)]*N
 for (i,j),v in G.items():A[j]+=V[i]*K*v
 auto=knapsack(A,V,c)
 auto_end=time.perf_counter()
 # Exactly eight sparse power proposals from w=1; quantize each to fixed 2^-24.
 # This does not rely on convergence; every positive vector is checked by CW.
 w=[Q(1)]*N;cw_values=[]
 for _ in range(8):
  z=[Q(0)]*N
  for (i,j),v in G.items():z[i]+=v*w[j]
  scale=max(z);need(scale>0,'zero matrix power')
  w=[Q(max(1,(v/scale*(1<<24)).numerator//(v/scale*(1<<24)).denominator),1<<24) for v in z]
  cw_values.append(cw(w))
 power_end=time.perf_counter()
 # Explicit residual repair of beta0=1 with automatic y=V*K. Denominator exactly 1.
 B=V;m=knapsack(B,V,c,False);R=knapsack([A[i]-B[i] for i in range(N)],V,c)
 repair=Q(1)+max(Q(0),R)/m
 best=min(rowsum,auto,*cw_values,repair)
 z=float(best);need(math.isfinite(z),'finite scalar export')
 if Q(z)<best:z=math.nextafter(z,math.inf)
 need(Q(z)>=best and Q(math.nextafter(z,-math.inf))<best,'smallest outward binary64')
 if timing is not None:timing.update(rowsum_s=row_end-start,automatic_s=auto_end-row_end,eight_power_CW_s=power_end-auto_end,repair_and_export_s=time.perf_counter()-power_end)
 return {'rowsum':rowsum,'automatic_normalization':auto,'cw_eight':cw_values,'cw_last_vector':w,'residual_repair':{'beta0':Q(1),'minimum_denominator':m,'residual':R,'repaired':repair},'best':best,'lambda_upper_float':z.hex(),'objective_lower_float':(-z).hex(),'nonzeros':len(G),'coordinate_LPs':0}

def encode(x):
 if isinstance(x,Q):return str(x)
 if isinstance(x,dict):return {str(k):encode(v) for k,v in x.items()}
 if isinstance(x,(tuple,list)):return [encode(v) for v in x]
 return x

def main():
 result={}
 for solver in ['discopt','scip']:
  METER.update(operations=0,max_bits=0)
  start=time.perf_counter();raw=json.loads((P/f'raw/{solver}-original.json').read_text());read=time.perf_counter()
  vs,rows,obj,sense,nodes=from_raw(raw,solver);expanded=time.perf_counter()
  S=recognize(vs,rows,obj,sense);indexed=time.perf_counter();variant_costs={};C=caps(S,variant_costs);ended=time.perf_counter()
  bits=[max(v.numerator.bit_length(),v.denominator.bit_length()) for r in rows for v in r['p'].values()]
  # Save complete exact loaded-model normal form plus auditable selected source map.
  exact={'vars':vs,'rows':rows,'objective':obj,'sense':sense}
  (P/f'certificates/{solver}-exact-model.json').write_text(json.dumps(encode(exact),indent=2)+'\n')
  record={'authority':raw['authority'],'source_map':S,'caps':C,'cost':{'json_read_s':read-start,'exact_expand_s':expanded-read,'indexed_recognize_s':indexed-expanded,'cheap_caps_s':ended-indexed,'variant_costs':variant_costs,'total_offline_s':ended-start,'expanded_expression_nodes':nodes,'max_source_coefficient_bits':max(bits),'source_bit_budget':MAX_BITS,'rational_operations':METER['operations'],'max_reduced_rational_bits':METER['max_bits'],'comparison_crossproduct_bit_ceiling':2*METER['max_bits'],'expression_node_budget':20000,'polynomial_term_budget':MAX_TERMS}}
  (P/f'certificates/{solver}.json').write_text(json.dumps(encode(record),indent=2)+'\n');result[solver]=encode(record)
  print(solver,'N,T',S['N'],S['T'],'U',float(C['best']),'cost',record['cost'],flush=True)
 (P/'results.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
