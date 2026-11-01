"""Independent restricted text-NL research decoder. Stdlib only, no native imports.

Recognition uses checked rational pairs, never unrestricted polynomial expansion.
Fraction is used only by the separate scalar point/identity evaluator.
"""
import collections, hashlib, json, math, pathlib, struct, sys, time
from fractions import Fraction

OUT = pathlib.Path(__file__).resolve().parent
LIMIT = (1 << 126)-1
sys.setrecursionlimit(10000)

class Refusal(Exception):
    def __init__(self, kind, reason):
        self.kind, self.reason = kind, reason
        super().__init__(kind+': '+reason)
    def record(self):
        return {'kind':self.kind, 'reason':self.reason}

class Work:
    def __init__(self):
        self.counts = collections.Counter()
        self.start = time.monotonic()
        self.stage = 'decode'
    def charge(self, ops=1, entries=0, edges=0):
        c=self.counts
        if c['ops']+ops>1000000 or c['entries']+entries>262144 or c['edges']+edges>65536:
            raise Refusal('Budget','cumulative ops/entries/edges ceiling at '+self.stage)
        if time.monotonic()-self.start>10:
            raise Refusal('Budget','10 second research soft wall at '+self.stage)
        c['ops']+=ops; c['entries']+=entries; c['edges']+=edges
        c[self.stage+'_ops']+=ops
        c['payload_bytes']=128*c['entries']
    def snap(self):
        return dict(self.counts)

