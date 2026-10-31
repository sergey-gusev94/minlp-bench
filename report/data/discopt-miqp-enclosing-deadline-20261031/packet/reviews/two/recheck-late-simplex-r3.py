"""Final result assembly is part of a newly published simplex optimum."""
import json
from unittest.mock import patch
import numpy as np
from discopt import _rust
from discopt.solvers import lp_simplex as L
from discopt.solvers import _deadline as D
from discopt.solvers import SolveStatus
clock=[100.0]; dual=np.empty(0); real=np.asarray
calls=[]
def native(*a,**k):
 calls.append(k['time_limit_s'])
 return 'optimal',np.array([0.]),0.,0,[],[],dual,[]
def array(value,*a,**k):
 if value is dual: clock[0]=100.2
 return real(value,*a,**k)
with patch.object(D.time,'perf_counter',lambda:clock[0]),patch.object(_rust,'solve_lp_warm_csc_py',native),patch.object(L.np,'asarray',array):
 result=L.solve_lp(np.ones(1),bounds=[(0,1)],deadline=100.1)
print(json.dumps({'assertions_executed':2,'status':str(result.status),'final_clock':clock[0],'deadline':100.1,'grants':calls}))
assert result.status == SolveStatus.TIME_LIMIT
assert clock[0] > 100.1
