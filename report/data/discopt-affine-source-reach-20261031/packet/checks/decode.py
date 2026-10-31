"""Fresh bounded source-as-data NL decoder. Does not import or execute solver code.
Wire/schema authority: captured candidate nl_parser.rs, parse_header/parse_expr/parse_nl_full.
No tolerance dropping; decimals lift through binary64 exactly as the primary parser.
"""
from pathlib import Path
from fractions import Fraction as F
import json,math,hashlib
P=Path(__file__).resolve().parents[1]
UNARY={15:'abs',16:'neg',37:'tanh',38:'tan',39:'sqrt',40:'sinh',41:'sin',42:'log10',43:'log',44:'exp',45:'cosh',46:'cos',47:'atanh',49:'atan',50:'asinh',51:'asin',52:'acosh',53:'acos'}
BINARY={0:'add',1:'sub',2:'mul',3:'div',5:'pow',76:'pow',78:'pow'}
NARY={11:'min',12:'max',54:'sum'}
class Refused(Exception):pass
def rat(s):
 x=float(s)
 if not math.isfinite(x):raise Refused('nonfinite numeric leaf')
 return F.from_float(x)
def qs(x):return str(x) if x is not None else None
def Q(s):return F(s)
def bound(s):return None if s is None else qs(rat(s))
def poly_add(a,b,sign=1):
 if a is None or b is None:return None
 c=dict(a)
 for k,v in b.items():
  c[k]=c.get(k,F(0))+sign*v
  if c[k]==0:del c[k]
 if len(c)>10000:raise Refused('polynomial terms cap')
 return c
def poly_mul(a,b):
 if a is None or b is None:return None
 c={}
 for ka,va in a.items():
  for kb,vb in b.items():
   k=tuple(sorted(ka+kb))
   if len(k)>8:raise Refused('polynomial degree cap')
   c[k]=c.get(k,F(0))+va*vb
   if c[k]==0:del c[k]
   if len(c)>10000:raise Refused('polynomial terms cap')
 return c
def polynomial(t):
 op=t['op'];a=[polynomial(c) for c in t.get('children',[])]
 if op=='number':return {} if Q(t['q'])==0 else {():Q(t['q'])}
 if op=='variable':return {(t['index'],):F(1)}
 if op=='defined':return a[0]
 if op=='sum':
  r={}
  for v in a:r=poly_add(r,v)
  return r
 if op=='add':return poly_add(*a)
 if op=='sub':return poly_add(*a,sign=-1)
 if op=='neg':return None if a[0] is None else {k:-v for k,v in a[0].items()}
 if op=='mul':return poly_mul(*a)
 if op=='div':
  if a[1] is None or set(a[1])- {()}:return None
  v=a[1].get((),F(0))
  if not v:raise Refused('zero denominator child; no masked cancellation')
  return None if a[0] is None else {k:x/v for k,x in a[0].items()}
 if op=='pow':
  if a[1] is None or set(a[1])-{()}:return None
  e=a[1].get((),F(0))
  if e.denominator!=1 or not 0<=e<=8:return None
  r={():F(1)}
  for _ in range(int(e)):r=poly_mul(r,a[0])
  return r
 return None

def packpoly(p):
 return None if p is None else [{'columns':list(k),'q':str(v),'strict_binary64_export':F.from_float(float(v))==v,'native_range_final':abs(v.numerator)<2**126 and v.denominator<2**126} for k,v in sorted(p.items())]
def degree(p):return None if p is None else max(map(len,p),default=0)
def nodes(t):return 1+sum(nodes(x) for x in t.get('children',[]))
def native_affinity(t):
 """Structural capability only; no runtime, charge, or native-arithmetic attestation."""
 op=t['op'];a=[native_affinity(c) for c in t.get('children',[])]
 if op=='number':return {():Q(t['q'])}
 if op=='variable':return {(t['index'],):F(1)}
 if op=='defined':return a[0]
 if any(v is None for v in a):return None
 if op in ['add','sub','sum','neg']:return polynomial(t)
 if op=='mul' and (not set(a[0])-{()} or not set(a[1])-{()}):return polynomial(t)
 if op=='div' and not set(a[1])-{()} and a[1].get((),0)!=0:return polynomial(t)
 return None

