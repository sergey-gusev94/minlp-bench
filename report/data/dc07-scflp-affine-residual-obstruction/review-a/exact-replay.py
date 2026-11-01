"""Fresh, bounded stdlib replay of the sixteen supplied certificates, not an optimizer."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import re
import sys

OUT = Path(__file__).resolve().parent
BASE = OUT.parent.parent / 'ROOT-two-independent-source-theory-tasks-20261101/dc07-scflp-affine-residual-tensor'
OLD = Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/certified-scenario-grouping-completion')
inputs = []
def read(p):
    b = p.read_bytes()
    inputs.append(dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest()))
    return b
def load(p):
    return json.loads(read(p))
def save(name, obj):
    with (OUT / name).open('x') as f:
        json.dump(obj, f, indent=2, default=str)
        f.write('\n')
def vec(v):
    return list(map(F, v))

capfile = OLD / 'inputs/scip/files/examples/SCFLP/data/cap41.cap'
capbytes = read(capfile)
assert hashlib.sha256(capbytes).hexdigest() == '1edeee6a8fb3919bb9d09495db02f9758bbab835285290e4d4f70c337eeeed49'
lines = capbytes.decode('ascii').splitlines()
assert len(lines) == 217
layout = [2] + [2]*16 + [n for i in range(50) for n in (1, 7, 7, 2)]
tokens = []
for ln, (line, count) in enumerate(zip(lines, layout), 1):
    matches = list(re.finditer(r'\S+', line))
    assert len(matches) == count
    for m in matches:
        tokens.append(dict(index=len(tokens), line=ln, column=m.start()+1,
                           lexeme=m.group(), rational=str(F(m.group()))))
assert len(tokens) == 884
assert [F(t['lexeme']) for t in tokens[:2]] == [16, 50]
tokens[0]['role'], tokens[1]['role'] = 'nfacilities', 'ncustomers'
K, setup, means, raw, cost = [], [], [], [], []
cursor = 2
for j in range(16):
    for name, dest in [('capacity', K), ('fixedcost', setup)]:
        t = tokens[cursor]
        t['role'] = f'{name}[{j}]'
        dest.append(F(t['lexeme']))
        cursor += 1
for i in range(50):
    tokens[cursor]['role'] = f'deterministic_demand[{i}]'
    means.append(F(tokens[cursor]['lexeme']))
    assert means[-1] > 0
    cursor += 1
    row = []
    for j in range(16):
        t = tokens[cursor]
        t['role'] = f'raw_transport[{i},{j}]'
        row.append(F(t['lexeme']))
        cursor += 1
    raw.append(row)
    cost.append([r/means[i] for r in row])
assert cursor == 884 and K == [5000]*16
assert setup == [F(0) if j == 10 else F(7500) for j in range(16)]
zeros = [(i,j) for i in range(50) for j in range(16) if cost[i][j] == 0]
assert zeros == [(22,10)]
assert sum(c > 0 for row in cost for c in row) == 799
assert all(c >= 0 for row in cost for c in row)
cm = load(BASE / 'cap-token-map-v1.json')
assert cm['tokens'] == tokens
assert vec(cm['capacity']) == K and vec(cm['fixedcost']) == setup
assert vec(cm['deterministic_demands']) == means
assert [vec(row) for row in cm['normalized_costs']] == cost
assert cm['disconnected_zero_coordinates'] == [[22,10]]
oldmap = load(OLD / 'scip-base-input-map.json')
assert oldmap['tokens_consumed'] == oldmap['tokens_total'] == 884
assert oldmap['nfacilities'] == 16 and oldmap['ncustomers'] == 50
assert len(oldmap['facilities']) == 16 and len(oldmap['customers']) == 50
for j, r in enumerate(oldmap['facilities']):
    assert r['j'] == j and F(r['capacity']) == K[j] and F(r['fixedcost']) == setup[j]
for i, r in enumerate(oldmap['customers']):
    assert r['i'] == i and F(r['deterministic_demand']) == means[i]
    assert vec(r['raw_transport']) == raw[i] and vec(r['normalized_transport']) == cost[i]

states = dict(x00={0,1}, x10={0,1,7}, x01={0,1,11}, x11={0,1,7,11})
columns = dict(LL=(2000,2000), HL=(3000,2000), LH=(2000,3000), HH=(3000,3000))
X = {name: [F(j in opened) for j in range(16)] for name, opened in states.items()}
assert all(X['x11'][j]-X['x10'][j]-X['x01'][j]+X['x00'][j] == 0 for j in range(16))
rhs = max(F(0), *(sum(d) for d in columns.values()))
assert rhs == 6000
source = load(BASE / 'certificates-v1.json')
claimed = load(BASE / 'results-v1.json')
assert source['state_order'] == list(states) and source['scenario_order'] == list(columns)
assert len(source['certificates']) == source['distinct_fixed_Q_cases'] == 16
assert len(source['full_original_completions']) == 4
save('replay-inputs.json', dict(python=sys.version, executable=sys.executable,
    program_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), external_inputs=inputs,
    tokens=tokens, capacity=K, setup=setup, deterministic_demands=means, raw_costs=raw,
    normalized_costs=cost, states=X, columns=columns, probability=F(1,4), master_rhs=rhs,
    order='i=0..49 outer, j=0..15 inner for 800-entry matrices; s=LL,HL,LH,HH'))

checked, values, expanded = set(), {k: {} for k in states}, []
counts = dict(primal_transport_bounds=0, facility_bounds_integrality=0, demand_rows=0,
              capacity_rows=0, master_rows=0, dual_transport_inequalities=0, dual_multiplier_signs=0)
by_case = {}
for cert in source['certificates']:
    st, s, col = cert['state'], cert['scenario'], cert['demand_column']
    assert st in states and 0 <= s < 4 and list(columns)[s] == col
    assert (st, s) not in checked
    checked.add((st, s))
    x = vec(cert['facility_values'])
    assert x == X[st]
    for v in x:
        assert v.denominator == 1 and 0 <= v <= 1
        counts['facility_bounds_integrality'] += 1
    d = [F(0)]*50
    for key, v in cert['demand_nonzeros'].items():
        i = int(key)
        assert str(i) == key and 0 <= i < 50
        d[i] = F(v)
    assert d == list(map(F, columns[col])) + [F(0)]*48
    z = [[F(0)]*16 for i in range(50)]
    seen = set()
    for r in cert['primal_nonzeros']:
        i,j = r['i'], r['j']
        assert 0 <= i < 50 and 0 <= j < 16 and (i,j) not in seen
        seen.add((i,j))
        assert r['name'] == f'customer({i},{j},{s})' and F(r['value']) > 0
        z[i][j] = F(r['value'])
    alpha = [F(0)]*50
    for key, v in cert['alpha_nonzeros'].items():
        i = int(key)
        assert str(i) == key and 0 <= i < 50
        alpha[i] = F(v)
    beta = vec(cert['capacity_prices'])
    assert len(beta) == 16
    for v in alpha+beta:
        assert v >= 0
        counts['dual_multiplier_signs'] += 1
    assert beta == [max(F(0), *(alpha[i]-cost[i][j] for i in range(50) if cost[i][j]>0)) for j in range(16)]
    reduced = [[F(0)]*16 for i in range(50)]
    demand_slacks = [sum(z[i][j] for j in range(16) if cost[i][j]>0)-d[i] for i in range(50)]
    cap_slacks = [K[j]*x[j]-sum(z[i][j] for i in range(50) if cost[i][j]>0) for j in range(16)]
    for i in range(50):
        assert demand_slacks[i] >= 0 and alpha[i]*demand_slacks[i] == 0
        counts['demand_rows'] += 1
        for j in range(16):
            assert z[i][j] >= 0
            counts['primal_transport_bounds'] += 1
            dual_coefficient = alpha[i]-beta[j] if cost[i][j]>0 else F(0)
            reduced[i][j] = cost[i][j]-dual_coefficient
            assert reduced[i][j] >= 0 and reduced[i][j]*z[i][j] == 0
            counts['dual_transport_inequalities'] += 1
    for j in range(16):
        assert cap_slacks[j] >= 0 and beta[j]*cap_slacks[j] == 0
        counts['capacity_rows'] += 1
    master_lhs = sum(K[j]*x[j] for j in range(16))
    assert master_lhs >= rhs
    counts['master_rows'] += 1
    assert vec(cert['demand_slacks']) == demand_slacks and vec(cert['capacity_slacks']) == cap_slacks
    assert F(cert['sufficient_capacity_rhs']) == rhs and F(cert['sufficient_capacity_lhs']) == master_lhs
    assert cert['disconnected_zero_values'] == [dict(i=22,j=10,name=f'customer(22,10,{s})',value='0')]
    assert z[22][10] == 0 and reduced[22][10] == 0
    primal = sum(cost[i][j]*z[i][j] for i in range(50) for j in range(16))
    dual = sum(alpha[i]*d[i] for i in range(50))-sum(beta[j]*K[j]*x[j] for j in range(16))
    assert primal == dual == F(cert['primal_value']) == F(cert['dual_value'])
    assert primal/4 == F(cert['weighted_recourse'])
    assert min(reduced[i][j] for i in range(50) for j in range(16) if cost[i][j]>0) == F(cert['min_positive_arc_reduced_cost'])
    # Independently check the source-scaled dual coefficient and objective identities.
    assert all((alpha[i]-beta[j])/4 <= cost[i][j]/4 for i in range(50) for j in range(16) if cost[i][j]>0)
    assert sum((alpha[i]/4)*d[i] for i in range(50))-sum((beta[j]/4)*K[j]*x[j] for j in range(16)) == primal/4
    assert cert['all_checks_pass'] is True
    values[st][col] = primal
    item = dict(state=st, scenario=s, column=col, facility=x, demands=d,
                transport=z, alpha=alpha, beta=beta, reduced_coefficients=reduced,
                demand_slacks=demand_slacks, capacity_slacks=cap_slacks,
                master_lhs=master_lhs, master_rhs=rhs, primal=primal, dual=dual,
                benders_objective=primal/4, disconnected_dual_inequality='0<=0')
    expanded.append(item)
    by_case[st,s] = item
assert checked == {(st,s) for st in states for s in range(4)}
assert counts == source['checks'] == claimed['checks']
assert {st: {col: str(q) for col,q in row.items()} for st,row in values.items()} == claimed['values']
D = {st: row['HH']-row['HL']-row['LH']+row['LL'] for st,row in values.items()}
T = D['x11']-D['x10']-D['x01']+D['x00']
assert {st: str(v) for st,v in D.items()} == claimed['D']
assert T == F(claimed['tensor']) == F(-4825,2) and T/4 == F(claimed['probability_scaled_tensor'])

completions = []
for st, rec in zip(states, source['full_original_completions']):
    assert rec['state'] == st
    variables = {f'facility_{j}': X[st][j] for j in range(16)}
    row_slacks = {}
    original_objective = sum(setup[j]*X[st][j] for j in range(16))
    fixed_setup = original_objective
    for s in range(4):
        case = by_case[st,s]
        assert case['facility'] == X[st]
        for i in range(50):
            row_slacks[f'demand_{i}_{s}'] = case['demand_slacks'][i]
            for j in range(16):
                name = f'customer({i},{j},{s})'
                assert name not in variables
                variables[name] = case['transport'][i][j]
                original_objective += (cost[i][j]/4)*variables[name]
        for j in range(16):
            row_slacks[f'capacity_{j}_{s}'] = case['capacity_slacks'][j]
    row_slacks['sufficientcapacity'] = sum(K[j]*X[st][j] for j in range(16))-rhs
    assert len(variables) == rec['physical_variable_count'] == 3216
    assert len(row_slacks) == rec['original_row_count'] == 265
    assert all(v>=0 for v in variables.values()) and all(v>=0 for v in row_slacks.values())
    expected = sum(values[st].values())/4
    assert original_objective == fixed_setup+expected == F(rec['full_original_objective'])
    assert fixed_setup == F(rec['setup']) and expected == F(rec['expected_recourse'])
    assert rec['all_scenarios_share_one_facility_state'] is True
    completions.append(dict(state=st, setup=fixed_setup, expected_recourse=expected,
        objective=original_objective, variables=variables, original_row_slacks=row_slacks,
        benders_facility_copies='facility_j in each s has identical fixed value, [0,1] continuous, objective zero'))
save('expanded-replay.json', dict(cases=expanded, completions=completions,
    identity='transport[i][j], reduced_coefficients[i][j]; customer(i,j,s); demand_i_s; capacity_j_s; facility_j; sufficientcapacity'))
summary = dict(passed=True, python=sys.version, executable=sys.executable,
    cap_tokens=884, normalized_coefficients=800, positive_arcs=799, disconnected=zeros,
    cases=16, counts=counts, values=values, D=D, tensor=T, probability_scaled_tensor=T/4,
    completions=[{k:v for k,v in r.items() if k not in ('variables','original_row_slacks')} for r in completions],
    numeric_domain='exact lexical rationals only; no optimizer or native operation',
    ready_for_code=False, actual_report_integration_reviewed=False,
    performance_qualified=False, native_numeric_transfer_qualified=False)
print(json.dumps(summary, indent=2, default=str))
