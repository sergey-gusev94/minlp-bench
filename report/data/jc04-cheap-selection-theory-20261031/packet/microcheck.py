"""Fresh stdlib arithmetic checks only. No solver imports or retained code execution."""
from fractions import Fraction as F
from pathlib import Path
import json,math,random,sys
O=Path(__file__).parent; B=O.parent.parent
UP=math.inf; I=1e20; TAU=float('0.0001')
def rnd(q):
    try:return float(q)
    except OverflowError:return math.copysign(math.inf, -1.0 if q<0 else 1.0)
def bound(c,v,t,ct=1.,norm='e',qualified=True):
    if norm!='e' or not qualified:return None
    if not all(math.isfinite(z) for z in (c,v,t)) or ct not in (-1.,1.) or not 1e-6<=abs(c)<=1e6:return None
    p=c*v
    if not math.isfinite(p):return None
    pu=math.nextafter(p,UP)
    z=pu+ct*t
    if not all(math.isfinite(x) for x in (pu,z)):return None
    au=math.nextafter(z,UP)
    return max(0.,au) if math.isfinite(au) else None

def model(c,v,t,ct=1.,fused=False):
    """Source formula model, not execution of native code."""
    p=rnd(F(c)*F(v));q=ct*t
    a=rnd(F(c)*F(v)+F(q)) if fused else rnd(F(p)+F(q))
    a=max(-I,min(I,a))
    # Both insertion orders give same two nonnegative norm contributions.
    n=math.sqrt(rnd(F(rnd(F(c)*F(c)))+1))
    f=min(-a,a+I)
    return -f/n

cases=[(0.8,.1,.08),(1e-6,1e18,-1e12),(1e6,1e-12,-1e-6),(-.8,.1,.08),
       (1.,0.,-0.),(1.,sys.float_info.min,-sys.float_info.min),
       (1e-6,math.ulp(0.),0.),(1e6,1e300,-1e306),
       (1e6,sys.float_info.max,0.),(1.,math.nan,1.),(1.,1.,math.inf)]
rng=random.Random(31042026)
for _ in range(5000):
    c=math.ldexp(rng.uniform(1,2),rng.randint(-19,18));c=math.copysign(c,rng.choice([-1,1]))
    v=math.ldexp(rng.uniform(-2,2),rng.randint(-1070,1000))
    p=c*v
    t=rng.choice([0.,-p,math.nextafter(-p,UP),math.nextafter(-p,-UP)]) if math.isfinite(p) else 0.
    cases.append((c,v,t))
passed=0; refused=0; fusedchecks=0; exactchecks=0
for c,v,t in cases:
    for ct in (-1.,1.):
        u=bound(c,v,t,ct)
        if u is None:refused+=1;continue
        p=c*v;pu=math.nextafter(p,UP);q=ct*t
        # Independent exact dyadic support checks include subnormal/cancellation.
        assert F(pu)>=F(c)*F(v)
        assert F(math.nextafter(pu+q,UP))>=F(pu)+F(q)
        exactchecks+=2
        for fused in (False,True):
            score=model(c,v,t,ct,fused)
            assert math.isfinite(score) and score<=u,(c,v,t,ct,score,u)
            fusedchecks+=1
        passed+=1
assert bound(0.,1.,1.) is None
assert bound(1.,1.,1.,norm='m') is None
assert bound(1.,1.,1.,qualified=False) is None
# Strict threshold and tie behavior: comparisons are with stored binary64.
assert not (TAU>TAU) and math.nextafter(TAU,UP)>TAU
assert bound(1.,0.,0.)<=TAU
assert not (1.>1.)
# Counterexamples to tempting replacements.
cancellation={'c':.8,'v':.1,'t':-.08}
p=.8*.1; raw=p-.08; ideal=F(.8)*F(.1)-F(.08)
assert F(raw)!=ideal
# Algebraic unnormalized slack ordering differs from native Euclidean ranking.
a=(1e6,1e-5,0.);b=(1.,.2,0.)
assert a[0]*a[1]>b[0]*b[1] and model(*a)<model(*b)
# A winner can fail native newness/final recheck; no cached bound rescues it.
# Prefix counterexample: freeing one slot without logical consumption exposes #65.
scores=[1.]+[0.]*63+[2.]
assert max(scores[:64])==1. and max(scores)==2.

