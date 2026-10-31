#!/usr/bin/env python3
"""One fixed Adhya2 PQ certificate calculation; exact, standard library only.

No solver is invoked. This enumerates 5x5 bases of four named terminal
polyhedra and verifies each chosen raw-row lower certificate directly.
"""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json

HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'research-20261026-bound-tightening/PROGRAM.md').is_file())
PARSER=ROOT/'research-20261026-bound-tightening/audit/native-structure-fit/check_structure.py'
SPEC=importlib.util.spec_from_file_location('sf',PARSER)
SF=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(SF)
MODEL=ROOT/'research-20261002-convexification/experiments/campaign-v1/snapshot/original-osil/pooling_adhya2pq.osil'


def square(a,b):
    n=len(b); aug=[list(row)+[rhs] for row,rhs in zip(a,b)]
    for j in range(n):
        k=next((k for k in range(j,n) if aug[k][j]),None)
        if k is None:return None
        aug[j],aug[k]=aug[k],aug[j]
        t=aug[j][j];aug[j]=[x/t for x in aug[j]]
        for k in range(n):
            if k!=j:
                t=aug[k][j]
                if t:aug[k]=[x-t*y for x,y in zip(aug[k],aug[j])]
    return [r[-1] for r in aug]


def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))


def terminal_certificate(d,term):
    cap=d['rows'][term['capacity_row']]
    ws=sorted(cap['lin']);assert len(ws)==5
    c=[d['obj'].get(w,F(0)) for w in ws]
    qs=term['quality_rows']
    a=[[d['rows'][r]['lin'].get(w,F(0)) for w in ws] for r in qs]
    assert len(a)==6
    assert all(d['rows'][r]['lo']=='-INF' and F(d['rows'][r]['hi'])==0 for r in qs)
    assert cap['lo']=='-INF' and all(x==1 for x in cap['lin'].values())
    nonnegative=[[-F(i==j) for i in range(5)] for j in range(5)]
    inequalities=a+nonnegative
    candidates=[]; tried=0
    for active in combinations(range(11),4):
        tried+=1
        basis=[[F(1)]*5]+[inequalities[k] for k in active]
        x=square(basis,[F(1)]+[F(0)]*4)
        if x is None or any(dot(row,x)>0 for row in inequalities):continue
        kappa=dot(c,x)
        z=square(list(map(list,zip(*basis))),c)
        assert z is not None and z[0]==kappa
        if any(v>0 for v in z[1:]):continue
        lam={qs[k]:-z[t+1] for t,k in enumerate(active) if k<6 and z[t+1]}
        mu=-kappa
        assert mu>=0
        residual=[c[j]+mu+sum(lam.get(r,F(0))*a[k][j] for k,r in enumerate(qs)) for j in range(5)]
        assert all(r>=0 for r in residual)
        demand=F(cap['hi'])
        actual=[demand*v for v in x]
        assert dot(c,actual)==-demand*mu
        candidates.append((kappa,x,lam,residual,actual))
    if not candidates:
        # This fixed terminal may admit only zero throughput. Search a small
        # quality-row certificate c+A^T lambda>=0, lambda>=0; verify directly.
        constraints=list(map(list,zip(*a)))+[[F(i==j) for i in range(6)] for j in range(6)]
        rhs=[-v for v in c]+[F(0)]*6
        extra_tried=0
        for active in combinations(range(11),6):
            extra_tried+=1
            z=square([constraints[i] for i in active],[rhs[i] for i in active])
            if z is None or any(v<0 for v in z):continue
            residual=[c[j]+sum(z[k]*a[k][j] for k in range(6)) for j in range(5)]
            if any(r<0 for r in residual):continue
            return dict(cap_row=term['capacity_row'],quality_rows=qs,paths=ws,capacity=F(cap['hi']),
                        kappa=F(0),capacity_multiplier=F(0),
                        quality_multipliers={r:v for r,v in zip(qs,z) if v},
                        residual=residual,normalized_primal=None,primal=[F(0)]*5,
                        normalized_bases_tried=tried,zero_certificate_bases_tried=extra_tried)
        raise AssertionError('no independently verified terminal certificate')
    best=min(candidates,key=lambda t:t[0])
    kappa,x,lam,residual,actual=best
    return dict(cap_row=term['capacity_row'],quality_rows=qs,paths=ws,capacity=F(cap['hi']),
                kappa=kappa,capacity_multiplier=-kappa,quality_multipliers=lam,
                residual=residual,normalized_primal=x,primal=actual,
                normalized_bases_tried=tried,zero_certificate_bases_tried=0)


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def pool_tables(d,mapping):
    defs=SF.path_definitions(d)
    tables=[]
    for pool in mapping['pools']:
        qs=pool['q'];byy={}
        for w,ds in defs.items():
            pair=set(ds[0][1]);overlap=pair&set(qs)
            if overlap:
                q,=overlap;y,=pair-{q};byy.setdefault(y,{})[q]=w
        assert all(set(paths)==set(qs) for paths in byy.values())
        tables.append((qs,byy))
    return tables


