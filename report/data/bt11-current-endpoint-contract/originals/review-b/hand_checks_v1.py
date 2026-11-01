"""Four fixed exact hand calculations from the assigned H traces, not a checker campaign."""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import sys

p = Path(__file__).resolve()
out = {'python': sys.version, 'program_sha256': hashlib.sha256(p.read_bytes()).hexdigest(), 'checks': []}

# H03: x+y=1, V=x, cutoff 1/2. Thus the cutoff projection is x in [0,1/2].
t, lo, hi, umax = Q(1,4), Q(0), Q(1), Q(1,2)
assert t <= umax < hi and hi-t == Q(3,4) and t-lo == Q(1,4)
out['checks'].append({'trace':'H03', 'q(t)':'1/4','cutoff':'1/2','max_C_x':'1/2','upper_movement_ceiling':'3/4','lower_movement_ceiling':'1/4','result':'PASS'})

# H08: x+y=1 and a new x>=1/4 implies y<=3/4; the old y=1 witness is lost.
assert Q(1)-Q(1,4) == Q(3,4) < Q(1)
out['checks'].append({'trace':'H08','new_max_y':'3/4','old_endpoint':'1','result':'PASS'})

# H10: with V=x and box x in [0,1/2], cutoff 1/4 reduces max x to 1/4.
assert min(Q(1,2),Q(1,4)) == Q(1,4) < Q(1,2)
out['checks'].append({'trace':'H10','old_max_x':'1/2','new_max_x':'1/4','result':'PASS'})

# H11: r(u)=max(0,3u-1). The K=2 inward slopes are 0,3,3,3.
width=Q(1,2)
lb=width*(Q(0)+Q(3));ub=width*(Q(3)+Q(3));value=Q(3)-Q(1)
assert lb == Q(3,2) < value == Q(2) < ub == Q(3)
assert Q(1,3).denominator & (Q(1,3).denominator-1) != 0
out['checks'].append({'trace':'H11','LB':str(lb),'value':str(value),'UB':str(ub),'result':'PASS','finite_dyadic_equality_argument':'1/3 has reduced denominator 3, hence is not any finite dyadic boundary; its cell straddles the jump strictly.'})
out['passed']=True
print(json.dumps(out,indent=2))
