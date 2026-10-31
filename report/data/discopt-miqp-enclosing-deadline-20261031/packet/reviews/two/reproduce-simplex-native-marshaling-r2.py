"""Native argument conversion must precede the final deadline sample."""
import json
from unittest.mock import patch
import numpy as np
from discopt import _rust
from discopt.solvers import lp_simplex as L
from discopt.solvers import _deadline as D
from discopt.solvers import SolveStatus
clock=[100.0];calls=[];original=np.ascontiguousarray

def contiguous(*a,**k):
 value=original(*a,**k)
 clock[0]=102.0
 return value

def native(*a,**k):
 calls.append({'start':clock[0],'grant':k['time_limit_s']})
 return 'iter_limit',np.zeros(1),0.,0,[],[],np.empty(0),[]

with patch.object(D.time,'perf_counter',lambda:clock[0]),patch.object(_rust,'solve_lp_warm_csc_py',native),patch.object(L.np,'ascontiguousarray',contiguous):
 result=L.solve_lp(np.ones(1),bounds=[(0,1)],deadline=100.1)
print(json.dumps({'assertions_executed':2,'backend_calls':calls,'status':str(result.status),'deadline':100.1}))
assert result.status == SolveStatus.TIME_LIMIT
assert calls and calls[0]['start'] > 100.1
