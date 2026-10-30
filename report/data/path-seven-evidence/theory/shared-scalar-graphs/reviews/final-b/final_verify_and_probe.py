"""Renewed independent whole-packet checks, restricted to final-b writes."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import hashlib
import json
import math
import random
import runpy

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
expected='2af304c720030fd407a052fb7c7f034cb41d4b523a0f69561066a9138153e25c'
assert sha(ROOT/'content-manifest.json')==expected
current=json.loads((ROOT/'content-manifest.json').read_text())
before=json.loads((ROOT/'reviews/author-correction/before-content-manifest.json').read_text())
assert sha(ROOT/'reviews/author-correction/before-content-manifest.json')=='5ac59b2fb2b30545b95175214c7c3cc4aa8e4aabfa0cd496b77e5e78212ee7ea'
assert current['files'].keys()==before['files'].keys()
changed=[p for p,h in current['files'].items() if h!=before['files'][p]]
assert changed==['check.py','development.md','evidence/check-results.json','report.tex']
after_export=json.loads((ROOT/'reviews/author-correction/after-export-content-manifest.json').read_text())
assert sha(ROOT/'reviews/author-correction/after-export-content-manifest.json')=='dbbafc797a4e4eed5893041cfa594c3723aeb560296ea0fb2c095e56a89ce4e0'
assert [p for p,h in current['files'].items() if h!=after_export['files'][p]]==['development.md','report.tex']
for p,h in current['files'].items():
    assert sha(ROOT/p)==h,p
sources=json.loads((ROOT/'source-manifest.json').read_text())
for rec in sources:
    data=(ROOT/rec['path']).read_bytes()
    assert len(data)==rec['bytes'] and hashlib.sha256(data).hexdigest()==rec['sha256'],rec['path']
actual={str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()
        and p.relative_to(ROOT).parts[0]!='reviews' and p.name not in ['content-manifest.json','seal.json']}
assert actual==set(current['files'])
initial_receipt=json.loads((HERE/'receipt.json').read_text())
for p,rec in initial_receipt['artifacts'].items():
    assert sha(HERE/p)==rec['sha256'],p

kernel=runpy.run_path(str(ROOT/'check.py'))
replay=kernel['run']()
assert replay==json.loads((ROOT/'evidence/check-results.json').read_text())
(HERE/'final-checker-replay.json').write_text(json.dumps(replay,indent=2)+'\n')
export=kernel['export_leq']

M=Q(float.fromhex('0x1.fffffffffffffp+1023'))
invalid=[
 ('missing_domain',([Q(1,7)],0,[])),
 ('extra_domain',([Q(1,7)],0,[(0,1),(0,1)])),
 ('empty_bound_pair',([1],0,[()])),
 ('short_bound_pair',([1],0,[(0,)])),
 ('long_bound_pair',([1],0,[(0,1,2)])),
 ('missing_pair',([1],0,[None])),
 ('missing_boxes',([1],0,None)),
 ('missing_coefficients',(None,0,[(0,1)])),
 ('reversed_pair',([1],0,[(2,-3)])),
 ('infinite_upper',([1],0,[(0,math.inf)])),
 ('infinite_lower',([1],0,[(-math.inf,0)])),
 ('nan_bound',([1],0,[(0,math.nan)])),
 ('nan_coefficient',([math.nan],0,[(0,1)])),
 ('infinite_coefficient',([math.inf],0,[(0,1)])),
 ('nonrational_coefficient',([1j],0,[(0,1)])),
 ('infinite_rhs',([1],math.inf,[(0,1)])),
 ('nan_rhs',([1],math.nan,[(0,1)])),
 ('coefficient_conversion_overflow',([10**1000],0,[(0,1)])),
 ('positive_rhs_conversion_overflow',([1],10**1000,[(0,1)])),
 ('negative_rhs_conversion_overflow',([1],-10**1000,[(0,1)])),
 ('positive_outward_step_overflow',([1],M+1,[(0,1)])),
 ('compensation_overflow',([Q(1,3)],0,[(-Q(2)**1100,-Q(2)**1100)])),
]
for label,args in invalid:
    try:
        export(*args)
    except ValueError:
        pass
    else:
        raise AssertionError(label+' was accepted')

valid=[
 ('zero_dimension',[],Q(2,3),[]),
 ('positive_half_subnormal_rhs',[0],Q(1,2**1075),[(0,0)]),
 ('negative_half_subnormal_rhs',[0],-Q(1,2**1075),[(0,0)]),
 ('subnormal_coefficients',[Q(1,2**1075),-Q(1,2**1075)],0,[(-3,7),(-2,4)]),
 ('largest_finite_rhs',[1],M,[(0,1)]),
 ('negative_rhs_below_minimum_float',[1],-M-1,[(0,1)]),
 ('finite_nearest_coefficient_above_max',[M+1],0,[(-1,2)]),
 ('exact_coefficient_enormous_finite_domain',[Q(1)],0,[(-Q(2)**2000,Q(2)**2000)]),
 ('fixed_nonzero_domain',[Q(1,3)],Q(2,7),[(-Q(5,3),-Q(5,3))]),
]
rng=random.Random(601404)
for i in range(80):
    c=[Q(rng.randrange(-40,41),rng.randrange(1,70)) for j in range(3)]
    box=[]
    for j in c:
        lo=Q(rng.randrange(-30,30),7);hi=lo+Q(rng.randrange(0,40),9)
        box.append((lo,hi))
    valid.append((f'finite_box_{i}',c,Q(rng.randrange(-30,31),11),box))
vertices=0
for label,c,b,box in valid:
    C,B=export(c,b,box)
    assert len(C)==len(c) and math.isfinite(float(B))
    assert all(math.isfinite(float(x)) for x in C)
    for point in product(*box):
        assert sum((cc-z)*x for cc,z,x in zip(C,c,point))<=B-b,label
        vertices+=1

# Renew the previous independent source/star/cubic/finite-box probes, preserving all old artifacts.
old_probe=HERE/'independent_probe.py'
source=old_probe.read_text().replace("'independent-probe-results.json'","'renewed-independent-probe-results.json'")
exec(compile(source,str(old_probe),'exec'),{'__name__':'renewed_review_probe','__file__':str(old_probe)})

# Accepted cubic laws on general intervals complement the deliberately broad rejection probes.
accepted=0
for a,b in [(Q(-3),Q(-1)),(Q(-2),Q(3)),(Q(1,100),Q(2,100)),(Q(0),Q(1))]:
    for i in range(24):
        xs=[a+(b-a)*Q(rng.randrange(9),8) for _ in range(4)]
        if i==0:xs=[a]*4
        if i==1:xs=[b]*4
        weights=[rng.randrange(1,8) for _ in xs];ps=[Q(p,sum(weights)) for p in weights]
        m,v,t=[sum(p*x**j for p,x in zip(ps,xs)) for j in (1,2,3)]
        assert kernel['moment3_separator'](a,b,m,v,t) is None
        accepted+=1

result={'status':'PASS','content_manifest_sha256':expected,'source_manifest_sha256':sha(ROOT/'source-manifest.json'),
        'content_files':len(current['files']),'source_records':len(sources),'changed_content_files':changed,
        'original_review_artifacts_unchanged':True,'checker_replay_matches_sealed_result':True,
        'independent_refusal_cases':len(invalid),'refusal_case_names':[x[0] for x in invalid],
        'independent_valid_export_cases':len(valid),'exact_export_vertex_checks':vertices,
        'general_interval_cubic_accepted_laws':accepted,
        'limits':'Whole theory packet corroboration; neither native activation nor timing.'}
(HERE/'final-probe-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
