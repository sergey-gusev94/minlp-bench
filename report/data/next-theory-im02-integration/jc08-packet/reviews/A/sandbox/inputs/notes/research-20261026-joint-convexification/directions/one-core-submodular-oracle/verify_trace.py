"""Literal certificate verifier; imports no oracle/checker or scientific source."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

O=Path('/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/one-core-submodular-oracle')
assert O.resolve()==O and Path(__file__).resolve().parent==O
checks=0

def check(value):
    global checks
    assert value
    checks+=1

def unique(pairs):
    out={}
    for k,v in pairs:check(k not in out);out[k]=v
    return out

def forbidden(value):raise AssertionError('inexact JSON number')

def q(value):
    check(type(value) is str);number=Q(value);check(str(number)==value);return number

def model(raw):
    check(set(raw)=={'r','v','c','s0','s1','linear','weights','leaf_square','pairs','orders'})
    out={key:q(raw[key]) for key in ['r','v','c','s0','s1']}
    for key in ['linear','weights','leaf_square']:out[key]=list(map(q,raw[key]))
    n=len(out['linear']);check(len(out['weights'])==len(out['leaf_square'])==n)
    check(all(w>=0 for w in out['weights']) and all(d<=0 for d in out['leaf_square']))
    out['pairs']=[];seen=set()
    for i,j,c in raw['pairs']:
        check(type(i) is int and type(j) is int and 0<=i<j<n and (i,j) not in seen)
        c=q(c);check(c<0);seen.add((i,j));out['pairs'].append((i,j,c))
    check(out['pairs']==sorted(out['pairs']))
    out['orders']=[tuple(e) for e in raw['orders']]
    check(out['orders']==sorted(set(out['orders'])))
    check(all(type(i) is int and type(j) is int and 0<=i<n and 0<=j<n and i!=j for i,j in out['orders']))
    return out

def leaf_data(data):
    a=[x+d for x,d in zip(data['linear'],data['leaf_square'])];edges={(i,j):c for i,j,c in data['pairs']}
    C=abs(data['r'])+abs(data['v'])+sum(map(abs,data['linear']))+sum(map(abs,data['leaf_square']))+sum(abs(c) for i,j,c in data['pairs'])+2*(abs(data['s0'])+abs(data['s1']))*sum(data['weights'])
    M=C+1 if data['orders'] else Q(0)
    for i,j in data['orders']:a[i]+=M;key=tuple(sorted((i,j)));edges[key]=edges.get(key,Q(0))-M
    return a,edges,M

def F(a,edges,S):return sum((a[i] for i in S),Q(0))+sum((c for (i,j),c in edges.items() if i in S and j in S),Q(0))
def W(w,S):return sum((w[i] for i in S),Q(0))

def subset(raw,n):
    check(type(raw) is list and raw==sorted(set(raw)))
    check(all(type(i) is int and 0<=i<n for i in raw));return frozenset(raw)

def query(record,a,edges,w):
    n=len(a);source=n;sink=n+1;V=n+2
    check(set(record)=={'lambda','selected','scale','arcs','flow_value','source_side','negative_unary_sum','augmentations'})
    lam=q(record['lambda']);scale=record['scale'];check(type(scale) is int and scale>0)
    unary=[a[i]-lam*w[i] for i in range(n)];caps={}
    for (i,j),c in edges.items():caps[i,j]=-c;unary[i]+=c
    for i,value in enumerate(unary):
        if value>0:caps[i,sink]=value
        elif value<0:caps[source,i]=-value
    actual={};flow={}
    for row in record['arcs']:
        check(set(row)=={'u','v','capacity','flow'})
        u,v,capacity,f=(row[k] for k in ['u','v','capacity','flow'])
        check(all(type(x) is int for x in [u,v,capacity,f]) and (u,v) not in actual)
        check(capacity>0 and 0<=f<=capacity);actual[u,v]=capacity;flow[u,v]=f
    check(set(actual)==set(caps))
    for edge,capacity in caps.items():check(capacity*scale==actual[edge])
    divergence=[0]*V;residual={}
    for (u,v),capacity in actual.items():
        check((v,u) not in actual)
        divergence[u]+=flow[u,v];divergence[v]-=flow[u,v]
        residual[u,v]=capacity-flow[u,v];residual[v,u]=flow[u,v]
    value=record['flow_value'];check(type(value) is int and value>=0)
    check(divergence[source]==value and divergence[sink]==-value and all(divergence[i]==0 for i in range(n)))
    reach={sink};todo=[sink]
    incoming=defaultdict(list)
    for (u,v),capacity in residual.items():
        if capacity>0:incoming[v].append(u)
    while todo:
        v=todo.pop()
        for u in incoming[v]:
            if u not in reach:reach.add(u);todo.append(u)
    check(source not in reach)
    side=set(range(V))-reach
    check(record['source_side']==sorted(side))
    cut=sum(capacity for (u,v),capacity in actual.items() if u in side and v not in side)
    check(cut==value)
    S=subset(record['selected'],n);check(S==side&set(range(n)))
    offset=sum((value for value in unary if value<0),Q(0));check(q(record['negative_unary_sum'])==offset)
    check(F(a,edges,S)-lam*W(w,S)==Q(cut,scale)+offset)
    check(type(record['augmentations']) is int and 0<=record['augmentations']<=2*V*(len(caps)+1))
    return lam,S,len(actual)

def candidates(r,b,c):
    answer=[(Q(0),c),(Q(1),r+b+c)]
    if r>0:
        x=-b/(2*r)
        if 0<=x<=1:answer.append((x,r*x*x+b*x+c))
    return answer

def original_value(data,S,x):
    return data['r']*x*x+data['v']*x+data['c']+sum((data['linear'][i]+data['leaf_square'][i] for i in S),Q(0))+sum((c for i,j,c in data['pairs'] if i in S and j in S),Q(0))-2*(data['s0']+data['s1']*x)*W(data['weights'],S)

def verify(answer):
    check(set(answer)=={'model','penalty','mode','queries','nodes','root','chain','quadratics','minimum','x','selected','mincut_calls','scope'})
    data=model(answer['model']);n=len(data['linear']);a,edges,M=leaf_data(data);w=data['weights']
    check(q(answer['penalty'])==M)
    queries=[query(row,a,edges,w) for row in answer['queries']]
    check(len(set(lam for lam,S,arcs in queries))==len(queries))
    check(answer['mincut_calls']==len(queries)<=(2*n+1 if n else 0))
    nodes=answer['nodes'];used=set();computed={}
    mode=answer['mode']
    if mode=='empty':check(n==0 and not queries and not nodes and answer['root'] is None);chain=[frozenset()]
    elif mode in ('constant','zero_weights'):
        check(n>0 and len(queries)==1 and not nodes and answer['root'] is None)
        if mode=='zero_weights':check(not any(w) and queries[0][0]==0)
        else:check(any(w) and data['s1']==0 and queries[0][0]==2*data['s0'])
        chain=[queries[0][1]];used={0}
    else:
        check(mode=='interval' and n>0 and any(w) and data['s1']!=0 and answer['root']==0 and nodes)
        alpha,beta=sorted([2*data['s0'],2*(data['s0']+data['s1'])])
        check(queries[0][0]==alpha and queries[1][0]==beta)
        check(nodes[0]['a_query']==0 and nodes[0]['b_query']==1)
        parent_counts=[0]*len(nodes)
        for index,node in enumerate(nodes):
            left,right=node['a_query'],node['b_query'];check(type(left) is int and type(right) is int and 0<=left<len(queries) and 0<=right<len(queries));used|={left,right}
            pa,A,_=queries[left];pb,B,_=queries[right];check(pa<pb and A<=B)
            kind=node['kind']
            if kind=='same':check(set(node)=={'a_query','b_query','kind'} and A==B);continue
            check(A<B and W(w,A)<W(w,B))
            middle=node['gamma_query'];check(type(middle) is int and 0<=middle<len(queries));used.add(middle)
            gamma,C,_=queries[middle];check(pa<gamma<=pb)
            check(gamma==(F(a,edges,B)-F(a,edges,A))/(W(w,B)-W(w,A)))
            if kind=='chord':check(set(node)=={'a_query','b_query','gamma_query','kind'} and C==B)
            else:
                check(kind=='split' and set(node)=={'a_query','b_query','gamma_query','kind','left','right'})
                check(A<C<B and W(w,A)<W(w,C)<W(w,B))
                check(F(a,edges,C)-gamma*W(w,C)<F(a,edges,A)-gamma*W(w,A))
                for side,expected in [('left',(left,middle)),('right',(middle,right))]:
                    child=node[side];check(type(child) is int and index<child<len(nodes));parent_counts[child]+=1
                    check((nodes[child]['a_query'],nodes[child]['b_query'])==expected)
        check(parent_counts[0]==0 and all(x==1 for x in parent_counts[1:]))
        for index in reversed(range(len(nodes))):
            node=nodes[index]
            if node['kind']=='same':computed[index]=[queries[node['a_query']][1]]
            elif node['kind']=='chord':computed[index]=[queries[node['a_query']][1],queries[node['b_query']][1]]
            else:
                L,R=computed.pop(node['left']),computed.pop(node['right']);check(L[-1]==R[0]);computed[index]=L[:-1]+R
        chain=computed[0]
    check(used==set(range(len(queries))))
    check([sorted(S) for S in chain]==answer['chain'] and len(chain)<=n+1)
    check(len(answer['quadratics'])==len(chain));choices=[]
    for S,row in zip(chain,answer['quadratics']):
        check(set(row)=={'selected','r','b','c','candidates'} and subset(row['selected'],n)==S)
        r=data['r'];b=data['v']-2*data['s1']*W(w,S);c=data['c']+F(a,edges,S)-2*data['s0']*W(w,S)
        check(q(row['r'])==r and q(row['b'])==b and q(row['c'])==c)
        saved=[]
        for item in row['candidates']:check(set(item)=={'x','value'});saved.append((q(item['x']),q(item['value'])))
        check(saved==candidates(r,b,c))
        choices.extend((value,x,tuple(sorted(S))) for x,value in saved)
    best=min(choices);S=subset(answer['selected'],n);x=q(answer['x']);minimum=q(answer['minimum'])
    check((minimum,x,tuple(sorted(S)))==best)
    check(all(i not in S or j in S for i,j in data['orders']) and original_value(data,S,x)==minimum)
    # Independent exhaustive Boolean/scalar ground truth for these SMALL fixtures.
    truth=[]
    for bits in product([0,1],repeat=n):
        T=frozenset(i for i,b in enumerate(bits) if b)
        if any(i in T and j not in T for i,j in data['orders']):continue
        r=data['r'];b=data['v']-2*data['s1']*W(w,T);c=original_value(data,T,Q(0))
        truth.extend(value for x,value in candidates(r,b,c))
    check(min(truth)==minimum)
    return len(queries),sum(arcs for lam,S,arcs in queries),len(nodes),len(chain)


def main():
    data=json.loads((O/'trace-certificate.json').read_text(),object_pairs_hook=unique,parse_float=forbidden,parse_constant=forbidden)
    check(set(data)=={'scope','records'})
    cuts=arcs=nodes=quadratics=0
    for record in data['records']:
        check(set(record)=={'name','answer','brute_minimum'})
        counts=verify(record['answer']);cuts+=counts[0];arcs+=counts[1];nodes+=counts[2];quadratics+=counts[3]
        check(q(record['brute_minimum'])==q(record['answer']['minimum']))
    result={'status':'PASS','assertions':checks,'fixtures':len(data['records']),'maxflow_cut_certificates':cuts,
       'original_arc_capacity_flow_entries':arcs,'chord_nodes':nodes,'scalar_quadratics':quadratics,
       'scope':'Literal exact verification, no constructor/oracle import or maxflow re-execution; author evidence zero OTHER votes.'}
    p=(O/'literal-verification-results.json').resolve();check(p.parent==O)
    p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':main()
