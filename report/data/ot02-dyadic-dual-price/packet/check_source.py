"""Offline diagnostic: untrusted role proposal, exact full-source reconstruction,
checked native scalar tape and independent Fraction shadows. No solver imports.
"""
from pathlib import Path
from fractions import Fraction as F
import json,math,ast,copy,collections
P=Path(__file__).resolve().parent
class Refuse(ValueError):pass
def need(ok,msg):
 if not ok:raise Refuse(msg)
def save(n,d):(P/n).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
class Tape:
 def __init__(self):self.lines=[];self.exact=[];self.rawmax=0;self.storedmax=0;self.reducedmax=0
 def put(self,line,q,raw=0):
  need(len(self.lines)<100000,'scalar work cap')
  self.lines.append(line);self.exact.append(q);self.rawmax=max(self.rawmax,raw)
  m,e=dyadic(q);self.storedmax=max(self.storedmax,abs(m).bit_length());self.reducedmax=max(self.reducedmax,abs(q.numerator).bit_length(),q.denominator.bit_length())
  need(abs(m).bit_length()<=120 and -4096<=e<=4096,'dyadic representation budget')
  return Q(self,len(self.lines)-1,q)
 def number(self,q):
  q=F(q);x=float(q);need(math.isfinite(x) and F(x)==q,'proposal scalar must be exact binary64')
  return self.put('F '+x.hex(),q,abs(dyadic(q)[0]).bit_length())
class Q:
 def __init__(self,t,i,q):self.t,self.i,self.q=t,i,q
 def coerce(self,b):return b if isinstance(b,Q) else self.t.number(b)
 def __add__(self,b):
  b=self.coerce(b);m,e=dyadic(self.q);n,f=dyadic(b.q);k=min(e,f)
  if not m:raw=abs(n).bit_length()
  elif not n:raw=abs(m).bit_length()
  else:
   need(abs(m).bit_length()+e-k<=120 and abs(n).bit_length()+f-k<=120,'alignment budget')
   raw=max(abs(m<< (e-k)).bit_length(),abs(n<< (f-k)).bit_length(),abs((m<<(e-k))+(n<<(f-k))).bit_length())
  return self.t.put(f'A {self.i} {b.i}',self.q+b.q,raw)
 __radd__=__add__
 def __neg__(self):return self.t.put(f'N {self.i}',-self.q)
 def __sub__(self,b):return self+-self.coerce(b)
 def __mul__(self,b):
  b=self.coerce(b);m,e=dyadic(self.q);n,f=dyadic(b.q)
  need(abs(m).bit_length()+abs(n).bit_length()<=127,'multiplication budget')
  return self.t.put(f'M {self.i} {b.i}',self.q*b.q,abs(m*n).bit_length())
 __rmul__=__mul__
 def cmp(self,b):
  b=self.coerce(b);z=(self.q>b.q)-(self.q<b.q);m,e=dyadic(self.q);n,f=dyadic(b.q);raw=0
  if m and n and abs(m).bit_length()+e==abs(n).bit_length()+f:
   k=min(e,f);raw=max(abs(m<<(e-k)).bit_length(),abs(n<<(f-k)).bit_length())
  self.t.put(f'C {self.i} {b.i}',F(z),raw);return z
 def __eq__(self,b):return self.cmp(b)==0
 def __lt__(self,b):return self.cmp(b)<0
 def __le__(self,b):return self.cmp(b)<=0
 def __gt__(self,b):return self.cmp(b)>0
 def __ge__(self,b):return self.cmp(b)>=0
 def __bool__(self):return self.cmp(0)!=0
 __hash__=None
def dyadic(q):
 q=F(q);need(q.denominator&(q.denominator-1)==0,'nondyadic')
 m=q.numerator;e=-(q.denominator.bit_length()-1)
 if not m:return 0,0
 while m%2==0:m//=2;e+=1
 return m,e

