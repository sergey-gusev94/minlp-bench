"""Exact standalone verification of the six-variable combined-baseline gap.

Standard library only. Reads frozen input hashes, imports no author/reviewer
module, calls no solver, and writes only beside this file. This is an author
check, not an independent review. Completeness is proved in note.md.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib,json

HERE=Path(__file__).resolve().parent
Q=(-4,-9,-2,-10,9,-1)
EDGES=tuple((i,i+1) for i in range(5))
LINEAR=(89,218,164,0,0,70)
COEFF=(-382,-715,-1000,1000,-134)
BOUND=F(479,10)
B=((52,220,4,4,88),(220,1632,880,16,16),(4,880,1632,880,16),
   (4,16,880,1632,880),(88,16,16,880,832))
# Columns correspond to original negative coordinates 3,5,0,1,2.
V=((0,0,F(9,13),0,0),(0,0,0,F(1,2),0),(0,0,0,0,F(9,11)),
   (F(9,19),0,0,0,0),(F(10,19),F(1,10),F(4,13),F(1,2),F(2,11)),
   (0,F(9,10),0,0,0))


def dot(a,b):return sum(x*y for x,y in zip(a,b))
def transpose(a):return list(map(list,zip(*a)))
def matmul(a,b):return [[dot(x,y) for y in transpose(b)] for x in a]
def det(a):
    a=[list(map(F,row)) for row in a];d=F(1)
    for j in range(len(a)):
        pivot=next((i for i in range(j,len(a)) if a[i][j]),None)
        if pivot is None:return F(0)
        if pivot!=j:a[pivot],a[j]=a[j],a[pivot];d=-d
        t=a[j][j];d*=t
        for i in range(j+1,len(a)):
            r=a[i][j]/t
            for k in range(j+1,len(a)):a[i][k]-=r*a[j][k]
    return d


def linear_value(u):return dot(LINEAR,u)
def value(u):return linear_value(u)+sum(c*u[i]*u[j] for c,(i,j) in zip(COEFF,EDGES))
def bilinear(u,v):return sum(c*(u[i]*v[j]+u[j]*v[i]) for c,(i,j) in zip(COEFF,EDGES))
def mix(v,w,t):return tuple((1-t)*a+t*b for a,b in zip(v,w))
def row_feasible(u):return min(u)>=0 and sum(u)==1 and dot(Q,u)==0


def vertex(i):
    assert i!=4
    u=[F(0)]*6;u[i]=F(9,9-Q[i]);u[4]=1-u[i]
    assert row_feasible(u)
    return tuple(u)


def generated_supports():
    ans={(i,) for i in range(6)};ans.update(combinations(range(6),2))
    for i,j in EDGES:
        for k in range(6):
            if k not in (i,j):ans.add(tuple(sorted((i,j,k))))
    for e,f in combinations(EDGES,2):
        if len(set(e+f))==4:ans.add(tuple(sorted(e+f)))
    return ans


def admissible(s):
    return not any(all(tuple(sorted(e)) not in EDGES for e in combinations(t,2))
                   for t in combinations(s,3))


def simplex_minimum(vs):
    points=list(vs);counts={'vertices':len(vs),'edge_stationary':0,'interior_stationary':0,'singular_triangles':0}
    for u,v in combinations(vs,2):
        d=tuple(b-a for a,b in zip(u,v));h=bilinear(d,d);g=dot(LINEAR,d)+bilinear(u,d)
        if h:
            t=-g/h
            if 0<t<1:points.append(mix(u,v,t));counts['edge_stationary']+=1
    if len(vs)==3:
        u,v,w=vs;d=tuple(b-a for a,b in zip(u,v));e=tuple(b-a for a,b in zip(u,w))
        a,b,c=bilinear(d,d),bilinear(d,e),bilinear(e,e)
        g,h=dot(LINEAR,d)+bilinear(u,d),dot(LINEAR,e)+bilinear(u,e)
        determinant=a*c-b*b
        if determinant:
            s,t=(-c*g+b*h)/determinant,(b*g-a*h)/determinant
            if s>=0 and t>=0 and s+t<=1:
                points.append(tuple(u[i]+s*d[i]+t*e[i] for i in range(6)));counts['interior_stationary']+=1
        else:counts['singular_triangles']+=1
    assert all(row_feasible(u) for u in points)
    best=min((value(u),u) for u in points)
    return best,counts,len(points)


def support_certificate():
    all_supports={s for k in range(1,7) for s in combinations(range(6),k) if admissible(s)}
    generated=generated_supports()
    assert generated==all_supports
    assert len(generated)==43 # unfiltered supports of the six-vertex path
    rows=[];best=None;total=0
    for s in sorted(generated):
        if 4 not in s or len(s)==1:continue
        vs=[vertex(i) for i in s if i!=4]
        assert 1<=len(vs)<=3
        local,counts,num=simplex_minimum(vs);total+=num
        rows.append({'support':s,'dimension':len(vs)-1,'minimum':str(local[0]),'argmin':list(map(str,local[1])),'candidates':num,'counts':counts})
        if best is None or local<best:best=local
    assert len(rows)==19 and total==55
    assert best[0]==F(27138359,566280)
    assert best[1]==(0,F(6989,25740),F(5881,15730),0,F(100403,283140),0)
    assert best[0]-BOUND==F(13547,566280)>0
    # Meaningful boundary/singular tests for the generic simplex routine.
    # These use actual row vertices; replace the objective locally and restore it.
    global LINEAR,COEFF
    old_linear,old_coeff=LINEAR,COEFF
    LINEAR=(7,)*6;COEFF=(0,)*5
    constant,cstats,_=simplex_minimum([vertex(0),vertex(1),vertex(2)])
    assert constant[0]==7 and cstats['singular_triangles']==1
    LINEAR=(0,)*6;COEFF=(-1,0,0,0,0)
    segment,_,_=simplex_minimum([vertex(0),vertex(1)])
    assert segment[0]==-F(9,104)
    LINEAR,COEFF=old_linear,old_coeff
    return {'global_minimum':str(best[0]),'attaining_atom':list(map(str,best[1])),
            'valid_cut_margin':str(best[0]-BOUND),'nonempty_supports':len(rows),'candidates':total,'slices':rows}


def baseline_certificate():
    minors=[det([row[:k] for row in B[:k]]) for k in range(1,6)]
    assert minors==[52,36464,20763136,5588111360,164259692544]
    assert all(t>0 for t in minors) and min(t for row in B for t in row)>0
    normalizer=sum(map(sum,B));assert normalizer==11788
    R=[[F(t,normalizer) for t in row] for row in B]
    for v in transpose(V):assert row_feasible(v)
    assert set(map(tuple,transpose(V)))=={vertex(i) for i in range(6) if i!=4}
    assert det([[V[i][j] for j in range(5)] for i in [3,5,0,1,2]])!=0
    X=matmul(matmul(V,R),transpose(V));x=list(map(sum,X))
    assert min(t for row in X for t in row)>0
    assert sum(x)==1 and dot(Q,x)==0
    assert all(dot(row,Q)==0 for row in X)
    # Check the displayed Shor congruence entry by entry.
    T=[list(map(F,[1]*6)),*[[F(i==j) for j in range(6)] for i in range(6)]]
    shor=matmul(matmul(T,X),transpose(T))
    assert shor==[[F(1),*x],*[[x[i],*X[i]] for i in range(6)]]
    # Full original-coordinate affine products have a nonnegative evaluation
    # by the proof in note.md. Also check every tight-bound coordinate factor.
    vertices=transpose(V);ub=[max(v[i] for v in vertices) for i in range(6)]
    slacks=[]
    for i in range(6):
        for j in range(6):
            slacks += [X[i][j],ub[i]*x[j]-X[i][j],ub[j]*x[i]-X[i][j],
                       ub[i]*ub[j]-ub[i]*x[j]-ub[j]*x[i]+X[i][j]]
    assert min(slacks)>=0
    z=[X[i][j] for i,j in EDGES]
    dd=[x[i]-2*sum(X[i][j] for j in range(6) if tuple(sorted((i,j))) in EDGES) for i in range(6)]
    assert min(dd)>0
    # The common vertex-pair certificate preserves *all* full X entries,
    # which is stronger than tying just the observed products and all means.
    pairweights=[];x_pair=[F(0)]*6;X_pair=[[F(0)]*6 for _ in range(6)]
    for a in range(5):
        for b in range(a,5):
            weight=R[a][b]*(1 if a==b else 2)
            va,vb=vertices[a],vertices[b];pairweights.append((a,b,weight))
            for i in range(6):
                x_pair[i]+=weight*(va[i]+vb[i])/2
                for j in range(6):X_pair[i][j]+=weight*(va[i]*vb[j]+vb[i]*va[j])/2
    assert sum(p[2] for p in pairweights)==1 and min(p[2] for p in pairweights)>0
    assert x_pair==x and X_pair==X
    evaluated=dot(LINEAR,x)+dot(COEFF,z)
    assert evaluated==F(13876219223,292563425)
    assert BOUND-evaluated==F(275137669,585126850)>0
    # The source fan separator certifies that this R itself is not CP.
    fan=((1,-1,1,0,0),(-1,1,-1,1,0),(1,-1,1,-1,1),(0,1,-1,1,-1),(0,0,1,-1,1))
    scales=(4,1,1,1,1)
    pairing=sum(F(fan[i][j])*scales[i]*scales[j]*R[i][j] for i in range(5) for j in range(5))
    assert pairing==-F(96,2947)
    return {'q':Q,'theta':0,'edges':EDGES,'row_rank':2,'barycentric_rank':5,'moment_rank':5,'P_affine_dimension':4,
            'V':[[str(t) for t in row] for row in V],'B':B,'normalizer':normalizer,'B_leading_minors':list(map(str,minors)),
            'x':list(map(str,x)),'z':list(map(str,z)),'X':[[str(t) for t in row] for row in X],
            'one_row_diagonal_dominance_margins':list(map(str,dd)),
            'tight_bound_RLT_slacks_checked':len(slacks),'minimum_tight_bound_RLT_slack':str(min(slacks)),
            'pairweights':[(a,b,str(w)) for a,b,w in pairweights],
            'cut_value':str(evaluated),'cut_lower_bound':str(BOUND),'strict_gap':str(BOUND-evaluated),
            'fan_pairing':str(pairing)}


def frozen_inputs():
    entries=json.loads((HERE/'input-manifest.json').read_text())
    for row in entries:
        p=HERE/'inputs'/row['path']
        assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
    return len(entries)

if __name__=='__main__':
    result={'status':'PASS (author exact checks; not independent review)',
            'frozen_inputs_verified':frozen_inputs(),
            'support':support_certificate(),'baseline':baseline_certificate()}
    (HERE/'check-output.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('support','baseline')},indent=2))
    print('support',result['support']['global_minimum'],'cut gap',result['baseline']['strict_gap'])