def relaxation_rows(d,tables):
    rows=[]
    def row(name,lin,lo=None,hi=None):rows.append(dict(name=name,lin=lin,lo=lo,hi=hi))
    for i,r in enumerate(d['rows']):
        if r['quad']:continue
        row('raw:'+str(i)+':'+r['name'],r['lin'],
            None if r['lo']=='-INF' else F(r['lo']),None if r['hi']=='INF' else F(r['hi']))
    for l,(qs,byy) in enumerate(tables):
        for y,paths in sorted(byy.items()):
            c,dd=d['bounds'][y]
            for q,w in sorted(paths.items()):
                a,b=d['bounds'][q]
                row('mc:'+str(w)+':lower-a',{w:F(1),y:-a,q:-c},-a*c,None)
                row('mc:'+str(w)+':lower-b',{w:F(1),y:-b,q:-dd},-b*dd,None)
                row('mc:'+str(w)+':upper-b',{w:F(1),y:-b,q:-c},None,-b*c)
                row('mc:'+str(w)+':upper-a',{w:F(1),y:-a,q:-dd},None,-a*dd)
            row('column:'+str(y),{w:F(1) for w in paths.values()}|{y:F(-1)},F(0),F(0))
        # Exact raw pool capacity: sum all paths of this pool <=75.
        cap=d['rows'][5+l]
        expected={w:F(1) for paths in byy.values() for w in paths.values()}
        assert cap['lin']==expected and cap['lo']=='-INF' and F(cap['hi'])==75
        for q in qs:
            row('rlt:pool:'+str(l)+':q:'+str(q),
                {paths[q]:F(1) for paths in byy.values()}|{q:-F(cap['hi'])},None,F(0))
    assert len(rows)==130
    return rows


def value(d,point):return sum((c*point[v] for v,c in d['obj'].items()),F(0))


def violations(d,rows,point,cutoff=None,original=False):
    bad=[]
    for v,(x,(lo,hi)) in enumerate(zip(point,d['bounds'])):
        if not lo<=x<=hi:bad.append(dict(location='bound:'+str(v),value=x,lo=lo,hi=hi))
    for r in rows:
        act=sum((c*point[v] for v,c in r['lin'].items()),F(0))
        if (r['lo'] is not None and act<r['lo']) or (r['hi'] is not None and act>r['hi']):
            bad.append(dict(location=r['name'],value=act,lo=r['lo'],hi=r['hi']))
    if cutoff is not None and value(d,point)>cutoff:bad.append(dict(location='cutoff',value=value(d,point),hi=cutoff))
    if original:
        for w,ds in SF.path_definitions(d).items():
            q,y=ds[0][1]
            if point[w]!=point[q]*point[y]:
                bad.append(dict(location='original-product:'+str(w),value=point[w]-point[q]*point[y]))
    return bad


