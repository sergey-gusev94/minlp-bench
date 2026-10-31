"""Controlled absolute-deadline crossing between guard and backend grant."""
import json
from unittest.mock import patch
from types import SimpleNamespace
import numpy as np
import pounce
from discopt import solver as S
from discopt.solvers import _deadline as D
calls=[]
reads=iter([100.0,100.09,100.1,100.11])
def now(): return next(reads,100.11)
def backend(**kw):
    calls.append(kw['time_limit'])
    return SimpleNamespace(status='time_limit')
with patch.object(D.time,'perf_counter',now),patch.object(pounce,'solve_qp',backend):
    result=S._structured_node_recovery(np.array([0.]),np.array([1.]),np.array([1.]),0.,None,None,None,None,deadline=100.1)
print(json.dumps({'assertions_executed':2,'backend_calls':calls,'result':result}))
assert result is None
assert len(calls) == 1 and calls[0] > 0.0, calls
