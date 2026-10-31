"""Fresh bounded source-as-data reader, written from frozen nl_parser.rs schema.
No production/archived reader imported. Polynomials are rational maps keyed by sorted variable tuples.
"""
import pathlib,json,math,hashlib,collections
from fractions import Fraction as Q
P=pathlib.Path(__file__).resolve().parents[1]
CAPS=dict(bytes=2000000,dimension=1000,expression_tokens=20000,depth=128,degree=8,monomials=10000,rational_bits=4096,algebra_work=1000000,records=200000)
class Refuse(Exception): pass
def need(c,m):
 if not c: raise Refuse(m)
def q(s):
 need(len(s)<=256,'numeric token cap'); f=float(s);need(math.isfinite(f),'nonfinite token');return Q.from_float(f)
def scalar(p): return p.get((),Q(0)) if all(not k for k in p) else None
def packed(p):return [[list(k),str(v)] for k,v in sorted(p.items()) if v]
class Reader:
 def __init__(self,b):
  self.b=b;self.i=0;self.tokens=0;self.work=0;self.segments=[];self.n=0;self.m=0
 def tick(self,n=1): self.work+=n;need(self.work<=CAPS['algebra_work'],'algebra work cap')
 def clean(self,p):
  p={k:v for k,v in p.items() if v};need(len(p)<=CAPS['monomials'],'monomial cap')
  for k,v in p.items():need(len(k)<=8,'degree cap');need(max(v.numerator.bit_length(),v.denominator.bit_length())<=4096,'rational bit cap')
  return p
 def plus(self,a,b,sign=1):
  p=a.copy()
  for k,v in b.items():self.tick();p[k]=p.get(k,Q(0))+sign*v
  return self.clean(p)
 def times(self,a,b):
  self.tick(len(a)*len(b));p={}
  for k,v in a.items():
   for j,w in b.items():
    z=tuple(sorted(k+j));need(len(z)<=8,'degree cap');p[z]=p.get(z,Q(0))+v*w
  return self.clean(p)
 def take(self):
  need(self.i<len(self.lines),'unexpected EOF');s=self.lines[self.i];self.i+=1;return s
 def index(self,s,limit):
  j=int(s);need(str(j)==s and 0<=j<limit,'index range/format');return j
 def pairs(self,c,limit):
  need(0<=c<=200000,'pair count cap');out=[];seen=set()
  for _ in range(c):
   t=self.take().split();need(len(t)==2,'pair arity');j=self.index(t[0],limit);need(j not in seen,'duplicate pair index');seen.add(j);out.append((j,q(t[1])))
  return out
 def expr(self,depth=0):
  need(depth<=128,'expression depth cap');self.tokens+=1;need(self.tokens<=20000,'expression token cap');s=self.take();tag=s[:1];v=s[1:]
  if tag=='n': return {():q(v)} if q(v) else {}
  if tag=='v':
   j=self.index(v,len(self.vars));return self.vars[j].copy()
  need(tag=='o','unsupported expression tag '+tag);op=int(v)
  if op==54:
   n=int(self.take());need(0<=n<=20000,'sum arity cap');out={}
   for _ in range(n):out=self.plus(out,self.expr(depth+1))
   return out
  if op==16:return {k:-v for k,v in self.expr(depth+1).items()}
  need(op in [0,1,2,3,5,76,77,78],'unsupported opcode '+str(op))
  a=self.expr(depth+1);b={():Q(2)} if op==77 else self.expr(depth+1)
  if op==0:return self.plus(a,b)
  if op==1:return self.plus(a,b,-1)
  if op==2:return self.times(a,b)
  if op==3:
   d=scalar(b);need(d is not None and d!=0,'nonconstant or zero denominator/domain');return self.clean({k:v/d for k,v in a.items()})
  e=scalar(b);need(e is not None and e.denominator==1 and 1<=e<=8,'power/domain unsupported (only positive integer1..8)');out={():Q(1)}
  for _ in range(int(e)):out=self.times(out,a)
  return out
 def bounds(self,count):
  out=[]
  for _ in range(count):
   t=self.take().split();need(t and t[0] in ['0','1','2','3','4'],'unsupported bound/complementarity');z=int(t[0]);need(len(t)=={0:3,1:2,2:2,3:1,4:2}[z],'bound arity')
   v=[q(a) for a in t[1:]];lo,hi={0:lambda:(v[0],v[1]),1:lambda:(None,v[0]),2:lambda:(v[0],None),3:lambda:(None,None),4:lambda:(v[0],v[0])}[z]();out.append((z,lo,hi))
  return out
 def parse(self):
  need(len(self.b)<=2000000,'body byte cap');need(self.b[:1]==b'g','binary/nontext encoding unsupported');text=self.b.decode('ascii');raw=text.splitlines();need(len(raw)>=10,'short header');self.header=[s.split('#',1)[0].strip() for s in raw[:10]]
  h=[list(map(int,s.split())) for s in self.header[1:]];need(self.header[0].split()==['g3','0','1','0'],'unsupported encoding flags');need(len(h[0])==5 and len(h[1])==2 and len(h[2])==2 and len(h[3])==3 and len(h[4])==4 and len(h[5])==5 and len(h[6])==2 and len(h[8])==5,'header schema');need(all(x>=0 for a in h for x in a),'negative header');self.n,self.m,no,nr,ne=h[0];need(1<=self.n<=1000 and self.m<=1000,'dimension cap');need(no==1 and h[1][0]<=self.m and h[1][1]<=1,'objective/header counts');need(h[2]==[0,0] and h[4]==[0,0,0,1],'network/functions/flags unsupported');self.lines=[s.split('#',1)[0].strip() for s in raw[10:] if s.split('#',1)[0].strip()];need(len(self.lines)<=200000,'record cap')
  self.vars=[{(j,):Q(1)} for j in range(self.n)];self.types=['Continuous']*self.n
  nc,nv,nb=h[3];lb,li,ib,ic,io=h[5];need(nb<=min(nc,nv) and max(nc,nv)<=self.n,'nonlinear variable header range'); objstart=nc if nv>nc else max(nc,nb);objend=nv if nv>nc else objstart+nv-nb;need(objend<=self.n,'objective block range');need(ib<=nb and ic<=nc-nb and io<=objend-objstart and lb+li<=self.n-max(nc,objend),'discrete block range')
  for start,end,typ in [(self.n-lb-li,self.n-li,'Binary'),(self.n-li,self.n,'Integer'),(nb-ib,nb,'Integer'),(nc-ic,nc,'Integer'),(objend-io,objend,'Integer')]:
   for j in range(start,end):need(self.types[j]=='Continuous','overlapping type blocks');self.types[j]=typ
  cs={};js={};gs={};os={};unique=set();self.vbounds=None;self.rbounds=None;self.rawJ=[];self.rawG=[];kvals=None;defined=0
  while self.i<len(self.lines):
   s=self.take();tag=s[:1];t=s[1:].split();self.segments.append(dict(line=self.i+10,record=s));need(tag in 'COVJGbrkxd','unsupported segment '+tag)
   if tag in 'COVJG':
    if tag=='C':
     need(len(t)==1,'C arity');j=self.index(t[0],self.m);need(j not in cs,'duplicate C');cs[j]=self.expr()
    elif tag=='O':
     need(len(t)==2 and t[1] in ['0','1'],'O arity/sense');j=self.index(t[0],1);need(j not in os,'duplicate O');self.sense=int(t[1]);os[j]=self.expr()
    elif tag=='V':
     need(len(t)==3,'V arity');j=int(t[0]);c=int(t[1]);need(j==len(self.vars) and 0<=int(t[2])<=self.m+1,'V definition/index');p={}
     for v,a in self.pairs(c,len(self.vars)):p=self.plus(p,self.times({():a},self.vars[v]))
     p=self.plus(p,self.expr());self.vars.append(p);defined+=1;need(defined<=1000,'definition cap')
    else:
     need(len(t)==2,'JG arity');j=self.index(t[0],self.m if tag=='J' else 1);dest=js if tag=='J' else gs;need(j not in dest,'duplicate JG');dest[j]=self.pairs(int(t[1]),self.n)
   else:
    need(tag not in unique,'duplicate segment '+tag);unique.add(tag)
    if tag in 'br':
     need(not t,'br arity')
     if tag=='b':self.vbounds=self.bounds(self.n)
     else:self.rbounds=self.bounds(self.m)
    elif tag=='k':
     need(len(t)==1 and int(t[0])==self.n-1,'k count');kvals=[int(self.take()) for _ in range(self.n-1)]
    else:
     need(len(t)==1,'initial arity');self.pairs(int(t[0]),self.n if tag=='x' else self.m)
  need(self.vbounds is not None and (self.rbounds is not None or self.m==0) and 0 in os,'missing bounds/objective');self.rbounds=self.rbounds or [];need(defined==sum(h[8]),'defined count mismatch');need(sum(z==0 for z,l,u in self.rbounds)==nr and sum(z==4 for z,l,u in self.rbounds)==ne,'row range/equality counts');need(sum(map(len,js.values()))==h[6][0] and sum(map(len,gs.values()))==h[6][1],'sparsity count mismatch')
  if kvals is not None:
   counts=collections.Counter(v for vals in js.values() for v,a in vals);running=0;expected=[]
   for j in range(self.n-1):running+=counts[j];expected.append(running)
   need(kvals==expected,'k cumulative mismatch')
  rows=[]
  for j in range(self.m):
   p=cs.get(j,{})
   for v,a in js.get(j,[]):p=self.plus(p,{(v,):a})
   rows.append(p)
  obj=os[0]
  for v,a in gs.get(0,[]):obj=self.plus(obj,{(v,):a})
  return rows,obj
 def result(self):
  try: rows,obj=self.parse()
  except (Refuse,ValueError,UnicodeError,OverflowError) as e:return dict(complete=False,disposition='PARTIAL_REFUSAL',reason=str(e),consumed_body_records=self.i,expression_tokens=self.tokens,algebra_work=self.work,segments=self.segments)
  reasons=[];squares=[];domains=[]
  if any(lo is not None and hi is not None and lo>hi for z,lo,hi in self.rbounds):reasons.append('empty/inverted original row range')
  for j,(z,lo,hi) in enumerate(self.vbounds):
   domain=dict(index=j,type=self.types[j],bound_code=z,lower=None if lo is None else str(lo),upper=None if hi is None else str(hi))
   if self.types[j]!='Continuous':
    # Binary carries a {0,1} domain independently of written endpoints.
    l=lo;u=hi
    if self.types[j]=='Binary':l=max(Q(0),l) if l is not None else Q(0);u=min(Q(1),u) if u is not None else Q(1)
    L=None if l is None else math.ceil(l);U=None if u is None else math.floor(u);domain.update(lattice_lower=L,lattice_upper=U,binary_lattice=L is not None and U is not None and L<=U and 0<=L<=U<=1)
    if L is not None and U is not None and L>U: reasons.append('empty original integer domain at '+str(j))
   elif lo is not None and hi is not None and lo>hi:reasons.append('empty continuous box at '+str(j))
   domains.append(domain)
  if any(len(k)>1 for r in rows for k in r):reasons.append('nonaffine original row')
  for k,a in obj.items():
   if len(k)<=1:continue
   if len(k)!=2 or k[0]!=k[1]:reasons.append('objective cross/higher term');continue
   j=k[0];squares.append(j)
   if not domains[j].get('binary_lattice',False): reasons.append('square coordinate lacks original nonempty binary lattice: '+str(j))
  if not squares:reasons.append('no surviving diagonal square')
  red={}
  for k,a in obj.items():
   t=(k[0],) if len(k)==2 and k[0]==k[1] else k;red[t]=red.get(t,Q(0))+a
  red={k:v for k,v in red.items() if v}
  reduced_box=[]
  for d in domains:
   lo=d['lower'];hi=d['upper']
   if d['type']!='Continuous':
    lo=None if d['lattice_lower'] is None else str(d['lattice_lower']);hi=None if d['lattice_upper'] is None else str(d['lattice_upper'])
   reduced_box.append(dict(index=d['index'],lower=lo,upper=hi))
  if any(abs(Q(d[side]))>=q('1e19') for d in domains for side in ['lower','upper'] if d[side] is not None):reasons.append('conservative finite-side guard >=1e19')
  normalized={k:(a if self.sense==0 else -a) for k,a in red.items()}
  exports=[]
  def export(label,v,matrix=False):
   try:f=float(v);exact=math.isfinite(f) and Q.from_float(f)==v
   except OverflowError:f=None;exact=False
   exports.append(dict(location=label,rational=str(v),hex=None if f is None else f.hex(),strict_exact=exact,tiny_matrix=matrix and v!=0 and abs(v)<=q('1e-12')))
  for k,a in red.items():export('objective '+str(k),a)
  rowmaps=[]
  for j,r in enumerate(rows):
   z,lo,hi=self.rbounds[j];c=r.get((),Q(0));terms={k:a for k,a in r.items() if k};mapping=[]
   for k,a in terms.items():export('row '+str(j)+' '+str(k),a,True)
   if z==4:mapping.append(dict(sense='=',scale=1,rhs=str(lo-c),logical='none; alternative existing layout fixed-zero logical'));export('rhs equality '+str(j),lo-c)
   else:
    if lo is not None:mapping.append(dict(sense='<=',scale=-1,rhs=str(c-lo)));export('rhs lower '+str(j),c-lo)
    if hi is not None:mapping.append(dict(sense='<=',scale=1,rhs=str(hi-c)));export('rhs upper '+str(j),hi-c)
   rowmaps.append(dict(original_row=j,constant=str(c),bound_code=z,lower=None if lo is None else str(lo),upper=None if hi is None else str(hi),standard_rows=mapping))
  for d in domains:
   for side in ['lower','upper']:
    if d[side] is not None:export('bound '+str(d['index'])+' '+side,Q(d[side]))
  for d in reduced_box:
   for side in ['lower','upper']:
    if d[side] is not None:export('reduced bound '+str(d['index'])+' '+side,Q(d[side]))
  if not all(x['strict_exact'] for x in exports):reasons.append('strict final export fails')
  if any(x['tiny_matrix'] for x in exports):reasons.append('small matrix entry guard')
  return dict(complete=True,disposition='QUALIFIED_SOURCE_ONLY' if not reasons else 'COMPLETE_NONQUALIFYING',reasons=sorted(set(reasons)),n=self.n,m=self.m,sense='min' if self.sense==0 else 'max',body_records=len(self.lines),consumed_body_records=self.i,expression_tokens=self.tokens,algebra_work=self.work,segments=self.segments,domains=domains,original_rows=[packed(r) for r in rows],original_objective=packed(obj),reduced_objective=packed(red) if not reasons else None,normalized_min_objective=packed(normalized) if not reasons else None,reduced_box=reduced_box,squared_coordinates=sorted(set(squares)),row_maps=rowmaps,column_map=list(range(self.n)),integer_indices=[j for j,t in enumerate(self.types) if t!='Continuous'],logical_map='fresh slack per inequality after standard-form conversion; no logical in original point; reduced slack=rhs-scale*original_affine_row_without_constant',exports=exports,finite_original_box=all(x['lower'] is not None and x['upper'] is not None for x in domains),native_consumers='UNKNOWN',native_intermediate_export_and_owner_budget='UNKNOWN')
def main():
 selection=json.loads((P/'selection-FROZEN.json').read_text());(P/'decoded').mkdir(exist_ok=True);summary=[]
 for x in selection['selected']:
  b=(P/'inputs/new'/ (x['name']+'.nl')).read_bytes();r=Reader(b).result();r.update(name=x['name'],source_sha256=hashlib.sha256(b).hexdigest());(P/'decoded'/ (x['name']+'.json')).write_text(json.dumps(r,indent=2)+'\n');summary.append({k:r[k] for k in ['name','source_sha256','complete','disposition','reason','reasons','n','m','expression_tokens','algebra_work'] if k in r})
 counts=collections.Counter(x['disposition'] for x in summary);out=dict(caps=CAPS,identities=1609,header_candidates=316,selected_new=64,reused_old12=12,counts=dict(counts),native_consumers='UNKNOWN',sources=summary);(P/'decode-summary.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(counts=counts,qualified=[x['name'] for x in summary if x['disposition']=='QUALIFIED_SOURCE_ONLY'],partial=[(x['name'],x['reason']) for x in summary if not x['complete']]),indent=2))
if __name__=='__main__':main()
