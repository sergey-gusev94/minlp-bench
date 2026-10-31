"""Reviewer B NEW bounded exact checks. The only imported topic code is a
review-owned copy of this task's NEW checker, never captured scientific code.
Reference vertices and binary endpoint routines below are independently written.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json,random
import exact_profiles as candidate
P=Path(__file__).resolve().parent
R=random.Random(20931030)

def make(shape,index):
    vertices=['s','t'];nodes=[];arcs=[];witness={}
    def descend(node,s,t):
        i=len(nodes);nodes.append(None)
        if node=='e':
            e='e'+str(len(arcs));x=F(R.randrange(-6,7),3);a=x-F(R.randrange(0,5),2);b=x+F(R.randrange(0,5),3)
            tail,head=(s,t) if R.randrange(2) else (t,s)
            c=F(0) if index%4==0 else F(R.randrange(-9,10),7)
            arcs.append({'id':e,'tail':tail,'head':head,'lo':str(a),'hi':str(b),'cost':str(c)});witness[e]=x;nodes[i]=['L',e]
        elif node[0]=='P':
            l=descend(node[1],s,t);r=descend(node[2],s,t);nodes[i]=['P',l,r]
        else:
            j='j'+str(len(vertices));vertices.append(j)
            l=descend(node[1],s,j);r=descend(node[2],j,t);nodes[i]=['S',l,r,j]
        return i
    descend(shape,'s','t');balance={v:F(0) for v in vertices}
    for a in arcs:balance[a['tail']]+=witness[a['id']];balance[a['head']]-=witness[a['id']]
    rows=[]
    for v in vertices:
        terms=[]
        for a in arcs:
            n=int(a['tail']==v)-int(a['head']==v)
            if n:
                # Deliberate repeated and cancelled raw terms, all retained.
                terms.extend([[a['id'],str(F(n,2))],[a['id'],str(F(n,2))],[a['id'],'5/7'],[a['id'],'-5/7']])
        rows.append({'vertex':v,'rhs':str(balance[v]),'terms':terms})
    return {'name':'B-'+str(index),'vertices':vertices,'arcs':arcs,'balance':{v:str(x) for v,x in balance.items()},'c0':str(F(index-5,11)),'root':[0,'s','t'],'nodes':nodes,'rows':rows,'column_map':{a['id']:i for i,a in enumerate(arcs)}}

# Solve a square exact linear system; independent from candidate.linear_solve.
def square(rows):
    n=len(rows);a=[list(coefs)+[rhs] for coefs,rhs in rows]
    for col in range(n):
        k=next((j for j in range(col,n) if a[j][col]!=0),None)
        if k is None:return None
        a[col],a[k]=a[k],a[col]
        for j in range(col+1,n):
            factor=a[j][col]/a[col][col]
            for z in range(col,n+1):a[j][z]-=factor*a[col][z]
    ans=[F(0)]*n
    for j in range(n-1,-1,-1):ans[j]=(a[j][n]-sum(a[j][k]*ans[k] for k in range(j+1,n)))/a[j][j]
    return ans

def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))

def direct_vertices(model,fix=None,U=None):
    arcs=model['arcs'];n=len(arcs);eq=[];extras=[];ids={a['id']:j for j,a in enumerate(arcs)}
    # For a connected ordinary graph, every vertex row except one has rank |V|-1.
    for v in model['vertices']:
        if v==model['root'][2]:continue
        eq.append(([F(int(a['tail']==v)-int(a['head']==v)) for a in arcs],F(model['balance'][v])))
    for j,a in enumerate(arcs):
        row=[F(int(k==j)) for k in range(n)]
        extras.extend([(row,F(a['lo'])),(row,F(a['hi']))])
    for e,t in (fix or {}).items():extras.append(([F(int(k==ids[e])) for k in range(n)],t))
    if U is not None:extras.append(([F(a['cost']) for a in arcs],U-F(model['c0'])))
    out=[]
    for chosen in combinations(extras,n-len(eq)):
        x=square(eq+list(chosen))
        if x is None:continue
        if any(not F(a['lo'])<=x[j]<=F(a['hi']) for j,a in enumerate(arcs)):continue
        if any(x[ids[e]]!=t for e,t in (fix or {}).items()):continue
        if U is not None and F(model['c0'])+dot([F(a['cost']) for a in arcs],x)>U:continue
        out.append(x)
    return out

def cost(model,x):return F(model['c0'])+dot([F(a['cost']) for a in model['arcs']],x)

def replay_all(model,flow,fix,value,U=None):
    assert set(flow)==set(model['column_map'])
    for a in model['arcs']:assert F(a['lo'])<=flow[a['id']]<=F(a['hi'])
    for row in model['rows']:assert sum((F(c)*flow[e] for e,c in row['terms']),F(0))==F(row['rhs'])
    assert F(model['c0'])+sum((F(a['cost'])*flow[a['id']] for a in model['arcs']),F(0))==value
    for e,t in fix.items():assert flow[e]==t
    if U is not None:assert value<=U

def binary_ends(p,U):
    # Independently implement T3's indexed searches. Setup scans the fixed table.
    minimum=min(p.y)
    if U<minimum:return None
    first=p.y.index(minimum);last=len(p.y)-1-p.y[::-1].index(minimum)
    if p.y[0]<=U:left=p.lo
    else:
        low,high=0,first
        while low<high:
            mid=(low+high)//2
            if p.y[mid]<=U:high=mid
            else:low=mid+1
        k=low;assert k>0 and p.seg[k-1][1]<0
        left=p.x[k-1]+(U-p.y[k-1])/p.seg[k-1][1]
    if p.y[-1]<=U:right=p.hi
    else:
        low,high=last,len(p.y)-1
        while low<high:
            mid=(low+high+1)//2
            if p.y[mid]<=U:low=mid
            else:high=mid-1
        k=low;assert k<len(p.seg) and p.seg[k][1]>0
        right=p.x[k]+(U-p.y[k])/p.seg[k][1]
    return left,right

shapes=['e',('S','e','e'),('P','e','e'),('P',('S','e','e'),'e'),('S',('P','e','e'),('P','e','e')),('P',('S','e',('P','e','e')),('S','e','e'))]
models=[make(shapes[i%len(shapes)],i) for i in range(12)]
(P/'independent-inputs.json').write_text(json.dumps(models,indent=2)+'\n')
checks=0;witnesses=0;end_checks=0;group_checks=0;ledger=[]
for model in models:
    q,root,at=candidate.engine(model);record={'name':model['name'],'arcs':len(model['arcs']),'profiles':{}}
    for e,p in q.items():
        coords=sorted(set(p.x+[(a+b)/2 for a,b in zip(p.x,p.x[1:])]))
        for t in coords:
            original=direct_vertices(model,{e:t});assert original
            value=min(cost(model,x) for x in original);assert p.val(t)==value
            replay_all(model,p.sample(t),{e:t},value);checks+=1;witnesses+=1
        cuts=sorted(set([min(p.y)-1,min(p.y),(min(p.y)+max(p.y))/2,max(p.y)+1]+p.y))
        for U in cuts:
            verts=direct_vertices(model,U=U);j=model['column_map'][e]
            expected=(min(x[j] for x in verts),max(x[j] for x in verts)) if verts else None
            assert binary_ends(p,U)==expected==p.endpoints(U);end_checks+=1
            if expected:
                for t in expected:replay_all(model,p.sample(t),{e:t},p.val(t),U);witnesses+=1
        assert len(p.seg)<=len(model['arcs'])
        record['profiles'][e]={'knots':list(zip(p.x,p.y)),'coordinates':coords,'cutoffs':cuts}
    # Request one joint rational group from the independent original model.
    fix={e:(p.lo+p.hi)/2 for e,p in list(q.items())[:2]};verts=direct_vertices(model,fix)
    try:
        _,restricted,at=candidate.engine(model,fix)
        assert verts
        value=restricted.val(at)+F(model['c0']);assert value==min(cost(model,x) for x in verts)
        replay_all(model,restricted.sample(at),fix,value);witnesses+=1;record['group']='FINITE'
    except candidate.Refusal as exc:
        assert str(exc)=='TARGET EMPTY' and not verts;record['group']='TARGET EMPTY'
    group_checks+=1;ledger.append(record)
result={'status':'PASS','seed':20931030,'models':len(models),'max_arcs':max(len(m['arcs']) for m in models),'scalar_value_comparisons':checks,'binary_endpoint_comparisons':end_checks,'joint_group_comparisons':group_checks,'full_raw_row_witness_replays':witnesses,'ledger':ledger,'limitations':'Deterministic bounded exact-math fixtures; candidate code is the NEW current-task checker copied into this review. No native/archived execution, timing or production-parser claim.'}
(P/'independent-results.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['ledger','limitations']}))