def domain_obligations(t):
 r=[]
 for c in t.get('children',[]):r+=domain_obligations(c)
 if t['op'] in ['div','pow','sqrt','log','log10','tan','asin','acos','acosh','atanh']:
  r.append({'op':t['op'],'line':t.get('line'),'rule':{'div':'denominator must be nonzero','pow':'positive integer powers are total after child checks; zero powers require a proven nonzero base under the native point policy','sqrt':'argument >= 0','log':'argument > 0','log10':'argument > 0','tan':'native checked-point domain unsupported','asin':'-1 <= argument <= 1','acos':'-1 <= argument <= 1','acosh':'argument >= 1','atanh':'-1 < argument < 1'}[t['op']]})
 return r
def total_domain(t):
 """Conservative source-domain proof; never erase an unchecked child."""
 if not all(total_domain(c) for c in t.get('children',[])):return False
 op=t['op']
 if op in ['number','variable','defined','sum','add','sub','neg','mul','abs','sin','cos','atan','asinh','exp','sinh','cosh','tanh','min','max']:return True
 ch=t.get('children',[])
 if op=='pow':
  e=polynomial(ch[1])
  if e is None or set(e)-{()} or e.get((),F(0)).denominator!=1:return False
  exponent=e.get((),F(0))
  if 1<=exponent<=8:return True
  base=polynomial(ch[0])
  return exponent==0 and base is not None and not set(base)-{()} and base.get((),F(0))!=0
 if op=='div':
  d=polynomial(ch[1]);return d is not None and not set(d)-{()} and d.get((),F(0))!=0
 p=polynomial(ch[0]) if ch else None
 if p is None or set(p)-{()}:return False
 q=p.get((),F(0))
 if op in ['log','log10']:return q>0
 if op=='sqrt':return q>=0
 if op in ['asin','acos']:return -1<=q<=1
 if op=='acosh':return q>=1
 if op=='atanh':return -1<q<1
 return False
