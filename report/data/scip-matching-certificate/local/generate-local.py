"""Construct fresh, serialized NL inputs for native matching admission."""
from pathlib import Path
from itertools import permutations
import json
import discopt.modeling as dm
HERE = Path(__file__).resolve().parent
CASES = [
    ('det4-exact-padding',4,8,'det',False,False),
    ('det5-complement-max',5,10,'det',True,True),
    ('perm4-single-negative',4,8,'weighted',True,False),
    ('det4-two-resources',4,9,'resources',False,False),
    ('det6-cardinality',6,9,'det',False,False),
]
records=[]
for name,r,cap,kind,complement,maximize in CASES:
    m=dm.Model(name)
    x=m.binary('cell',shape=r*r)
    y=[1-x[i] if complement and i%3==0 else x[i] for i in range(r*r)]
    m.subject_to(sum(y)==cap)
    f=0
    for number,p in enumerate(permutations(range(r))):
        parity=sum(p[i]>p[j] for i in range(r) for j in range(i+1,r))%2
        c=1-2*parity
        if kind=='weighted': c=-3 if number==0 else 1+number%3
        term=c
        for i in range(r): term=term*y[i*r+p[i]]
        f=f+term
    if kind=='resources':
        m.subject_to(sum(y[:4])==3)
        m.subject_to(sum(y[4:8])==2)
        m.subject_to(y[0]==0)
    if maximize: m.maximize(-f)
    else: m.minimize(f)
    m.to_nl(str(HERE/(name+'.nl')))
    records.append(dict(name=name,r=r,cap=cap,kind=kind,expected=3 if maximize else -3 if kind in ('resources','weighted') else -2))
(HERE/'local-models.json').write_text(json.dumps(records,indent=2)+'\n')
