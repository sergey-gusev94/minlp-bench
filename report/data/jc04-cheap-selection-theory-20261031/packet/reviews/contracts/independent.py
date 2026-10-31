"""Scoped independent source and arithmetic review; stdlib only, no solver execution."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib,json,math,subprocess,sys
O=Path(__file__).resolve().parents[2]; R=Path('/home/sgusev/repo/scip-dev'); REF='9b8ddca0453f1ffb5e454909dc5f2c68d9332986'
def digest(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
src=json.loads((O/'source-map.json').read_text()); bindings=[]
for z in src['files']:
 b=git('show',REF+':'+z['path']);assert digest(b)==z['sha256']; assert git('rev-parse',REF+':'+z['path']).decode().strip()==z['git_blob']
 bindings.append({'path':z['path'],'sha256':digest(b)})
assert digest((O/'source-excerpts.txt').read_bytes())==src['excerpts_sha256']
# Reconstruct displayed excerpts exactly, independent of author code.
expect=[]
for z in src['files']:
 lines=git('show',REF+':'+z['path']).decode().splitlines()
 for lo,hi in z['ranges']:
  expect.append(f'\n{REF}:{z["path"]}:{lo}-{hi}\n'+'\n'.join(f'{i+1}: {lines[i]}' for i in range(lo-1,hi)))
assert (O/'source-excerpts.txt').read_text()=='\n'.join(expect)+'\n'
# Read current prose and complete structured result population; never import author code.
rows=json.loads((O/'microchecks.json').read_text())
for q in rows['queries']:
 assert q['prefix']==64 and len(q['rows'])==64 and sum(q['counts'].values())==64
for f in ['TASK.md','development.md','report-ready.tex','microcheck.py','component-readback.txt']:
 (O/f).read_text()
# Independent exact source formula tests on boundary grid, with clipping and both sides.
def finite_float(q):
 try:return float(q)
 except OverflowError:return math.copysign(math.inf, -1 if q<0 else 1)
coeffs=[-1e6,-1.,-.8,-1e-6,1e-6,.8,1.,1e6]
vals=[0.,math.ulp(0.),-math.ulp(0.),sys.float_info.min,-sys.float_info.min,.1,-.1,1e18,-1e18,1e300,-1e300]
checks=0;fallbacks=0;floors=0;maxerr=0
for c in coeffs:
 square=finite_float(Q(c)*Q(c)); n=math.sqrt(finite_float(Q(square)+1));assert n>=1;floors+=1
 for v in vals:
  p=finite_float(Q(c)*Q(v))
  targets=[0.,v,-v]
  if math.isfinite(p):targets += [p,-p,math.nextafter(-p,math.inf),math.nextafter(-p,-math.inf)]
  for t in targets:
   for d in (-1.,1.):
    if not math.isfinite(p):fallbacks+=1;continue
    pu=math.nextafter(p,math.inf);h=pu+d*t
    if not math.isfinite(pu) or not math.isfinite(h):fallbacks+=1;continue
    au=math.nextafter(h,math.inf)
    if not math.isfinite(au):fallbacks+=1;continue
    assert Q(pu)>=Q(c)*Q(v) and Q(au)>=Q(pu)+Q(d*t)
    upper=max(0.,au)
    for raw in [finite_float(Q(p)+Q(d*t)),finite_float(Q(c)*Q(v)+Q(d*t))]:
     assert raw<=au
     for inf in [1e10,1e20,1e100]:
      a=min(inf,max(-inf,raw)); f=min(-a,a+inf)
      for floor in [1e-12,1.,2.,1e6]:
       score=-f/max(n,floor);assert score<=upper
       checks+=1
# Distinct source-level comparison cases: strict threshold and stable equal scores.
tau=float(.0001)
def winner(scores):
 best=None
 for i,s in enumerate(scores):
  if math.isfinite(s) and s>tau and (best is None or s>best[1]):best=(i,s)
 return best
assert winner([tau,math.nextafter(tau,-math.inf)]) is None
assert winner([1.,1.,.5])==(0,1.)
assert winner([tau,math.nextafter(tau,math.inf)])==(1,math.nextafter(tau,math.inf))
assert winner([1.]+[0.]*63+[2.])==(64,2.)
assert winner(([1.]+[0.]*63+[2.])[:64])==(0,1.)
result={'status':'PASS','source_bindings':bindings,'exact_excerpts_match':True,'independent_score_checks':checks,'numerical_fallback_cases':fallbacks,'native_norm_floor_boundary_cases':floors,'strict_threshold_tie_prefix_checks':5,'native_executions':0,'author_or_historical_program_executions':0,'limits':'Arithmetic models corroborate the conditional source proof, not native environment/build/sqrt or corrected-baseline qualification; no native admission/payoff prediction.'}
(Path(__file__).parent/'independent-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