def lower_certificate(d,certs):
    multipliers={}
    for t in certs:
        if t['capacity_multiplier']:multipliers[t['cap_row']]=t['capacity_multiplier']
        multipliers.update(t['quality_multipliers'])
    residual=[d['obj'].get(v,F(0)) for v in range(len(d['names']))]
    rhs=F(0)
    for r,lam in multipliers.items():
        raw=d['rows'][r]
        assert not raw['quad'] and raw['hi']!='INF' and lam>=0
        rhs+=lam*F(raw['hi'])
        for v,c in raw['lin'].items():residual[v]+=lam*c
    assert all(r>=0 for r in residual)
    assert all(lo==0 for lo,hi in d['bounds'])
    lower=-rhs
    assert lower==-F(13220,23)
    return dict(raw_upper_multipliers=multipliers,residual=residual,lower=lower,
                identity='v-L = sum_v residual_v*z_v + sum_r lambda_r*(rhs_r-A_r*z)')


def current_primal(d,tables,certs):
    point=[F(0)]*len(d['names'])
    for t in certs:
        for w,v in zip(t['paths'],t['primal']):point[w]=v
    intervals=[]
    for qs,byy in tables:
        for y,paths in byy.items():point[y]=sum(point[w] for w in paths.values())
        lows=[];ups=[]
        for q in qs:
            assert d['bounds'][q]==(F(0),F(1))
            lo=max(point[paths[q]]/d['bounds'][y][1] for y,paths in byy.items())
            hi=min((point[paths[q]]-point[y]+d['bounds'][y][1])/d['bounds'][y][1] for y,paths in byy.items())
            lows.append(lo);ups.append(hi)
        assert sum(lows)<=1<=sum(ups)
        candidate=list(lows);remaining=1-sum(candidate)
        for i in range(len(candidate)):
            take=min(remaining,ups[i]-candidate[i]);candidate[i]+=take;remaining-=take
        assert remaining==0
        if qs==[0,1]:candidate=[F(1,4),F(3,4)]
        for q,x,lo,hi in zip(qs,candidate,lows,ups):
            assert lo<=x<=hi;point[q]=x
        intervals.append(dict(q=qs,lower=lows,upper=ups,chosen=candidate))
    return point,intervals


def original_incumbent(d,mapping,tables):
    point=[F(0)]*len(d['names'])
    a,b=F(13819,50000),F(31949,50000)
    point[:5]=[a,1-a,F(0),b,1-b]
    intervals=[]
    for j in [1,3]:
        term=mapping['terminals'][j];ws=sorted(d['rows'][term['capacity_row']]['lin'])
        demand=F(d['rows'][term['capacity_row']]['hi']);lo=F(0);hi=demand
        for r in term['quality_rows']:
            cs=[d['rows'][r]['lin'].get(w,F(0)) for w in ws]
            left=cs[0]*a+cs[1]*(1-a);right=cs[3]*b+cs[4]*(1-b)
            slope=left-right;rhs=-right*demand
            if slope>0:hi=min(hi,rhs/slope)
            elif slope<0:lo=max(lo,rhs/slope)
            else:assert rhs>=0
        assert lo<=hi
        cs=[d['obj'].get(w,F(0)) for w in ws]
        left=cs[0]*a+cs[1]*(1-a);right=cs[3]*b+cs[4]*(1-b)
        chosen=lo if left>right else hi
        point[5+j]=chosen;point[9+j]=demand-chosen
        intervals.append(dict(terminal=j,lower=lo,upper=hi,chosen=chosen))
    for qs,byy in tables:
        for y,paths in byy.items():
            for q,w in paths.items():point[w]=point[q]*point[y]
    return point,intervals


def pb_proposals(d,rows,point,tables,cutoff):
    records=[]
    for l,(qs,byy) in enumerate(tables):
        p=list(point)
        columns={y:sum(point[w] for w in paths.values()) for y,paths in byy.items()}
        total=sum(columns.values(),F(0))
        margins={q:sum(point[paths[q]] for paths in byy.values()) for q in qs}
        for q in qs:p[q]=margins[q]/total if total else point[q]
        for y,paths in byy.items():
            p[y]=columns[y]
            for q,w in paths.items():p[w]=p[q]*p[y]
        records.append(dict(pool=l,selected_originals=qs+sorted(byy),
                            changed={v:p[v] for v in range(len(p)) if p[v]!=point[v]},
                            qhat=[p[q] for q in qs],value=value(d,p),
                            violations=violations(d,rows,p,cutoff),point=p))
    return records