def check(raw,proposal):
 t=Tape();q=t.number;visits=0;termswork=0;maxterms=0
 need(len(raw['vars'])<=1024 and len(raw['rows'])<=1024,'source dimensions')
 # Complete objective before polynomial acquisition, avoiding full nonmatch expansion.
 need(raw['sense']==1 and q(float.fromhex(raw['offset']))==0,'objective sense/offset')
 obj=[(i,q(float.fromhex(v['obj']))) for i,v in enumerate(raw['vars'])]
 nz=[i for i,c in obj if c];need(nz==[proposal['objective']] and obj[nz[0]][1]==-1,'complete objective')
 inf=q(float.fromhex(raw['infinity']));need(inf>0,'infinity sentinel')
 def scalar(h):
  x=float.fromhex(h);need(math.isfinite(x),'nonfinite source scalar');return q(x)
 def bound(h):
  x=scalar(h)
  if x>=inf:return 'inf'
  if x<=-inf:return '-inf'
  return x
 def add(a,b,scale=None):
  nonlocal termswork,maxterms
  if scale is None:scale=q(1)
  out=dict(a)
  for k,v in b.items():
   termswork+=1;need(termswork<=100000,'total term work')
   out[k]=out.get(k,q(0))+scale*v
  out={k:v for k,v in out.items() if v};maxterms=max(maxterms,len(out));need(len(out)<=4096,'polynomial terms')
  return out
 def mul(a,b):
  nonlocal termswork,maxterms
  need(len(a)*len(b)<=4096,'polynomial product work');out={}
  for k,v in a.items():
   for l,w in b.items():
    termswork+=1;need(termswork<=100000,'total term work');key=tuple(sorted(k+l));need(len(key)<=2,'degree grammar')
    out[key]=out.get(key,q(0))+v*w
  out={k:v for k,v in out.items() if v};maxterms=max(maxterms,len(out));need(len(out)<=4096,'polynomial terms');return out
 def expand(e,depth=0):
  nonlocal visits
  visits+=1;need(visits<=20000 and depth<=128,'expression traversal')
  typ=e['type'];kids=e['children'];need(len(kids)<=4096,'expression arity')
  if typ=='var':
   need(not kids and 0<=e['index']<len(raw['vars']),'source variable reference');return {(e['index'],):q(1)}
  if typ=='val':need(not kids,'value arity');return {():scalar(e['value'])}
  if typ=='sum':
   need(len(kids)==len(e['coefs']),'sum arity');out={():scalar(e['constant'])}
   for c,k in zip(e['coefs'],kids):out=add(out,expand(k,depth+1),scalar(c))
   return out
  if typ=='prod':
   out={():scalar(e['coef'])}
   for k in kids:out=mul(out,expand(k,depth+1))
   return out
  need(typ=='pow' and len(kids)==1 and scalar(e['exponent'])==2,'expression grammar')
  a=expand(kids[0],depth+1);return mul(a,a)
 vs=[{'lb':bound(v['lb']),'ub':bound(v['ub']),'type':v['type']} for v in raw['vars']]
 rows=[]
 for r in raw['rows']:
  if 'linear' in r:
   need(len(r['linear'])<=4096,'linear arity');a={}
   for j,c in r['linear']:
    need(0<=j<len(vs),'linear variable');a=add(a,{(j,):scalar(c)})
  else:a=expand(r['expr'])
  c=a.pop((),q(0));lo=bound(r['lb']);hi=bound(r['ub'])
  if isinstance(lo,Q):lo=lo-c
  if isinstance(hi,Q):hi=hi-c
  rows.append(dict(p=a,lb=lo,ub=hi))
 # Values are proposals too: full identities below must authenticate each one.
 m=proposal;N=m['N'];T=m['T'];need(1<N<=64 and 2<=T<=32,'role dimensions')
 def pairmap(name):return {ast.literal_eval(k):int(v) for k,v in m[name].items()}
 k=pairmap('k');phi=pairmap('phi');lam={int(a):int(b) for a,b in m['lambda'].items()}
 need(set(k)==set(phi)=={(i,s) for i in range(N) for s in range(T)} and set(lam)==set(range(T)),'complete physical map')
 physical=list(k.values())+list(phi.values())+list(lam.values())
 need(len(set(physical))==len(physical) and all(0<=j<len(vs) for j in physical),'physical injectivity')
 need(lam[T-1]==nz[0],'final objective target')
 for j in physical:need(isinstance(vs[j]['lb'],Q) and vs[j]['lb']>=0,'physical nonnegativity')
 K=q(F(m['K']));a=q(F(m['a']));V={int(i):q(F(v)) for i,v in m['V'].items()};c={int(i):q(F(v)) for i,v in m['c'].items()};G={ast.literal_eval(ij):q(F(v)) for ij,v in m['G'].items()}
 need(set(V)==set(c)==set(range(N)) and K>0 and a>0 and all(v>0 for v in V.values()) and all(v>=0 for v in c.values()),'parameter domains')
 need(all(0<=i<N and 0<=j<N and v>=0 for (i,j),v in G.items()),'matrix domains')
 need(not m['aliases'],'this diagnostic supports direct selectors only')
 groups={ty:{int(y):q(F(v)) for y,v in ys.items()} for ty,ys in m['type_selectors'].items()}
 roles=m['type_role'];pred=m['predecessor_types'];need(set(groups)==set(roles),'type completeness')
 selectors=[y for ys in groups.values() for y in ys]
 kappas=[role for role in roles.values() if role!='fresh']
 need(len(set(kappas))==len(kappas) and len(set(selectors))==len(selectors),'selection/kappa injectivity')
 need(not(set(selectors)&(set(physical)|set(kappas))) and not(set(kappas)&set(physical)),'disjoint roles')
 need(all(isinstance(y,int) and 0<=y<len(vs) for y in selectors+kappas),'role variable range')
 for y in selectors:need(vs[y]['type'] in (0,1) and vs[y]['lb']==0 and vs[y]['ub']==1,'integral unit selector')
 # Kappa domains may be unbounded: exact predecessor-average rows prove nonnegativity.
 need(set(pred)=={ty for ty in roles if roles[ty]!='fresh'} and all(ty in roles for ty in pred.values()),'predecessor graph')
 depths={}
 for ty in roles:
  chain=[];cur=ty
  while roles[cur]!='fresh':
   need(cur not in chain,'predecessor cycle');chain.append(cur);cur=pred[cur]
  depths[ty]=len(chain)
 # Rows proposed as witnesses by exact index are checked against fresh originals.
 # No hash, name, prior canonical row signature or approximate equality admits them.
 used=set();counts=collections.Counter();row_comparisons=0
 def witness(poly,lo,hi,kind,rid=None):
  nonlocal row_comparisons
  poly={tuple(sorted(term)):co if isinstance(co,Q) else q(co) for term,co in poly.items()}
  poly={term:co for term,co in poly.items() if co}
  candidates=range(len(rows)) if rid is None else [int(rid)]
  for ix in candidates:
   row_comparisons+=1;need(row_comparisons<=1048576,'row scan budget')
   need(0<=ix<len(rows),'row reference range');r=rows[ix]
   if set(r['p'])!=set(poly):continue
   if not all(r['p'][term]==co for term,co in poly.items()):continue
   def eq(x,y):
    if isinstance(x,str) or isinstance(y,str):return x==y if isinstance(x,str) and isinstance(y,str) else False
    return x==y
   if not eq(r['lb'],lo) or not eq(r['ub'],hi):continue
   need(ix not in used,'reused witness');used.add(ix);counts[kind]+=1;return ix
  raise Refuse('missing/changed '+kind)
 # Build all source rows from mathematical roles. Scan cost is charged and bounded.
 for s in range(T):
  for i in range(N):
   eigen={tuple(sorted((phi[j,s],k[j,s]))):v for (ii,j),v in G.items() if ii==i}
   eigen[tuple(sorted((lam[s],phi[i,s])))]=q(-1)
   witness(eigen,q(0),q(0),'eigen')
   witness({(phi[i,s],k[i,s]):q(1)},'-inf',c[i],'peaking')
   if s<T-1:witness({(k[i,s+1],):q(1),(k[i,s],):q(-1),(phi[i,s],k[i,s]):a},q(0),q(0),'burn')
  witness({(phi[i,s],k[i,s]):V[i] for i in range(N)},q(1),q(1),'normalization')
 # Type/node incidence is proposed by selector grouping and physical coordinate order.
 # Infer node assignment solely by matching exact original reload rows, then check weights.
 y_at={};at={};
 for i in range(N):
  r=rows[int(m['reload_rows'][str(i)])];rest={term:co for term,co in r['p'].items() if term!=(k[i,0],)}
  need((k[i,0],) in r['p'] and r['p'][(k[i,0],)]==1,'reload head')
  for ty,ys in groups.items():
   role=roles[ty];matches=[]
   for y in ys:
    term=(y,) if role=='fresh' else tuple(sorted((y,role)))
    if term in rest:matches.append(y)
   need(len(matches)==1,'one selector per type/node');y=matches[0];need(y not in at,'repeated selector');at[y]=i;y_at[i,ty]=y
  expected={(k[i,0],):q(1)}
  for ty in groups:
   y=y_at[i,ty];role=roles[ty];expected[(y,) if role=='fresh' else tuple(sorted((y,role)))]=-K if role=='fresh' else q(-1)
  witness(expected,q(0),q(0),'reload',m['reload_rows'][str(i)])
  witness({(y_at[i,ty],):q(1) for ty in groups},q(1),q(1),'node type')
 need(set(at)==set(selectors),'complete selector incidence')
 for ty,ys in groups.items():
  need(all(co==V[at[y]] for y,co in ys.items()),'same type weights')
  witness({(y,):co for y,co in ys.items()},q(1),q(1),'type weight',ty)
  if roles[ty]!='fresh':
   expected={(roles[ty],):q(1)}
   for i in range(N):expected[tuple(sorted((y_at[i,pred[ty]],k[i,T-1])))]=-V[i]
   witness(expected,q(0),q(0),'predecessor average')
 canonical={'vars':[{'lb':str(v['lb'].q) if isinstance(v['lb'],Q) else v['lb'],'ub':str(v['ub'].q) if isinstance(v['ub'],Q) else v['ub'],'type':v['type']} for v in vs], 'rows':[dict(p={str(k):str(v.q) for k,v in sorted(r['p'].items())},lb=str(r['lb'].q) if isinstance(r['lb'],Q) else r['lb'],ub=str(r['ub'].q) if isinstance(r['ub'],Q) else r['ub']) for r in rows]}
 return t,dict(status='PASS_DIAGNOSTIC_SOURCE_IDENTITIES',variables=len(vs),rows=len(rows),expression_visits=visits,term_work=termswork,max_polynomial_terms=maxterms,scalar_operations=len(t.lines),row_comparisons=row_comparisons,max_raw_integer_bits=t.rawmax,max_stored_odd_bits=t.storedmax,max_reduced_numerator_or_denominator_bits=t.reducedmax,witnesses=dict(counts),used_rows=sorted(used),extra_rows=len(rows)-len(used),depths=depths,source_recognizer_qualified=False),canonical

def main():
 need((P/'raw/original.json').stat().st_size<=16*2**20,'capture byte cap')
 raw=json.loads((P/'raw/original.json').read_text());m=json.loads((P/'inputs/13-scip.json').read_text())['source_map']
 t,result,canon=check(raw,m)
 save('source-check.json',result);save('canonical.json',canon);save('role-proposal.json',m)
 (P/'source.tape').write_text('\n'.join(t.lines)+'\n')
 (P/'source.shadow').write_text(''.join(f'{(n>0)-(n<0)} {abs(n)} {e}\n' for n,e in map(dyadic,t.exact)))
 print(json.dumps(result))
if __name__=='__main__':main()
