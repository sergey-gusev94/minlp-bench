"""New bounded stdlib specification checker; no archive imports or native calls.
Explicit PL lists and dense provenance deliberately do not implement the bulk bound.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json, random, hashlib

class Refusal(Exception): pass
class Empty(Exception):
    def __init__(self, proof=None): self.proof=proof

def Q(x):
    if isinstance(x, float): raise Refusal('float input is not an exact rational declaration')
    return F(x)

def normal(raw):
    n=len(raw['bounds']); b=[tuple(map(Q,x)) for x in raw['bounds']]
    c=list(map(Q,raw['cost'])); assert len(c)==n
    if raw.get('integer',False): raise Refusal('integer domain')
    rows=[]
    for row in raw['rows']:
        if row['sense'] not in ['<=','=']: raise Refusal('unsupported row type')
        d={}
        for j,a in row['terms']:
            if not isinstance(j,int) or not 0<=j<n: raise Refusal('bad index')
            d[j]=d.get(j,F(0))+Q(a)
        rows.append((dict((j,a) for j,a in d.items() if a),row['sense'],Q(row['rhs'])))
    parent=list(range(n+len(rows)))
    def find(i):
        while parent[i]!=i: i=parent[i]
        return i
    adj=[[] for _ in parent]
    for r,(d,s,h) in enumerate(rows):
        for j,a in d.items():
            u,v=find(j),find(n+r)
            if u==v: raise Refusal('incidence cycle')
            parent[u]=v;adj[j].append(n+r);adj[n+r].append(j)
    return b,c,Q(raw.get('constant',0)),rows,adj

# PL represented by left coordinate, value there, and positive (length,slope) pieces.
class PL:
    def __init__(self,a,v,seg):
        self.a=a;self.v=v;self.seg=[]
        for d,s in seg:
            assert d>=0
            if not d: continue
            if self.seg and self.seg[-1][1]==s:self.seg[-1]=(self.seg[-1][0]+d,s)
            else:self.seg.append((d,s))
        assert all(self.seg[i][1]<self.seg[i+1][1] for i in range(len(self.seg)-1))
        self.b=a+sum((d for d,s in self.seg),F(0))
    def value(self,x):
        assert self.a<=x<=self.b
        z=x-self.a;v=self.v
        for d,s in self.seg:
            t=min(d,z);v+=t*s;z-=t
        assert z==0
        return v
    def slope(self,x):
        z=x-self.a
        for d,s in self.seg:
            if z<d:return s
            z-=d
        raise AssertionError('slope queried at endpoint')
    def knots(self):
        x=self.a;out=[x]
        for d,s in self.seg:x+=d;out.append(x)
        return out
    def firstmin(self):return self.a+sum((d for d,s in self.seg if s<0),F(0))
    def clip(self,l,u):
        l=max(l,self.a);u=min(u,self.b)
        if l>u:raise Empty()
        knots=sorted(set([l,u]+[x for x in self.knots() if l<x<u]))
        return PL(l,self.value(l),[(y-x,self.slope((x+y)/2)) for x,y in zip(knots,knots[1:])])
    def map(self,q,r=F(0)):
        assert q
        # return f(q*x+r)
        if q>0:return PL((self.a-r)/q,self.v,[(d/q,s*q) for d,s in self.seg])
        return PL((self.b-r)/q,self.value(self.b),[(d/(-q),s*q) for d,s in reversed(self.seg)])

def add(f,g):
    l=max(f.a,g.a);u=min(f.b,g.b)
    if l>u:raise Empty()
    x=sorted(set([l,u]+[t for t in f.knots()+g.knots() if l<t<u]))
    return PL(l,f.value(l)+g.value(l),[(b-a,f.slope((a+b)/2)+g.slope((a+b)/2)) for a,b in zip(x,x[1:])])

def conv(fs):
    # Keep uncoalesced origin records as the attaining policy, ties by child ID.
    tagged=sorted([(s,i,k,d) for i,f in enumerate(fs) for k,(d,s) in enumerate(f.seg)])
    h=PL(sum((f.a for f in fs),F(0)),sum((f.v for f in fs),F(0)),[(d,s) for s,i,k,d in tagged])
    def policy(t):
        assert h.a<=t<=h.b
        x=[f.a for f in fs];z=t-h.a
        for s,i,k,d in tagged:
            v=min(d,z);x[i]+=v;z-=v
        assert z==0
        return x
    return h,policy

def optimize(model):
    b,c,c0,rows,adj=normal(model);n=len(b);seen=set();messages={};plans={};roots=[];total=c0;pieces=0
    if any(l>u for l,u in b):raise Empty()
    for d,s,h in rows:
        if not d and not (h==0 if s=='=' else h>=0):raise Empty()
    for root in range(n):
        if root in seen:continue
        order=[];par={root:None};stack=[root]
        while stack:
            v=stack.pop();seen.add(v);order.append(v)
            for w in adj[v]:
                if w!=par[v]:par[w]=v;stack.append(w)
        children={v:[w for w in adj[v] if w!=par[v]] for v in order}
        for v in reversed(order):
            if v<n:
                l,u=b[v];f=PL(l,c[v]*l,[(u-l,c[v])])
                for w in children[v]:f=add(f,messages[w])
            else:
                d,s,h=rows[v-n];p=par[v];cs=children[v]
                fs=[messages[j].map(1/d[j]) for j in cs]
                C,policy=conv(fs);zlo,zhi=sorted([h-d[p]*b[p][0],h-d[p]*b[p][1]])
                if s=='=':g=C.clip(zlo,zhi);minimum=None
                else:
                    if zhi<C.a:raise Empty()
                    minimum=C.firstmin();prefix=C.clip(C.a,minimum)
                    g=PL(prefix.a,prefix.v,prefix.seg+[(max(minimum,zhi)-minimum,F(0))]).clip(max(C.a,zlo),zhi)
                f=g.map(-d[p],h);plans[v]=(cs,d,h,s,minimum,policy)
            messages[v]=f;pieces+=len(f.seg)
        t=messages[root].firstmin();total+=messages[root].value(t);roots.append((root,t,children))
    x=[None]*n
    for root,t,children in roots:
        stack=[(root,t)]
        while stack:
            v,t=stack.pop()
            if v<n:
                x[v]=t
                for w in children[v]:stack.append((w,t))
            else:
                cs,d,h,s,minimum,policy=plans[v];z=h-d[next(j for j in d if j not in cs)]*t
                if s=='<=':z=min(z,minimum)
                for j,y in zip(cs,policy(z)):stack.append((j,y/d[j]))
    assert primal(model,x)==total
    return total,x,pieces

def primal(model,x):
    b,c,c0,rows,adj=normal(model)
    assert all(l<=t<=u for (l,u),t in zip(b,x))
    for d,s,h in rows:
        a=sum((v*x[j] for j,v in d.items()),F(0));assert a==h if s=='=' else a<=h
    return c0+sum((v*t for v,t in zip(c,x)),F(0))

def gauss(A,b):
    n=len(b);a=[list(row)+[v] for row,v in zip(A,b)]
    for i in range(n):
        p=next((j for j in range(i,n) if a[j][i]),None)
        if p is None:return None
        a[i],a[p]=a[p],a[i];s=a[i][i];a[i]=[t/s for t in a[i]]
        for j in range(n):
            if i!=j:
                s=a[j][i];a[j]=[x-s*y for x,y in zip(a[j],a[i])]
    return [row[-1] for row in a]

def vertices(model):
    b,c,c0,rows,adj=normal(model);n=len(b);hyper=[]
    for d,s,h in rows:hyper.append(([d.get(j,F(0)) for j in range(n)],h))
    for j,(l,u) in enumerate(b):
        a=[F(0)]*n;a[j]=F(1);hyper.extend([(a,l),(a,u)])
    best=None
    for ix in combinations(range(len(hyper)),n):
        x=gauss([hyper[i][0] for i in ix],[hyper[i][1] for i in ix])
        if x is None:continue
        try:v=primal(model,x)
        except AssertionError:continue
        if best is None or v<best[0]:best=(v,x)
    return best

def certcheck(model,rowprice,lo,up,infeasible=False):
    b,c,c0,rows,adj=normal(model);n=len(b)
    assert len(rowprice)==len(rows) and len(lo)==len(up)==n
    assert all(t>=0 for t in lo+up)
    for (_,s,_),v in zip(rows,rowprice):assert s=='=' or v>=0
    residual=[F(0) if infeasible else t for t in c]
    rhs=F(0)
    for (d,s,h),v in zip(rows,rowprice):
        rhs+=h*v
        for j,a in d.items():residual[j]+=a*v
    for j,(l,u) in enumerate(b):residual[j]+=-lo[j]+up[j];rhs+=-l*lo[j]+u*up[j]
    assert all(t==0 for t in residual)
    if infeasible:assert rhs<0;return rhs
    return c0-rhs

def run():
    P=Path(__file__).resolve().parent; rng=random.Random(61031);fixtures=[]
    def row(terms,rhs,sense='<='):return dict(terms=terms,rhs=rhs,sense=sense)
    fixtures.extend([
      dict(name='empty',bounds=[],cost=[],rows=[]),
      dict(name='constant-false',bounds=[],cost=[],rows=[row([], -1)]),
      dict(name='singleton',bounds=[[0,0],[2,2]],cost=[3,-3],rows=[]),
      dict(name='flat-ties-negative',bounds=[[0,1]]*3,cost=[1,-2,3],rows=[row([[0,1],[1,-2],[2,3]],1,'=')]),
      dict(name='endpoint-conflict',bounds=[[0,1]]*3,cost=[1,0,1],rows=[row([[0,1],[1,1]],0),row([[1,-1],[2,1]],-1)]),
      dict(name='raw-cancel',bounds=[[0,1]]*2,cost=[-1,2],rows=[row([[0,3],[0,-3],[1,0]],0),row([[0,1],[1,-1]],0,'=')]),
      dict(name='empty-bound',bounds=[[2,1]],cost=[0],rows=[]),
      dict(name='non-dyadic',bounds=[['1/3','5/3'],[-1,2]],cost=['2/7','-3/11'],rows=[row([[0,'-2/5'],[1,'3/7']],'1/13')]),
    ])
    for case in range(100):
        n=rng.randrange(1,5);b=[[rng.randrange(-2,1),rng.randrange(1,4)] for _ in range(n)];c=[rng.randrange(-3,4) for _ in range(n)];rr=[]
        # Each new row joins one existing variable to fresh children, so it is a forest.
        nextvar=1
        while nextvar<n:
            parent=rng.randrange(nextvar);count=rng.randrange(1,n-nextvar+1);js=[parent]+list(range(nextvar,nextvar+count));nextvar+=count
            rr.append(row([[j,rng.choice([-3,-1,1,2])] for j in js],rng.randrange(-3,5),rng.choice(['<=','='])))
        fixtures.append(dict(name='generated-'+str(case),bounds=b,cost=c,rows=rr))
    (P/'fixtures.json').write_text(json.dumps(fixtures,indent=2)+'\n')
    results=[]
    for m in fixtures:
        v=vertices(m)
        try:q,x,p=optimize(m);assert v is not None and q==v[0];out=dict(status='optimal',value=str(q),point=list(map(str,x)),total_message_pieces=p)
        except Empty:
            assert v is None;out=dict(status='infeasible')
        results.append(dict(name=m['name'],**out))
    refusals=[]
    for m,reason in [
      (dict(bounds=[[0,1]]*2,cost=[0,0],rows=[row([[0,1],[1,1]],1),row([[0,-1],[1,-1]],-1)]),'incidence cycle'),
      (dict(bounds=[[0,1]],cost=[0],rows=[],integer=True),'integer domain'),
      (dict(bounds=[[0.0,1]],cost=[0],rows=[]),'float'),
      (dict(bounds=[[0,1]],cost=[0],rows=[row([[0,1]],1,'range')]),'unsupported')]:
        try:optimize(m);raise AssertionError('accepted refusal fixture')
        except Refusal as e:assert reason in str(e);refusals.append(str(e))
    # Original-row certificate identities, singleton normals and corrupt signs.
    m=fixtures[2];assert certcheck(m,[],[F(3),F(0)],[F(0),F(3)])==-6
    m=fixtures[4];assert certcheck(m,[F(1),F(1)],[F(1),F(0),F(1)],[F(0)]*3,True)==-1
    rejected=0
    try:certcheck(m,[F(-1),F(1)],[F(1),F(0),F(1)],[F(0)]*3,True)
    except AssertionError:rejected+=1
    # Dense cutoff is compared after optimization; equality must retain the attainer.
    q,x,_=optimize(fixtures[3]);assert q==1
    cutoff_checks=[dict(cutoff=str(u),feasible=q<=u) for u in [q-F(1,7),q,q+1]]
    # A chain accumulates genuine hinges: x_i=x_(i+1)+z_i, z_i in [0,1],
    # distinct marginal costs. Explicit stored message pieces grow quadratically.
    chain=[];chain_inputs=[]
    for k in [2,4,8,16]:
        b=[[0,k] for _ in range(k+1)]+[[0,1] for _ in range(k)];b[k]=[0,0];c=[0]*(k+1)+list(range(1,k+1));rr=[]
        for i in range(k):rr.append(row([[i,1],[i+1,-1],[k+1+i,-1]],0,'='))
        chain_model=dict(bounds=b,cost=c,rows=rr);chain_inputs.append(chain_model)
        q,x,p=optimize(chain_model);chain.append(dict(k=k,total_message_pieces=p,value=str(q)))
    (P/'chain-fixtures.json').write_text(json.dumps(chain_inputs,indent=2)+'\n')
    primitive_checks=0
    fs=[PL(F(-1),F(2),[(F(1),F(-2)),(F(2),F(3))]),PL(F(0),F(4),[(F(2),F(-2)),(F(1),F(5))]),PL(F(1),F(-3),[])]
    h,policy=conv(fs)
    for k in range(25):
        t=h.a+(h.b-h.a)*F(k,24);ys=policy(t)
        assert sum(ys)==t and sum(f.value(y) for f,y in zip(fs,ys))==h.value(t)
        primitive_checks+=1
    result=dict(primitive_policy_queries=primitive_checks,seed=61031,fixtures=results,refusals=refusals,corrupt_certificates_rejected=rejected,cutoff_checks=cutoff_checks,chain=chain,limits='108 fixtures, at most 4 variables for vertex enumeration; chain at most 33 variables; explicit lists only; no bulk AVL, auxiliary price recovery or timing evidence')
    (P/'results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(checked=len(results),optimal=sum(x['status']=='optimal' for x in results),infeasible=sum(x['status']=='infeasible' for x in results),refusals=len(refusals),chain=chain),indent=2))
if __name__=='__main__':run()
