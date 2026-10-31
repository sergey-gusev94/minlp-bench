"""Additional fresh finite pricing and immutable endpoint checks."""
import csv, io, json, subprocess
from fractions import Fraction as F
from itertools import product, permutations, combinations
from pathlib import Path
import random
# Import only THIS review's authored checker, never saved author/native code.
from independent_check import PACKET,HERE,diagram,optimum,row,TARGET,digest

records=json.loads((PACKET/'inputs/triage/input-identities.json').read_text())
endpoints={}
for rec in records['immutable_git_inputs'][:2]:
    blob=subprocess.check_output(['git','-C',rec['repo'],'show',rec['commit']+':'+rec['path']])
    assert digest(blob)==rec['sha256'] and len(blob)==rec['bytes']
    values=list(csv.DictReader(io.StringIO(blob.decode())))
    matches=[r for r in values if r.get('instance')=='stockcycle']
    assert len(matches)==1
    fields=['base_class','base_status','base_time','base_objective','base_bound','base_nodes']
    solver='discopt' if 'discopt' in rec['path'] else 'scip'
    saved=json.loads((PACKET/'inputs/triage/saved-BASE-context.json').read_text())['rows'][solver]['stockcycle']
    assert all(matches[0][k]==saved[k] for k in fields)
    endpoints[solver]={k:matches[0][k] for k in fields}

rng=random.Random(938511)
count=0
for n in range(3,7):
    for K in range(2,n):
        for trial in range(4):
            m=F(rng.randrange(-2,4),3)
            q=[F(rng.randrange(-3,5),4) for _ in range(n)]
            v=[F(rng.randrange(-3,5),3) for _ in range(n)]
            if trial==0: m=F(0); q=[F(0)]*n; v=[F(0)]*n
            if trial==1: m=F(1); q=[F(1,2)]*n; v=[F(1,3)]*n
            order=sorted(range(n),key=lambda i:(-q[i],i))
            base=order[:K+1]; boundary=base[-3:]; inside=base[:-3]; outside=order[K+1:]
            for kind in ['sq','rec']:
                R=[q[i]-2*v[i] if kind=='sq' else (q[i]-3*v[i])/4 for i in range(n)]
                blines=[(-q[i],R[i]) for i in range(n)]
                tlines=[(q[i],-v[i]) for i in range(n)]
                db=diagram(blines,inside,F(0),F(1) if kind=='sq' else F(1,4))
                dt=diagram(tlines,outside,F(1,2) if kind=='sq' else F(1,3),F(1))
                ib=len(db)-1; it=0; cells=[]
                while True:
                    cells.append((db[ib][2],dt[it][2]))
                    b=db[ib][0] if ib else None
                    t=dt[it][1] if it+1<len(dt) else None
                    if b is None and t is None: break
                    if t is None: ib-=1
                    elif b is None: it+=1
                    else:
                        mapped=4*t*(1-t) if kind=='sq' else 2*t*(1-t)/(1+t)**2
                        if b>=mapped: ib-=1
                        if b<=mapped: it+=1
                fR=sorted(outside,key=lambda i:(-R[i],i))[:3]
                fv=sorted(inside,key=lambda i:(v[i],i))[:3]
                fH=sorted(outside,key=lambda i:(-(q[i]-v[i]),i))[:3]
                reduced=[]
                for lb,lt in cells:
                    for roles in product(list(lb)+fR+boundary,fv+list(lt)+boundary,fv+fH+boundary):
                        if len(set(roles))<3: continue
                        fill=tuple(i for i in order if i not in roles)[:K-2]
                        reduced.append(optimum(kind,m,q,v,K,roles,fill))
                brute=[]
                for roles in permutations(range(n),3):
                    for fill in combinations([i for i in range(n) if i not in roles],K-2):
                        brute.append(optimum(kind,m,q,v,K,roles,fill))
                assert max(reduced)==max(brute)
                assert len(cells)<=16*(n-3)+1
                count+=1

# Weighted strict-cover pricing versus exhaustive ordered cover triples.
covers=0
for n in range(3,8):
    for trial in range(6):
        weights=[F(rng.randrange(0,6),2) for _ in range(n)]
        budget=F(rng.randrange(1,5));m=F(rng.randrange(-2,5),3)
        q=[F(rng.randrange(-3,4),3) for _ in range(n)]
        v=[F(rng.randrange(-2,5),4) for _ in range(n)]
        for kind in ['sq','rec']:
            R=[q[i]-2*v[i] if kind=='sq' else (q[i]-3*v[i])/4 for i in range(n)]
            order=sorted(range(n),key=lambda i:(weights[i],i))
            suffix=[[] for _ in range(n+1)]
            for p in range(n-1,-1,-1): suffix[p]=sorted(suffix[p+1]+[order[p]],key=lambda i:(-R[i],i))[:3]
            fast=[]
            for j in range(n):
                p=n
                for k in order:
                    while p and weights[order[p-1]]>budget-weights[j]-weights[k]: p-=1
                    if k==j: continue
                    eligible=[i for i in suffix[p] if i not in [j,k]]
                    if eligible: fast.append(optimum(kind,m,q,v,2,(eligible[0],j,k),()))
            brute=[optimum(kind,m,q,v,2,roles,()) for roles in permutations(range(n),3) if sum(weights[i] for i in roles)>budget]
            assert (max(fast) if fast else None)==(max(brute) if brute else None)
            covers+=1

# Preserved common-scalar fiber and both anchor expectations.
atoms=[(F(0),(0,3),F(1,6)),(F(0),(0,4),F(1,12)),(F(1,4),(3,4),F(1,3)),
       (F(1),(1,2),F(1,12)),(F(1),(1,4),F(1,6)),(F(1),(2,4),F(1,6))]
m=sum(s*p for s,z,p in atoms)
q=[sum(p for s,z,p in atoms if i in z) for i in range(5)]
v=[sum(s*p for s,z,p in atoms if i in z) for i in range(5)]
assert m==F(1,2) and q==[F(1,4)]*3+[F(1,2),F(3,4)]
assert v==[F(0),F(1,4),F(1,4),F(1,12),F(5,12)]
for kind,expected in [('sq',F(7,16)),('rec',F(29,40))]:
    assert sum(p*(s*s if kind=='sq' else 1/(1+s)) for s,z,p in atoms)==expected
    assert row(kind,m,q,v,2,(0,3,4),(),F(1,4))==expected

assert digest((PACKET/'FINAL-CONTENT.json').read_bytes())==TARGET
out=dict(immutable_stockcycle_endpoints=endpoints,full_nearlinear_vs_exhaustive=count,
         weighted_strict_cover_comparisons=covers,preserved_fiber=True)
(HERE/'supplemental-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
print('PASS fresh A-r2 supplemental checks')