def er_mass_proposals(d,rows,point,tables,cutoff):
    records=[]
    for l,(qs,byy) in enumerate(tables):
        for q in qs:
            donor=qs[1] if q==qs[0] else qs[0]
            p=list(point)
            for y,paths in byy.items():
                error=point[q]*point[y]-point[paths[q]]
                p[paths[q]]+=error;p[paths[donor]]-=error
            records.append(dict(pool=l,selected_q=q,donor_q=donor,value=value(d,p),
                                violations=violations(d,rows,p,cutoff),point=p))
    return records


def gap_certificate(d,certs):
    data=[]
    for j in [1,3]:
        t=certs[j]
        priced_rows=[t['cap_row']]+list(t['quality_multipliers'])
        forbidden=[i for i,r in enumerate(t['residual']) if r]
        assert forbidden==([0,4] if j==1 else [0,3])
        matrix=[[d['rows'][r]['lin'].get(w,F(0)) for w in t['paths']] for r in priced_rows]
        matrix += [[F(i==k) for i in range(5)] for k in forbidden]
        assert len(matrix)==5
        columns=[square(matrix,[F(i==k) for i in range(5)]) for k in range(5)]
        assert all(c is not None for c in columns)
        inverse=list(map(list,zip(*columns)))
        assert all(sum((matrix[i][k]*inverse[k][j] for k in range(5)),F(0))==F(i==j)
                   for i in range(5) for j in range(5))
        prices=[t['capacity_multiplier']]+list(t['quality_multipliers'].values())
        prices += [t['residual'][k] for k in forbidden]
        assert all(p>0 for p in prices)
        ks=[max(abs(x)/p for x,p in zip(row,prices)) for row in inverse]
        data.append(dict(terminal=j,matrix=matrix,inverse=inverse,prices=prices,K=ks))
    kb=data[0]['K'][3];kd=data[1]['K'][4]
    assert kb==F(25,49) and kd==F(3,7)
    tau=F(6);a=F(150,23);b=F(10,3)
    lower=(a-kb*tau)*(b-kd*tau)
    upper=tau*tau/(certs[3]['residual'][3]*certs[1]['residual'][4])
    assert a-kb*tau>0 and b-kd*tau>0 and lower>upper
    return dict(data=data,threshold=tau,determinant_lower_if_gap_at_most_threshold=lower,
                determinant_upper_if_gap_at_most_threshold=upper,
                difference=lower-upper,strict_original_lower=-F(13220,23)+tau)


