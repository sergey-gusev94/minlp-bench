"""New bounded stdlib checker; never imports archived or native code.
Scan-based quantity oracle, exact vertex reference, uniform/adaptive intervals.
This is an executable mathematical fixture checker, not a solver adapter.
"""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import json, hashlib, heapq
P=Path(__file__).resolve().parents[1]

def frac(x):
    if isinstance(x,bool) or isinstance(x,float): raise ValueError('INVALID rational')
    return Q(x)
def clamp(x,I):return min(max(x,I[0]),I[1])
def intersect(a,b):return (max(a[0],b[0]),min(a[1],b[1]))
def neg(a):return (-a[1],-a[0])
def add(*args):return tuple(sum(a[i] for a in args) for i in (0,1))
def solve(A,b,n):
    a=[list(row)+[rhs] for row,rhs in zip(A,b)]; rank=0;piv=[]
    for j in range(n):
        k=next((i for i in range(rank,len(a)) if a[i][j]),None)
        if k is None:continue
        a[rank],a[k]=a[k],a[rank]; d=a[rank][j];a[rank]=[x/d for x in a[rank]]
        for i in range(len(a)):
            if i!=rank and a[i][j]:
                d=a[i][j];a[i]=[x-d*y for x,y in zip(a[i],a[rank])]
        piv.append(j);rank+=1
    if any(not any(row[:n]) and row[n] for row in a):return None,rank
    if rank<n:return None,rank
    out=[Q(0)]*n
    for i,j in enumerate(piv):out[j]=a[i][n]
    return tuple(out),rank

def vertices(A,b,box):
    n=len(box);_,r=solve(A,b,n);out=set();trials=0
    for active in combinations(range(n),n-r):
        for sides in product((0,1),repeat=n-r):
            rows=[list(x) for x in A];rhs=list(b)
            for j,s in zip(active,sides):
                row=[Q(0)]*n;row[j]=Q(1);rows.append(row);rhs.append(box[j][s])
            point,_=solve(rows,rhs,n);trials+=1
            if point is not None and all(l<=x<=u for x,(l,u) in zip(point,box)):out.add(point)
    return sorted(out),trials

