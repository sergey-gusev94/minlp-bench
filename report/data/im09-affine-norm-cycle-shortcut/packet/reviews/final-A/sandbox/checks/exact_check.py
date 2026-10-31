"""New bounded IM09 exact-math checker. No archived/project imports.
Not a solver adapter. The complete fixture schema is deliberately tiny.
"""
from fractions import Fraction as Q
from math import isqrt, isfinite
from time import monotonic
import hashlib
import json

class Refusal(ValueError):
    pass

def need(ok, why):
    if not ok:
        raise Refusal(why)

class Work:
    def __init__(self):
        self.left = 2_000_000
        self.end = monotonic() + 5
    def tick(self, q=None):
        self.left -= 1
        need(self.left >= 0 and monotonic() <= self.end, 'bounded work/deadline')
        if q is not None:
            need(max(q.numerator.bit_length(), q.denominator.bit_length()) <= 4096, 'intermediate bits')

def rat(x):
    need(type(x) is list and len(x) == 2 and all(type(v) is int for v in x), 'rational schema')
    a,b = x
    need(b > 0 and max(abs(a).bit_length(),b.bit_length()) <= 256, 'input rational bits/sign')
    return Q(a,b)

def enc(x):
    return [x.numerator,x.denominator]

def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def add(p,q,w):
    o=dict(p)
    for t,v in q.items():
        w.tick(v);o[t]=o.get(t,Q(0))+v;w.tick(o[t])
        if not o[t]: del o[t]
    need(len(o)<=4096,'polynomial support cap')
    return o

def scale(p,c,w):
    return add({}, {t:v*c for t,v in p.items() if v*c},w)

def mul(p,q,n,w):
    o={}
    for t,v in p.items():
        for u,z in q.items():
            w.tick();vs=sorted(t+u);key=tuple(sorted(set(i for i in vs if i<n))+[i for i in vs if i>=n])
            o=add(o,{key:v*z},w)
    return o

def const(c):
    return {():Q(c)} if c else {}

def loadpoly(rows,n,m,w):
    need(type(rows) is list and len(rows)<=2048,'polynomial schema/size')
    out={}
    for row in rows:
        need(type(row) is list and len(row)==2,'term schema')
        t,c=row;need(type(t) is list and len(t)<=4 and all(type(i) is int and 0<=i<n+m for i in t),'variable/degree')
        # Original syntax retained; all terms, including duplicates, participate.
        key=tuple(sorted(set(i for i in t if i<n))+sorted(i for i in t if i>=n))
        out=add(out,{key:rat(c)},w)
    return out

def dump(p):
    return [[list(t),enc(v)] for t,v in sorted(p.items())]

def evaluate(p,values):
    total=Q(0)
    for t,c in p.items():
        for i in t: c*=values[i]
        total+=c
    return total

def split(p,n,m,w,objective=False):
    base={};a=[{} for _ in range(m)];d=[Q(0) for _ in range(m)]
    for t,v in p.items():
        b=tuple(i for i in t if i<n);ys=[i-n for i in t if i>=n]
        if not ys: base=add(base,{b:v},w)
        elif len(ys)==1: a[ys[0]]=add(a[ys[0]],{b:v},w)
        elif not objective and len(ys)==2 and ys[0]==ys[1] and not b: d[ys[0]]+=v
        else: raise Refusal('unsupported continuous monomial')
    return base,a,d

def sqrtcmp(x,u,v):
    """Sign of x+sqrt(u)-sqrt(v), rational inputs, including zero."""
    need(u>=0 and v>=0,'negative radicand')
    if x<0: return -sqrtcmp(-x,v,u)
    if x==0: return (u>v)-(u<v)
    # x+sqrt(u) is positive; square against sqrt(v).
    t=v-x*x-u
    if t<0: return 1
    if t==0: return 0 if u==0 else 1
    z=4*x*x*u-t*t
    return (z>0)-(z<0)

