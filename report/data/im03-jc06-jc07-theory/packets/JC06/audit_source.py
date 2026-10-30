"""JC06 bounded reader/source screen. Reads only; outputs belong to this packet.

No solve, feature, presolve, LP reconstruction or frozen capture is run.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import csv
import hashlib
import json
import math
import subprocess
import time
import zipfile

HERE = Path(__file__).resolve().parent
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
REPO = '/home/sgusev/repo/discopt-dev'
CORPUS = Path('/home/sgusev/minlp-bench-data/minlplib')

def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''): h.update(b)
    return h.hexdigest()

def plus(a, b, sign=1):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, F(0)) + sign*v
    return {k:v for k,v in r.items() if v}

def times(a, b):
    r = {}
    for k,v in a.items():
        for l,w in b.items():
            mon = tuple(sorted(k+l))
            if len(mon)>2: raise ValueError('degree > 2')
            r[mon] = r.get(mon,F(0))+v*w
    return {k:v for k,v in r.items() if v}

def polynomial(e):
    name = type(e).__name__
    if name == 'Constant': return {(): F(float(e.value))} if e.value else {}
    if name == 'Variable': return {(e._index,):F(1)}
    if name == 'UnaryOp' and e.op in ('neg','-'):
        return {k:-v for k,v in polynomial(e.operand).items()}
    if name == 'BinaryOp':
        a,b = polynomial(e.left),polynomial(e.right)
        if e.op == '+': return plus(a,b)
        if e.op == '-': return plus(a,b,-1)
        if e.op == '*': return times(a,b)
        if e.op == '/' and set(b)=={()}: return {k:v/b[()] for k,v in a.items()}
        if e.op == '**' and b == {():F(2)}: return times(a,a)
    raise ValueError('unsupported '+name+':'+str(getattr(e,'op','')))

def encode(p): return [[list(k),str(v)] for k,v in sorted(p.items())]
def decode(p): return {tuple(k):F(v) for k,v in p}
def number(v): return str(F(float(v))) if math.isfinite(float(v)) else str(float(v))

def cycle(n, edges):
    parent=list(range(n))
    def root(i):
        while parent[i]!=i: i=parent[i]
        return i
    for i,j in edges:
        a,b=root(i),root(j)
        if a==b: return True
        parent[a]=b
    return False

def main():
    t0=time.perf_counter()
    expected=json.loads((HERE/'inputs/jc07/source/default-read-models.json').read_text())
    names=(HERE/'inputs/harness/sets/full.txt').read_text().split()
    meta={r['name']:r for r in csv.DictReader((HERE/'inputs/harness/instancedata.csv').open(),delimiter=';')}
    selected=[n for n in names if (int(meta[n]['nvars'])<=60 and meta[n]['objtype']=='quadratic') or n.startswith('nvs')]
    assert selected==[d['name'] for d in expected] and len(selected)==164
    pins=(HERE/'inputs/harness/data/minlplib.sha256').read_text()
    assert digest(CORPUS/'minlplib_nl.zip') in pins
    assert digest(HERE/'inputs/harness/instancedata.csv') in pins
    nl_checks=[]
    with zipfile.ZipFile(CORPUS/'minlplib_nl.zip') as z:
        for e in expected:
            n=e['name']; p=HERE/'inputs/nl'/(n+'.nl')
            h=digest(p)
            assert h==e['sha256']==digest(CORPUS/'nl'/(n+'.nl'))
            assert hashlib.sha256(z.read('minlplib/nl/'+n+'.nl')).hexdigest()==h
            nl_checks.append({'name':n,'sha256':h})
    # Authenticate the installed Python package against immutable Git before import.
    site=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages/discopt')
    auth=[]
    for p in sorted(site.rglob('*.py')):
        rel='python/discopt/'+str(p.relative_to(site))
        blob=subprocess.check_output(['git','-C',REPO,'show',BASE+':'+rel])
        h=hashlib.sha256(blob).hexdigest()
        assert digest(p)==h
        auth.append({'source':rel,'sha256':h})
    assert len(auth)==377
    rust=json.loads((HERE/'inputs/jc07/source/discopt-rust-authentication.json').read_text())
    assert rust['source_commit']==BASE and rust['all_build_inputs_match']
    for row in rust['build_source_files']:
        blob=subprocess.check_output(['git','-C',REPO,'show',BASE+':'+row['path']])
        assert hashlib.sha256(blob).hexdigest()==row['frozen_sha256']==row['build_source_sha256']
    wheel=Path(rust['wheel']); assert digest(wheel)==rust['wheel_sha256']
    extensions=list(site.glob('_rust*.so')); assert len(extensions)==1
    extension_sha=digest(extensions[0]); assert extension_sha==rust['installed_extension_sha256']
    with zipfile.ZipFile(wheel) as z:
        members=[n for n in z.namelist() if n.endswith('.so') and '/_rust' in n]
        assert len(members)==1
        assert hashlib.sha256(z.read(members[0])).hexdigest()==extension_sha
    from discopt.modeling import from_nl
    loaded=[]; failures=[]; rows=[]; counters=Counter()
    for e in expected:
        n=e['name']; m=from_nl(str(HERE/'inputs/nl'/(n+'.nl')))
        try: obj=polynomial(m._objective.expression)
        except ValueError as exc:
            assert 'failure' in e
            failures.append({'name':n,'failure':str(exc),'historical_failure':e['failure']})
            continue
        assert 'objective_min' in e
        sense=m._objective.sense.value
        if sense=='maximize': obj={k:-v for k,v in obj.items()}
        assert encode(obj)==e['objective_min'] and sense==e['original_sense']
        variables=[{'index':i,'name':v.name,'type':v.var_type.value,'bounds':[number(v._lb),number(v._ub)]} for i,v in enumerate(m._variables)]
        assert variables==e['variables']
        fresh=[]
        for c,old in zip(m._constraints,e['rows'],strict=True):
            try: p=polynomial(c.body); p=plus(p,{():F(float(c.rhs))},-1)
            except ValueError as exc:
                assert 'failure' in old
                fresh.append({'sense':c.sense,'failure':str(exc)})
                continue
            row={'sense':c.sense,'polynomial':encode(p)}
            assert row==old; fresh.append(row)
        loaded.append({'name':n,'sha256':e['sha256'],'variables':variables,'original_sense':sense,'objective_min':encode(obj),'rows':fresh})
        for ri,row in enumerate(fresh):
            if row['sense']!='==' or 'polynomial' not in row: continue
            p=decode(row['polynomial']); co={k[0]:v for k,v in p.items() if len(k)==1}
            if any(len(k)>1 for k in p) or not 2<=len(co)<=12: continue
            if not (all(v>0 for v in co.values()) or all(v<0 for v in co.values())): continue
            support=sorted(co); local={k:v for k,v in obj.items() if k and set(k)<=set(support)}
            edges=[k for k in local if len(k)==2 and k[0]!=k[1]]
            reasons=[]
            if not edges: reasons.append('no induced objective product')
            elif cycle(len(variables),edges): reasons.append('induced graph is not a forest')
            if any(v>0 for k,v in local.items() if len(k)==2 and k[0]==k[1]): reasons.append('positive square in minimization direction')
            if any(variables[i]['type']!='continuous' for i in support): reasons.append('integer coordinate requires relaxation authority')
            if any(variables[i]['bounds'][0]=='-inf' for i in support): reasons.append('no finite lower shift')
            assert reasons # No source passes even the cheap necessary gates.
            triangle=next(([a,b,c] for a in support for b in support for c in support if a<b<c and all(tuple(sorted(t)) in edges for t in [(a,b),(a,c),(b,c)])),None)
            rows.append({'name':n,'row':ri,'support':support,'resource_row':row,'block_objective_min':encode(local),'residual_objective_min':encode({k:v for k,v in obj.items() if k not in local}),'edges':[list(k) for k in edges],'triangle':triangle,'reasons':reasons})
            counters['rows']+=1; counters['product_rows' if edges else 'zero_product_rows']+=1
    assert counters==Counter(rows=124,zero_product_rows=120,product_rows=4)
    result={'status':'PASS: source deferral','ready_for_code':False,'selection': 'official full-set metadata quadratic objectives <=60 variables plus every nvs prefix; stored explicit sign-uniform affine equalities on 2..12 coordinates; entire induced objective direction, no direction search','counts':dict(counters),'selected':164,'expanded_objectives':len(loaded),'objective_failures':failures,'rows':rows,'native_LP_points_acquired':0,'elapsed_diagnostic_seconds':time.perf_counter()-t0,'performance_evidence':False}
    for filename,data in [('source-screen.json',result),('source-models.json',loaded),('reader-authentication.json',{'commit':BASE,'all_match':True,'files':auth,'selected_nl':nl_checks,'extension_sha256':extension_sha,'wheel_sha256':rust['wheel_sha256'],'historical_build_inputs':len(rust['build_source_files']),'limit':'Fresh source/wheel/extension hashes renew the preserved source/build/wheel chain; no fresh reproducible rebuild or full toolchain attestation.'})]:
        (HERE/filename).write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('rows','objective_failures')},indent=2))

if __name__=='__main__': main()
