#!/usr/bin/env python3
"""Bounded exact projector-proposal evaluation on one reviewed retained LP."""
from fractions import Fraction as F
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(root, package):
    exact = module('shared_affine_exact', HERE/'check_exact.py')
    acquisition = json.loads((package/'acquisition.json').read_text())
    relaxation = json.loads((package/'relaxation.json').read_text())
    parser_path = root/acquisition['parser']
    assert sha(parser_path) == acquisition['parser_sha256']
    reader = module('shared_affine_raw_reader', parser_path)
    source = root/acquisition['source']
    assert sha(source) == acquisition['source_sha256'] == relaxation['source_sha256']
    raw = reader.read(source)
    assert len(raw['bounds']) == 33
    assert raw['bounds'] == [tuple(map(F, bound)) for bound in relaxation['bounds']]
    assert raw['obj'] == {int(k):F(v) for k,v in relaxation['objective'].items()}
    defs = reader.path_definitions(raw)
    assert set(defs) == set(range(13,33))
    for i in range(5):
        for j in range(4):
            w = 13+4*i+j
            y = (5 if i<2 else 9)+j
            assert len(defs[w]) == 1 and set(defs[w][0][1]) == {i,y}
    expected = {}
    def add(name, lin, lo, hi):
        assert name not in expected
        expected[name] = ({k:F(v) for k,v in lin.items()},lo,hi)
    for i,row in enumerate(raw['rows']):
        if not row['quad']:
            add('raw:'+str(i)+':'+row['name'],row['lin'],
                None if row['lo']=='-INF' else F(row['lo']),
                None if row['hi']=='INF' else F(row['hi']))
    for pool, sources in enumerate([list(range(2)),list(range(2,5))]):
        for j in range(4):
            y=5+4*pool+j
            c,d=raw['bounds'][y]
            for q in sources:
                w=13+4*q+j
                a,b=raw['bounds'][q]
                add('mc:'+str(w)+':lower-a',{w:1,y:-a,q:-c},-a*c,None)
                add('mc:'+str(w)+':lower-b',{w:1,y:-b,q:-d},-b*d,None)
                add('mc:'+str(w)+':upper-b',{w:1,y:-b,q:-c},None,-b*c)
                add('mc:'+str(w)+':upper-a',{w:1,y:-a,q:-d},None,-a*d)
            add('column:'+str(y),{**{13+4*q+j:F(1) for q in sources},y:F(-1)},F(0),F(0))
        cap=raw['rows'][5+pool]
        assert cap['lin']=={13+4*q+j:F(1) for q in sources for j in range(4)}
        assert cap['lo']=='-INF' and F(cap['hi'])==75
        for q in sources:
            add('rlt:pool:'+str(pool)+':q:'+str(q),{**{13+4*q+j:F(1) for j in range(4)},q:F(-75)},None,F(0))
    assert len(expected)==len(relaxation['rows'])==130
    rows=[]
    for row in relaxation['rows']:
        coeffs={int(k):F(v) for k,v in row['lin'].items()}
        lo=None if row['lo'] is None else F(row['lo'])
        hi=None if row['hi'] is None else F(row['hi'])
        assert expected.pop(row['name'])==(coeffs,lo,hi)
        rows.append((row['name'],coeffs,lo,hi))
    assert not expected
    point=list(map(F,acquisition['current_point']))
    value=lambda z:sum(c*z[v] for v,c in raw['obj'].items())
    def violations(z):
        bad=[]
        for v,(lo,hi) in enumerate(raw['bounds']):
            if not lo<=z[v]<=hi:
                bad.append(dict(name='bound:'+str(v),value=z[v],lo=lo,hi=hi))
        for name,coeff,lo,hi in rows:
            activity=sum(c*z[v] for v,c in coeff.items())
            if (lo is not None and activity<lo) or (hi is not None and activity>hi):
                bad.append(dict(name=name,value=activity,lo=lo,hi=hi))
        if value(z)>F(acquisition['cutoff']):
            bad.append(dict(name='cutoff',value=value(z),hi=F(acquisition['cutoff'])))
        return bad
    assert not violations(point)
    lower=F(acquisition['lower_certificate']['lower'])
    residual={v:raw['obj'].get(v,F(0)) for v in range(33)}
    rhs=F(0)
    for rid,m in acquisition['lower_certificate']['raw_upper_multipliers'].items():
        multiplier=F(m)
        row=raw['rows'][int(rid)]
        assert multiplier>=0 and not row['quad'] and row['hi']!='INF'
        rhs-=multiplier*F(row['hi'])
        for v,c in row['lin'].items():
            residual[v]+=multiplier*c
    assert rhs==lower==value(point)==F(acquisition['current_value'])
    assert all(v>=0 for v in residual.values())
    assert all(raw['bounds'][j][0]>=0 for j,v in residual.items() if v)
    original=list(map(F,acquisition['original_incumbent']))
    assert not violations(original)
    for w,ds in defs.items():
        _,(a,b)=ds[0]
        assert original[w]==original[a]*original[b]
    # Fixed-input slice: all first13 original coordinates remain point values;
    # all20 W vary. Even constant substituted rows are checked.
    e,a,labels=[],[],[]
    zbar=point[13:]
    for name,coeff,lo,hi in rows:
        fixed=sum(c*point[v] for v,c in coeff.items() if v<13)
        vector=[coeff.get(v,F(0)) for v in range(13,33)]
        act=sum(x*y for x,y in zip(vector,zbar))
        if lo is not None and hi is not None and lo==hi:
            assert act==lo-fixed
            e.append(vector)
        else:
            if hi is not None:
                a.append(vector);labels.append((name+':upper',hi-fixed-act))
            if lo is not None:
                a.append([-v for v in vector]);labels.append((name+':lower',act-(lo-fixed)))
    for j,(lo,hi) in enumerate(raw['bounds'][13:]):
        a.append([F(i==j) for i in range(20)]);labels.append(('bound:'+str(13+j)+':upper',hi-zbar[j]))
        a.append([F(-int(i==j)) for i in range(20)]);labels.append(('bound:'+str(13+j)+':lower',zbar[j]-lo))
    p=exact.projector(e,20)
    ap=exact.mm(a,p)
    c=[raw['obj'].get(v,F(0)) for v in range(13,33)]
    cp=exact.mm([c],p)[0]
    signatures=[]
    for pool, sources in enumerate([list(range(2)),list(range(2,5))]):
        cols=[[F(1)]+[raw['rows'][11+6*j+k]['lin'].get(13+4*i+j,F(0))
                        for j in range(4) for k in range(6)] for i in sources]
        rank=len(exact.row_basis(exact.transpose(cols)))
        assert rank==len(sources)
        signatures.append(dict(pool=pool,sources=sources,columns=cols,rank=rank))
    reports=[]
    for q in range(5):
        pool=0 if q<2 else 1
        support=[4*q+j for j in range(4)]
        delta=[point[q]*point[5+4*pool+j]-point[13+4*q+j] for j in range(4)]
        h,lam,witness=exact.patch(p,support,delta)
        assert witness is None
        changed=point[:13]+[z+hvalue for z,hvalue in zip(zbar,h)]
        assert all(changed[13+4*q+j]==point[q]*point[5+4*pool+j] for j in range(4))
        assert all(v==0 for v in exact.mv(e,h))
        compiled=exact.mv([[row[j] for j in support] for row in ap],lam)
        direct=exact.mv(a,h)
        assert compiled==direct
        bad=violations(changed)
        expected_bad=[name for (name,slack),change in zip(labels,compiled) if change>slack]
        assert bool(expected_bad)==bool([v for v in bad if v['name']!='cutoff'])
        rho=sum(cp[j]*v for j,v in zip(support,lam))
        assert value(changed)==lower+rho
        reports.append(dict(selected_q=q,pool=pool,support_raw=[j+13 for j in support],
            delta=delta,lambda_values=lam,patch=h,point=changed,value=value(changed),
            increase=rho,pass_flag=not bad,violations=bad,
            compiled_violations=expected_bad,below_original_gap_threshold=value(changed)<lower+6))
    return dict(source=acquisition['source'],source_sha256=sha(source),
        package=str(package.relative_to(root)) if package.is_relative_to(root) else str(package),
        acquisition_sha256=sha(package/'acquisition.json'),relaxation_sha256=sha(package/'relaxation.json'),
        raw_row_count=130,original_coordinates=list(range(13)),residual_coordinates=list(range(13,33)),
        true_equalities_including_constants=len(e),nonzero_equality_rank=len(exact.row_basis(e)),
        inequality_sides_including_bounds=len(a),current_value=lower,
        original_incumbent_value=value(original),original_strict_gap=F(6),
        complete_terminal_signatures=signatures,proposals=reports)


def encode(obj):
    if isinstance(obj,F):return str(obj)
    raise TypeError(type(obj).__name__)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo-root',type=Path,default=Path.cwd())
    parser.add_argument('--package',type=Path)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    root=args.repo_root.resolve()
    package=args.package or root/'research-20261026-bound-tightening/reviews/inputs/retained-certificate-acquisition-r1'
    result=run(root,package.resolve())
    text=json.dumps(result,default=encode,indent=2,sort_keys=True)+'\n'
    if args.output is not None:args.output.write_text(text)
    else:assert (HERE/'retained-evaluation.json').read_text()==text
    for r in result['proposals']:
        print('q',r['selected_q'],'pass',r['pass_flag'],'increase',r['increase'],
              'violations',[(v['name'],str(v['value'])) for v in r['violations']])


if __name__=='__main__':main()
