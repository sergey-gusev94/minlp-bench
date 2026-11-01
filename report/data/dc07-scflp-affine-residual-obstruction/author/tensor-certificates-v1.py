"""Only the assigned 4 x 4 rational transport certificates; no optimization engine."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import re
import sys
import time

start=time.perf_counter()
here=Path(__file__).resolve().parent
old=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/certified-scenario-grouping-completion')
cap=old/'inputs/scip/files/examples/SCFLP/data/cap41.cap'
b=cap.read_bytes()
assert hashlib.sha256(b).hexdigest()=='1edeee6a8fb3919bb9d09495db02f9758bbab835285290e4d4f70c337eeeed49'
prior=json.loads((old/'scip-base-input-map.json').read_bytes())
assert hashlib.sha256((old/'scip-base-input-map.json').read_bytes()).hexdigest()=='aee7b8e93459f3d8be1d30e8197279412ed52291b56e3ce713cfbaf61b67de2d'
lines=b.decode('ascii').splitlines()
assert len(lines)==217 and len(lines[0].split())==2
assert [int(v) for v in lines[0].split()]==[16,50]
tokens=[]
def consume(line, roles):
    matches=list(re.finditer(r'\S+',lines[line]))
    assert len(matches)==len(roles)
    values=[]
    for m,role in zip(matches,roles):
        v=F(m.group())
        tokens.append(dict(index=len(tokens),line=line+1,column=m.start()+1,
                           lexeme=m.group(),rational=str(v),role=role))
        values.append(v)
    return values
consume(0,['nfacilities','ncustomers'])
K=[]
setup=[]
for j in range(16):
    k,f=consume(1+j,[f'capacity[{j}]',f'fixedcost[{j}]'])
    K.append(k)
    setup.append(f)
    assert prior['facilities'][j]==dict(j=j,capacity=str(k),fixedcost=str(f))
cost=[]
raw=[]
det=[]
for i in range(50):
    line=17+4*i
    d,=consume(line,[f'deterministic_demand[{i}]'])
    assert d>0
    det.append(d)
    row=[]
    for r,(lo,hi) in enumerate([(0,7),(7,14),(14,16)]):
        row+=consume(line+1+r,[f'raw_transport[{i},{j}]' for j in range(lo,hi)])
    raw.append(row)
    cost.append([v/d for v in row])
    c=prior['customers'][i]
    assert c['i']==i and F(c['deterministic_demand'])==d
    assert [F(v) for v in c['raw_transport']]==row
    assert [F(v) for v in c['normalized_transport']]==cost[-1]
assert len(tokens)==884==prior['tokens_total']==prior['tokens_consumed']
assert all(k==5000 for k in K)
assert all(c>=0 for row in cost for c in row)
zeros=[(i,j) for i in range(50) for j in range(16) if cost[i][j]==0]
assert len(zeros)==1
assert sum(c>0 for row in cost for c in row)==799
selected=[[str(cost[i][j]) for j in [0,1,7,11]] for i in [0,1]]
assert selected==[['3693/80','2837/40','527/20','573/20'],['2947/80','2509/40','521/20','409/20']]
def dump(name,data):
    with (here/name).open('x') as f:
        json.dump(data,f,indent=2)
        f.write('\n')
dump('cap-token-map-v1.json',dict(source_path=str(cap),source_sha256=hashlib.sha256(b).hexdigest(),
    original_revision='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',
    exact_revision='b4a481d944097755c652877421d4d40ba043f3fa',
    lexical_rational_only=True,tokens=tokens,capacity=list(map(str,K)),fixedcost=list(map(str,setup)),
    deterministic_demands=list(map(str,det)),normalized_costs=[[str(c) for c in row] for row in cost],
    incidence_rule='customer(i,j,s) occurs with coefficient +1 in demand_i_s and capacity_j_s iff normalized_costs[i][j]>0; always exists with bound [0,+infinity)',
    disconnected_zero_coordinates=zeros,full_old_map_comparison=True))

states=[(0,0),(1,0),(0,1),(1,1)]
columns=[('LL',2000,2000),('HL',3000,2000),('LH',2000,3000),('HH',3000,3000)]
certs=[]
Q={}
counts=dict(primal_transport_bounds=0,facility_bounds_integrality=0,demand_rows=0,
            capacity_rows=0,master_rows=0,dual_transport_inequalities=0,dual_multiplier_signs=0)
full=[]
for a,beta in states:
    state=f'x{a}{beta}'
    x=[F(int(j in [0,1] or (a and j==7) or (beta and j==11))) for j in range(16)]
    assert all(v in [0,1] for v in x)
    master=sum(k*v for k,v in zip(K,x))
    assert master>=6000
    state_values=[]
    for s,(label,d0,d1) in enumerate(columns):
        d=[F(d0),F(d1)]+[F(0)]*48
        z=[[F(0)]*16 for _ in range(50)]
        alpha=[F(0)]*50
        if (a,beta)==(1,1):
            z[0][7]=d[0]
            z[1][11]=d[1]
            alpha[:2]=[cost[0][7],cost[1][11]]
        else:
            primary={(0,0):0,(1,0):7,(0,1):11}[(a,beta)]
            moved_customer=0 if (a,beta)==(0,0) else 1
            fallback=1 if (a,beta)==(0,0) else 0
            for i in [0,1]:
                z[i][primary]=d[i]
            excess=max(F(0),d[0]+d[1]-K[primary])
            z[moved_customer][primary]-=excess
            z[moved_customer][fallback]+=excess
            price=cost[moved_customer][fallback]-cost[moved_customer][primary] if excess else F(0)
            alpha[:2]=[cost[i][primary]+price for i in [0,1]]
        # Closed facilities retain all original arcs. Their nonnegative prices
        # enforce every dual inequality without adding objective cost (x_j=0).
        prices=[max([F(0)]+[alpha[i]-cost[i][j] for i in range(50) if cost[i][j]>0]) for j in range(16)]
        assert all(v>=0 for v in alpha+prices)
        demand_slack=[]
        cap_slack=[]
        reduced=[]
        for i in range(50):
            lhs=sum(z[i][j] for j in range(16) if cost[i][j]>0)
            demand_slack.append(lhs-d[i])
            assert lhs>=d[i]
            counts['demand_rows']+=1
            for j in range(16):
                assert z[i][j]>=0
                counts['primal_transport_bounds']+=1
                r=cost[i][j]-(alpha[i]-prices[j] if cost[i][j]>0 else F(0))
                assert r>=0
                assert z[i][j]*r==0
                reduced.append(r)
                counts['dual_transport_inequalities']+=1
        for j in range(16):
            lhs=sum(z[i][j] for i in range(50) if cost[i][j]>0)
            slack=K[j]*x[j]-lhs
            assert slack>=0 and prices[j]*slack==0
            cap_slack.append(slack)
            counts['capacity_rows']+=1
        for i in range(50):
            assert alpha[i]*demand_slack[i]==0
        for i,j in zeros:
            assert z[i][j]==0
        primal=sum(cost[i][j]*z[i][j] for i in range(50) for j in range(16))
        dual=sum(alpha[i]*d[i] for i in range(50))-sum(prices[j]*K[j]*x[j] for j in range(16))
        assert primal==dual
        Q[state,label]=primal
        state_values.append(primal)
        counts['master_rows']+=1
        counts['facility_bounds_integrality']+=16
        counts['dual_multiplier_signs']+=66
        certs.append(dict(state=state,scenario=s,demand_column=label,facility_values=list(map(str,x)),
            demand_nonzeros={'0':str(d[0]),'1':str(d[1])},
            primal_nonzeros=[dict(i=i,j=j,name=f'customer({i},{j},{s})',value=str(z[i][j])) for i in range(50) for j in range(16) if z[i][j]],
            alpha_nonzeros={str(i):str(v) for i,v in enumerate(alpha) if v},capacity_prices=list(map(str,prices)),
            primal_value=str(primal),dual_value=str(dual),weighted_recourse=str(primal/4),
            capacity_slacks=list(map(str,cap_slack)),demand_slacks=list(map(str,demand_slack)),
            min_positive_arc_reduced_cost=str(min(reduced[i*16+j] for i in range(50) for j in range(16) if cost[i][j]>0)),
            sufficient_capacity_lhs=str(master),sufficient_capacity_rhs='6000',
            disconnected_zero_values=[dict(i=i,j=j,name=f'customer({i},{j},{s})',value='0') for i,j in zeros],
            all_checks_pass=True))
    fixed=sum(f*v for f,v in zip(setup,x))
    full.append(dict(state=state,setup=str(fixed),expected_recourse=str(sum(state_values)/4),
                     full_original_objective=str(fixed+sum(state_values)/4),
                     physical_variable_count=3216,original_row_count=265,
                     all_scenarios_share_one_facility_state=True))

D={f'x{a}{b}':Q[f'x{a}{b}','HH']-Q[f'x{a}{b}','HL']-Q[f'x{a}{b}','LH']+Q[f'x{a}{b}','LL'] for a,b in states}
tensor=D['x11']-D['x10']-D['x01']+D['x00']
assert tensor==F(-4825,2)
dump('certificates-v1.json',dict(
    scope='exact lexical-rational, linear mode, only sixteen distinct assigned cases',
    state_order=['x00','x10','x01','x11'],scenario_order=['LL','HL','LH','HH'],
    identities=dict(facility='facility_j for j=0..15, bounds [0,1], binary; explicit vector in each case',
                    transport='customer(i,j,s), i=0..49, j=0..15, s=0..3; every unlisted primal coordinate exactly zero; bounds [0,+infinity), continuous',
                    demand='demand_i_s for i=0..49,s=0..3; demand_nonzeros defaults exactly zero',
                    capacity='capacity_j_s for j=0..15,s=0..3; sum on positive-cost coordinates minus K_j*facility_j <=0',
                    alpha='demand multipliers i=0..49; unlisted alpha exactly zero; all >=0',
                    beta='capacity_prices[j], j=0..15; all >=0; coefficient -K_j*x_j in dual objective',
                    dual='for positive arcs alpha_i-beta_j<=c_ij; for disconnected zero coordinate 0<=0; normalized costs from cap-token-map-v1.json',
                    probabilities='all four original probe scenarios have probability 1/4; dual multipliers scale by 1/4 for source objective coefficients',
                    benders='subproblem facility_j copies are assigned identical x_j, [0,1] continuous with zero objective; master facility_j remains binary'),
    certificates=certs,full_original_completions=full,checks=counts,distinct_fixed_Q_cases=len(certs)))
result=dict(passed=True,python=sys.version,arithmetic='fractions.Fraction only; no native numeric transfer claimed',
            cap_tokens_checked=len(tokens),normalized_coordinates_checked=800,zero_coordinates=zeros,
            distinct_fixed_Q_cases=len(certs),checks=counts,
            values={state:{label:str(Q[state,label]) for label,_,_ in columns} for state in ['x00','x10','x01','x11']},
            D={k:str(v) for k,v in D.items()},tensor=str(tensor),probability_scaled_tensor=str(tensor/4),
            ready_for_code=False,actual_report_integration_reviewed=False,performance_qualified=False,
            native_numeric_transfer_qualified=False,elapsed_seconds=time.perf_counter()-start)
dump('results-v1.json',result)
print(json.dumps(result,indent=2))