def inspect_retained(d,rows):
    base=ROOT/'research-20261002-convexification/experiments/campaign-v1'
    runs=[]
    for path in sorted((base/'runs').glob('*_pooling_adhya2pq__*.json')):
        r=json.loads(path.read_text())
        assert r['name']=='pooling_adhya2pq'
        floats=r.get('original_values')
        exact=[F(x) for x in floats] if floats is not None else None
        runs.append(dict(path=str(path.relative_to(ROOT)),sha256=sha(path),run_id=r['run_id'],
                         top_level_keys=sorted(r),original_values_length=len(floats) if floats else None,
                         exact_binary64_bound_violations=[v for v,x in enumerate(exact)
                           if not d['bounds'][v][0]<=x<=d['bounds'][v][1]] if exact else None,
                         exact_binary64_full_original_violation_count=len(violations(d,rows,exact,original=True)) if exact else None,
                         numerical_primal=r.get('primal'),numerical_dual=r.get('dual'),
                         numerical_root_dual=r.get('root_dual'),bound_status=r.get('bound_status'),
                         primal_check=r.get('primal_check')))
    assert len(runs)==8
    case=base/'cases/pooling_adhya2pq.json';case_data=json.loads(case.read_text())
    manifest=base/'source-manifest.json';source_manifest=json.loads(manifest.read_text())
    assert case_data['source_sha256']==sha(MODEL)==source_manifest['original-osil/pooling_adhya2pq.osil']
    return dict(case_path=str(case.relative_to(ROOT)),case_sha256=sha(case),
                manifest_path=str(manifest.relative_to(ROOT)),manifest_sha256=sha(manifest),runs=runs)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path);ap.add_argument('--matrix-output',type=Path)
    args=ap.parse_args()
    d=SF.read(MODEL);mapping=SF.pq_physical(d)
    tables=pool_tables(d,mapping);rows=relaxation_rows(d,tables)
    certs=[terminal_certificate(d,t) for t in mapping['terminals']]
    lower=lower_certificate(d,certs)
    point,q_intervals=current_primal(d,tables,certs)
    incumbent,outlet_intervals=original_incumbent(d,mapping,tables)
    cutoff=value(d,incumbent)
    assert not violations(d,rows,incumbent,cutoff,original=True)
    assert not violations(d,rows,point,cutoff)
    assert value(d,point)==lower['lower']
    assert violations(d,rows,point,cutoff,original=True)
    pb=pb_proposals(d,rows,point,tables,cutoff)
    assert not pb[0]['violations'] and pb[1]['violations']
    assert pb[0]['value']==lower['lower']
    assert pb[0]['qhat']==[F(0),F(1)]
    assert all(v<5 for v in pb[0]['changed'])
    er=er_mass_proposals(d,rows,point,tables,cutoff)
    gap=gap_certificate(d,certs)
    assert cutoff>gap['strict_original_lower']>lower['lower']
    retained=inspect_retained(d,rows)
    data=dict(status='author candidate, all factual and mathematical claims need two independent reviews',
              source=str(MODEL.relative_to(ROOT)),source_sha256=sha(MODEL),
              parser=str(PARSER.relative_to(ROOT)),parser_sha256=sha(PARSER),
              representation='33 coordinates;20 W are named direct q*y lifts; all37 raw affine rows retained',
              raw_mccormick_row_count=117,declared_strengthened_row_count=len(rows),
              added_column_equalities=8,added_pool_capacity_rlt=5,
              terminal_certificates=certs,lower_certificate=lower,current_point=point,
              q_intervals=q_intervals,current_value=value(d,point),cutoff=cutoff,
              original_incumbent=incumbent,original_outlet_intervals=outlet_intervals,
              pb_proposals=pb,er_mass_only_default_proposals=er,
              original_gap_certificate=gap,retained_artifact_audit=retained)
    def encode(x):
        if isinstance(x,F):return str(x)
        raise TypeError(type(x))
    if args.output:args.output.write_text(json.dumps(data,default=encode,indent=2,sort_keys=True)+'\n')
    if args.matrix_output:
        matrix=dict(source_sha256=sha(MODEL),variables=d['names'],bounds=d['bounds'],objective=d['obj'],rows=rows,cutoff=cutoff)
        args.matrix_output.write_text(json.dumps(matrix,default=encode,indent=2,sort_keys=True)+'\n')
    for t in certs:
        print('cap',t['cap_row'],'value',-t['capacity']*t['capacity_multiplier'],
              'primal',t['primal'],'quality dual',t['quality_multipliers'])
    print('exact declared-LP optimum',lower['lower'],float(lower['lower']))
    print('exact original incumbent/cutoff',cutoff,float(cutoff))
    print('PB full-pool flags',[not p['violations'] for p in pb])
    print('ER mass-only default flags',[not p['violations'] for p in er])
    print('strict original lower bound',gap['strict_original_lower'],float(gap['strict_original_lower']))
    print('retained numerical records audited',len(retained['runs']))
    print('PASS exact row/box/product/cutoff/certificate checks; all claims 0/2 independent reviews')


if __name__=='__main__':main()