class Reader:
 def __init__(self,text):
  self.lines=text.splitlines();self.i=10;self.token_nodes=0;self.segments=[];self.defs={}
  self.h=[list(map(int,s.split('#')[0].split())) for s in self.lines[1:10]]
  self.n,self.m,self.no=self.h[0][:3]
  if not text.startswith('g') or self.no!=1:raise Refused('requires text NL and one objective')
  if max(self.n,self.m)>1000 or len(text)>2_000_000:raise Refused('source-size cap')
  if any(self.h[2]):raise Refused('network constraints unsupported')
 def line(self):
  if self.i>=len(self.lines):raise Refused('truncated record')
  n=self.i+1;s=self.lines[self.i].split('#')[0].strip();self.i+=1;return s,n
 def expr(self,depth=0):
  self.token_nodes+=1
  if depth>128 or self.token_nodes>20000:raise Refused('expression cap')
  s,l=self.line();tag=s[:1]
  if tag=='n':return {'op':'number','token':s[1:],'q':qs(rat(s[1:])),'line':l}
  if tag=='v':
   j=int(s[1:])
   if 0<=j<self.n:return {'op':'variable','index':j,'line':l}
   if j in self.defs:return {'op':'defined','index':j,'children':[self.defs[j]],'line':l}
   raise Refused('forward/invalid variable reference')
  if tag!='o':raise Refused('unknown expression '+s)
  code=int(s[1:]);count=2
  if code in BINARY:op=BINARY[code]
  elif code in UNARY:op=UNARY[code];count=1
  elif code==77:op='pow';count=1
  elif code in NARY:
   op=NARY[code];v,_=self.line();count=int(v)
   if not 0<=count<=10000 or (op!='sum' and count==0):raise Refused('nary count')
  else:raise Refused('unsupported opcode '+str(code))
  ch=[self.expr(depth+1) for _ in range(count)]
  if code==77:ch.append({'op':'number','token':'2','q':'2','line':l,'derived':'o77 exponent'})
  return {'op':op,'opcode':code,'children':ch,'line':l}
 def pairs(self,count):
  result=[]
  for _ in range(count):
   s,l=self.line();j,v=s.split();j=int(j)
   if not 0<=j<self.n:raise Refused('invalid pair index')
   result.append({'column':j,'q':qs(rat(v)),'token':v,'line':l})
  return result
 def readbounds(self,count):
  result=[]
  for i in range(count):
   s,l=self.line();v=s.split();k=int(v[0]);lo=hi=None
   if k==0 and len(v)==3:lo,hi=map(bound,v[1:])
   elif k==1 and len(v)==2:hi=bound(v[1])
   elif k==2 and len(v)==2:lo=bound(v[1])
   elif k==3 and len(v)==1:pass
   elif k==4 and len(v)==2:lo=hi=bound(v[1])
   else:raise Refused('unsupported or malformed bound '+s)
   result.append({'slot':i,'code':k,'lower':lo,'upper':hi,'line':l,'raw':s})
  return result
 def run(self):
  cs={};obj=None;js={};gs=[];vb=rb=None;init=[];defs=[];suffixes=[];aux=[]
  while self.i<len(self.lines):
   s,l=self.line()
   if not s:continue
   tag=s[0];v=s[1:].split();self.segments.append({'tag':tag,'line':l,'record':s})
   if tag=='C':
    j=int(v[0]);assert 0<=j<self.m and j not in cs;cs[j]=self.expr()
   elif tag=='O':
    assert obj is None and int(v[0])==0 and v[1] in ['0','1'];sense=int(v[1]);obj=self.expr()
   elif tag=='V':
    j,c,k=map(int,v);assert j==self.n+len(defs);pa=self.pairs(c);t=self.expr();t=join(t,pa);self.defs[j]=t;defs.append({'index':j,'k':k,'line':l,'pairs':pa,'tree':t})
   elif tag=='b':assert vb is None;vb=self.readbounds(self.n)
   elif tag=='r':assert rb is None;rb=self.readbounds(self.m)
   elif tag=='J':
    j,c=map(int,v);assert 0<=j<self.m and j not in js;js[j]=self.pairs(c)
   elif tag=='G':assert int(v[0])==0 and not gs;gs=self.pairs(int(v[1]))
   elif tag=='x':init+=self.pairs(int(v[0]))
   elif tag in ['k','d']:
    count=int(v[0]);entries=[self.line() for _ in range(count)];aux.append({'tag':tag,'line':l,'entries':entries})
   elif tag=='S':raise Refused('suffix semantics not admitted')
   else:raise Refused('unknown segment '+s)
  assert obj is not None and vb is not None and (rb is not None or self.m==0)
  assert len(defs)==sum(self.h[8]); rb=rb or []
  # Header-defined source column types, including objective-only nonlinear integer tail.
  typ=['continuous']*self.n;nb,ni,nbi,nci,noi=(self.h[5]+[0]*5)[:5];nc,no,both=self.h[3][:3]
  for j in range(self.n-nb-ni,self.n-ni):typ[j]='binary'
  for j in range(self.n-ni,self.n):typ[j]='integer'
  for start,end,c in [(0,both,nbi),(both,nc,nci),(nc,no,noi) if no>nc else (max(nc,both),max(nc,both)+no-both,noi)]:
   assert c<=end-start
   for j in range(end-c,end):typ[j]='integer'
  for j,b in enumerate(vb):
   b['type']=typ[j];b['source_column']=j;b['native_column']=j
   if typ[j]=='binary':
    b['lower']=str(max(F(0),Q(b['lower']))) if b['lower'] is not None else '0';b['upper']=str(min(F(1),Q(b['upper']))) if b['upper'] is not None else '1'
   b['finite_bound_guard']=all(x is None or abs(Q(x))<10**19 for x in [b['lower'],b['upper']])
   b['integer_lattice_binary']=typ[j]!='continuous' and b['lower'] is not None and b['upper'] is not None and math.ceil(Q(b['lower']))>=0 and math.floor(Q(b['upper']))<=1 and math.ceil(Q(b['lower']))<=math.floor(Q(b['upper']))
  rr=[]
  for i,b in enumerate(rb):
   t=join(cs.get(i,{'op':'number','q':'0','token':'0','derived':'missing C'}),js.get(i,[]));p=polynomial(t);orig={'source_row':i,'bounds':b,'nonlinear_tree':cs.get(i),'linear_pairs':js.get(i,[]),'tree':t,'polynomial':packpoly(p),'degree':degree(p),'native_structural_affine':native_affinity(t) is not None,'domain_obligations':domain_obligations(t)}
   rr.append(orig)
  obj=join(obj,gs);po=polynomial(obj)
  model={'n':self.n,'m':self.m,'header':self.lines[:10],'segments':self.segments,'definitions':defs,'suffixes':suffixes,'initial_point_entries':init,'auxiliary_records':aux,'variables':vb,'rows':rr,'objective':{'sense':'min' if sense==0 else 'max','tree':obj,'linear_pairs':gs,'polynomial':packpoly(po),'degree':degree(po),'native_structural_affine':native_affinity(obj) is not None,'domain_obligations':domain_obligations(obj)},'token_expression_nodes':self.token_nodes,'covered_nonempty_lines':sum(bool(s.split('#')[0].strip()) for s in self.lines[10:]),'complete_decode':True}
  native=[]
  for r in rr:
   b=r['bounds'];sides=[('==',b['lower'])] if b['code']==4 else ([('>=',b['lower']),('<=',b['upper'])] if b['code']==0 else [('>=',b['lower'])] if b['code']==2 else [('<=',b['upper'])] if b['code']==1 else [])
   for sense,rhs in sides:native.append({'native_row':len(native),'source_row':r['source_row'],'sense':sense,'rhs':rhs,'source_body_constant':str((polynomial(r['tree']) or {}).get((),F(0)))})
  order=[r for r in native if r['sense']=='==']+[r for r in native if r['sense']!='==']
  model['native_row_map']=native;model['standard_row_order']=[r['native_row'] for r in order]
  model['logical_layouts']={}
  for eqlog in [False,True]:
   logical=[];j=self.n
   for k,r in enumerate(order):
    col=j if eqlog or r['sense']!='==' else None
    logical.append({'standard_row':k,'native_row':r['native_row'],'source_row':r['source_row'],'sense':r['sense'],'structural_rhs':str(Q(r['rhs'])-Q(r['source_body_constant'])),'column':col,'coefficient':None if col is None else '-1' if r['sense']=='>=' else '1','lower':None if col is None else '0','upper':None if col is None or r['sense']!='==' else '0'})
    if col is not None:j+=1
   model['logical_layouts']['all_rows' if eqlog else 'inequalities_only']=logical
  model['integer_indices']=[j for j,t in enumerate(typ) if t!='continuous']
  model['all_rows_affine']=all(r['degree'] is not None and r['degree']<=1 for r in rr)
  model['all_original_domains_proved']=total_domain(obj) and all(total_domain(r['tree']) for r in rr)
  model['whole_model_affine']=model['all_rows_affine'] and degree(po) is not None and degree(po)<=1 and model['all_original_domains_proved']
  model['materialized_tree_nodes']=nodes(obj)+sum(nodes(r['tree']) for r in rr)
  model['admission']='no whole-affine adapter: objective '+('nonpolynomial' if po is None else 'degree '+str(degree(po))) if not model['whole_model_affine'] else 'mathematically affine; activation unqualified'
  return model

def join(t,pairs):
 ch=[t]+[{'op':'mul','children':[{'op':'number','q':p['q'],'token':p['token'],'line':p['line']},{'op':'variable','index':p['column'],'line':p['line']}],'derived':'J/G/V pair','line':p['line']} for p in pairs]
 return {'op':'sum','children':ch,'derived':'nonlinear plus linear'}
def main():
 sel=json.loads((P/'source-selection.json').read_text())['sources'];summary=[];(P/'decoded').mkdir(exist_ok=True)
 for s in sel:
  b=(P/s['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==s['sha256'];m=Reader(b.decode()).run();m['source_binding']=s
  (P/'decoded'/(s['name']+'.json')).write_text(json.dumps(m,indent=2)+'\n')
  r={k:m[k] for k in ['n','m','integer_indices','all_rows_affine','whole_model_affine','materialized_tree_nodes','token_expression_nodes','admission']};r.update(name=s['name'],objective_degree=m['objective']['degree'],finite_bound_guard=all(b['finite_bound_guard'] for b in m['variables']),lattice_binary_columns=[b['slot'] for b in m['variables'] if b['integer_lattice_binary']]);summary.append(r)
 (P/'decode-summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
