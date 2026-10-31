"""Fresh independent NL-as-data reader; no imports of author, historical, or solver code."""
from pathlib import Path
from fractions import Fraction as Q
import json,math,hashlib,collections
P=Path(__file__).resolve().parents[1]
class Stop(Exception): pass
def need(c,s):
 if not c:raise Stop(s)
def num(s):
 need(len(s)<100,'numeric token length'); x=float(s);need(math.isfinite(x),'nonfinite numeric token');return Q.from_float(x)
def plus(a,b,scale=1):
 c=dict(a)
 for k,v in b.items():
  z=c.get(k,Q(0))+scale*v
  if z:c[k]=z
  else:c.pop(k,None)
 return check(c)
def check(c):
 need(len(c)<=10000,'monomial cap')
 for k,v in c.items():need(len(k)<=8 and v.numerator.bit_length()<=4096 and v.denominator.bit_length()<=4096,'degree/arithmetic cap')
 return c
def prod(a,b):
 need(len(a)*len(b)<=100000,'multiplication work cap');c={}
 for ka,va in a.items():
  for kb,vb in b.items():
   k=tuple(sorted(ka+kb));c[k]=c.get(k,Q(0))+va*vb
 return check({k:v for k,v in c.items() if v})
def enc(c):return [{'powers':list(k),'coefficient':str(v)} for k,v in sorted(c.items())]
def encbounds(bs):return [[None if a is None else str(a),None if b is None else str(b)] for a,b in bs]
class Reader:
 def __init__(self,data):
  self.data=data;self.i=0;self.count=0;self.depth=0;self.records=[];self.lines=[]
 def take(self):
  need(self.i<len(self.lines),'unexpected EOF');s=self.lines[self.i];self.i+=1;return s
 def index(self,s,bound):
  need(s.isdigit(),'unsigned index');x=int(s);need(x<bound,'index out of range');return x
 def expr(self,d=0):
  need(d<=128,'depth cap');self.depth=max(self.depth,d);self.count+=1;need(self.count<=20000,'expression token cap');s=self.take();tag=s[:1];rest=s[1:]
  if tag=='n':return {():num(rest)} if num(rest) else {}
  if tag=='v':
   ix=self.index(rest,len(self.variables));return self.variables[ix]
  need(tag=='o','expression tag');need(rest.isdigit(),'opcode syntax');op=int(rest)
  if op==54:
   count=int(self.take());need(0<=count<=20000,'sum count');p={}
   for _ in range(count):p=plus(p,self.expr(d+1))
   return p
  if op==16:return {k:-v for k,v in self.expr(d+1).items()}
  if op==77:
   a=self.expr(d+1);return prod(a,a)
  need(op in (0,1,2,3,5,76,78),'unsupported opcode '+str(op))
  a=self.expr(d+1);b=self.expr(d+1)
  if op==0:return plus(a,b)
  if op==1:return plus(a,b,-1)
  if op==2:return prod(a,b)
  if op==3:
   need(set(b)=={()} and b[()]!=0,'nonconstant/zero divisor');return {k:v/b[()] for k,v in a.items()}
  need(set(b)=={()} and b[()].denominator==1 and 1<=b[()]<=8,'unsupported power or zero exponent domain');c={():Q(1)}
  for _ in range(int(b[()])):c=prod(c,a)
  return c
 def bounds(self,n):
  out=[]
  for _ in range(n):
   t=self.take().split();need(t and t[0] in ('0','1','2','3','4'),'bound type');k=int(t[0]);need(len(t)==(3 if k==0 else 1 if k==3 else 2),'bound operand count');v=[num(x) for x in t[1:]]
   if k==0:l,u=v
   elif k==1:l,u=None,v[0]
   elif k==2:l,u=v[0],None
   elif k==3:l,u=None,None
   else:l,u=v[0],v[0]
   need(l is None or u is None or l<=u,'inverted bound');out.append((l,u))
  return out
 def read(self):
  need(len(self.data)<=2000000,'body byte cap');need(self.data[:1]==b'g','binary encoding unsupported')
  self.lines=[s.split('#',1)[0].strip() for s in self.data.decode('ascii').splitlines()];need(len(self.lines)>=10,'header short');h=self.lines[:10];need(all(h),'empty header');self.i=10
  a=list(map(int,h[1].split()));need(len(a)==5,'dimension header');n,m,no,nrange,neq=a;need(0<n<=1000 and 0<=m<=1000 and no==1,'dimension/objective cap')
  nh=list(map(int,h[2].split()));net=list(map(int,h[3].split()));nv=list(map(int,h[4].split()));flags=list(map(int,h[5].split()));dt=list(map(int,h[6].split()));sp=list(map(int,h[7].split()));ce=list(map(int,h[9].split()))
  need(net==[0,0] and len(flags)==4 and flags[0]==flags[1]==flags[2]==0 and flags[3] in (0,1),'network/function/arithmetic header');need(len(dt) in (2,3,5) and len(nv)==3 and len(sp)==2 and len(ce)==5,'header counts');dt+= [0]*(5-len(dt));nb,ni,ib,ic,io=dt;c,o,b=nv
  need(all(x>=0 for x in a+nh+net+nv+flags+dt+sp+ce),'negative header');need(b<=min(c,o) and max(c,o)<=n and nb+ni<=n,'nonlinear/discrete count');need(ib<=b and ic<=c-b,'integer group count')
  typ=['Continuous']*n
  def mark(start,end,k,t):
   need(0<=start<=end<=n and 0<=k<=end-start,'integer group range')
   for ix in range(end-k,end):need(typ[ix]=='Continuous','overlapping type groups');typ[ix]=t
  mark(n-nb-ni,n-ni,nb,'Binary');mark(n-ni,n,ni,'Integer');mark(0,b,ib,'Integer');mark(b,c,ic,'Integer')
  os,oe=(c,o) if o>c else (max(c,b),max(c,b)+o-b);mark(os,oe,io,'Integer')
  need(max(c,o)+(0 if o>c else o-b)<=n-nb-ni,'nonlinear/linear group overlap')
  self.variables=[{(j,):Q(1)} for j in range(n)];row={};ob=None;rb=[] if m==0 else None;vb=None;J={};G=None;seen=set();kc=None;initial=[];duals=[];ndef=0
  while self.i<len(self.lines):
   s=self.take()
   if not s:continue
   t=s[1:].split();tag=s[0];self.records.append([tag,self.i])
   if tag in ('b','r'):
    need(s==tag and tag not in seen,'duplicate/malformed bounds');seen.add(tag);bs=self.bounds(n if tag=='b' else m)
    if tag=='b':vb=bs
    else:rb=bs
   elif tag in ('C','O'):
    if tag=='C':
     need(len(t)==1,'C fields');j=self.index(t[0],m);need(j not in row,'duplicate C');row[j]=self.expr()
    else:
     need(len(t)==2 and t[0]=='0' and t[1] in ('0','1') and ob is None,'objective fields/duplicate');sense=int(t[1]);ob=self.expr()
   elif tag in ('J','G'):
    need(len(t)==2,'linear fields');j=self.index(t[0],m if tag=='J' else 1);ct=int(t[1]);need(0<=ct<=n,'linear term count');p={};cols=[]
    for _ in range(ct):
     v=self.take().split();need(len(v)==2,'linear entry fields');k=self.index(v[0],n);need(k not in cols,'duplicate linear index');cols.append(k);q=num(v[1]);p=plus(p,{(k,):q} if q else {})
    if tag=='J':need(j not in J,'duplicate J');J[j]=(p,cols)
    else:need(G is None,'duplicate G');G=(p,cols)
   elif tag=='V':
    need(len(t)==3 and int(t[0])==len(self.variables),'defined variable index');ct=int(t[1]);need(0<=ct<=n and t[2].isdigit(),'V count/owner');p={}
    for _ in range(ct):
     v=self.take().split();need(len(v)==2,'V linear entry');ix=self.index(v[0],len(self.variables));p=plus(p,self.variables[ix],num(v[1]))
    self.variables.append(plus(p,self.expr()));ndef+=1
   elif tag=='k':
    need(len(t)==1 and int(t[0])==max(0,n-1) and kc is None,'k fields');kc=[int(self.take()) for _ in range(n-1)];need(all(x>=0 for x in kc) and kc==sorted(kc),'column cumulative counts')
   elif tag in ('x','d'):
    need(len(t)==1 and t[0].isdigit() and tag not in seen,'initial/dual fields');seen.add(tag);ct=int(t[0]);need(ct<=n if tag=='x' else ct<=m,'initial count');vls=[]
    for _ in range(ct):
     v=self.take().split();need(len(v)==2,'initial/dual entry');ix=self.index(v[0],n if tag=='x' else m);vls.append([ix,str(num(v[1]))])
    if tag=='x':initial=vls
    else:duals=vls
   else:raise Stop('unsupported segment '+tag)
  need(vb is not None and rb is not None and ob is not None,'missing b/r/O');need(len(row)==m,'missing C definition');need(ndef==sum(ce),'defined variable census')
  totalJ=sum(len(cols) for _,cols in J.values());totalG=0 if G is None else len(G[1]);need([totalJ,totalG]==sp,'header J/G nonzero counts')
  if kc is not None:
   counts=[0]*n
   for _,cols in J.values():
    for j in cols:counts[j]+=1
   need(kc==[sum(counts[:j+1]) for j in range(n-1)],'k/J mismatch')
  need(sum(1 for l,u in rb if l is not None and u is not None and l!=u)==nrange,'range census');need(sum(1 for l,u in rb if l is not None and u is not None and l==u)==neq,'equality census')
  for j in range(n):
   if typ[j]=='Binary':
    l,u=vb[j];l=Q(0) if l is None else max(Q(0),l);u=Q(1) if u is None else min(Q(1),u);vb[j]=(l,u)
  ob=plus(ob,{} if G is None else G[0]);rows=[plus(row[j],J.get(j,({},[]))[0]) for j in range(m)]
  reasons=[]
  if any(any(len(k)>1 for k in p) for p in rows):reasons.append('nonaffine row')
  squared=[];cross=[];general=[];continuous=[]
  for k,v in ob.items():
   if len(k)<=1:continue
   if len(k)!=2 or k[0]!=k[1]:cross.append(list(k));continue
   j=k[0];squared.append(j);l,u=vb[j]
   if typ[j]=='Continuous':continuous.append(j)
   elif l is None or u is None or math.ceil(l)>math.floor(u) or math.ceil(l)<0 or math.floor(u)>1:general.append(j)
  if cross:reasons.append('cross/higher objective terms')
  if continuous:reasons.append('continuous square')
  if general:reasons.append('integer square outside nonempty binary lattice')
  if not squared:reasons.append('no diagonal quadratic term')
  for j,(l,u) in enumerate(vb):
   if l is not None and u is not None and (l>u or typ[j]!='Continuous' and math.ceil(l)>math.floor(u)):reasons.append('empty original domain');break
  reduced={}
  if not reasons:
   for k,v in ob.items():reduced=plus(reduced,{(k[0],) if len(k)==2 else k:v})
  return dict(status='complete',qualifying=not reasons,refusal_reasons=reasons,n=n,m=m,objective_sense=sense,types=typ,bounds=encbounds(vb),row_bounds=encbounds(rb),objective=enc(ob),rows=[enc(x) for x in rows],reduced=enc(reduced),squared_indices=squared,cross_terms=cross[:20],general_square_indices=general,continuous_square_indices=continuous,expression_tokens=self.count,depth=self.depth,consumed_lines=self.i,total_lines=len(self.lines),segments=self.records,initial=initial,dual_initial=duals)
def run(data):
 r=Reader(data)
 try:return r.read()
 except (Stop,ValueError,UnicodeDecodeError,OverflowError) as e:return dict(status='partial',qualifying=False,reason=str(e),consumed_lines=r.i,expression_tokens=r.count,depth=r.depth)
def main():
 out={}
 for x in json.loads((P/'selection-FROZEN.json').read_text())['selected']:
  b=(P/'inputs/new'/ (x['name']+'.nl')).read_bytes();res=run(b);res['sha256']=hashlib.sha256(b).hexdigest();out[x['name']]=res
 (P/'reviews/independent-streams.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(dict(dispositions=dict(collections.Counter(x['status'] for x in out.values())),qualifying=[k for k,v in out.items() if v['qualifying']],partial={k:v['reason'] for k,v in out.items() if v['status']=='partial'}),indent=2))
if __name__=='__main__':main()
