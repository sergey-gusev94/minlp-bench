"""Independent exact mixed-difference and unchanged-matcher probes."""
import json,os,random
from fractions import Fraction
from pathlib import Path
import numpy as np
import discopt.modeling as dm
from discopt.modeling.core import BinaryOp,Constant,SumOverExpression
from discopt._relax.separable_refusal import futile_separable_expansion
from discopt._relax.milp_relaxation import _DISTRIBUTE_TERM_BUDGET,_separable_objective_lower_bound
rng=random.Random(31029)
m=dm.Model('independent')
x=[m.continuous('x'+str(i),lb=-1,ub=2) for i in range(64)]
records=[]
for case in range(120):
 a=[Fraction(rng.randrange(-4,5),8) for _ in x]
 b=[Fraction(rng.randrange(-4,5),4) for _ in x]
 c=Fraction(rng.randrange(-4,5),2);d=Fraction(rng.randrange(-4,5),2)
 left=sum(float(v)*xx for v,xx in zip(a,x))+float(c)
 right=sum(float(v)*xx for v,xx in zip(b,x))+float(d)
 scale=Fraction((-1)**case,2**(case%4))
 e=float(scale)*(left*right if case%3 else left**2)
 # Occasional literal dyadic division tests inverse-sign/exponent normalization.
 divisor=Fraction((-2)**(case%5))
 if case%5==0:e=e/float(divisor)
 else:divisor=Fraction(1)
 if case%3==0:b=a;d=c
 values=[]
 for lane in range(4):
  p=[0 if lane==0 else int(lane==3 or (lane==1)==(i%2==0)) for i in range(64)]
  values.append(scale*(c+sum(ai*pi for ai,pi in zip(a,p)))*(d+sum(bi*pi for bi,pi in zip(b,p)))/divisor)
 D=values[3]-values[1]-values[2]+values[0]
 answer=futile_separable_expansion(e,m,expansion_limit=_DISTRIBUTE_TERM_BUDGET)
 assert answer==bool(D),(case,answer,D)
 os.environ['DISCOPT_SEPARABLE_REFUSAL']='0'
 old=_separable_objective_lower_bound(e,m,np.full(64,-1.),np.full(64,2.),expand_powers=True)
 if answer:assert old is None,(case,old)
 os.environ['DISCOPT_SEPARABLE_REFUSAL']='1'
 new=_separable_objective_lower_bound(e,m,np.full(64,-1.),np.full(64,2.),expand_powers=True)
 assert old==new,(case,old,new)
 records.append(dict(case=case,refused=answer,mixed_numerator=D.numerator,mixed_denominator=D.denominator,legacy_bound=old))
# Guard may be invoked with candidate selection limits; oversized squares keep
# their useful original representation rather than claiming futile expansion.
q=sum(x)**2
assert not futile_separable_expansion(q,m,expansion_limit=4095)
# Degree/cancellation/special-form controls must retain the old behavior.
controls=[(x[0]-2)**2, sum(xx**2 for xx in x),sum(x[::2])**2,(sum(x)/3)**2,dm.exp(x[0]), (sum(x)**2)*0]
for e in controls:
 for expand in (False,True):
  os.environ['DISCOPT_SEPARABLE_REFUSAL']='0'
  old=_separable_objective_lower_bound(e,m,np.full(64,-1.),np.full(64,2.),expand_powers=expand)
  os.environ['DISCOPT_SEPARABLE_REFUSAL']='1'
  new=_separable_objective_lower_bound(e,m,np.full(64,-1.),np.full(64,2.),expand_powers=expand)
  assert old==new,(e,expand,old,new)
# Source parser must remain bounded on shared source cycles/fanout.
cyc=BinaryOp('+',x[0],x[1]);cyc.left=cyc
assert not futile_separable_expansion(BinaryOp('**',cyc,Constant(2)),m,expansion_limit=_DISTRIBUTE_TERM_BUDGET)
wide=SumOverExpression([x[0]]*5000)
assert not futile_separable_expansion(wide*sum(x),m,expansion_limit=_DISTRIBUTE_TERM_BUDGET)
Path('/home/sgusev/work/minlp-campaign/separable-refusal/independent_review_probe.json').write_text(json.dumps(dict(models=120,certified_refusals=sum(r['refused'] for r in records),controls=len(controls)*2,records=records),indent=2)+'\n')
print('Independent exact/legacy cases:',len(records),'refusals:',sum(r['refused'] for r in records),'unchanged controls:',len(controls)*2)
