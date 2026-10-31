"""Independent scoped arithmetic corroboration; stdlib only, no author imports."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import product
import math,random,json,hashlib,subprocess
D=Path(__file__).resolve().parents[2]; O=Path(__file__).resolve().parent
rng=random.Random(43061031)

def audit(c,v,t,d):
    # An explicit source-style activity model and an independently checked
    # outward certificate. The universal proof is in review.md.
    p=c*v
    if not math.isfinite(p):return None
    p_hi=math.nextafter(p,math.inf)
    h=p_hi+d*t
    if not math.isfinite(p_hi) or not math.isfinite(h):return None
    hi=math.nextafter(h,math.inf)
    if not math.isfinite(hi):return None
    assert Q(p_hi)>=Q(c)*Q(v)
    assert Q(hi)>=Q(p_hi)+Q(d*t)
    separately=float(Q(p)+Q(d*t))
    fused=float(Q(c)*Q(v)+Q(d*t))
    assert separately<=hi and fused<=hi
    U=max(0.,hi)
    # Enlarge denominator over a grid including 1, large norm floors and
    # values immediately above 1; only N>=1 matters for this proof.
    checked=0
    for a,den in product((separately,fused),(1.,math.nextafter(1.,math.inf),math.sqrt(c*c+1),1e100)):
        a=max(-1e20,min(1e20,a))
        f=min(-a,a+1e20)
        s=-f/den
        assert s<=U
        checked+=1
    return U,checked

C=[-1e6,-.8,-1e-6,1e-6,.8,1.,1e6]
V=[-1e300,-1e20,-1.,-math.ulp(0.),-0.,0.,math.ulp(0.),math.ldexp(1.,-1022),1.,1e20,1e300]
checks=0;accepted=0;fall=0
for c,v,d in product(C,V,(-1.,1.)):
    p=c*v
    for t in [0.,-p,p,math.nextafter(-p,math.inf),math.nextafter(-p,-math.inf)]:
        if not math.isfinite(t):continue
        r=audit(c,v,t,d)
        if r is None:fall+=1
        else:accepted+=1;checks+=r[1]
for _ in range(2000):
    c=math.ldexp(rng.uniform(1,2),rng.randint(-19,18))*rng.choice([-1,1])
    v=math.ldexp(rng.uniform(-2,2),rng.randint(-1070,1000))
    p=c*v;t=-p if rng.randrange(2) else math.nextafter(-p,math.inf)
    if not math.isfinite(t):continue
    r=audit(c,v,t,rng.choice([-1.,1.]))
    if r is None:fall+=1
    else:accepted+=1;checks+=r[1]

# Explicit overflow and nextafter-to-infinity fallback boundaries.
for c,v,t,d in [(1e6,float.fromhex('0x1.fffffffffffffp1023'),0.,1.),(1.,float.fromhex('0x1.fffffffffffffp1023'),0.,1.),(1.,float.fromhex('0x1.fffffffffffffp1022'),float.fromhex('0x1.fffffffffffffp1023'),1.)]:
    assert audit(c,v,t,d) is None
    fall+=1

# Independent abstract stream induction tests, including native admission
# refusals unrelated to efficacy and stable score ties.
stream_checks=0
for vals in product((-1.,0.,.1,.2),repeat=5):
 for admiss in product((False,True),repeat=5):
    full=None;screen=None;tau=.1
    for i,(s,a) in enumerate(zip(vals,admiss)):
        if a and s>tau and (full is None or s>full[1]):full=(i,s)
        U=max(0.,s) # exact upper bound also exercises U == tau / U == best
        if U<=tau or (screen is not None and U<=screen[1]):continue
        if a and s>tau and (screen is None or s>screen[1]):screen=(i,s)
    assert full==screen
    stream_checks+=1

# Validate every retained-query claimed upper certificate from saved rows.
x=json.loads((D/'microchecks.json').read_text());saved=0
for q in x['queries']:
    counts={k:0 for k in q['counts']};full=None;screen=None
    for z in q['rows']:
        v={k:float.fromhex(s) for k,s in z['inputs_hex'].items()}
        r=audit(v['c'],v['v'],v['t'],v['ct']);assert r is not None
        U=r[0];assert U.hex()==z['upper_hex'];s=float.fromhex(z['score_model_hex']);assert s<=U
        tau=float('0.0001');i=z['index']
        if s>tau and (full is None or s>full[1]):full=(i,s)
        reason='threshold' if U<=tau else 'cannot_beat' if screen is not None and U<=screen[1] else 'fallback'
        assert reason==z['decision'];counts[reason]+=1
        if reason=='fallback' and s>tau and (screen is None or s>screen[1]):screen=(i,s)
        saved+=1
    assert full==screen and counts==q['counts']

# Direct immutable owner digest verification, no native code execution.
sourcemap=json.loads((D/'source-map.json').read_text())
for z in sourcemap['files']:
    raw=subprocess.check_output(['git','-C',sourcemap['repository'],'show',sourcemap['source']+':'+z['path']])
    assert hashlib.sha256(raw).hexdigest()==z['sha256']
assert hashlib.sha256((D/'source-excerpts.txt').read_bytes()).hexdigest()==sourcemap['excerpts_sha256']
res={'status':'PASS','accepted_numeric_cases':accepted,'numeric_fallback_cases':fall,'score_bounds_at_arbitrary_denominators':checks,'abstract_native_admission_tie_streams':stream_checks,'retained_query_candidate_certificates':saved,'native_executions':0,'author_or_retained_program_executions':0,'scope':'conditional arithmetic theorem and explicit policy justification only'}
(O/'independent-results.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
