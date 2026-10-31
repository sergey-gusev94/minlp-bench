# Mathematical commands actually run

All commands ran from the repository root. The numerical commands are
discovery observations; the exact checker supplies the arithmetic record.
No project-wide or CI checks ran.

## Initial discovery

```sh
python3 -B - <<'PY'
import json
import numpy as np
from scipy.optimize import linprog
A=34.92732674; B=2.03724124; H=12.9
best=None
for count in (1,2):
    D=5*count**2+63.61644904
    e=B/(2*A); r=(D/A+e*e)**0.5; delta=H/A
    atoms=[]
    for q in np.linspace(.24,.58,35):
      for w in np.linspace(.7,1,35):
        power=17.4714791*w**3-39.98407808*q*w*w+134.55943082*q*q*w-135.88441782*q**3
        u=w+(e-r)*q
        if power<=.309838295393634*42.066542469172 and u>0:
          t=w+(e+r)*q
          g=A*w*w+B*q*w-D*q*q-H
          atoms.append((q,w,t,u,g))
    arr=np.array(atoms)
    q,w,t,u,g=arr.T
    eq=np.vstack((np.ones(len(g)),g,q*g,w*g))
    moments=np.stack((u**3/delta**3,u*u/delta**2,u/delta,np.ones(len(g)),t,t*t,t**3))
    for center in np.linspace(1.05,1.8,16):
      coef=np.array([-center**3,3*center**2,-3*center,1.])
      poly=np.convolve(coef,coef)
      objective=poly@moments
      result=linprog(objective,A_eq=eq,b_eq=[1,0,0,0],bounds=(0,None),method='highs')
      if result.success and (best is None or result.fun<best['value']):
        ix=np.flatnonzero(result.x>1e-8)
        best={'count':count,'center':float(center),'value':float(result.fun),'atoms':[[float(arr[j,0]),float(arr[j,1]),float(result.x[j])] for j in ix],'residual':float(np.max(np.abs(eq@result.x-np.array([1,0,0,0]))))}
print(json.dumps({'discovery_only':True,'best':best},indent=2))
PY
```

Exited zero: count 2, center approximately 1.45, value
`-0.00041667796831976883`, residual `7.523842660006608e-14`.
The rational reconstruction supersedes those tolerances.

## Exact reconstruction

```sh
python3 -B research-20261026-joint-convexification/directions/pump-cubic-ideal-followup/check_exact.py
```

Exited zero with `exact four-atom separation passed`. All three head
residuals are exactly zero and the rational violation exceeds `1/2400`.
The complete output is `certificate.json`.
This command ran once for the initial exact reconstruction and once after
adding the fifteen source-marker assertions. Both executions passed.

## Optional normalization experiment, not used in the proof

```sh
python3 -B - <<'PY'
import json
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
p=Path('research-20261026-joint-convexification/directions/pump-cubic-ideal-followup/certificate.json')
c=json.loads(p.read_text())['rational_cut']
keys=list(c)
exp=[tuple(map(int,key.replace('q^','').replace('w^','').split())) for key in keys]
base={(0,0):-F('12.9'),(0,2):F('34.92732674'),(1,1):F('2.03724124'),(2,0):-F('83.61644904')}
g=np.array([[float(base.get((i-di,j-dj),0)) for di,dj in [(0,0),(1,0),(0,1)]] for i,j in exp])
v=np.array([float(F(c[k])) for k in keys])
mat=np.vstack((np.column_stack((-g,-np.ones(len(v)))),np.column_stack((g,-np.ones(len(v))))))
r=linprog([0,0,0,1],A_ub=mat,b_ub=np.r_[-v,v],bounds=[(None,None)]*3+[(0,None)],method='highs')
print(json.dumps({'discovery_only':True,'success':r.success,'multipliers':r.x[:3].tolist(),'maximum_coefficient':r.x[3]},indent=2))
PY
```

Exited zero, reporting a maximum coefficient near 799.06. This is not an
exact optimality certificate and is not used in the reported cut.

Primary-source inspection used bounded `sed -n` reads of the GAMS
locations enumerated in `note.md`, Section 4. No external source was read.