# Each operation checks unreduced products before gcd reduction, like the owner.
def rat(n,d=1):
    if abs(n)>LIMIT or abs(d)>LIMIT or not d:
        raise Refusal('Arithmetic','fixed 126-bit rational intermediate')
    if d<0: n,d=-n,-d
    g=math.gcd(abs(n),d)
    return (n//g,d//g)
ZERO=(0,1); ONE=(1,1)
def add(a,b,w):
    w.charge(); x=a[0]*b[1]; y=b[0]*a[1]; d=a[1]*b[1]
    rat(x);rat(y);rat(d)
    return rat(x+y,d)
def mul(a,b,w):
    w.charge();return rat(a[0]*b[0],a[1]*b[1])
def neg(a,w):
    w.charge();return rat(-a[0],a[1])
def inv(a,w):
    w.charge()
    if not a[0]:raise Refusal('Source','zero constant denominator')
    return rat(a[1],a[0])
def export(a,w):
    w.charge()
    n,d=a
    if d&(d-1):raise Refusal('Export','non-dyadic exact value')
    if n:
        odd=abs(n)//(abs(n)&-abs(n))
        if odd.bit_length()>53:raise Refusal('Export','more than 53 significant bits')
    x=n/d
    if not math.isfinite(x) or x.as_integer_ratio()!=a:
        raise Refusal('Export','binary64 strict round trip')
    return x.hex()

def encoded(a):return [str(a[0]),str(a[1])]
def form_record(f):
    d,c,h=f
    return {'d':encoded(d),'c':[[j,encoded(a)] for j,a in sorted(c.items())],
            'h':[[j,k,encoded(a)] for (j,k),a in sorted(h.items())]}
def constant(a):return (a,{}, {})
def isconstant(f):return not f[1] and not f[2]
def mono(f):
    if f[0]==ZERO and not f[2] and len(f[1])==1:return next(iter(f[1].items()))
def copyform(f,w):
    w.charge(1+len(f[1])+len(f[2]),1+len(f[1])+len(f[2]))
    return f[0],dict(f[1]),dict(f[2])
def scale(f,s,w):
    w.charge(1+len(f[1])+len(f[2]),1+len(f[1])+len(f[2]))
    d=mul(f[0],s,w); c={};h={}
    for source,target in [(f[1],c),(f[2],h)]:
        for k,a in sorted(source.items()):
            v=mul(a,s,w)
            if v!=ZERO:target[k]=v
    return d,c,h
def sumform(a,b,w):
    d,c,h=copyform(a,w);d=add(d,b[0],w)
    for source,target in [(b[1],c),(b[2],h)]:
        for k,v in sorted(source.items()):
            w.charge(1,1)
            v=add(target.get(k,ZERO),v,w)
            if v==ZERO:target.pop(k,None)
            else:target[k]=v
    return d,c,h

def binary_lines(data,w):
    """Restricted LE i32/f64 lexer, retaining every emitted token's byte origin."""
    header=data.split(b'\n',10)
    if len(header)!=11:raise Refusal('Source','binary header EOF')
    lines=[v.decode('ascii') for v in header[:10]];lines[0]='g'+lines[0][1:]
    n,m=map(int,lines[1].split()[:2]);pos=sum(len(v)+1 for v in header[:10]);origins=[None]*10
    numeric=[]
    def emit(s,start):
        w.charge(1,1)
        if len(lines)>=262144:raise Refusal('Budget','binary token buffer')
        lines.append(s);origins.append(start)
    def take(count):
        nonlocal pos
        w.charge()
        if pos+count>len(data):raise Refusal('Source','truncated binary payload')
        v=data[pos:pos+count];pos+=count;return v
    def integer():return struct.unpack('<i',take(4))[0]
    def count():
        v=integer()
        if not 0<=v<=65536:raise Refusal('Budget','binary count limit')
        return v
    def real():
        start=pos;x=struct.unpack('<d',take(8))[0]
        if not math.isfinite(x):raise Refusal('Source','binary nonfinite scalar')
        numeric.append({'byte_offset':start,'binary64_hex':x.hex(),'dyadic':encoded(x.as_integer_ratio())})
        return repr(x)
    def marker():
        nonlocal pos
        while pos<len(data) and data[pos] in b' \t\r\n':pos+=1
        return take(1).decode('ascii')
    def expression(depth=0):
        if depth>1024:raise Refusal('Budget','binary expression depth')
        start=pos;t=marker()
        if t=='n':emit('n'+real(),start)
        elif t=='v':emit('v'+str(integer()),start)
        elif t=='o':
            op=integer();emit('o'+str(op),start)
            if op in [0,1,2,3,5,76,78]:arity=2
            elif op in [16,15,37,38,39,40,41,42,43,44,45,46,47,49,50,51,52,53,77]:arity=1
            elif op in [54,11,12]:arity=count();emit(str(arity),pos-4)
            else:raise Refusal('Unsupported','binary opcode '+str(op))
            for _ in range(arity):expression(depth+1)
        else:raise Refusal('Unsupported','binary expression marker '+t)
    while pos<len(data):
        if not data[pos:].strip():break
        start=pos;t=marker()
        if t in ['C','O','V','J','G','x','d','k','S']:
            a=integer()
            if t=='C':emit('C'+str(a),start);expression()
            elif t=='O':emit('O'+str(a)+' '+str(integer()),start);expression()
            elif t in ['J','G','V']:
                b=count();scope=integer() if t=='V' else None
                emit(t+str(a)+' '+str(b)+(' '+str(scope) if scope is not None else ''),start)
                for _ in range(b):
                    loc=pos;j=integer();emit(str(j)+' '+real(),loc)
                if t=='V':expression()
            elif t in ['x','d']:
                if not 0<=a<=65536:raise Refusal('Budget','binary initial count')
                emit(t+str(a),start)
                for _ in range(a):
                    loc=pos;j=integer();emit(str(j)+' '+real(),loc)
            elif t=='k':
                if a!=n-1:raise Refusal('Source','binary k count')
                emit('k'+str(a),start)
                for _ in range(a):loc=pos;emit(str(integer()),loc)
            elif t=='S':
                b=count();name=[]
                while True:
                    ch=take(1)
                    if ch==b'\n':break
                    name.append(ch)
                emit('S'+str(a)+' '+str(b)+' '+b''.join(name).decode('ascii').strip(),start)
                for _ in range(b):
                    loc=pos;j=integer();v=real() if a&4 else str(integer());emit(str(j)+' '+v,loc)
        elif t in ['b','r']:
            emit(t,start)
            for _ in range(n if t=='b' else m):
                loc=pos;kind=take(1).decode('ascii');nv={'0':2,'1':1,'2':1,'3':0,'4':1}.get(kind)
                if nv is None:raise Refusal('Unsupported','binary bound type '+kind)
                emit(kind+''.join(' '+real() for _ in range(nv)),loc)
        else:raise Refusal('Unsupported','binary segment '+t)
    return lines,origins,numeric

class Reader:
    def __init__(self,data,w):
        self.w=w;self.encoding='binary-LE' if data.startswith(b'b') else 'text'
        if self.encoding=='binary-LE':self.lines,self.byte_origins,self.binary_numeric=binary_lines(data,w)
        else:self.lines=data.decode('ascii').splitlines();self.byte_origins=[];self.binary_numeric=[]
        self.pos=0
        self.nodes=[];self.intern={};self.leaves=[];self.segments=[];self.maxdepth=0
    def line(self):
        self.w.charge()
        if self.pos>=len(self.lines):raise Refusal('Source','unexpected EOF')
        raw=self.lines[self.pos];self.pos+=1
        return raw.split('#',1)[0].strip()
    def number(self,s,where):
        self.w.charge(1,1)
        x=float(s)
        if not math.isfinite(x):raise Refusal('Source','nonfinite scalar at '+where)
        self.leaves.append({'line':self.pos,'role':where,'token':s,'binary64_hex':x.hex(),
                            'dyadic':encoded(x.as_integer_ratio())})
        return x.as_integer_ratio()
    def node(self,op,args=(),value=None):
        key=(op,tuple(args),value)
        if key in self.intern:return self.intern[key]
        if len(self.nodes)>=16384:raise Refusal('Budget','16384 unique source/generated nodes')
        self.w.charge(1,1, len(args))
        i=len(self.nodes);self.nodes.append({'op':op,'args':list(args),'value':value})
        self.intern[key]=i;return i
    def expr(self,depth=0):
        self.maxdepth=max(self.maxdepth,depth)
        if depth>1024:raise Refusal('Budget','source depth >1024')
        s=self.line()
        if s.startswith('n'):return self.node('n',value=self.number(s[1:],'expression'))
        if s.startswith('v'):
            j=int(s[1:])
            if j<0 or j>=len(self.vars):raise Refusal('Source','undefined/foreign source column')
            return self.vars[j]
        if not s.startswith('o'):raise Refusal('Source','unknown expression record '+s)
        op=int(s[1:])
        if op in [0,1,2,3,5,76,78]:arity=2
        elif op in [16,15,37,38,39,40,41,42,43,44,45,46,47,49,50,51,52,53,77]:arity=1
        elif op in [54,11,12]:arity=int(self.line())
        else:raise Refusal('Unsupported','decoder opcode o'+str(op)+'; source stopped')
        if arity<0 or arity>16384:raise Refusal('Budget','operator arity')
        args=[self.expr(depth+1) for _ in range(arity)]
        if op==77:args.append(self.node('n',value=(2,1)));op=5
        if op in [76,78]:op=5
        return self.node(str(op),args)
    def pairs(self,count,role):
        if count<0 or count>65536:raise Refusal('Budget','linear/sparse segment count')
        out=[]
        for _ in range(count):
            p=self.line().split()
            if len(p)!=2:raise Refusal('Source','malformed '+role)
            j=int(p[0]);v=self.number(p[1],role)
            if not 0<=j<(self.m if role=='d' else self.n):raise Refusal('Source','foreign '+role+' column')
            out.append([j,v]);self.w.charge(1,1)
        return out
    def bounds(self,count,role):
        out=[]
        for _ in range(count):
            p=self.line().split();kind=int(p[0]);expected={0:3,1:2,2:2,3:1,4:2}
            if kind not in expected:raise Refusal('Unsupported','bound kind '+str(kind))
            if len(p)!=expected[kind]:raise Refusal('Source','malformed '+role+' bound')
            v=[self.number(s,role+' bound') for s in p[1:]]
            lo=v[0] if kind in [0,2,4] else None
            hi=v[-1] if kind in [0,1,4] else None
            if lo is not None and hi is not None and lo[0]*hi[1]>hi[0]*lo[1]:
                raise Refusal('Source','crossed original bounds')
            out.append({'kind':kind,'lo':lo,'hi':hi})
        return out
    def linear(self,pairs):
        terms=[]
        for j,a in pairs:
            self.w.charge()
            if a==ZERO:continue
            v=self.vars[j]
            if a==ONE:terms.append(v)
            elif a==(-1,1):terms.append(self.node('16',[v]))
            else:terms.append(self.node('2',[self.node('n',value=a),v]))
        if not terms:return None
        return terms[0] if len(terms)==1 else self.node('54',terms)
    def join(self,nonlin,linear):
        if nonlin is None:return linear if linear is not None else self.node('n',value=ZERO)
        if linear is None:return nonlin
        if self.nodes[nonlin]['op']=='n' and self.nodes[nonlin]['value']==ZERO:return linear
        return self.node('0',[nonlin,linear])
    def decode(self):
        header=[self.line() for _ in range(10)]
        if not header[0].startswith('g'):raise Refusal('Source','non-text NL')
        ints=[[int(x) for x in h.split()] for h in header[1:]]
        self.n,self.m,no,nrange,neq=ints[0][:5]
        if not 0<self.n<=16384 or not 0<=self.m<=16384:raise Refusal('Budget','column/row limit')
        if no!=1:raise Refusal('Unsupported','multiple/absent objectives')
        # Refuse network/function declarations rather than silently lose semantics.
        if any(ints[2]) or any(ints[4][:2]):raise Refusal('Unsupported','network/function header')
        self.vars=[self.node('v',value=j) for j in range(self.n)]
        self.C={};self.O={};self.J={};self.G={};self.V=[];self.suffixes=[];self.initial=[];self.dual=[];self.k=[]
        self.vbounds=None;self.rbounds=None;self.sense=None
        while self.pos<len(self.lines):
            s=self.line()
            if not s:continue
            tag=s[0];p=s[1:].split();loc=self.pos
            self.segments.append({'line':loc,'header':s})
            if tag in ['C','O']:
                j=int(p[0]);target=self.C if tag=='C' else self.O
                if j in target:raise Refusal('Source','duplicate '+tag+' segment')
                if not 0<=j<(self.m if tag=='C' else 1):raise Refusal('Source','foreign root')
                if tag=='O':
                    if len(p)!=2 or p[1] not in ['0','1']:raise Refusal('Source','objective sense')
                    self.sense='min' if p[1]=='0' else 'max'
                target[j]=self.expr()
            elif tag in ['J','G']:
                j,count=map(int,p);target=self.J if tag=='J' else self.G
                if j in target or not 0<=j<(self.m if tag=='J' else 1):raise Refusal('Source','duplicate/foreign '+tag)
                target[j]=self.pairs(count,tag)
            elif tag in ['b','r']:
                field='vbounds' if tag=='b' else 'rbounds'
                if getattr(self,field) is not None:raise Refusal('Source','duplicate bounds')
                setattr(self,field,self.bounds(self.n if tag=='b' else self.m,tag))
            elif tag=='V':
                j,count,scope=map(int,p)
                if j!=len(self.vars):raise Refusal('Source','nonsequential defined variable')
                pairs=self.pairs(count,'V');body=self.expr();root=self.join(body,self.linear(pairs))
                self.V.append({'index':j,'scope':scope,'linear':pairs,'nonlinear_root':body,'root':root});self.vars.append(root)
            elif tag in ['x','d']:
                vals=self.pairs(int(p[0]),tag);(self.initial if tag=='x' else self.dual).extend(vals)
            elif tag=='k':
                count=int(p[0])
                if count!=self.n-1:raise Refusal('Source','Jacobian k length')
                self.k=[int(self.line()) for _ in range(count)]
                if self.k!=sorted(self.k):raise Refusal('Source','nonmonotone k')
            elif tag=='S':
                kind,count=int(p[0]),int(p[1]);name=p[2]
                vals=[]
                for _ in range(count):
                    t=self.line().split();vals.append([int(t[0]),self.number(t[1],'suffix')])
                self.suffixes.append({'kind':kind,'name':name,'entries':vals})
            else:raise Refusal('Unsupported','unknown segment '+s)
        if self.vbounds is None or (self.m and self.rbounds is None) or self.sense is None:
            raise Refusal('Source','missing complete bounds/objective')
        self.rbounds=self.rbounds or []
        self.obj=self.join(self.O.get(0),self.linear(self.G.get(0,[])))
        self.rows=[self.join(self.C.get(i),self.linear(self.J.get(i,[]))) for i in range(self.m)]
        self.types=['continuous']*self.n
        nlvc,nlvo,nlvb=ints[3][:3];lb,li,bi,ci,oi=(ints[5]+[0]*5)[:5]
        def mark(start,count,kind):
            if start<0 or start+count>self.n:raise Refusal('Source','invalid discrete header group')
            for j in range(start,start+count):self.types[j]=kind
        mark(self.n-lb-li,lb,'binary');mark(self.n-li,li,'integer')
        if bi:mark(nlvb-bi,bi,'integer')
        if ci:mark(nlvc-ci,ci,'integer')
        if oi:
            end=nlvo if nlvo>nlvc else max(nlvc,nlvb)+(nlvo-nlvb)
            mark(end-oi,oi,'integer')
        self.effective=[]
        for j,b in enumerate(self.vbounds):
            lo,hi=b['lo'],b['hi']
            if self.types[j]=='binary':
                lo=ZERO if lo is None or lo[0]<0 else lo
                hi=ONE if hi is None or hi[0]>hi[1] else hi
            self.effective.append({'lo':lo,'hi':hi})
        # Verify complete sparsity counts, retaining zero-valued explicit entries.
        if sum(map(len,self.J.values()))!=ints[6][0] or sum(map(len,self.G.values()))!=ints[6][1]:
            raise Refusal('Source','header J/G count mismatch')
        self.header=header
        return self
    def record(self):
        return {k:getattr(self,k) for k in ['encoding','byte_origins','binary_numeric','header','n','m','nodes','leaves','segments','maxdepth','C','O','J','G','V',
                    'suffixes','initial','dual','k','vbounds','rbounds','sense','obj','rows','types','effective']}

class Extractor:
    def __init__(self,r,mode):self.r=r;self.w=r.w;self.mode=mode;self.memo={};self.errors=[]
    def get(self,i):
        if i in self.memo:
            value=self.memo[i]
            if isinstance(value,Refusal):raise value
            return copyform(value,self.w)
        self.w.charge(1,1)
        nd=self.r.nodes[i];op=nd['op'];args=nd['args'];children=[];errors=[]
        for j in args:
            try:children.append(self.get(j))
            except Refusal as e:
                children.append(None);errors.append(e)
                if e.kind=='Budget':raise
        try:
            if errors:
                strong=[e for e in errors if e.kind!='Unsupported']
                raise (strong or errors)[0]
            if op=='n':value=constant(rat(*nd['value']))
            elif op=='v':value=(ZERO,{nd['value']:ONE},{})
            elif op=='16':value=scale(children[0],(-1,1),self.w)
            elif op in ['0','1']:
                a,b=children;value=sumform(a,b if op=='0' else scale(b,(-1,1),self.w),self.w)
            elif op=='54':
                value=constant(ZERO)
                for a in children:value=sumform(value,a,self.w)
            elif op=='2':
                a,b=children
                if isconstant(a):value=scale(b,a[0],self.w)
                elif isconstant(b):value=scale(a,b[0],self.w)
                elif self.mode=='quadratic' and mono(a) is not None and mono(b) is not None:
                    (j,alpha),(k,beta)=mono(a),mono(b)
                    value=(ZERO,{}, {tuple(sorted((j,k))):mul(alpha,beta,self.w)})
                else:raise Refusal('Unsupported','nonconstant product outside '+self.mode+' grammar')
            elif op=='3':
                a,b=children
                if not isconstant(b):raise Refusal('Unsupported','variable denominator')
                value=scale(a,inv(b[0],self.w),self.w)
            elif op=='5' and self.mode=='quadratic' and self.r.nodes[args[1]]['op']=='n' and self.r.nodes[args[1]]['value']==(2,1) and mono(children[0]) is not None:
                j,alpha=mono(children[0]);value=(ZERO,{}, {(j,j):mul(alpha,alpha,self.w)})
            else:raise Refusal('Unsupported','operator '+op+' outside '+self.mode+' grammar')
        except Refusal as e:
            self.memo[i]=e;self.errors.append({'node':i,**e.record()});raise
        self.memo[i]=value
        return copyform(value,self.w)

def attempt(fn):
    try:return {'status':'pass','value':fn()}
    except Refusal as e:return {'status':'refused',**e.record()}

def check_exact(q):
    if abs(q.numerator)>LIMIT or q.denominator>LIMIT:raise Refusal('Arithmetic','independent identity range')
    return q
def frac(a):return Fraction(*a)
def scalar_values(r,x):
    vals=[]
    for nd in r.nodes:
        r.w.charge()
        op=nd['op'];a=[vals[j] for j in nd['args']]
        if op=='n':v=frac(nd['value'])
        elif op=='v':v=x[nd['value']]
        elif any(t is None for t in a):v=None
        elif op=='0':v=a[0]+a[1]
        elif op=='1':v=a[0]-a[1]
        elif op=='2':v=a[0]*a[1]
        elif op=='3':v=None if not a[1] else a[0]/a[1]
        elif op=='16':v=-a[0]
        elif op=='54':v=sum(a,Fraction())
        elif op=='5' and a[1]==2:v=a[0]*a[0]
        else:v=None
        vals.append(None if v is None else check_exact(v))
    return vals
def canonical(f,x,w):
    d,c,h=f;v=frac(d)
    for j,a in c.items():w.charge();v=check_exact(v+frac(a)*x[j])
    for (j,k),a in h.items():w.charge();v=check_exact(v+frac(a)*x[j]*x[k])
    return v
def identities(r,f,rows,Q,delta):
    n=r.n;points=[[Fraction(0)]*n,[Fraction(1)]*n,
        [Fraction(1 if j%2 else -1) for j in range(n)],
        [Fraction(j%5-2) for j in range(n)],[Fraction(j%7-3,2) for j in range(n)]]
    checks=[]
    for p,x in enumerate(points):
        values=scalar_values(r,x);v=canonical(f,x,r.w)
        assert values[r.obj]==v,('original objective',p)
        matrix=frac(f[0])+sum((frac(a)*x[j] for j,a in f[1].items()),Fraction())
        square=matrix
        for (j,k),a in Q.items():
            r.w.charge(2)
            matrix+=frac(a)*x[j]*x[k]*(Fraction(1,2) if j==k else 1)
            if j!=k:square+=abs(frac(a))*(x[j]+(1 if a[0]>0 else -1)*x[k])**2/2
        for j,a in enumerate(delta):r.w.charge();square+=frac(a)*x[j]**2/2
        assert matrix==v and square==v,('Q/DD identity',p)
        for i,row in enumerate(rows):
            if row is not None:
                assert values[r.rows[i]]==canonical(row,x,r.w),('row',i,p)
        checks.append({'point':p,'objective':str(v),'objective_source_Q_DD_equal':True,
                       'affine_rows_checked':sum(row is not None for row in rows)})
    # Independent finite differences recover representative diagonal/cross coefficients.
    zero=[Fraction(0)]*n;v0=scalar_values(r,zero)[r.obj];probes=[]
    for j in sorted({j for j,k in Q}|{k for j,k in Q})[:3]:
        xp=zero.copy();xm=zero.copy();xp[j]=1;xm[j]=-1
        vp=scalar_values(r,xp)[r.obj];vm=scalar_values(r,xm)[r.obj]
        got=(vp+vm-2*v0)/2;assert got==frac(f[2].get((j,j),ZERO))
        assert (vp-vm)/2==frac(f[1].get(j,ZERO))
        probes.append({'kind':'diagonal-and-linear','column':j,'h':str(got)})
    for j,k in [key for key in sorted(Q) if key[0]!=key[1]][:3]:
        xj=zero.copy();xk=zero.copy();xjk=zero.copy();xj[j]=1;xk[k]=1;xjk[j]=xjk[k]=1
        got=scalar_values(r,xjk)[r.obj]-scalar_values(r,xj)[r.obj]-scalar_values(r,xk)[r.obj]+v0
        assert got==frac(f[2][j,k]);probes.append({'kind':'cross','columns':[j,k],'h':str(got)})
    return {'status':'pass','points':checks,'representative_coefficient_probes':probes,
            'scope':'exact independent identities only; no production/global-floor qualification'}

def analyze(r,result):
    w=r.w;w.stage='forms';rowex=Extractor(r,'affine');objex=Extractor(r,'quadratic')
    rows=[];rowresults=[];physical=[]
    for i,root in enumerate(r.rows):
        outcome=attempt(lambda:rowex.get(root))
        f=outcome.pop('value',None);rows.append(f)
        rowresults.append({'source_row':i,**outcome,'form':form_record(f) if f else None})
        if f is not None:
            b=r.rbounds[i]
            sides=[]
            if b['kind']==4:sides=[('==',b['lo'])]
            else:
                if b['lo'] is not None:sides.append(('>=',b['lo']))
                if b['hi'] is not None:sides.append(('<=',b['hi']))
            for sense,side in sides:
                shifted=attempt(lambda:add(rat(*side),neg(f[0],w),w))
                exact=shifted.pop('value',None)
                exp=attempt(lambda:{'side_hex':export(exact,w),'terms_hex':[[j,export(a,w)] for j,a in sorted(f[1].items())]}) if exact else shifted
                physical.append({'source_row':i,'physical_row':len(physical),'sense':sense,
                                 'shifted_side':encoded(exact) if exact else None,'export':exp})
    objresult=attempt(lambda:objex.get(r.obj));f=objresult.pop('value',None)
    result.update({'row_results':rowresults,'physical_rows':physical,'affine_rows_authority':all(f is not None for f in rows),
        'objective_grammar':objresult,'objective_form':form_record(f) if f else None,
        'all_source_children_total_in_proposed_grammar':f is not None and all(f is not None for f in rows),
        'refusals':{'rows':rowex.errors,'objective':objex.errors},
        'native_consumer_cost_speed':'UNQUALIFIED; no native import/build/solve',
        'source_suffix_semantics':'none' if not r.suffixes else 'UNQUALIFIED; requires caller audit'})
    finite=all(b['lo'] is not None and b['hi'] is not None for b in r.effective)
    inside=finite and all(abs(frac(a))<10**15 for b in r.effective for a in [b['lo'],b['hi']])
    result['box']={'original_finite':finite,'original_inside_backend_range':inside,
        'actual_projected_working_box':'UNKNOWN; exact native projection not run',
        'interpretation':'original box supplies a finite in-range enclosing box' if inside else 'original box unsuitable; projection may tighten, so actual box admission remains unknown'}
    if f is None:return result
    w.stage='DD-export';Q={};delta=[ZERO for _ in range(r.n)];w.charge(r.n,r.n)
    for (j,k),a in sorted(f[2].items()):
        w.charge(1,1)
        q=mul((2,1),a,w) if j==k else a;Q[j,k]=q
        if j==k:delta[j]=add(delta[j],q,w)
        else:
            minus=(-abs(q[0]),q[1]);delta[j]=add(delta[j],minus,w);delta[k]=add(delta[k],minus,w)
    result['nonzero_cross_pairs']=sum(j!=k for j,k in Q)
    result['already_diagonal']=not result['nonzero_cross_pairs']
    result['Q_upper']=[[j,k,encoded(a)] for (j,k),a in sorted(Q.items())]
    result['delta']=[encoded(a) for a in delta]
    result['DD']='certified-DD' if all(a[0]>=0 for a in delta) else 'certificate-unavailable'
    result['DD_negative_columns']=[j for j,a in enumerate(delta) if a[0]<0]
    result['Q_c_d_export']=attempt(lambda:{'d_hex':export(f[0],w),'c_hex':[[j,export(a,w)] for j,a in sorted(f[1].items())],
        'Q_upper_hex':[[j,k,export(a,w)] for (j,k),a in sorted(Q.items())]})
    result['delta_export']=attempt(lambda:[export(a,w) for a in delta])
    all_sides=all(p['export']['status']=='pass' for p in physical)
    result['all_shifted_row_sides_export']=all_sides
    result['strict_export_all']=result['Q_c_d_export']['status']=='pass' and result['delta_export']['status']=='pass' and all_sides
    vals=list(f[1].values())+list(Q.values())
    for rf in rows:
        if rf is not None:vals.extend(rf[1].values())
    sides=[frac(p['shifted_side']) for p in physical if p['shifted_side'] is not None]
    result['backend_coefficients']={'magnitude_pass':all(abs(frac(a))<10**15 for a in vals) and abs(frac(f[0]))<10**15 and all(abs(v)<10**15 for v in sides),
        'tiny_entry_pass':all(not a[0] or abs(float(frac(a)))>1e-12 for a in vals),
        'scope':'source coefficient screen only; no backend/numerical cost qualification'}
    split_m=len(physical);size=r.n+split_m+1
    result['existing_backend_staging_envelope_bytes']=1024*size+128*size*size
    result['existing_staging_envelope_over_32MiB']=result['existing_backend_staging_envelope_bytes']>32*1024**2
    result['required_new_Q_buffers']={'upper_entries':len(Q),'offdiagonal_mirrors':result['nonzero_cross_pairs'],
        'full_CSR_nnz':len(Q)+result['nonzero_cross_pairs'],'delta_entries':r.n,
        'qualification':'must reserve actual additional copies within same native owner, not allocated here'}
    w.stage='identity-checks'
    result['exact_checks']=attempt(lambda:identities(r,f,rows,Q,delta))
    result['bounded_source_pilot_potential']=bool(result['nonzero_cross_pairs'] and result['DD']=='certified-DD' and
        result['affine_rows_authority'] and result['strict_export_all'] and result['backend_coefficients']['magnitude_pass'] and
        result['backend_coefficients']['tiny_entry_pass'] and not result['existing_staging_envelope_over_32MiB'] and not r.suffixes)
    return result

def main():
    bindings=json.loads((OUT/'input-bindings.json').read_text());results=[]
    incident=json.loads((OUT/'failures/incident.json').read_text())
    totalbytes=bindings['source_body_read_bytes']+incident['bytes_read_first_execution']+incident['additional_manual_raw_read_bytes']
    (OUT/'decoded').mkdir(exist_ok=True);(OUT/'results').mkdir(exist_ok=True)
    for record in bindings['sources']:
        name=record['name'];w=Work();result={'rank':record['rank'],'name':name,'sha256':record['original']['sha256'],
            'historical_loss':record['history']['loss'],'history_base_class':record['history']['base_class'],
            'history_old_candidate_class':record['history']['cand_class'],'semantic_decode_complete':False}
        # Neither retry completed alan nor the stopped binary du-opt source.
        if record['rank']==1:
            results.append(json.loads((OUT/'results/alan.json').read_text()));continue
        if record['rank']==2:
            result.update({'stopped_source_refusal':{'stage':'decode','kind':'Unsupported',
                'reason':'initial restricted ASCII decoder failed on binary NL; preserved failure; stopped without replacement/retry'},
                'failure_record':'failures/du-opt-first-execution.json','work':{},
                'cumulative_original_body_read_bytes':totalbytes})
            (OUT/'results'/(name+'.json')).write_text(json.dumps(result,indent=2)+'\n');results.append(result);continue
        data=pathlib.Path(record['private_raw']).read_bytes();totalbytes+=len(data)
        assert totalbytes<=32*1024**2 and hashlib.sha256(data).hexdigest()==result['sha256']
        try:
            r=Reader(data,w).decode();result['semantic_decode_complete']=True
            result.update({'n':r.n,'original_m':r.m,'sense':r.sense,'types_count':dict(collections.Counter(r.types)),
                'source_nodes':len(r.nodes),'max_source_depth':r.maxdepth})
            (OUT/'decoded'/(name+'.json')).write_text(json.dumps(r.record(),indent=2)+'\n')
            result['analysis']={}
            analyze(r,result['analysis'])
        except Refusal as e:result['stopped_source_refusal']={'stage':w.stage,**e.record()}
        except Exception as e:
            result['unexpected_failure']={'stage':w.stage,'type':type(e).__name__,'text':str(e)}
            (OUT/'results'/(name+'.json')).write_text(json.dumps(result,indent=2)+'\n')
            raise
        result['work']=w.snap();result['research_elapsed_seconds']=time.monotonic()-w.start
        result['cumulative_original_body_read_bytes']=totalbytes
        (OUT/'results'/(name+'.json')).write_text(json.dumps(result,indent=2)+'\n');results.append(result)
        print(name, 'complete' if result['semantic_decode_complete'] else 'decode-refused',
              result.get('analysis',{}).get('DD'),result.get('stopped_source_refusal'),flush=True)
    (OUT/'results.json').write_text(json.dumps(results,indent=2)+'\n')
    (OUT/'budget.json').write_text(json.dumps({'original_body_read_bytes':totalbytes,'original_body_limit':32*1024**2,
        'distinct_selected_bodies':len(results),'new_native_calls':0,'new_solver_calls':0,'new_children':0,
        'per_source_limits':{'nodes':16384,'rows_columns':16384,'edges':65536,'depth':1024,'work_units':1000000,
            'entries':262144,'modeled_payload_bytes':32*1024**2,'soft_wall_seconds':10},
        'total_charged_work':dict(sum((collections.Counter(r['work']) for r in results),collections.Counter())),
        'cost_scope':'fresh research accounting, not reproduction or qualification of native allocation/capture/runtime cost'},indent=2)+'\n')

if __name__=='__main__':main()
