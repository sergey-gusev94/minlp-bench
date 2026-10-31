"""Exact universal-schema audit and a few floor-retargeted q-support witnesses.

No optimizer, numerical proposal, original solve or external service.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
sys.dont_write_bytecode=True
import xml.etree.ElementTree as ET
HERE=Path(__file__).resolve().parent
CP='research-20261026-bound-tightening/reviews/inputs/retained-coupled-protection-r1/model.py'
CP_SHA='d226be472728daf2df506fc8df0ac068fe3fd5e84cf61659557b3e2bcee4623f'
RAW='research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil'
RAW_SHA='59c425121fcc924c77eda60e7f3b5f67b1f7f36ab533dd285f7e72099e9e0851'
AS='research-20261026-bound-tightening/reviews/inputs/retained-coupled-anchor-scan-r1'


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    value=importlib.util.module_from_spec(spec);spec.loader.exec_module(value)
    return value


def encode(value):
    if isinstance(value,F):return str(value)
    raise TypeError(type(value).__name__)


def row(label,a,b,eq=False):
    terms=defaultdict(F)
    for j,c in a:terms[j]+=c
    return dict(id=label,a={j:c for j,c in terms.items() if c},b=F(b),eq=eq)


def mc(m,qboxes):
    result={}
    for w,p in m['products'].items():
        q,y=p['q'],p['y'];l,u=qboxes[q];a,b=m['raw']['bounds'][y]
        specs=[('ll',[(w,-1),(q,a),(y,l)],l*a),
               ('uu',[(w,-1),(q,b),(y,u)],u*b),
               ('lu',[(w,1),(q,-b),(y,-l)],-l*b),
               ('ul',[(w,1),(q,-a),(y,-u)],-u*a)]
        for name,coefs,rhs in specs:
            r=row('mc:'+str(w)+':'+name,coefs,rhs);result[r['id']]=r
    return result


def validate_schema(root,cp,m):
    d=m['raw'];N=len(d['bounds']);qs={q for p in m['pools'] for q in p['q']}
    nonq=[j for j in range(N) if j not in qs]
    assert N==1537 and len(qs)==174 and len(nonq)==1363
    assert len(d['rows'])==1957 and len(m['products'])==1153
    assert all(p['q'] in qs and p['y'] not in qs and w not in qs and w!=p['y']
               for w,p in m['products'].items())
    assert len(m['rows'])==5705 and len(m['columns'])==115
    assert all(d['bounds'][q]==(F(0),F(1)) for q in qs)
    assert all(lo==0 and hi>=0 for j,(lo,hi) in enumerate(d['bounds']) if j not in qs)
    assert not(set(d['obj'])&qs)
    assert sha(root/RAW)==RAW_SHA
    ns='{os.optimizationservices.org}'
    xml=ET.parse(root/RAW).getroot().find(ns+'instanceData')
    objs=xml.find(ns+'objectives');assert len(objs)==1 and F(objs[0].get('constant','0'))==0
    assert all(F(r.get('constant','0'))==0 for r in xml.find(ns+'constraints'))
    expected={};simplexes=[];flowrows=[]
    simplex_support={frozenset(p['q']):p['simplex'] for p in m['pools']}
    for rid,r in enumerate(d['rows']):
        if r['quad']:
            assert len(r['lin'])==len(r['quad'])==1
            (w,c),=r['lin'].items();(pair,k),=r['quad'].items()
            assert c==1 and k==-1 and r['lo']==r['hi']=='0'
            assert w in m['products'] and set(pair)=={m['products'][w]['q'],m['products'][w]['y']}
            continue
        qsupport=set(r['lin'])&qs
        if qsupport:
            assert set(r['lin'])==qsupport and set(r['lin'].values())=={F(1)}
            assert r['lo']==r['hi']=='1' and simplex_support[frozenset(qsupport)]==rid
            simplexes.append(rid)
        else:
            assert r['lo']=='-INF' or F(r['lo'])<=0
            assert r['hi']=='INF' or F(r['hi'])>=0
            flowrows.append(rid)
        lo=None if r['lo']=='-INF' else F(r['lo']);hi=None if r['hi']=='INF' else F(r['hi'])
        if lo is not None and lo==hi:
            z=row('raw:'+str(rid)+':eq',r['lin'].items(),hi,True);expected[z['id']]=z
        else:
            if hi is not None:
                z=row('raw:'+str(rid)+':hi',r['lin'].items(),hi);expected[z['id']]=z
            if lo is not None:
                z=row('raw:'+str(rid)+':lo',[(j,-a) for j,a in r['lin'].items()],-lo);expected[z['id']]=z
    assert len(simplexes)==17 and len(flowrows)==787
    expected.update(mc(m,{q:d['bounds'][q] for q in qs}))
    for y,qw in m['columns'].items():
        z=row('column:'+str(y),[(w,F(1)) for w in qw.values()]+[(y,F(-1))],0,True);expected[z['id']]=z
    for poolid,pool in enumerate(m['pools']):
        assert pool['cap']>=0
        for q in pool['q']:
            terms=[(w,F(1)) for w in pool['paths'] if m['products'][w]['q']==q]+[(q,-pool['cap'])]
            z=row('rlt:'+str(poolid)+':'+str(q),terms,0);expected[z['id']]=z
    assert len(expected)==len(m['rows'])
    for actual in m['rows']:
        assert actual==expected.pop(actual['id'])
    assert not expected
    # The templates prove zero-section feasibility for every q in its C box
    # and true pool simplexes; the checks below are additional finite fixtures.
    return qs,nonq,dict(fields=N,q_fields=len(qs),nonq_fields=len(nonq),
        raw_rows=len(d['rows']),raw_q_simplex_rows=simplexes,raw_flow_rows_admitting_zero=flowrows,
        products=len(m['products']),mc_rows=4612,column_equalities=115,capacity_rlt_rows=174,
        nominal_lp_rows=5705,q_costs_zero=True,objective_constant_zero=True,
        nominal_q_boxes_unit=True,all_nonq_lower_bounds_zero=True,
        universal_basis='Exact raw/generated templates plus symbolic McCormick endpoint inequalities, not finite-point sampling.')


def value(m,point):return sum(c*point[j] for j,c in m['raw']['obj'].items())


def replay(m,point,qs,qboxes=None,T=None,U=None):
    assert len(point)==1537
    bounds=m['raw']['bounds']
    for j,(lo,hi) in enumerate(bounds):
        if qboxes is not None and j in qs:lo,hi=qboxes[j]
        assert lo<=point[j]<=hi,('bound',j)
    changed=None if qboxes is None else mc(m,qboxes)
    for original in m['rows']:
        r=changed[original['id']] if changed is not None and original['id'].startswith('mc:') else original
        residual=sum(a*point[j] for j,a in r['a'].items())-r['b']
        assert residual==0 if r['eq'] else residual<=0,original['id']
    f=value(m,point)
    if T is not None:assert f>=T
    if U is not None:assert f<=U
    return f


def retarget(m,point,qs,T):
    assert T<=0
    f=value(m,point)
    if f>=T:return point[:],F(1)
    assert f<T<=0 and f<0
    alpha=T/f;assert 0<=alpha<1
    return [v if j in qs else alpha*v for j,v in enumerate(point)],alpha


def nominal_lower(m,data):
    prices={entry['row']:F(entry['value']) for entry in data['prices']};lookup={r['id']:r for r in m['rows']}
    residual=[m['raw']['obj'].get(j,F(0)) for j in range(1537)];rhs=F(0)
    for rid,p in prices.items():
        r=lookup[rid];assert r['eq'] or p<=0
        rhs+=p*r['b']
        for j,c in r['a'].items():residual[j]-=p*c
    assert residual==list(map(F,data['all_1537_residuals']))
    lower=rhs+sum(min(r*lo,r*hi) for r,(lo,hi) in zip(residual,m['raw']['bounds']))
    assert lower==F(data['Lcert'])
    return lower


def actual_examples(root,cp,m,qs,nonq):
    assert sha(cp.ROOT)==cp.ROOT_SHA and sha(cp.LOWER)==cp.LOWER_SHA
    primal=json.loads(cp.ROOT.read_text());lower_data=json.loads(cp.LOWER.read_text())
    anchor=list(map(F,primal['point']));V=replay(m,anchor,qs,U=F(-40835))
    assert V==F(primal['V']);L=nominal_lower(m,lower_data);T=L+4;U=F(-40835)
    assert V<T<=U<0 and L<=V and V-L<F(1,10**7)
    asroot=root/AS
    records=json.loads((asroot/'replay.json').read_text())['compact_representative_witnesses']
    requests=[('root',None,None),('q99_lower',99,'lo'),('q144_lower',144,'lo'),('q59_upper',59,'hi')]
    handles=[];old_lower=set();old_upper=set();new_lower=set();new_upper=set()
    root_lower_count=sum(anchor[q]==m['raw']['bounds'][q][0] for q in qs)
    assert root_lower_count==111 and not any(anchor[q]==m['raw']['bounds'][q][1] for q in qs)
    for name,target,side in requests:
        point=anchor[:];patch={}
        if target is not None:
            choices=[r for r in records if r['q']==target and r['side']==side];assert len(choices)==1
            record=choices[0];patch={int(j):F(v) for j,v in record['changed_q'].items()}
            for j,v in patch.items():assert j in qs;point[j]=v
            assert point[target]==F(record['value'])==m['raw']['bounds'][target][0 if side=='lo' else 1]
        oldV=replay(m,point,qs,U=U);assert oldV==V
        transformed,alpha=retarget(m,point,qs,T)
        assert [transformed[q] for q in qs]==[point[q] for q in qs]
        assert replay(m,transformed,qs,T=T,U=U)==T
        assert 0<alpha<1
        for q in qs:
            lo,hi=m['raw']['bounds'][q]
            if point[q]==lo:old_lower.add(q)
            if point[q]==hi:old_upper.add(q)
            if transformed[q]==lo:new_lower.add(q)
            if transformed[q]==hi:new_upper.add(q)
        handles.append(dict(name=name,changed_q=patch,alpha=alpha,old_value=oldV,new_value=T,
                            retained_raw_endpoint=None if target is None else dict(q=target,side=side,value=point[target]),
                            expanded_fields_verified=1537,full_rows_verified=5705,
                            max_scaled_numerator_bits=max(abs(v.numerator).bit_length() for v in transformed),
                            max_scaled_denominator_bits=max(v.denominator.bit_length() for v in transformed)))
    assert old_lower==new_lower and old_upper==new_upper
    assert len(old_lower)==113 and old_upper=={59}
    # A few simultaneous q-box choices exercise all regenerated planes and
    # the zero section. The universal proof is the checked schema, not this list.
    zero=[v if j in qs else F(0) for j,v in enumerate(anchor)]
    tests=[]
    cases=[('nominal',{q:m['raw']['bounds'][q] for q in qs}),
           ('all_q_fixed',{q:(anchor[q],anchor[q]) for q in qs}),
           ('all_q_interiors',{q:(anchor[q]/2,(1+anchor[q])/2) for q in qs})]
    for name,boxes in cases:
        assert replay(m,zero,qs,qboxes=boxes)==0
        tests.append(dict(name=name,all_q_boxes_changed=len(boxes),zero_value=F(0),rows_verified=5705))
    zeroT,zeroalpha=retarget(m,zero,qs,T)
    assert zeroalpha==1 and zeroT==zero
    assert replay(m,zeroT,qs,T=T,U=F(0))==0
    to_zero,alpha0=retarget(m,anchor,qs,F(0))
    assert alpha0==0 and to_zero==zero
    assert replay(m,to_zero,qs,T=F(0),U=F(0))==0
    return dict(model_fingerprint=primal['model_sha256'],cutoff=U,Lcert=L,root_value=V,objective_floor=T,
        root_sha256=cp.ROOT_SHA,lower_sha256=cp.LOWER_SHA,
        as_replay_sha256=sha(asroot/'replay.json'),old_lower_directions=sorted(old_lower),old_upper_directions=sorted(old_upper),
        directions_preserved=114,root_lower_directions=root_lower_count,new_endpoint_directions_claimed=0,
        compact_point_handles=handles,zero_section_box_fixtures=tests,
        support_scope='These points attain raw q-box endpoints, so those exact directional extrema and trivial bound duals survive the added floor. No full all-direction endpoint campaign or new filtering gains.')


def boundaries():
    # Same-q retargeting at rational values; floor=0 and f=0 need no division0.
    z=F(1);f=-z;T=F(-1,2);alpha=T/f
    assert alpha*z==F(1,2) and -alpha*z==T
    assert F(0)>=T and F(0)/f==0
    # No zero section: y=1+q, f=-y, U=-1,T=-3/2 changes q[0,1] to[0,1/2].
    assert -(1+F(1))<=-1 and -(1+F(1))<F(-3,2)
    assert -(1+F(1,2))==F(-3,2)
    # q objective costs: f=-q-y on unit square, U=-1/2,T=-3/4.
    assert -F(1)<=F(-1,2) and -F(1)<F(-3,4)
    assert -F(3,4)-0==F(-3,4)
    # T>0: q+y<=1, f=y,U=1,T=1/2 removes q>1/2.
    assert F(1)+F(0)<=1 and F(1)+F(1,2)>1
    # A changed upper cutoff changes q projection despite uniform zero section.
    # 0<=y<=q<=1, f=-y: U=-1/4 admits q1/4, U=-3/4 does not.
    assert -F(1,4)<=-F(1,4) and -F(1,4)>-F(3,4)
    # Non-q projection and objective min can change: f=-y,U0,T=-1/2.
    assert -F(1)<T and -F(1,2)==T==max(F(-1),T)
    # Nonconvex y in{0,1}, f=-y,U=-1/4,T=-1/2: no value in strip.
    assert all(not(F(-1,2)<=-y<=F(-1,4)) for y in [F(0),F(1)])
    # Incompatible T>U and empty old sublevel boundary are not silently accepted.
    assert F(-1,4)>F(-1,2)
    assert all(-y>F(-2) for y in [F(0),F(1)])
    # An arbitrary old-floor dual need not remain exact or retain stationarity
    # when the floor price is simply zeroed. Nominal support duals avoid it.
    a=[(F(1),F(0)),(F(0),F(-1)),(F(0),F(1))]
    prices=[F(1),F(1),F(1)]
    assert tuple(sum(prices[i]*a[i][j] for i in range(3)) for j in range(2))==(F(1),F(0))
    assert sum(prices[i]*b for i,b in enumerate([F(1),F(0),F(1,2)]))==F(3,2)
    assert tuple(sum(prices[i]*a[i][j] for i in range(2)) for j in range(2))==(F(1),F(-1))
    return dict(groups=9,labels=['same_q_scaling_zero_boundaries','no_zero_section_positive_demand',
        'q_objective_cost','positive_floor','changed_upper_cutoff','nonq_projection_and_minimum',
        'nonconvex_integral_flow','incompatible_or_empty_sublevel','arbitrary_old_floor_dual_prices'])


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo-root',type=Path,default=Path.cwd());ap.add_argument('--output-dir',type=Path)
    args=ap.parse_args();root=args.repo_root.resolve()
    assert sha(root/CP)==CP_SHA
    cp=module('frozen_floor_cp_model',root/CP);m=cp.build()
    qs,nonq,schema=validate_schema(root,cp,m)
    examples=actual_examples(root,cp,m,qs,nonq);edges=boundaries()
    outputs={'schema.json':schema,'examples.json':examples,'boundaries.json':edges}
    for name,data in outputs.items():
        content=json.dumps(data,default=encode,indent=2,sort_keys=True)+'\n'
        if args.output_dir is not None:
            assert args.output_dir.is_dir();(args.output_dir/name).write_text(content)
        else:assert (HERE/name).read_text()==content,name
    print('PASS universal raw/generated zero-section schema:174q,1363nonq,17simplexes,787flowrows,5705LProws')
    print('PASS4 floor-retargeted full1537-field witnesses preserve114 exact q endpoint directions')
    print('PASS3 simultaneous q-box zero-section fixtures and exact floor0/f0 boundaries')
    print('PASS9 counterexample/boundary groups; no LP or optimization call')


if __name__=='__main__':main()