class Tree:
    def __init__(self,raw):
        self.raw=raw
        if raw.get('extra_rows') or raw.get('integer') or raw.get('gain'):raise ValueError('UNSUPPORTED')
        self.rows=raw['rows'];self.term=raw['terminals'];self.ids=list(self.rows)+list(self.term)
        if len(set(self.ids))!=len(self.ids):raise ValueError('INVALID duplicate ID')
        self.box={k:tuple(map(frac,v['box'])) for k,v in {**self.rows,**self.term}.items()}
        self.d={k:frac(v.get('cost',0)) for k,v in self.rows.items()}
        self.c={k:frac(v.get('cost',0)) for k,v in self.term.items()}
        self.bias={k:frac(v.get('bias',0)) for k,v in self.rows.items()}
        self.c0=frac(raw.get('constant',0));self.child={k:list(v.get('children',[])) for k,v in self.rows.items()}
        self.att={k:[] for k in self.rows};self.parent={}
        for k,ch in self.child.items():
            for w in ch:
                if w not in self.rows or w in self.parent:raise ValueError('UNSUPPORTED topology')
                self.parent[w]=k
        for j,v in self.term.items():self.att[v['owner']].append(j)
        self.roots=[k for k in self.rows if k not in self.parent];self.order=[];todo=list(self.roots)
        while todo:
            v=todo.pop();self.order.append(v);todo.extend(self.child[v])
        if len(self.order)!=len(self.rows):raise ValueError('UNSUPPORTED cycle')
        for r in self.roots:
            if 'root' not in self.rows[r]:raise ValueError('UNSUPPORTED missing fixed root')
            self.box[r]=intersect(self.box[r],(frac(self.rows[r]['root']),)*2)
        self.A=[];self.rhs=[];ix={k:i for i,k in enumerate(self.ids)}
        for v in self.rows:
            a=[Q(0)]*len(ix);a[ix[v]]=1
            for k in self.child[v]+self.att[v]:a[ix[k]]-=1
            self.A.append(a);self.rhs.append(self.bias[v])
        self.cost=[self.d.get(k,self.c.get(k,Q(0))) for k in self.ids]
        self.vtx,self.trials=vertices(self.A,self.rhs,[self.box[k] for k in self.ids])
        self.D={};self.E={};self.proj={};self.tau={};self.sig={};self.probes=0
        for v in reversed(self.order):
            inputs=[self.D[w] for w in self.child[v]]+[self.box[j] for j in self.att[v]]
            self.D[v]=((Q(1),Q(0)) if any(l>u for l,u in inputs+[self.box[v]]) else intersect(self.box[v],add((self.bias[v],)*2,*inputs)))
        self.feasible=bool(self.vtx)
        assert self.feasible==all(self.D[r][0]<=self.D[r][1] for r in self.roots)
        if not self.feasible:return
        for v in self.order:
            self.tau[v]=self.d[v]+self.tau.get(self.parent.get(v),Q(0))
            for j in self.att[v]:self.sig[j]=self.c[j]+self.tau[v]
        self.kappa=self.c0+sum(self.tau[v]*self.bias[v] for v in self.rows)
        self.keys=sorted(set(self.sig.values()))
        for r in self.roots:self.E[r]=neg(self.box[r])
        for v in self.order:
            total=add(self.E[v],(self.bias[v],)*2,*[self.D[w] for w in self.child[v]],*[self.box[j] for j in self.att[v]])
            for k in self.child[v]+self.att[v]:
                own=self.D[k] if k in self.rows else self.box[k]
                self.E[k]=intersect(neg(self.box[k]),(total[0]-own[0],total[1]-own[1]))
        for i,k in enumerate(self.ids):
            own=self.D[k] if k in self.rows else self.box[k]
            self.proj[k]=intersect(own,neg(self.E[k]));assert self.proj[k]==(min(v[i] for v in self.vtx),max(v[i] for v in self.vtx))
        self.a=min(self.vtx,key=lambda v:(self.value(v),v));self.b=self.value(self.a)
        for v in self.vtx:
            assert self.value(v)==self.kappa+sum(self.sig[j]*v[ix[j]] for j in self.term)
        self.hulls={k:self.hull(i) for i,k in enumerate(self.ids)}
    def value(self,v):return self.c0+sum(c*x for c,x in zip(self.cost,v))
    def hull(self,i):
        pts={}
        for v in self.vtx:pts[v[i]]=min(pts.get(v[i],self.value(v)),self.value(v))
        hull=[]
        for x,y in sorted(pts.items()):
            while len(hull)>=2:
                a,b=hull[-2:]
                if (b[1]-a[1])*(x-b[0])<(y-b[1])*(b[0]-a[0]):break
                hull.pop()
            hull.append((x,y))
        return hull
    def truth(self,k,t):
        h=self.hulls[k]
        if len(h)==1:return h[0][1]
        for a,b in zip(h,h[1:]):
            if a[0]<=t<=b[0]:return a[1]+(t-a[0])*(b[1]-a[1])/(b[0]-a[0])
        raise ValueError('TARGET EMPTY')
    def quantity(self,theta):
        self.probes+=1;z={j:self.box[j][int(s<=theta)] for j,s in self.sig.items()};X={};Y={r:self.E[r][0] for r in self.roots}
        for v in reversed(self.order):X[v]=clamp(self.bias[v]+sum(X[w] for w in self.child[v])+sum(z[j] for j in self.att[v]),self.D[v])
        for v in self.order:
            total=Y[v]+self.bias[v]+sum(X[w] for w in self.child[v])+sum(z[j] for j in self.att[v])
            for k in self.child[v]+self.att[v]:Y[k]=clamp(total-(X[k] if k in X else z[k]),self.E[k])
        return X,Y
    def side_derivative(self,k,y,direction,outside=False):
        I=self.E[k] if outside else (self.D[k] if k in self.rows else self.box[k])
        assert I[0]<=y<I[1] if direction=='+' else I[0]<y<=I[1]
        lo,hi=0,len(self.keys)
        while lo<hi:
            m=(lo+hi)//2;X,Y=self.quantity(self.keys[m]);greatest=Y[k] if outside else X.get(k,self.box[k][int(self.sig.get(k,Q(0))<=self.keys[m])])
            ok=greatest>y if direction=='+' else greatest>=y
            if ok:hi=m
            else:lo=m+1
        assert lo<len(self.keys)
        return self.keys[lo]
    def derivative(self,k,y,direction):
        inside=self.sig[k] if k in self.term else self.side_derivative(k,y,direction)
        return inside-self.side_derivative(k,-y,'-' if direction=='+' else '+',True)
    def slope(self,k,t,e,direction):
        return self.derivative(k,t,direction) if e==1 else -self.derivative(k,t,'-' if direction=='+' else '+')
    def query(self,k,t,K,U=None,adaptive=False):
        # All submitted fields are validated before direct/empty returns.
        if k not in self.ids:raise ValueError('INVALID ID')
        t=frac(t);U=None if U is None else frac(U)
        if type(K) is not int or K<=0:raise ValueError('INVALID K')
        if not self.feasible:return {'status':'UNCUT EMPTY'}
        if not self.proj[k][0]<=t<=self.proj[k][1]:return {'status':'TARGET EMPTY'}
        a=self.a[self.ids.index(k)];start=self.probes
        if a==t:lb=ub=self.b;cells=[];history=[]
        else:
            e=1 if t>a else -1;ell=abs(t-a)
            def cell(l,r):
                sl=self.slope(k,a+e*l,e,'+');sr=self.slope(k,a+e*r,e,'-')
                return (l,r,sl,sr)
            def bounds(cells):
                return (max(self.b,self.b+sum((r-l)*sl for l,r,sl,sr in cells)),self.b+sum((r-l)*sr for l,r,sl,sr in cells))
            def status(lb,ub):return 'EXISTENCE' if U is not None and ub<=U else ('EXCLUSION' if U is not None and lb>U else 'UNRESOLVED')
            history=[]
            if adaptive:
                first=cell(Q(0),ell);heap=[];serial=0
                def push(c):
                    nonlocal serial
                    l,r,sl,sr=c;heapq.heappush(heap,(-(r-l)*(sr-sl),serial,c));serial+=1
                push(first);lower=self.b+ell*first[2];upper=self.b+ell*first[3]
                history.append((max(self.b,lower),upper))
                for _ in range(K-1):
                    lb,ub=history[-1]
                    if lb==ub or (U is not None and U>=self.b and status(lb,ub)!='UNRESOLVED'):break
                    _,_,old=heapq.heappop(heap);l,r,sl,sr=old;m=(l+r)/2
                    left=(l,m,sl,self.slope(k,a+e*m,e,'-'))
                    right=(m,r,self.slope(k,a+e*m,e,'+'),sr)
                    lower+=(m-l)*left[2]+(r-m)*right[2]-(r-l)*sl
                    upper+=(m-l)*left[3]+(r-m)*right[3]-(r-l)*sr
                    push(left);push(right);new=(max(self.b,lower),upper)
                    assert new[0]>=lb and new[1]<=ub;history.append(new)
                cells=[c for _,_,c in heap]
            else:cells=[cell(ell*i/K,ell*(i+1)/K) for i in range(K)]
            lb,ub=bounds(cells)
        truth=self.truth(k,t);assert lb<=truth<=ub
        return dict(status=('GLOBAL CUTOFF EMPTY' if U is not None and U<self.b else ('INTERVAL' if U is None else ('EXISTENCE' if ub<=U else ('EXCLUSION' if lb>U else 'UNRESOLVED')))),LB=lb,UB=ub,truth=truth,cells=len(cells),quantity_scans=self.probes-start,history=history)

