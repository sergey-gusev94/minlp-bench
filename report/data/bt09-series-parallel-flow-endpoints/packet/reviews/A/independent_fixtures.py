"""Reviewer A's bounded independent rational TTSP fixtures and vertex oracle.
Imports only the newly authored candidate checker copy. No archived or native code.
The reference enumerates every free/lower/upper box pattern (plus cutoff face),
then solves the original equations with its own fraction elimination.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,random,sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'new-checks-copy'))
from exact_profiles import engine,Refusal
out=Path(__file__).resolve().parent
rng=random.Random(91031)

def solve(equations,n):
    basis={}
    for coeff,rhs in equations:
        v=list(coeff)+[rhs]
        for pivot,b in sorted(basis.items()):
            if v[pivot]:
                scale=v[pivot];v=[a-scale*c for a,c in zip(v,b)]
        pivot=next((i for i,x in enumerate(v[:-1]) if x),None)
        if pivot is None:
            if v[-1]:return None
        else:
            scale=v[pivot];basis[pivot]=[a/scale for a in v]
    if len(basis)!=n:return None
    result=[F(0)]*n
    for pivot,b in sorted(basis.items(),reverse=True):
        result[pivot]=b[-1]-sum(b[j]*result[j] for j in range(pivot+1,n))
    return result

def reference(raw,targets=None,U=None):
    arcs=raw['arcs'];n=len(arcs);eq=[]
    for v in raw['vertices']:
        eq.append(([F((a['tail']==v)-(a['head']==v)) for a in arcs],F(raw['balance'][v])))
    for e,t in (targets or {}).items():eq.append(([F(a['id']==e) for a in arcs],t))
    cost=[F(a['cost']) for a in arcs];base=F(raw['c0']);ans=set()
    for modes in product([0,1,2],repeat=n):
        rows=list(eq)
        for i,mode in enumerate(modes):
            if mode:rows.append(([F(j==i) for j in range(n)],F(arcs[i]['lo' if mode==1 else 'hi'])))
        for oncut in ([False,True] if U is not None else [False]):
            test=rows+([(cost,U-base)] if oncut else [])
            x=solve(test,n)
            if x is None or not all(F(a['lo'])<=v<=F(a['hi']) for a,v in zip(arcs,x)):continue
            if U is not None and base+sum(c*v for c,v in zip(cost,x))>U:continue
            ans.add(tuple(x))
    return sorted(ans)

def make(k,trial):
    nodes=[];arcs=[];verts=['s','t'];jcount=0
    def grow(m,s,t):
        nonlocal jcount
        idx=len(nodes);nodes.append(None)
        if m==1:
            name='e'+str(len(arcs));sign=rng.choice([-1,1]);center=F(rng.randint(-3,3),rng.choice([1,2,3]));lo=center-F(rng.randint(0,4),3);hi=center+F(rng.randint(0,4),2)
            a={'id':name,'tail':s if sign==1 else t,'head':t if sign==1 else s,'lo':str(lo),'hi':str(hi),'cost':str(F(rng.randint(-4,4),rng.choice([1,2,5])))}
            arcs.append((a,center));nodes[idx]=['L',name]
        else:
            left=rng.randint(1,m-1)
            if rng.choice([False,True]):
                j='j'+str(jcount);jcount+=1;verts.append(j);li=grow(left,s,j);ri=grow(m-left,j,t);nodes[idx]=['S',li,ri,j]
            else:
                li=grow(left,s,t);ri=grow(m-left,s,t);nodes[idx]=['P',li,ri]
        return idx
    grow(k,'s','t');balances={v:F(0) for v in verts}
    for a,center in arcs:balances[a['tail']]+=center;balances[a['head']]-=center
    aa=[a for a,c in arcs]
    rows=[{'vertex':v,'rhs':str(balances[v]),'terms':[[a['id'],str((a['tail']==v)-(a['head']==v))] for a in aa]} for v in verts]
    # Explicit raw zeros plus cancelling repetitions exercise whole-row aggregation.
    for row in rows:row['terms'] += [[aa[0]['id'],'7/13'],[aa[0]['id'],'-7/13']]
    return {'name':f'independent-k{k}-trial{trial}','vertices':verts,'arcs':aa,'balance':{v:str(balances[v]) for v in verts},'c0':str(F(rng.randint(-4,4),7)),'root':[0,'s','t'],'nodes':nodes,'rows':rows,'column_map':{a['id']:i for i,a in enumerate(aa)}}

def objective(raw,x):return F(raw['c0'])+sum(F(a['cost'])*v for a,v in zip(raw['arcs'],x))
def replay(raw,x,targets,U,value):
    assert set(x)==set(raw['column_map'])
    for a in raw['arcs']:assert F(a['lo'])<=x[a['id']]<=F(a['hi'])
    for v in raw['vertices']:assert sum(F((a['tail']==v)-(a['head']==v))*x[a['id']] for a in raw['arcs'])==F(raw['balance'][v])
    val=F(raw['c0'])+sum(F(a['cost'])*x[a['id']] for a in raw['arcs']);assert val==value
    for e,t in (targets or {}).items():assert x[e]==t
    if U is not None:assert val<=U

cases=[make(k,i) for k in [1,2,3,4,5] for i in range(3)]
(out/'independent-inputs.json').write_text(json.dumps(cases,indent=2)+'\n')
counts={'models':len(cases),'conditional_values':0,'cutoff_endpoints':0,'group_values':0,'replays':0};details=[]
for raw in cases:
    q,root,xroot=engine(raw)
    summary={'name':raw['name'],'arcs':len(raw['arcs']),'segments':{e:len(p.seg) for e,p in q.items()}}
    assert all(len(p.seg)<=len(raw['arcs']) for p in q.values())
    for i,a in enumerate(raw['arcs']):
        e=a['id'];p=q[e]
        points=set(p.x)
        for lo,hi in zip(p.x,p.x[1:]):points.update(lo+(hi-lo)*F(j,4) for j in [1,2,3])
        for t in sorted(points):
            verts=reference(raw,{e:t});assert verts
            val=min(objective(raw,x) for x in verts);assert p.val(t)==val
            replay(raw,p.sample(t),{e:t},None,val);counts['conditional_values']+=1;counts['replays']+=1
        levels=set(p.y+[min(p.y)-1,max(p.y)+1,(min(p.y)+max(p.y))/2])
        for U in sorted(levels):
            vv=reference(raw,U=U);expected=(min(x[i] for x in vv),max(x[i] for x in vv)) if vv else None
            assert p.endpoints(U)==expected;counts['cutoff_endpoints']+=1
            if expected:
                for t in expected:replay(raw,p.sample(t),{e:t},U,p.val(t));counts['replays']+=1
    targets={e:(p.lo+p.hi)/2 for e,p in list(q.items())[:2]};vv=reference(raw,targets)
    try:
        _,fp,x=engine(raw,targets);assert vv;val=fp.val(x)+F(raw['c0']);assert val==min(objective(raw,v) for v in vv)
        replay(raw,fp.sample(x),targets,None,val);counts['replays']+=1
    except Refusal as err:assert str(err)=='TARGET EMPTY' and not vv
    counts['group_values']+=1;details.append(summary)
result={'status':'PASS','seed':91031,'counts':counts,'models':details,'scope':'15 independently generated full-map models, 1–5 arcs; exact rational source data and raw zero/cancelling row terms; independent 3^m box-mode vertex oracle; no native performance statement'}
(out/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
