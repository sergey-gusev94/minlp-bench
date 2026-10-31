"""Pure exact combinatorial prototype. No I/O, numerical solver or source import."""
from collections import deque
from fractions import Fraction as Q
from math import lcm


def rational(x):
    if type(x) not in (int,Q):raise TypeError('exact Fraction/int required')
    return Q(x)


def normalize(data):
    names={'r','v','c','s0','s1','linear','weights','leaf_square','pairs','orders'}
    if set(data)-names:raise ValueError('unknown input field')
    out={k:rational(data[k]) for k in ['r','v','c','s0','s1']}
    out['linear']=list(map(rational,data['linear']));n=len(out['linear'])
    out['weights']=list(map(rational,data['weights']))
    out['leaf_square']=list(map(rational,data.get('leaf_square',[0]*n)))
    if len(out['weights'])!=n or len(out['leaf_square'])!=n:raise ValueError('leaf array lengths')
    if any(w<0 for w in out['weights']):raise ValueError('negative weight')
    if any(d>0 for d in out['leaf_square']):raise ValueError('positive leaf own square')
    pairs={}
    for i,j,c in data.get('pairs',[]):
        if type(i) is not int or type(j) is not int or not 0<=i<j<n:raise ValueError('ordered pair indices')
        c=rational(c)
        if c>0 or (i,j) in pairs:raise ValueError('positive or repeated leaf pair')
        if c:pairs[i,j]=c
    out['pairs']=[(i,j,c) for (i,j),c in sorted(pairs.items())]
    orders=set()
    for i,j in data.get('orders',[]):
        if type(i) is not int or type(j) is not int or not (0<=i<n and 0<=j<n):raise ValueError('order indices')
        if i!=j:orders.add((i,j))
    out['orders']=sorted(orders)
    return out


def leaf_model(data):
    a=[x+d for x,d in zip(data['linear'],data['leaf_square'])]
    pairs={(i,j):c for i,j,c in data['pairs']}
    C=abs(data['r'])+abs(data['v'])+sum(map(abs,data['linear']))+sum(map(abs,data['leaf_square']))
    C+=sum(abs(c) for i,j,c in data['pairs'])+2*(abs(data['s0'])+abs(data['s1']))*sum(data['weights'])
    penalty=C+1 if data['orders'] else Q(0)
    for i,j in data['orders']:
        a[i]+=penalty;key=tuple(sorted((i,j)));pairs[key]=pairs.get(key,Q(0))-penalty
    return a,pairs,penalty


def F_value(a,pairs,S):
    return sum((a[i] for i in S),Q(0))+sum((c for (i,j),c in pairs.items() if i in S and j in S),Q(0))


def W_value(w,S):return sum((w[i] for i in S),Q(0))


def objective(data,x,S):
    W=W_value(data['weights'],S)
    return data['r']*x*x+data['v']*x+data['c']+sum((data['linear'][i]+data['leaf_square'][i] for i in S),Q(0))+sum((c for i,j,c in data['pairs'] if i in S and j in S),Q(0))-2*(data['s0']+data['s1']*x)*W


def maximal_cut(a,pairs,w,lam):
    n=len(a);source=n;sink=n+1;V=n+2;capacities={}
    unary=[x-lam*y for x,y in zip(a,w)]
    for (i,j),c in sorted(pairs.items()):
        assert c<=0
        if c:capacities[i,j]=-c;unary[i]+=c
    for i,t in enumerate(unary):
        if t>0:capacities[i,sink]=t
        elif t<0:capacities[source,i]=-t
    scale=1
    for c in capacities.values():scale=lcm(scale,c.denominator)
    cap={edge:int(c*scale) for edge,c in capacities.items()}
    residual={};adj=[set() for v in range(V)]
    for (u,v),c in cap.items():
        assert c>0 and (v,u) not in cap
        residual[u,v]=c;residual[v,u]=0;adj[u].add(v);adj[v].add(u)
    adj=[sorted(v) for v in adj];flowvalue=0;augmentations=0
    while True:
        parent={source:None};queue=deque([source])
        while queue and sink not in parent:
            u=queue.popleft()
            for v in adj[u]:
                if v not in parent and residual[u,v]>0:parent[v]=u;queue.append(v)
        if sink not in parent:break
        path=[];v=sink
        while v!=source:u=parent[v];path.append((u,v));v=u
        amount=min(residual[edge] for edge in path)
        for u,v in path:residual[u,v]-=amount;residual[v,u]+=amount
        flowvalue+=amount;augmentations+=1
    reaches_sink={sink};queue=deque([sink])
    while queue:
        v=queue.popleft()
        for u in adj[v]:
            if u not in reaches_sink and residual[u,v]>0:reaches_sink.add(u);queue.append(u)
    assert source not in reaches_sink
    source_side=set(range(V))-reaches_sink
    selected=frozenset(i for i in range(n) if i in source_side)
    cutvalue=sum(c for (u,v),c in cap.items() if u in source_side and v not in source_side)
    assert cutvalue==flowvalue
    offset=sum((u for u in unary if u<0),Q(0))
    assert F_value(a,pairs,selected)-lam*W_value(w,selected)==Q(flowvalue,scale)+offset
    trace={'lambda':lam,'selected':sorted(selected),'scale':scale,
       'arcs':[{'u':u,'v':v,'capacity':c,'flow':c-residual[u,v]} for (u,v),c in sorted(cap.items())],
       'flow_value':flowvalue,'source_side':sorted(source_side),'negative_unary_sum':offset,
       'augmentations':augmentations}
    return selected,trace


