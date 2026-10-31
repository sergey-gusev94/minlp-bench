"""Independent bounded check of SCC/forced ideal proof; no packet-code imports."""
from itertools import product,combinations
from pathlib import Path
import json
n=3
arcs=[(i,j) for i in range(n) for j in range(n) if i!=j]
counts=dict(graphs=0,forced_systems=0,contradictions=0,satisfying_assignments=0,ideal_checks=0)
for flags in product([0,1],repeat=len(arcs)):
    edges=[e for e,f in zip(arcs,flags) if f]
    reach=[[i==j or (i,j) in edges for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):reach[i][j] |= reach[i][k] and reach[k][j]
    classes=[];seen=set()
    for i in range(n):
        if i not in seen:
            c={j for j in range(n) if reach[i][j] and reach[j][i]};classes.append(c);seen |= c
    owner={u:c for c,nodes in enumerate(classes) for u in nodes}
    ce={(owner[i],owner[j]) for i,j in edges if owner[i]!=owner[j]}
    counts['graphs']+=1
    for force in product([-1,0,1],repeat=n):
        counts['forced_systems']+=1
        original=[x for x in product([0,1],repeat=n) if all(x[i]<=x[j] for i,j in edges) and all(v==-1 or x[i]==v for i,v in enumerate(force))]
        yes={owner[i] for i,v in enumerate(force) if v==1};no={owner[i] for i,v in enumerate(force) if v==0}
        changed=True
        while changed:
            new_yes=yes|{j for i,j in ce if i in yes};new_no=no|{i for i,j in ce if j in no}
            changed=(new_yes!=yes or new_no!=no);yes,no=new_yes,new_no
        if yes&no:
            assert not original;counts['contradictions']+=1;continue
        free=set(range(len(classes)))-yes-no
        # A selected component requires target predecessors; enumerate ideals in the explicit remaining poset.
        represented=[];sets=[]
        for flags2 in product([0,1],repeat=len(free)):
            selected={u for u,f in zip(sorted(free),flags2) if f}
            if any(i in selected and j not in selected for i,j in ce if i in free and j in free):continue
            full=selected|yes
            x=tuple(int(owner[i] in full) for i in range(n));represented.append(x);sets.append(selected)
        assert sorted(represented)==sorted(original)
        assert set() in sets and free in sets
        for s,t in product(sets,repeat=2):
            assert s&t in sets and s|t in sets;counts['ideal_checks']+=1
        counts['satisfying_assignments']+=len(original)
result=dict(status='PASS',scope='all directed implication graphs on 3 bits and all ternary forced masks',counts=counts)
p=Path(__file__).with_name('scc-results.json');p.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