queries=[]
x=json.loads((B/'diagnostics/jc04-centered-cost-strength/source-map.json').read_text())
for point in (0,1):
    maps=[z for z in x['maps'] if z['checkpoint']==point]
    queries.append((f'AB5_early_{point}',[{'root':z['root'],'box':z['physical_boxes'][0],'query':z['stored_values']} for z in maps]))
x=json.loads((B/'diagnostics/jc04-post-fixed-native-checkpoint/source-map.json').read_text())
queries.append(('8cb_first_post_one_row',[{'root':int(k),'box':z['scalar_box'],'query':z['query']} for k,z in sorted(x['triples'].items(),key=lambda kv:kv[1]['square_row'])]))
outputs=[]
for name,records in queries:
    rows=[];zero=0
    for z in records:
        v,t=[float(F(q)) for q in z['query'][1:]]
        for side in (0,1):
            c=float(F(z['box'][side]))*(1 if side==0 else -1)
            if c==0.:zero+=1;continue
            rows.append({'root':z['root'],'side':side,'c':c,'v':v,'t':t,'ct':-1. if side==0 else 1.})
    prefix=rows[:64]; best=None;baseline=None;counts={'threshold':0,'cannot_beat':0,'fallback':0,'refusal':0}
    detail=[]
    for i,z in enumerate(prefix):
        args=(z['c'],z['v'],z['t'],z['ct']);s=model(*args);u=bound(*args)
        if s>TAU and (baseline is None or s>baseline['score']):baseline={'index':i,'score':s,'root':z['root'],'side':z['side']}
        if u is None:reason='refusal'
        elif u<=TAU:reason='threshold'
        elif best is not None and u<=best['score']:reason='cannot_beat'
        else:reason='fallback'
        counts[reason]+=1
        if reason in ('fallback','refusal') and s>TAU and (best is None or s>best['score']):best={'index':i,'score':s,'root':z['root'],'side':z['side']}
        if reason in ('threshold','cannot_beat'):assert s<=TAU or (best is not None and s<=best['score'])
        detail.append({**{k:v for k,v in z.items() if k not in ('c','v','t','ct')},'index':i,'inputs_hex':{k:z[k].hex() for k in ('c','v','t','ct')},'score_model_hex':s.hex(),'upper_hex':u.hex() if u is not None else None,'decision':reason})
    assert best==baseline
    outputs.append({'query':name,'scope':'Arithmetic-only source-order prefix, all native admission presumed for score comparison; not actual callback/admission/payoff evidence. These queries differ from current 9b callback.','available_nonzero_sides':len(rows),'zero_endpoint_sides':zero,'prefix':len(prefix),'counts':counts,'model_winner':best,'rows':detail})
result={'status':'PASS','seed':31042026,'arithmetic_candidate_cases':passed,'fallback_cases':refused,'exact_dyadic_enclosure_checks':exactchecks,'fused_and_nonfused_score_checks':fusedchecks,'queries':outputs,'counterexamples':{'cancellation':{'inputs':{k:v.hex() for k,v in cancellation.items()},'rounded_activity':raw.hex(),'exact_activity':str(ideal),'difference':str(F(raw)-ideal)},'slack_ranking':{'first_raw':a[0]*a[1],'second_raw':b[0]*b[1],'first_efficacy_model':model(*a),'second_efficacy_model':model(*b)},'prefix_64_vs_65':{'old_winner':1,'naive_skip_winner':2}},'bound_contract':'RN binary64 gradual underflow; exact unit and two distinct live columns; Euclidean mode; finite outward operations; unknown environment/mode falls back to original native path.','native_executions':0,'retained_program_executions':0}
(O/'microchecks.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ('queries',)},indent=2))
for q in outputs:print(q['query'],q['counts'],'winner',q['model_winner'])