def scalar(a,b,c):
    out=[{'x':Q(0),'value':c},{'x':Q(1),'value':a+b+c}]
    if a>0:
        x=-b/(2*a)
        if 0<=x<=1:out.append({'x':x,'value':a*x*x+b*x+c})
    return out


def solve(raw):
    data=normalize(raw);a,pairs,penalty=leaf_model(data);w=data['weights'];n=len(w)
    queries=[];cache={};sets=[];nodes=[]
    def query(lam):
        if lam not in cache:
            selected,trace=maximal_cut(a,pairs,w,lam);cache[lam]=len(queries);queries.append(trace);sets.append(selected)
        return cache[lam]
    if n==0:mode='empty';chain=[frozenset()];root=None
    elif not any(w):mode='zero_weights';chain=[sets[query(Q(0))]];root=None
    elif data['s1']==0:mode='constant';chain=[sets[query(2*data['s0'])]];root=None
    else:
        mode='interval';alpha,beta=sorted([2*data['s0'],2*(data['s0']+data['s1'])])
        first,last=query(alpha),query(beta);stack=[(first,last,None,None)];root=0
        while stack:
            left,right,parent,side=stack.pop();index=len(nodes)
            node={'a_query':left,'b_query':right};nodes.append(node)
            if parent is not None:nodes[parent][side]=index
            A,B=sets[left],sets[right];pa,pb=queries[left]['lambda'],queries[right]['lambda']
            assert A<=B
            if A==B:node['kind']='same';continue
            wa,wb=W_value(w,A),W_value(w,B);assert wa<wb
            gamma=(F_value(a,pairs,B)-F_value(a,pairs,A))/(wb-wa)
            assert pa<gamma<=pb
            middle=query(gamma);C=sets[middle];node['gamma_query']=middle
            if C==B:node['kind']='chord'
            else:
                assert A<C<B and wa<W_value(w,C)<wb
                assert F_value(a,pairs,C)-gamma*W_value(w,C)<F_value(a,pairs,A)-gamma*wa
                node['kind']='split'
                stack.append((middle,right,index,'right'));stack.append((left,middle,index,'left'))
        results={}
        for index in reversed(range(len(nodes))):
            node=nodes[index]
            if node['kind']=='same':results[index]=[sets[node['a_query']]]
            elif node['kind']=='chord':results[index]=[sets[node['a_query']],sets[node['b_query']]]
            else:
                L=results.pop(node['left']);R=results.pop(node['right']);assert L[-1]==R[0]
                results[index]=L[:-1]+R
        chain=results[0]
    assert len(chain)<=n+1
    assert len(queries)<=(2*n+1 if n else 0)
    quadratics=[];choices=[]
    for S in chain:
        W=W_value(w,S);b=data['v']-2*data['s1']*W;c=data['c']+F_value(a,pairs,S)-2*data['s0']*W
        candidates=scalar(data['r'],b,c)
        quadratics.append({'selected':sorted(S),'r':data['r'],'b':b,'c':c,'candidates':candidates})
        for candidate in candidates:choices.append((candidate['value'],candidate['x'],tuple(sorted(S))))
    value,x,selected=min(choices);S=frozenset(selected)
    assert all(i not in S or j in S for i,j in data['orders'])
    assert objective(data,x,S)==value
    return {'model':data,'penalty':penalty,'mode':mode,'queries':queries,'nodes':nodes,'root':root,
       'chain':[sorted(S) for S in chain],'quadratics':quadratics,
       'minimum':value,'x':x,'selected':sorted(S),'mincut_calls':len(queries),
       'scope':'Exact one-core submodular optimization; no generic SDP/SOS Gram or ordinary full moment-hull assertion.'}


def jsonable(value):
    if isinstance(value,Q):return str(value)
    if isinstance(value,dict):return {k:jsonable(v) for k,v in value.items()}
    if isinstance(value,(tuple,list)):return [jsonable(v) for v in value]
    return value
