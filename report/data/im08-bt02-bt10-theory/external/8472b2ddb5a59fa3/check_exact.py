"""Read-only exact rows/witnesses plus independent 2D vertex enumeration."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import time
import model

parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path)
args=parser.parse_args();start=time.perf_counter()


def combine(rows,weights,expected,rhs):
    lookup={r['id']:r for r in rows};a=[F(0)]*3;b=F(0)
    for name,weight in weights.items():
        r=lookup[name];weight=F(weight);assert r['eq'] or weight>=0
        for j,value in enumerate(r['a']):a[j]+=weight*value
        b+=weight*r['b']
    assert a==list(map(F,expected)) and b==F(rhs)


inc=(F(1,2),F(1,2),F(1,4));opt=(F(1,2),F(3,5),F(3,10))
assert model.original(inc) and model.objective(inc)==F(-1,2)
assert model.original(opt) and model.objective(opt)==F(-3,5)>F(-5,8)
expected={'nominal':(F(5,12),F(3,4),F(-3,4)),
 'nominal_floor':(F(5,12),F(3,4),F(-5,8)),
 'bound_only':(F(5,12),F(3,4),F(-3,4)),
 'bound_only_floor':(F(5,12),F(3,4),F(-5,8)),
 'rebuilt':(F(5,11),F(2,3),F(-3,4)),
 'rebuilt_floor':(F(5,11),F(5,8),F(-5,8))}
lo_nom=(F(5,12),F(1,2),F(1,4));hi_nom=(F(3,4),F(1,2),F(1,4))
lo_re=(F(5,11),F(6,11),F(3,11));hi_re=(F(2,3),F(2,3),F(1,3))
hi_floor=(F(5,8),F(5,8),F(5,16));obj_hi=(F(5,8),F(3,4),F(3,8))
reports={};all_vertices={}
for name,answer in expected.items():
    rows=model.build(name);vertices,pairs,parallel=model.enumerate_vertices(rows)
    actual=(min(p[0] for p in vertices),max(p[0] for p in vertices),min(model.objective(p) for p in vertices))
    assert actual==answer
    low,high=(lo_re,hi_floor if name=='rebuilt_floor' else hi_re) if name.startswith('rebuilt') else (lo_nom,hi_nom)
    obj=hi_floor if name.endswith('floor') else obj_hi
    for p in [low,high,obj]:assert not model.violations(rows,p)
    # Independent short row aggregation certificates for all extrema.
    if name.startswith('rebuilt'):
        combine(rows,{'cap':F(1,11),'mc:ul':F(10,11),'quality':F(-5,11)},(-1,0,0),F(-5,11))
        if name.endswith('floor'):combine(rows,{'mc:ll':2,'quality':1,'floor':1},(1,0,0),F(5,8))
        else:combine(rows,{'mc:ll':F(2,3),'mc:uu':F(2,3),'quality':F(2,3)},(1,0,0),F(2,3))
    else:
        combine(rows,{'cap':F(1,6),'cutoff':F(5,6)},(-1,0,0),F(-5,12))
        combine(rows,{'mc:uu':1,'quality':F(1,2),'cutoff':F(1,2)},(1,0,0),F(3,4))
    if not name.endswith('floor'):
        combine(rows,{'cap':F(1,8),'mc:uu':F(3,4),'quality':F(3,8)},(0,1,0),F(3,4))
    reports[name]={'q_projection':[str(actual[0]),str(actual[1])],'LP_minimum':str(actual[2]),
        'vertices':[[str(v) for v in p] for p in vertices],'line_pairs':pairs,'parallel_pairs':parallel,
        'lower_witness':list(map(str,low)),'upper_witness':list(map(str,high)),
        'objective_attainer':list(map(str,obj)),'all_short_row_certificates_pass':True}
    all_vertices[name]=set(vertices)
assert all_vertices['nominal']==all_vertices['bound_only']
assert all_vertices['nominal_floor']==all_vertices['bound_only_floor']
# Explicit scaled point remains within y's new lower bound, but violates LL.
alpha=F(15,16);scaled=(hi_re[0],alpha*hi_re[1],alpha*hi_re[2])
bad=model.violations(model.build('rebuilt_floor'),scaled)
assert scaled==(F(2,3),F(5,8),F(5,16)) and bad=={'mc:ll':'1/48'}
assert not model.violations(model.build('bound_only_floor'),scaled)
assert F(2,3)-F(5,8)==F(1,24)
assert F(-3,5)-F(-5,8)==F(1,40)
# Zero-section checks include both q endpoints and a nontrivial interior.
for q in [F(0),F(1,3),F(1)]:
    zero=(q,F(0),F(0))
    uncut=[r for r in model.build('nominal') if r['id']!='cutoff']
    assert not model.violations(uncut,zero)
positive_origin=(F(2,3),F(0),F(0))
assert model.violations([r for r in model.build('rebuilt') if r['id']!='cutoff'],positive_origin)=={'box:1:lo':'1/2','mc:ll':'1/3','mc:ul':'1/6'}
report={'status':'FER0-FER4 exact author checks PASS; allnew0/2',
 'variables':['q','y','w'],'original_incumbent':list(map(str,inc)),'U':'-1/2',
 'original_optimum':'-3/5','original_attainer':list(map(str,opt)),'original_valid_floor':'-5/8',
 'states':reports,'floor_changes_rebuilt_q_upper_by':'1/24','rebuilt_floor_original_gap':'1/40',
 'scaled_point':list(map(str,scaled)),'scaled_point_only_rebuilt_violation':bad,
 'scaled_point_passes_new_flow_bound_and_old_envelopes':True,
 'positive_lower_origin_failures':{'box:1:lo':'1/2','mc:ll':'1/3','mc:ul':'1/6'},
 'new_solver_calls':0,'elapsed_seconds':time.perf_counter()-start,
 'scope':'Generic single-product counterexample, not retained PQ. Different envelope states; no installation-order dependence for the same final constraints.'}
if args.output:
    args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
