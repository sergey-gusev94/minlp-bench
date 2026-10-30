"""Small exact JC06 fixtures. Not production code or a general hull engine."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent

def rank(a):
    if not a: return 0
    a=[list(map(F,r)) for r in a]; k=0
    for j in range(len(a[0])):
        p=next((i for i in range(k,len(a)) if a[i][j]),None)
        if p is None: continue
        a[k],a[p]=a[p],a[k]; v=a[k][j]; a[k]=[x/v for x in a[k]]
        for i in range(k+1,len(a)):
            v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a): break
    return k

def solve(a,b):
    a=[list(map(F,r))+[F(v)] for r,v in zip(a,b)]; n=len(a)
    for j in range(n):
        p=next((i for i in range(j,n) if a[i][j]),None)
        if p is None: return None
        a[j],a[p]=a[p],a[j]; v=a[j][j]; a[j]=[x/v for x in a[j]]
        for i in range(n):
            if i!=j:
                v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[j])]
    return [r[-1] for r in a]

def subsets(s):
    return (t for k in range(1,len(s)+1) for t in combinations(s,k))

def supports(n,edges):
    ans={(i,) for i in range(n)}|set(combinations(range(n),2))
    ans|={tuple(sorted(set(e)|{i})) for e in edges for i in range(n) if i not in e}
    ans|={tuple(sorted(set(e)|set(f))) for e,f in combinations(edges,2) if not set(e)&set(f)}
    return ans

def forest(n,edges):
    parent=list(range(n))
    def root(i):
        while i!=parent[i]: i=parent[i]
        return i
    for i,j in edges:
        i,j=root(i),root(j)
        if i==j:return False
        parent[i]=j
    return True

def value(u,c,edges,d):
    return sum(a*b for a,b in zip(u,c))+sum(v*u[i]*u[j] for (i,j),v in edges.items())+sum(v*u[i]**2 for i,v in d.items())

def oracle(q,theta,c,edges,d=None,all_faces=False):
    n=len(q); d=d or {}; assert n<=6 and all(v>=0 for v in d.values())
    assert forest(n,list(edges))
    a=[[F(1)]*n,list(map(F,q))]; b=[F(1),F(theta)]
    h=[[F(0)]*n for _ in range(n)]
    for (i,j),v in edges.items(): h[i][j]=h[j][i]=F(v)
    for i,v in d.items():h[i][i]=2*F(v)
    family=set(subsets(tuple(range(n)))) if all_faces else supports(n,list(edges))
    best=None; systems=0; singular=0
    for s in sorted(family):
        if not all_faces and any(q[i]==q[j] and (i,j) not in edges for i,j in combinations(s,2)):continue
        # Each generated slice is solved on all its coordinate faces.
        for t in subsets(s):
            basis=[]; rhs=[]
            for row,bi in zip(a,b):
                row=[row[i] for i in t]
                if rank(basis+[row])>len(basis):basis.append(row);rhs.append(bi)
            k=len(t);r=len(basis)
            matrix=[[h[i][j] for j in t]+[-basis[v][w] for v in range(r)] for w,i in enumerate(t)]
            matrix += [row+[F(0)]*r for row in basis]
            systems+=1; sol=solve(matrix,[-F(c[i]) for i in t]+rhs)
            if sol is None:singular+=1;continue
            u=[F(0)]*n
            for i,v in zip(t,sol[:k]):u[i]=v
            if min(u)<0 or any(sum(x*y for x,y in zip(row,u))!=bi for row,bi in zip(a,b)):continue
            v=value(u,c,edges,d)
            if best is None or v>best[0]:best=(v,u)
    return best,{'systems':systems,'singular':singular}

def main():
    counts={}
    for n in range(1,6):
        universe=list(combinations(range(n),2));count=0
        for mask in range(1<<len(universe)):
            es=[e for i,e in enumerate(universe) if mask>>i&1]
            if not forest(n,es):continue
            brute={s for s in subsets(tuple(range(n))) if not any(all(p not in es for p in combinations(t,2)) for t in combinations(s,3))}
            gen=supports(n,es);assert gen==brute
            degree=[sum(i in e for e in es) for i in range(n)];m=len(es)
            assert len(gen)==n+n*(n-1)//2+m*(n-2)+m*(m-1)//2-sum(v*(v-1) for v in degree)
            count+=1
        counts[str(n)]=count
    records=[]
    cases=[('P4 interior',[-1,-1,1,1],0,[0]*4,{(0,1):1,(1,2):0,(2,3):1},{},F(1,8)),
           ('singular ridge',[-1,-1,1,1],0,[0]*4,{(0,1):1,(1,2):0,(2,3):0},{},F(1,16)),
           ('redundant row',[0]*3,0,[0]*3,{}, {0:1,1:1,2:1},F(1)),
           ('empty',[1,1],2,[0,0],{}, {},None),
           ('threshold',[0,0,2],0,[1,2,3],{}, {},F(2)),
           ('P5 disjoint supports',[-1,-1,0,1,1],0,[0]*5,{(0,1):1,(1,2):0,(2,3):0,(3,4):1},{},F(1,8)),
           ('combined-baseline direction',[-4,-9,-2,-10,9,-1],0,[-89,-218,-164,0,0,-70],{(0,1):382,(1,2):715,(2,3):1000,(3,4):-1000,(4,5):134},{},-F(27138359,566280))]
    for name,q,t,c,e,d,want in cases:
        best,stats=oracle(q,t,c,e,d);brute,_=oracle(q,t,c,e,d,True)
        assert (None if best is None else best[0])==want
        assert (None if brute is None else brute[0])==want
        if best:assert sum(x>0 for x in best[1])<=4
        records.append({'name':name,'best':best,'stats':stats})
    # A negative-square maximization would invalidate support deletion.
    assert -3*F(1,3)**2== -F(1,3)>-1
    # Six upper caps force six positive coordinates, unlike the uncapped theorem.
    assert sum([F(1,6)]*6)==1 and 4*F(1,6)<1
    # Upper graph support z<=1/4 cannot be exported to arbitrary z>=xy.
    assert F(2)>F(1,4) and F(2)>=F(0)*F(0)
    # Complete-objective lower-only bound survives a containing optimum excluded by an extra row.
    # min xy on x+y=1,x,y>=0 is 0; x=y=1/2 has value 1/4.
    assert F(0)<=F(1,4)
    # Outward upper-row coefficient compensation, including signed bounds.
    exact=F(1,10); rounded=F(float(exact)); error=abs(rounded-exact)*3
    assert max((rounded-exact)*v for v in [-F(2),F(3)])<=error
    # Kernel common law and all path products, including two edges with zero objective weight.
    law=[(F(1,3),[0,F(1,5),F(3,5),F(1,5),0]),(F(2,3),[F(3,10),F(1,5),0,F(1,5),F(3,10)])]
    assert all(sum(w*u[i] for w,u in law)==F(1,5) for i in range(5))
    assert all(sum(w*u[i]*u[i+1] for w,u in law)==F(1,25) for i in range(4))
    assert F(2,25)-F(1,16)==F(7,400)
    result={'status':'PASS','forest_counts':counts,'oracle_cases':records,'boundary_contracts':['negative squares excluded','caps not inherited','upward product slack refused','lower-only containing domain','outward coefficient compensation','common law preserves all edges'],'generic_proof':'report-theory.tex; finite tests do not prove completeness'}
    (HERE/'exact-results.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps(result,indent=2,default=str))

if __name__=='__main__':main()