def bracket(s,D):
    need(type(D) is int and 1<=D and D.bit_length()<=256,'bracket denominator')
    need(s>=0,'negative radical')
    k=isqrt((s.numerator*D*D)//s.denominator);lo=Q(k,D)
    hi=lo if lo*lo==s else Q(k+1,D)
    need(lo*lo<=s<=hi*hi,'bracket validation')
    return lo,hi

def rational_root(s):
    need(s>=0,'negative square')
    a,b=isqrt(s.numerator),isqrt(s.denominator)
    return Q(a,b) if a*a==s.numerator and b*b==s.denominator else None

def admit(model,B):
    w=Work()
    need(type(model) is dict and set(model)=={'n','m','binary_bounds','continuous_bounds','edges','rows','objective','sense','offset','parameters'},'complete model fields')
    n,m=model['n'],model['m']
    need(type(n) is int and 3<=n<=6 and type(m) is int and 0<=m<=8,'fixture dimension')
    need(model['binary_bounds']==[[0,1] for _ in range(n)] and all(type(x) is int for r in model['binary_bounds'] for x in r),'full binary domains')
    need(model['continuous_bounds']==[[None,None] for _ in range(m)],'free continuous domains')
    edges=model['edges'];need(type(edges) is list and len(edges)==n,'cycle edge count')
    adj=[[] for _ in range(n)];seen=set();V={};parity=0
    for e in edges:
        need(type(e) is list and len(e)==3 and all(type(x) is int for x in e),'edge schema')
        i,j,s=e;need(0<=i<n and 0<=j<n and i!=j and s in (0,1),'signed edge')
        pair=tuple(sorted((i,j)));need(pair not in seen,'duplicate edge');seen.add(pair)
        adj[i].append((j,s));adj[j].append((i,s));parity^=s
        xor={(i,):Q(1),(j,):Q(1),pair:Q(-2)}
        V=add(V,xor if s==0 else add(const(1),scale(xor,-1,w),w),w)
    need(all(len(a)==2 for a in adj),'cycle degrees')
    reached={0};todo=[0]
    while todo:
        for j,_ in adj[todo.pop()]:
            if j not in reached: reached.add(j);todo.append(j)
    need(len(reached)==n,'connected cycle')
    rows=model['rows'];need(type(rows) is list and len(rows)==1 and type(rows[0]) is dict and set(rows[0])=={'lhs','sense','rhs'} and rows[0]['sense']=='<=','one original energy row')
    rhs=rat(rows[0]['rhs']);offset=rat(model['offset']);need(type(B) is Q and B>=0 and B.numerator.bit_length()<=256 and B.denominator.bit_length()<=256,'ceiling')
    need(model['sense'] in ('min','max'),'objective sense')
    energy=loadpoly(rows[0]['lhs'],n,m,w);obj=loadpoly(model['objective'],n,m,w)
    normalized=scale(obj,1 if model['sense']=='min' else -1,w)
    p,A,d=split(energy,n,m,w);q,C,_=split(normalized,n,m,w,True)
    for z in range(m):
        need(d[z]>=0,'negative curvature')
        if d[z]==0: need(not A[z] and not C[z],'noninert flat coordinate')
    R=add(p,const(-offset),w);H=q;N={}
    for z in range(m):
        if not d[z]: continue
        R=add(R,scale(mul(A[z],A[z],n,w),-1/(4*d[z]),w),w)
        H=add(H,scale(mul(C[z],A[z],n,w),-1/(2*d[z]),w),w)
        N=add(N,scale(mul(C[z],C[z],n,w),1/d[z],w),w)
    z=model['parameters'];need(type(z) is dict and set(z)=={'g','a','b','alpha','sigma'},'parameter schema')
    g,a,b,alpha,sigma=(rat(z[t]) for t in ('g','a','b','alpha','sigma'))
    need(g>0,'positive energy/count scale')
    need(R==scale(V,g,w),'full Schur remainder identity')
    need(H==add(const(a),scale(V,b,w),w),'full center objective identity')
    need(N==add(const(alpha),scale(V,sigma,w),w),'full norm identity')
    counts=list(range(parity,n+1,2));need(all(alpha+sigma*k>=0 for k in counts),'nonnegative reachable norm')
    # Propagate a chosen parity-compatible violation set, closing edge included.
    bits=[None]*n;bits[0]=0;prev=-1;i=0;order=[]
    while True:
        choices=[(j,s) for j,s in adj[i] if j!=prev]
        j,s=choices[0];order.append((i,j,s))
        if j==0: break
        bits[j]=bits[i]^s;prev,i=i,j
    if parity:
        # Violate closing edge only: propagation already gives count one.
        pass
    need(evaluate(V,bits)==parity,'binary parity witness')
    return dict(model=model,identity=digest({'source':model,'B':enc(B)}),B=B,n=n,m=m,V=V,energy=energy,obj=obj,A=A,C=C,d=d,g=g,a=a,b=b,alpha=alpha,sigma=sigma,r=parity,counts=counts,bits=bits,offset=offset,rhs=rhs)

def value(f,theta):
    # Re-admit detached family data; no mutable trusted flag or stale coefficients.
    fresh=admit(f['model'],f['B']);need(fresh==f,'family/source tampering')
    need(type(theta) is Q and max(abs(theta.numerator).bit_length(),theta.denominator.bit_length())<=256,'budget rational')
    beta=theta-f['offset'];need(beta<=f['B'],'query above ceiling')
    r,g=f['r'],f['g']
    if beta<g*r: return {'status':'infeasible','identity':f['identity']}
    k=r+2
    if k in f['counts'] and beta>=g*k:
        u=(beta-g*r)*(f['alpha']+f['sigma']*r);v=(beta-g*k)*(f['alpha']+f['sigma']*k)
        need(sqrtcmp(2*f['b'],u,v)>=0,'minimum-count query shortcut not applicable')
    h=f['a']+f['b']*r;s=(beta-g*r)*(f['alpha']+f['sigma']*r)
    return {'status':'value','identity':f['identity'],'count':r,'h':h,'s':s,'support_sign':-1 if f['model']['sense']=='min' else 1,'original_h':h if f['model']['sense']=='min' else -h}

def uniform(f):
    # Certificate for every feasible beta<=B, independent of source RHS query.
    fresh=admit(f['model'],f['B']);need(fresh==f,'family/source tampering')
    k=f['r']+2
    if k not in f['counts'] or f['B']<f['g']*k: return True
    star=f['B']
    if f['sigma']<0: star=min(star,-f['g']*f['alpha']/f['sigma'])
    r=f['r'];u=(star-f['g']*r)*(f['alpha']+f['sigma']*r);v=(star-f['g']*k)*(f['alpha']+f['sigma']*k)
    return sqrtcmp(2*f['b'],u,v)>=0

def export_point(f,theta):
    res=value(f,theta);need(res['status']=='value','no feasible point')
    beta=theta-f['offset'];bits=f['bits'];Nr=f['alpha']+f['sigma']*f['r']
    t=Q(0) if Nr==0 else rational_root((beta-f['g']*f['r'])/Nr)
    need(t is not None,'irrational support: symbolic value only')
    ys=[]
    for A,C,d in zip(f['A'],f['C'],f['d']):
        ys.append(Q(0) if not d else -evaluate(A,bits)/(2*d)-t*evaluate(C,bits)/d)
    point=list(map(Q,bits))+ys
    for z in point:
        try: fl=float(z)
        except OverflowError: raise Refusal('native overflow')
        need(isfinite(fl) and Q.from_float(fl)==z,'not exactly binary64 representable')
    need(evaluate(f['energy'],point)<=theta,'original row export check')
    obj=evaluate(f['obj'],point);root=rational_root(res['s']);need(root is not None,'irrational objective')
    need(obj==res['original_h']+res['support_sign']*root,'original objective export check')
    return point