def fixture(name,rows,terminals,**kw):return dict(name=name,rows=rows,terminals=terminals,**kw)
def row(box,children=(),bias=0,cost=0,**kw):return dict(box=box,children=list(children),bias=bias,cost=cost,**kw)
def term(owner,box,cost=0):return dict(owner=owner,box=box,cost=cost)

def main():
    fixtures=[
      fixture('nondyadic-hinge',{'r':row([1,1],['x'],root=1),'x':row([0,1])},{'cheap':term('x',[0,'1/3']),'dear':term('x',[0,'2/3'],3),'outside':term('r',[0,1])}),
      fixture('signed-biased-root-cost',{'r':row([-2,-2],['v'],bias=-1,cost=5,root=-2),'v':row([-3,2],bias='1/2',cost=-2)},{'j':term('v',[-2,1],-3),'k':term('v',[-1,1],2),'o':term('r',[-3,2],1)},constant='2/7'),
      fixture('ties-fixed-unary',{'r':row([-1,-1],['v'],cost=2,root=-1),'v':row([-2,2],['w'],bias=-1,cost=-2),'w':row([-2,3],bias=1)},{'j':term('w',[-2,1],2),'k':term('w',[0,2],2),'fixed':term('r',[0,0],-4)}),
      fixture('no-terminals',{'r':row([2,2],['v'],bias=1,cost=3,root=2),'v':row([1,1],bias=1,cost=-5)},{}),
      fixture('infeasible',{'r':row([2,2],root=2)},{'j':term('r',[0,1])}),
      fixture('nested-empty-must-propagate',{'r':row([0,0],['v'],root=0),'v':row([0,1],bias=5)},{'o':term('r',[-10,10])}),
      fixture('empty-forest',{}, {},constant=4),
      fixture('disconnected',{'r':row([0,0],root=0),'s':row([1,1],root=1)},{'j':term('r',[-1,1],-2),'k':term('r',[-1,1],3),'h':term('s',[0,2],-1),'i':term('s',[-1,1],4)}),
    ]
    results=[];queries=0;slope_checks=0
    for raw in fixtures:
        T=Tree(raw);record=dict(input=raw,feasible=T.feasible,vertex_trials=T.trials,vertices=T.vtx,original_coordinate_ids=T.ids,rows=T.A,rhs=T.rhs,objective=T.cost,constant=T.c0,queries=[])
        # Explicit uncancelled occurrence ledger, including repeats and zeros.
        rawrows=[]
        for i,a in enumerate(T.A):
            entries=[(k,0) for k in T.ids]
            for k,c in zip(T.ids,a):
                if c:entries.extend([(k,c+2),(k,-2)])
            totals={k:sum(frac(c) for j,c in entries if j==k) for k in T.ids}
            assert [totals[k] for k in T.ids]==a
            rawrows.append(dict(id='row:'+list(T.rows)[i],entries=entries,rhs=T.rhs[i]))
        record['uncancelled_original_rows']=rawrows
        record['uncancelled_objective']=[(k,c+1) for k,c in zip(T.ids,T.cost)]+[(k,-1) for k in T.ids]+[(k,0) for k in T.ids]
        if T.feasible:
            for rr in rawrows:assert sum(frac(c)*T.a[T.ids.index(k)] for k,c in rr['entries'])==rr['rhs']
            assert T.c0+sum(frac(c)*T.a[T.ids.index(k)] for k,c in record['uncancelled_objective'])==T.b
            record.update(anchor=T.a,optimum=T.b,projection=T.proj,hulls=T.hulls,pushed_prices=T.sig,kappa=T.kappa)
            for k,h in T.hulls.items():
                for (x,v),(y,w) in zip(h,h[1:]):
                    s=(w-v)/(y-x)
                    for t,d in [(x,'+'),((x+y)/2,'+'),((x+y)/2,'-'),(y,'-')]:assert T.derivative(k,t,d)==s;slope_checks+=1
                lo,hi=T.proj[k]
                for t in sorted({lo,hi,(lo+hi)/2,*[x for x,y in h]}):
                    for K in [1,2,3,5]:
                        truth=T.truth(k,t)
                        for U in [truth-1,truth,truth+1,T.b-1]:
                            for adaptive in [False,True]:
                                q=T.query(k,t,K,U,adaptive);record['queries'].append(dict(id=k,t=t,K=K,U=U,adaptive=adaptive,result=q));queries+=1
                assert T.query(k,lo-1,1)['status']=='TARGET EMPTY'
        results.append(record)
    T=Tree(fixtures[0]);eq=[]
    for K in [1,2,4,8,16,32]:
        q=T.query('x',1,K,2,True);assert q['status']=='UNRESOLVED';eq.append(dict(K=K,result=q))
    # A cutoff resolved by the first cell avoids all remaining authorized refinements.
    early=T.query('x',1,100,4,True);uniform=T.query('x',1,100,4)
    assert early['cells']==1 and early['quantity_scans']<uniform['quantity_scans']
    failures=[]
    for args in [('r',1,0),('r',1,True),('r',1,'2'),('missing',0,1),('r',float('nan'),1)]:
        try:T.query(*args);raise AssertionError('validation escaped')
        except ValueError as e:failures.append(dict(input=repr(args),status=str(e)))
    bad=fixtures[0]|{'extra_rows':['x<=0']}
    try:Tree(bad);raise AssertionError('extra row admitted')
    except ValueError as e:failures.append(dict(input='complete extra row',status=str(e)))
    output=dict(scope='new bounded exact fixtures only; no native speed measurement',fixtures=results,query_count=queries,derivative_comparisons=slope_checks,nondyadic_equality=eq,early_cutoff=dict(adaptive=early,uniform=uniform),refusals=failures)
    def clean(x):
        if isinstance(x,Q):return str(x)
        if isinstance(x,dict):return {k:clean(v) for k,v in x.items()}
        if isinstance(x,(list,tuple)):return [clean(v) for v in x]
        return x
    (P/'checks/results.json').write_text(json.dumps(clean(output),indent=2)+'\n')
    print(json.dumps(dict(fixtures=len(fixtures),queries=queries,derivative_comparisons=slope_checks,refusals=len(failures),all_pass=True,early_cutoff_scans=[early['quantity_scans'],uniform['quantity_scans']]),indent=2))
if __name__=='__main__':main()
