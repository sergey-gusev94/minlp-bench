"""Read-only exact authorized family/boundaries; no optimizer or search."""
from fractions import Fraction as F
import argparse
import hashlib
import json
from pathlib import Path
import sys
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent
TOPIC='research-20261026-bound-tightening'


def dot(a,x):
    assert len(a)==len(x)
    return sum((u*v for u,v in zip(a,x)),F(0))


def boxmin(a,box):return sum((min(c*l,c*u) for c,(l,u) in zip(a,box)),F(0))


def complete(h,h0,rows,prices,box):
    assert len(rows)==len(prices) and len(h)==len(box)
    residual=h[:];rhs=F(0)
    for (a,b,eq),price in zip(rows,prices):
        assert len(a)==len(h) and (eq or price<=0)
        rhs+=price*b
        for j,c in enumerate(a):residual[j]-=price*c
    return h0+rhs+boxmin(residual,box),residual


def feasible(x,rows,box):
    assert len(x)==len(box) and all(l<=v<=u for v,(l,u) in zip(x,box))
    for a,b,eq in rows:
        value=dot(a,x)
        assert value==b if eq else value<=b


def gap(x,h,h0,rows,prices,box,L,residual):
    feasible(x,rows,box)
    terms=[(-price)*(b-dot(a,x)) for (a,b,eq),price in zip(rows,prices) if not eq]
    terms += [r*v-min(r*l,r*u) for r,v,(l,u) in zip(residual,x,box)]
    assert all(t>=0 for t in terms)
    delta=dot(h,x)+h0-L
    assert delta==sum(terms,F(0))>=0
    return delta


def row(a,b):return (list(map(F,a)),F(b),False)


def sharpness(eta):
    assert 0<=eta<=1
    box=[(F(0),F(1))]*2
    c,h=[F(-1),F(-1)],[F(-1),F(0)]
    T,U,b=F(-3,2),F(-1,2),F(-1)
    sigma=min(b-T,U-T);assert sigma==F(1,2)
    rows=[row([0,-1],0),row([1,1],F(3,2)),row([-1,-1],F(-1,2))]
    prices=[-eta,-eta,F(0)]
    L,r=complete(h,F(0),rows,prices,box)
    assert r==[eta-1,F(0)] and L==-1-eta/2
    p=[F(1),F(0)];delta=gap(p,h,F(0),rows,prices,box,L,r)
    assert delta==eta/2 and eta==delta/sigma and dot(c,p)-T==sigma
    # Endpoint theta1 check inside this same authorized family.
    before=[F(1),F(1,2)];s=[F(1),F(0)]
    feasible(before,rows,box);feasible(s,[rows[0]],box)
    H=T+sigma;theta=(H-dot(c,before))/(dot(c,s)-dot(c,before))
    assert theta==1 and dot(h,before)==dot(h,s)
    assert [(1-theta)*x+theta*y for x,y in zip(before,s)]==p
    flat_rows=[rows[0],rows[2]];flat_prices=[prices[0],prices[2]]
    L0,r0=complete(h,F(0),flat_rows,flat_prices,box)
    assert r0==[F(-1),-eta]==[x+eta*y for x,y in zip(r,c)]
    assert L0==-1-eta
    vmin=boxmin(c,box);assert vmin==-2
    loss=max(F(0),L-L0);allowance=delta*max(F(0),T-vmin)/sigma
    assert L0==L-eta*(T-vmin) and loss==allowance==eta/2
    assert gap(p,h,F(0),flat_rows,flat_prices,box,L0,r0)==eta
    return dict(eta=str(eta),sigma=str(sigma),point=list(map(str,p)),
        residual=list(map(str,r)),bound=str(L),endpoint_gap=str(delta),
        flat_residual=list(map(str,r0)),flat_bound=str(L0),
        actual_loss=str(loss),loss_allowance=str(allowance),box_economic_minimum=str(vmin),
        within_family_theta1=True,exact_support_value='-1',
        proof_of_support='Unit box x<=1 and attaining point(1,0)')


def upper_boundary():
    box=[(F(0),F(1))]*2;c=[F(-1),F(-1)];h=[F(0),F(0)]
    T=U=F(-1);b=F(0);M=F(7,3)
    rows=[row([1,1],1),row([-1,-1],-1)];prices=[-M,-M]
    L,r=complete(h,F(0),rows,prices,box)
    p=[F(1),F(0)];s=[F(0),F(0)]
    assert L==0 and r==[F(0),F(0)] and gap(p,h,F(0),rows,prices,box,L,r)==0
    assert dot(h,p)==dot(h,s)==0 and dot(c,s)==b>T and U==T
    assert min(b-T,U-T)==0 and M>0
    return dict(query='Constant affine d=0; not an ordinary nonconstant endpoint',
        floor='-1',upper='-1',section_value_lower='0',sigma='0',
        sampled_arbitrary_price=str(M),bound='0',residual=['0','0'],exact_primal_value='0',
        analytic_family='All M>=0 cancel floor/upper normals and RHS contributions')


def section_boundary():
    box=[(F(0),F(1))];c=h=[F(-1)];T=b=F(-1);U=F(0)
    rows=[row([1],1),row([-1],0)];prices=[F(-1),F(0)]
    L,r=complete(h,F(0),rows,prices,box);p=[F(1)]
    assert L==-1 and r==[F(0)] and gap(p,h,F(0),rows,prices,box,L,r)==0
    assert dot(c,p)==b==T and U>T and min(b-T,U-T)==0
    return dict(query='min d=-x',floor='-1',upper='0',section_lower='-1',
        normalized_floor_price='1',bound='-1',residual=['0'],exact_primal_value='-1')


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path);ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    if args.repo is None:
        args.repo=next((p for p in HERE.parents if (p/TOPIC).is_dir()),None)
        assert args.repo is not None,'Pass --repo for an external checker copy'
    pins=(HERE/'sources.sha256').read_text().splitlines();total=largest=0;names=set()
    for line in pins:
        expected,name=line.split('  ',1);assert name not in names;names.add(name)
        data=(args.repo/name).read_bytes();total+=len(data);largest=max(largest,len(data))
        assert hashlib.sha256(data).hexdigest()==expected,name
    report=dict(status='PASS analytic supporting checks',review_status='PT0-PT5 all 0/2',
        sharpness_family=[sharpness(eta) for eta in [F(0),F(2,5),F(1)]],
        upper_cutoff_strictness=upper_boundary(),section_margin_strictness=section_boundary(),
        general_interval_proof_is_analytic_not_sampling=True,new_LP_calls=0,
        new_retained_record_or_fixture=False,new_price_or_basis_search=False,
        equality_row_and_constant_scope='Proved analytically in PT0-PT3; no additional toy',
        source_pins=len(pins),pinned_source_bytes=total,largest_whole_file_hash_buffer_bytes=largest)
    text=json.dumps(report,indent=2,sort_keys=True)+'\n'
    if args.output is not None:args.output.write_text(text)
    else:assert report==json.loads((HERE/'checks.json').read_text())
    print('PASS eta0,2/5,1 sharpness; upper-equality and section-equality boundaries; no optimizer/search')


if __name__=='__main__':main()
