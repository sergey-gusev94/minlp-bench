"""Pinned nominal sppb0pq full LP and exactly two q85 graph-face models."""
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
TOPIC=next(p for p in HERE.parents if (p/'PROGRAM.md').is_file())
RCE=TOPIC/'reviews/inputs/retained-coupled-economic-data-r1/model.py'
RCE_SHA='2037a0bbd41370b57675b9d7fa3de258c8b29f7d34735d30ff1103c2a0d2ea49'
ROOT=TOPIC/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/primal-certificate.json'
ROOT_SHA='11c5acdea1c2d30f9196e4aae8af509702349e8123cc3df8a5d0fde339073bef'
LOWER=TOPIC/'reviews/inputs/retained-coupled-economic-data-r1/artifacts/lower-certificate.json'
LOWER_SHA='b846879dd05dd5c4c4da4a7fe934fc90510a799d62c19701b29c414a8a727cb1'
CI=TOPIC/'reviews/inputs/retained-coupled-incumbent-r1/incumbent.json'
CI_SHA='c143717757a4796c0e98fda7fa94055c2ba328fcf34331054204811ea73d4275'
NOMINAL_SHA='85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec'
Q=85
STAR=tuple(range(922,927))
U=F(-40835)
VALUES={'zero':F(0),'twentieth':F(1,20)}


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def driver():
    assert sha(RCE)==RCE_SHA
    spec=importlib.util.spec_from_file_location('frozen_rce',RCE)
    rce=importlib.util.module_from_spec(spec);spec.loader.exec_module(rce)
    return rce


def build():
    rce=driver();m=rce.build()
    assert rce.fingerprint(m)==NOMINAL_SHA and len(m['rows'])==5705
    assert m['raw']['bounds'][Q]==(F(0),F(1))
    assert tuple(w for w,p in m['products'].items() if p['q']==Q)==STAR
    assert [m['products'][w]['y'] for w in STAR]==list(range(299,304))
    return m


def face(key,nominal=None):
    t=VALUES[key];m=build() if nominal is None else dict(nominal)
    rows=[{'id':f'face:{key}:q85','a':{Q:F(1)},'b':t,'eq':True}]
    for w in STAR:
        y=m['products'][w]['y']
        rows.append({'id':f'face:{key}:graph:{w}',
            'a':{j:a for j,a in [(w,F(1)),(y,-t)] if a},'b':F(0),'eq':True})
    m['rows']=m['rows']+rows
    assert len(m['rows'])==5711 and sum(r['eq'] for r in m['rows'])==138
    assert len({r['id'] for r in m['rows']})==5711
    return m


def rebuild(nominal,lo,hi):
    """Only q85 box, its five MC stars and natural product boxes change."""
    oldlo,oldhi=nominal['raw']['bounds'][Q]
    assert oldlo<=lo<=hi<=oldhi
    replacements={};bounds=list(nominal['raw']['bounds']);bounds[Q]=(lo,hi)
    for w in STAR:
        y=nominal['products'][w]['y'];ly,uy=bounds[y]
        specs=[('ll',[(w,-1),(Q,ly),(y,lo)],lo*ly),
               ('uu',[(w,-1),(Q,uy),(y,hi)],hi*uy),
               ('lu',[(w,1),(Q,-uy),(y,-lo)],-lo*uy),
               ('ul',[(w,1),(Q,-ly),(y,-hi)],-hi*ly)]
        for tag,items,rhs in specs:
            rid=f'mc:{w}:{tag}'
            replacements[rid]={'id':rid,'a':{j:F(a) for j,a in items if a},'b':rhs,'eq':False}
        corners=[lo*ly,lo*uy,hi*ly,hi*uy]
        wl,wu=bounds[w];bounds[w]=(max(wl,min(corners)),min(wu,max(corners)))
        assert bounds[w][0]<=bounds[w][1]
    assert len(replacements)==20
    rows=[replacements.get(r['id'],r) for r in nominal['rows']]
    assert sum(r['id'] in replacements for r in rows)==20
    result=dict(nominal);result['rows']=rows
    result['raw']={**nominal['raw'],'bounds':bounds}
    return result


def fingerprint(m):return driver().fingerprint(m)


def activity(row,x):return sum((a*x[j] for j,a in row['a'].items()),F(0))


def violations(m,x):
    assert len(x)==len(m['raw']['bounds'])
    bad=[]
    for j,(lo,hi) in enumerate(m['raw']['bounds']):
        if not lo<=x[j]<=hi:bad.append((f'box:{j}',str(x[j])))
    for r in m['rows']:
        v=activity(r,x)-r['b']
        if (r['eq'] and v) or (not r['eq'] and v>0):bad.append((r['id'],str(v)))
    return bad


def selected_graph(m,x):
    return {str(w):str(x[w]-x[Q]*x[m['products'][w]['y']]) for w in STAR}


def value(m,x):return sum((a*x[j] for j,a in m['raw']['obj'].items()),F(0))
