"""Reviewer-only exact probes; imports no submitted module or native solver."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import Counter
import ast
import hashlib
import json
import math

BASE = Path('/home/sgusev/work/minlp-theory-speed-20261030')
OUT = Path(__file__).resolve().parent
result = {}

def sqrtq(q):
    a, b = math.isqrt(q.numerator), math.isqrt(q.denominator)
    assert a*a == q.numerator and b*b == q.denominator
    return F(a, b)

# Independently rebuild all fifteen ordinary category fixtures from their
# explicitly published source grammar, not from the submitted oracle/costs.
checks = json.loads((BASE/'theory/product-category-endpoints/checks.json').read_text())
count = 0
for receipt in checks['receipts']:
    if 'n' not in receipt:
        continue
    n, R = receipt['n'], F(receipt['R'])
    full, residual = divmod(R, 4)
    full = int(full)
    residual_count = int(residual != 0)
    values = []
    for state in (F(-1), F(1)):
        for roles in product(range(4), repeat=n):
            # 0 off, 1 empty-on, 2 full, 3 residual.
            if roles.count(2) != full or roles.count(3) != residual_count:
                continue
            if not residual_count and 3 in roles:
                continue
            cost = F(6)
            for i, role in enumerate(roles):
                weight = 1 if i % 2 == 0 else 4
                activity = F(4, weight) if role == 2 else residual/weight if role == 3 else F(0)
                on = int(role != 0)
                cost += (i+1)*sqrtq(activity)-i*activity+(1-3*i)*activity*state-F(i, 2)*on
            values.append(cost)
    assert values and min(values) == F(receipt['bound'])
    count += 1
result['IM07_fixture_endpoint_category_recomputations'] = count

# JC09's continuous resource minimum is established by exact coefficient
# ordering; probes include both ordering changes and all stated equality cases.
grid = sorted({F(i, 800) for i in range(801)} | {F(1,113),F(1,104),F(1,8),F(1,12),F(1,4)})
for s in grid:
    c = [-1+8*s, -F(15,16)+F(3,2)*s, -F(15,16)+F(15,16)*s]
    y = [F(0)]*3
    room = 2+s
    for i in sorted(range(3), key=lambda i:(c[i],i)):
        if c[i] < 0:
            y[i] = min(F(1), room)
            room -= y[i]
    q = s*s+F(31,16)-F(47,16)*s+sum(a*b for a,b in zip(c,y))
    assert q >= 0
    if s <= F(1,104):
        assert q == F(5,2)*s*s+F(81,16)*s
    elif s <= F(1,8):
        assert q == 9*(s-F(1,12))**2
    # Independently verify all four displayed high-s corner identities.
    base = s*s+F(31,16)-F(47,16)*s
    assert base == (1-s)*(F(31,16)-s)
    assert base+c[1] == (1-s)**2+F(9,16)*s
    assert base+c[2] == (1-s)**2
    assert base+c[1]+c[2] == (s-F(1,4))**2
result['JC09_exact_resource_and_corner_probes'] = len(grid)

# Reconstruct each native-reader cap independently using the saved exact source
# matrix/map. The original recognizer/checker/capture is never executed.
for solver in ('discopt','scip'):
    data = json.loads((BASE/f'diagnostics/ot02-root-cap/certificates/{solver}.json').read_text())
    src, caps = data['source_map'], data['caps']
    N, K = src['N'], F(src['K'])
    G = {ast.literal_eval(k): F(v) for k,v in src['G'].items()}
    V = [F(src['V'][str(i)]) for i in range(N)]
    c = [F(src['c'][str(i)]) for i in range(N)]
    assert N == 14 and src['T'] == 6 and len(G) == 80
    assert K == F(5404319552844595,4503599627370496)
    assert all(v > 0 for v in V) and all(v >= 0 for v in c) and all(v >= 0 for v in G.values())
    def cw(w):
        sums = [F(0)]*N
        for (i,j), value in G.items():
            sums[i] += K*value*w[j]
        return max(sums[i]/w[i] for i in range(N))
    def kp(score):
        remaining, total = F(1), F(0)
        for j in sorted(range(N), key=lambda j:score[j]/V[j], reverse=True):
            take = min(c[j], remaining/V[j])
            total += take*score[j]
            remaining -= V[j]*take
        assert remaining == 0
        return total
    rowsum = cw([F(1)]*N)
    score = [F(0)]*N
    for (i,j), value in G.items():
        score[j] += V[i]*K*value
    automatic = kp(score)
    assert rowsum == F(caps['rowsum']) and automatic == F(caps['automatic_normalization'])
    w = [F(1)]*N
    values = []
    for iteration in range(8):
        z = [F(0)]*N
        for (i,j), value in G.items():
            z[i] += value*w[j]
        scale = max(z)
        w = [F(max(1, (value/scale*(1<<24)).numerator // (value/scale*(1<<24)).denominator),1<<24) for value in z]
        values.append(cw(w))
    assert values == list(map(F,caps['cw_eight']))
    assert w == list(map(F,caps['cw_last_vector']))
    cap = min(rowsum, automatic, *values)
    assert cap == F(caps['best']) == F(50784000700045508326794116432406664685095,42285966962267324045027420025738206642176)
    upper = float.fromhex(caps['lambda_upper_float'])
    assert F(math.nextafter(upper,-math.inf)) < cap <= F(upper)
    assert F(float.fromhex(caps['objective_lower_float'])) <= -cap
    repair = caps['residual_repair']
    assert F(repair['minimum_denominator']) == 1
    assert F(repair['residual']) == kp([score[i]-V[i] for i in range(N)])
    assert 1+max(F(0),F(repair['residual'])) == F(repair['repaired']) == automatic
    result['OT02_'+solver] = {'eight_CW_and_automatic_recomputed':True,'outward_export_and_predecessor_checked':True,'exact_cap':str(cap)}

# Verify every cubic matrix/direction/polynomial and represented-byte allowance
# directly from source-domain data and saved query numbers.
cube = json.loads((BASE/'diagnostics/jc04-native-checkpoint/offline-results.json').read_text())
domains = json.loads((BASE/'diagnostics/jc04-native-checkpoint/discopt-loaded-source.json').read_text())['domains']
counts = Counter()
significant = Counter()
for record in cube['records']:
    counts[record['status']] += 1
    a,b = map(F,record['loaded_box'])
    m,v,t = map(F,record['values'])
    h,k,l = ((m-a,v-a*m,t-a*v) if record['side']=='A' else (b-m,b*m-v,b*v-t))
    assert list(map(F,record['matrix'])) == [h,k,l]
    assert F(record['determinant']) == h*l-k*k
    if record['status'] == 'PSD_nonviolated':
        assert h>=0 and l>=0 and h*l>=k*k
        continue
    u,w = map(F,record['direction'])
    assert h*u*u+2*k*u*w+l*w*w < 0
    square = [u*u,2*u*w,w*w]
    poly = [F(0)]*4
    endpoint = [-a,F(1)] if record['side']=='A' else [b,F(-1)]
    for i,x in enumerate(square):
        for j,y in enumerate(endpoint):
            poly[i+j] += x*y
    assert list(map(F,record['polynomial'])) == poly
    assert poly[0]+poly[1]*m+poly[2]*v+poly[3]*t == F(record['exact_slack'])
    assert record['upward_square_epigraph_safe'] == (poly[2]>=0)
    assert record['upward_cube_epigraph_safe'] == (poly[3]>=0)
    aliases = record['active_aliases']
    coefficient = {}
    boxes = {}
    point = {}
    for name, alias, value, factor in zip(record['names'],aliases,[m,v,t],poly[1:]):
        coefficient[alias] = coefficient.get(alias,F(0))-factor
        domain = domains[int(name[1:])]
        box = F(domain['lb']), F(domain['ub'])
        boxes[alias] = (min(box[0], boxes[alias][0]),max(box[1],boxes[alias][1])) if alias in boxes else box
        if alias in point:
            assert point[alias] == value
        point[alias] = value
    coefficient = {n:x for n,x in coefficient.items() if x}
    scale = max(map(abs,coefficient.values()))
    exact = {n:x/scale for n,x in coefficient.items()}
    stored = {n:F(float.fromhex(x)) for n,x in record['final_coefficients_hex'].items()}
    assert set(stored) == set(exact)
    error = sum(max((stored[n]-x)*edge for edge in boxes[n]) for n,x in exact.items())
    rhs = F(float.fromhex(record['final_rhs_hex']))
    assert error == F(record['exact_compensation']) and rhs >= poly[0]/scale+error
    violation = sum(x*point[n] for n,x in stored.items())-rhs
    assert violation == F(record['final_exact_violation'])
    assert (violation>0) == (record['status']=='violated_certified_original_graph')
    if violation>0:
        lower,upper = map(F,record['native_efficacy_exact_enclosure'])
        norm2 = sum(x*x for x in stored.values())
        assert 0<lower<=upper and lower*lower*norm2 <= violation*violation <= upper*upper*norm2
        if lower > F(1,10000):
            significant[record['checkpoint']] += 1
assert counts == {'PSD_nonviolated':171,'violated_certified_original_graph':129,'nonviolated_after_allowance':12}
assert significant == {0:25,1:37}
result['JC04_all312_records'] = {'counts':dict(counts),'above_root_threshold':dict(significant),'new_native_rows_inserted':0}

# Independent rational reflection probes and both fan decompositions.
reflection_count = 0
for x,y in product([F(-2),F(0),F(1,3),F(1),F(3)],repeat=2):
    for f,g in product([0,1], repeat=2):
        left = (f+(1-2*f)*x)*(g+(1-2*g)*y)
        right = f*g+f*(1-2*g)*y+(1-2*f)*g*x+(1-2*f)*(1-2*g)*x*y
        assert left == right
        assert (f+(1-2*f)*x)**2 == f-2*f*x+x*x
        reflection_count += 1
for a,b,c,d,e in product([F(0),F(1,3),F(2)],repeat=5):
    fan = a*a+b*b+c*c+d*d+e*e-2*a*b-2*b*c-2*c*d-2*d*e+2*a*c+2*b*d+2*c*e
    identity = (b-c+d-e)**2+a*a+2*a*c+2*(e-a)*b if e>=a else (a-b+c-d)**2+e*e+2*e*c+2*(a-e)*d
    assert fan == identity and fan >= 0
result['path_reflection_probes'] = reflection_count
result['path_fan_identity_probes'] = 3**5
result['authority'] = 'Reviewer-only independent arithmetic on saved inputs; no submitted checker/capture/solver was executed. Finite probes supplement explicit algebraic proofs, not speed or global source-coverage claims.'
(OUT/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
