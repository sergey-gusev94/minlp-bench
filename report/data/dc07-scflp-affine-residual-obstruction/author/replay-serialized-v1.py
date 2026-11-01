"""Read back retained identities and certificates; only the same sixteen cases."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys

p=Path(__file__).resolve().parent
def read(name):
    return json.loads((p/name).read_bytes())
m=read('cap-token-map-v1.json')
c=read('certificates-v1.json')
r=read('results-v1.json')
raw=Path(m['source_path']).read_bytes()
assert hashlib.sha256(raw).hexdigest()==m['source_sha256']
assert raw.decode().split()==[t['lexeme'] for t in m['tokens']]
assert len(m['tokens'])==884
assert all(t['index']==n and str(F(t['lexeme']))==t['rational'] for n,t in enumerate(m['tokens']))
cost=[[F(v) for v in row] for row in m['normalized_costs']]
K=list(map(F,m['capacity']))
fixed=list(map(F,m['fixedcost']))
seen=set()
values={}
for case in c['certificates']:
    state=case['state']
    s=case['scenario']
    label=case['demand_column']
    assert (state,label) not in seen
    seen.add((state,label))
    assert label==['LL','HL','LH','HH'][s]
    d=[F(case['demand_nonzeros'].get(str(i),'0')) for i in range(50)]
    assert d==[F(3000 if label[0]=='H' else 2000),F(3000 if label[1]=='H' else 2000)]+[F(0)]*48
    x=list(map(F,case['facility_values']))
    assert x==[F(int(j in [0,1] or (state[1]=='1' and j==7) or (state[2]=='1' and j==11))) for j in range(16)]
    z={(i,j):F(0) for i in range(50) for j in range(16)}
    named=set()
    for entry in case['primal_nonzeros']:
        i,j=entry['i'],entry['j']
        assert (i,j) in z and (i,j) not in named
        assert entry['name']==f'customer({i},{j},{s})'
        assert F(entry['value'])>0
        named.add((i,j))
        z[i,j]=F(entry['value'])
    alpha=[F(case['alpha_nonzeros'].get(str(i),'0')) for i in range(50)]
    beta=list(map(F,case['capacity_prices']))
    assert len(beta)==16 and all(v>=0 for v in alpha+beta)
    ds=[sum(z[i,j] for j in range(16) if cost[i][j]>0)-d[i] for i in range(50)]
    cs=[K[j]*x[j]-sum(z[i,j] for i in range(50) if cost[i][j]>0) for j in range(16)]
    assert list(map(str,ds))==case['demand_slacks'] and all(v>=0 for v in ds)
    assert list(map(str,cs))==case['capacity_slacks'] and all(v>=0 for v in cs)
    assert sum(K[j]*x[j] for j in range(16))>=6000
    primal=sum(cost[i][j]*z[i,j] for i in range(50) for j in range(16))
    dual=sum(alpha[i]*d[i] for i in range(50))-sum(beta[j]*K[j]*x[j] for j in range(16))
    for i in range(50):
        assert alpha[i]*ds[i]==0
        for j in range(16):
            assert z[i,j]>=0
            reduced=cost[i][j]-(alpha[i]-beta[j] if cost[i][j]>0 else F(0))
            assert reduced>=0 and reduced*z[i,j]==0
    assert all(beta[j]*cs[j]==0 for j in range(16))
    assert primal==dual==F(case['primal_value'])==F(case['dual_value'])==F(r['values'][state][label])
    assert primal/4==F(case['weighted_recourse'])
    for zero in case['disconnected_zero_values']:
        i,j=zero['i'],zero['j']
        assert cost[i][j]==z[i,j]==F(zero['value'])==0
        assert zero['name']==f'customer({i},{j},{s})'
    values[state,label]=primal
assert len(seen)==16
D={state:values[state,'HH']-values[state,'HL']-values[state,'LH']+values[state,'LL'] for state in c['state_order']}
assert {k:str(v) for k,v in D.items()}==r['D']
assert D['x11']-D['x10']-D['x01']+D['x00']==F(r['tensor'])==F(-4825,2)
for completion in c['full_original_completions']:
    state=completion['state']
    x=next(e['facility_values'] for e in c['certificates'] if e['state']==state)
    setup=sum(f*F(v) for f,v in zip(fixed,x))
    q=sum(values[state,label] for label in c['scenario_order'])/4
    assert setup==F(completion['setup'])
    assert q==F(completion['expected_recourse'])
    assert setup+q==F(completion['full_original_objective'])
print(json.dumps(dict(passed=True,python=sys.version,distinct_cases=16,
    readback_files=[dict(path=n,bytes=(p/n).stat().st_size,sha256=hashlib.sha256((p/n).read_bytes()).hexdigest()) for n in ['cap-token-map-v1.json','certificates-v1.json','results-v1.json']],
    tensor='-4825/2',probability_scaled_tensor='-4825/8',native_numeric_transfer_qualified=False),indent=2))
