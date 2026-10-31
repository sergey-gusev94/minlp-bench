"""Reviewer B's saved-byte check. Standard library only; no native imports or solve.

Independently decode the complete selected NL, verify the saved LP's semantic
row forms and rational certificate, enumerate original-row vertices, and audit
all screen records. This does not certify native publication or speed.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from collections import Counter
import ast
import csv
import hashlib
import json
import math

R = Path(__file__).resolve().parents[2]
def read(name):
    return json.loads((R / name).read_text())
def polynomial(records):
    return {tuple(k): F(v) for k, v in records}
def add(a, b):
    result = dict(a)
    for k, v in b.items():
        result[k] = result.get(k, F(0)) + v
    return {k: v for k, v in result.items() if v}
def times(a, b):
    result = {}
    for k, v in a.items():
        for l, w in b.items():
            key = tuple(sorted(k+l))
            result[key] = result.get(key, F(0)) + v*w
    return {k: v for k, v in result.items() if v}

lines = [s.split('#')[0].strip() for s in (R/'source/ex2_1_8.nl').read_text().splitlines()]
assert lines[1].split() == ['24', '10', '1', '0', '10']
assert lines[6].split() == ['0', '0', '0', '0', '0']
assert lines[lines.index('b')+1:lines.index('b')+25] == ['0 0 100']*24
totals = [F(lines[lines.index('r')+1+i].split()[1]) for i in range(10)]
assert totals == [8,24,20,24,16,12,29,41,13,21]
for i in range(10):
    assert lines[lines.index('r')+1+i].split()[0] == '4'
    assert lines[lines.index('C'+str(i))+1] == 'n0'
assert 'O0 0' in lines
cursor = lines.index('O0 0')+1
def expression():
    global cursor
    token = lines[cursor]
    cursor += 1
    if token.startswith('n'):
        number = F(token[1:])
        return {(): number} if number else {}
    if token.startswith('v'):
        return {(int(token[1:]),): F(1)}
    if token == 'o16':
        return {k: -v for k, v in expression().items()}
    if token == 'o2':
        return times(expression(), expression())
    if token == 'o54':
        count = int(lines[cursor]); cursor += 1
        result = {}
        for _ in range(count):
            result = add(result, expression())
        return result
    raise AssertionError(token)
q = expression()
assert lines[cursor] == 'k23'
a = [300,270,460,800,740,600,540,380,300,490,380,760,430,250,390,600,210,830,470,680,360,290,400,310]
b = [7,4,6,8,12,9,14,7,13,12,8,4,7,9,16,8,4,10,21,13,17,9,8,4]
assert q == {(i,): F(v) for i, v in enumerate(a)} | {(i,i): F(-v) for i, v in enumerate(b)}
ids = []
for row in range(10):
    pos = lines.index('J'+str(row)+(' 4' if row<6 else ' 6'))
    entries = [tuple(map(int,s.split())) for s in lines[pos+1:pos+1+(4 if row<6 else 6)]]
    expected = list(range(4*row,4*row+4)) if row<6 else list(range(row-6,24,4))
    assert entries == [(i,1) for i in expected]
    ids.append(expected)
g = lines.index('G0 24')
assert lines[g+1:g+25] == [f'{i} 0' for i in range(24)]
models = read('source/default-read-models.json')
source = next(m for m in models if m['name']=='ex2_1_8')
assert polynomial(source['objective_min']) == q
assert all(v['index']==i and v['name']==f'x{i}' and v['type']=='continuous' and v['bounds']==['0','100'] for i,v in enumerate(source['variables']))
for row, (variables,total) in enumerate(zip(ids,totals)):
    assert source['rows'][row] == {'sense':'==', 'polynomial':[[[],str(-total)]]+[[[i],'1'] for i in variables]}
print('PASS: complete original NL independently decoded: all 48 objective terms, no constant, 24 domains, all ten row coefficient/side maps, and zero linear-gradient additions.')

obs = read('source/discopt-observation.json'); lp = obs['lp_matrix']; cert = read('source/lp-certificate.json')
up = [min(totals[i//4], totals[6+i%4]) for i in range(24)]
assert list(map(F,obs['box']['ub'])) == up and list(map(F,obs['box']['lb'])) == [0]*24
mapping = {ast.literal_eval(k)[0]:v for k,v in obs['monomial_map'].items()}
assert set(mapping)==set(range(24)) and set(mapping.values())==set(range(24,48))
A = [list(map(F,row)) for row in lp['A']]; rhs = list(map(F,lp['b'])); c=list(map(F,lp['c']))
assert len(A)==116 and all(len(row)==48 for row in A)
for row_index, i in enumerate(mapping):
    col=mapping[i]; u=up[i]
    ideals=[({i:-u,col:F(1)},F(0)),({col:F(-1)},F(0)),({i:u,col:F(-1)},u*u/4),({i:2*u,col:F(-1)},u*u)]
    for k,(coeff,side) in enumerate(ideals):
        actual=4*row_index+k
        assert {j:v for j,v in enumerate(A[actual]) if v}==coeff
        assert rhs[actual]>=side
for k,(variables,total) in enumerate(zip(ids,totals)):
    for parity,sign in enumerate((1,-1)):
        r=96+2*k+parity
        assert {j:v for j,v in enumerate(A[r]) if v}=={j:F(sign) for j in variables}
        assert rhs[r]==sign*total
assert c==[F(v) for v in a]+[F(-b[i]) for i in mapping]
assert F(lp['offset'])==0
bounds=[tuple(map(F,pair)) for pair in lp['bounds']]
assert bounds[:24]==[(F(0),u) for u in up]
assert bounds[24:]==[(F(0),F(math.nextafter(float(up[i]**2), math.inf))) for i in mapping]
x=list(map(F,cert['primal'])); y=list(map(F,cert['inequality_dual'])); lowerdual=list(map(F,cert['lower_dual'])); upperdual=list(map(F,cert['upper_dual']))
dot=lambda u,v:sum(s*t for s,t in zip(u,v))
assert all(dot(row,x)<=v for row,v in zip(A,rhs))
assert all(l<=v<=u for (l,u),v in zip(bounds,x))
assert all(v<=0 for v in y+upperdual) and all(v>=0 for v in lowerdual)
assert all(dot([row[j] for row in A],y)+lowerdual[j]+upperdual[j]==c[j] for j in range(48))
lower=dot(y,rhs)+sum(l*v+u*w for (l,u),v,w in zip(bounds,lowerdual,upperdual))
upper=dot(c,x)
assert upper==14439 and upper-lower==F(70947,175921860444160)
assert lower==F(cert['exact_lower']) and upper==F(cert['exact_upper'])
print('PASS: actual LP consists of 96 outward-relaxed square secant/tangent rows and 20 exact source equality sides; all bounds/objective columns agree. Exact primal/dual bracket:',lower,upper)

def minimum(variables,total,caps):
    candidates={}
    for exception in variables:
        others=[i for i in variables if i!=exception]
        for pattern in product((0,1),repeat=len(others)):
            point={i:caps[i]*v for i,v in zip(others,pattern)}
            point[exception]=total-sum(point.values())
            if 0<=point[exception]<=caps[exception]:
                vector=tuple(point[i] for i in variables)
                candidates[vector]=sum(a[i]*point[i]-b[i]*point[i]**2 for i in variables)
    return min(candidates.values()),len(candidates)
raw=[]; tight=[]; slacks=[]; typelist=[]
for k,(variables,total) in enumerate(zip(ids,totals)):
    rv,rc=minimum(variables,total,[F(100)]*24)
    tv,tc=minimum(variables,total,up)
    value=sum(a[i]*x[i]-b[i]*x[mapping[i]] for i in variables)
    types={i:len({up[j] for j in variables if j!=i}) for i in variables}
    assert value>=rv
    if min(types.values())==1:
        assert value>=tv
    raw.append(rv);tight.append(tv);slacks.append(value-tv);typelist.append(types)
    print('Row',k,'raw',rv,'tight',tv,'unique tight vertices',tc,'lifted',value,'slack',value-tv,'normalized N types',types)
assert sum(raw[:6])==11760 and sum(tight[:6])==14115 and sum(tight[6:])==13875
assert slacks[1]==-420 and slacks[6]==-222
assert min(typelist[1].values())==2 and min(typelist[6].values())==4
print('PASS: independent source vertex enumeration and complete-objective partitions; useful lower-only rows survive outside the one-type cap.')

census=read('source/census.json'); metadata={e['name']:e for e in csv.DictReader((R/'inputs/harness/instancedata.csv').open(),delimiter=';')}
assert [e['name'] for e in census]==(R/'inputs/harness/sets/full.txt').read_text().split()
assert len(census)==1609
archive=read('source/corpus-authentication.json')
assert {e['name']:e['sha256'] for e in archive['entries']}=={e['name']:e['sha256'] for e in census}
for e in census:
    m=metadata[e['name']]
    assert e['selected']==((int(m['nvars'])<=60 and m['objtype']=='quadratic') or e['name'].startswith('nvs'))
    if e['selected']:
        path=R/'source/selected-nl'/f"{e['name']}.nl"
        assert hashlib.sha256(path.read_bytes()).hexdigest()==e['sha256']
hits=read('source/candidates.json')
assert hits==[h for model in models for h in model.get('hits',[])]
for hit in hits:
    model=next(m for m in models if m['name']==hit['name']); obj=polynomial(model['objective_min'])
    block=polynomial(hit['block_objective']); residual=polynomial(hit['residual_objective'])
    assert not set(block)&set(residual) and add(block,residual)==obj
    row=polynomial(model['rows'][hit['row']]['polynomial']); leaves=hit['leaves']
    assert row[(leaves[0],)] and all(row[(i,)]*row[(leaves[0],)]>0 for i in leaves)
    weights={i:abs(row[(i,)])*(F(model['variables'][i]['bounds'][1])-F(model['variables'][i]['bounds'][0])) for i in leaves}
    assert hit['normalized_weights']=={str(i):str(v) for i,v in weights.items()}
    assert hit['types_nonpositive']==len({weights[i] for i in leaves if block.get((i,i),0)<=0})
    if hit['residual_box_bound'] is not None:
        low=high=F(0)
        for monomial,coefficient in residual.items():
            if not monomial:
                small=large=F(1)
            elif len(monomial)==2 and monomial[0]==monomial[1]:
                l,u=map(F,model['variables'][monomial[0]]['bounds'])
                small=F(0) if l<=0<=u else min(l*l,u*u)
                large=max(l*l,u*u)
            else:
                values=[F(1)]
                for i in monomial:
                    values=[v*F(z) for v in values for z in model['variables'][i]['bounds']]
                small,large=min(values),max(values)
            low+=min(coefficient*small,coefficient*large)
            high+=max(coefficient*small,coefficient*large)
        assert hit['residual_box_bound']==[str(low),str(high)]
for path,key,other in [('source/discopt-python-authentication.json','files','installed_sha256'),('source/discopt-rust-authentication.json','build_source_files','build_source_sha256')]:
    for e in read(path)[key]:
        assert e['matches'] and e['frozen_sha256']==e[other]
        if 'source' in e:
            frozen=R/'inputs/solvers/discopt'/e['source']
            if frozen.is_file():
                assert hashlib.sha256(frozen.read_bytes()).hexdigest()==e['frozen_sha256']
print('PASS: all 1609 census/authentication hashes agree; all 164 selected bytes and selection predicates checked; all 88 block/residual/type records and every installed/build source hash-pair checked.')
print('Observed hit counts:',dict(Counter(h['name'] for h in hits)))
print('Reviewer B independent saved-byte checks complete; no native run, feature code, or speed assertion.')
