from pathlib import Path
import hashlib, json
import numpy as np
from discopt import _rust
assert 'primal_values' in _rust.PyTreeManager.import_results.__doc__
print('module',_rust.__file__,hashlib.sha256(Path(_rust.__file__).read_bytes()).hexdigest(),flush=True)
calls=[]
def reject(x):
    calls.append(x.copy().tolist())
    return [(np.array([0.]),1.)]  # valid tautology, no separating progress; explicitly rejects
r = _rust.solve_milp_lazy_csc_py(np.array([-1.,0.]),1,2,
    np.array([0,1,2],dtype=np.int64),np.array([0,0],dtype=np.int64),np.array([1.,1.]),
    np.array([1.]),np.array([0.,0.]),np.array([1.,1.]),np.array([0],dtype=np.int64),1,reject,
    root_cuts=0,cut_rounds=0,gmi_cuts=False,heuristics=False,presolve=False,strong_branch=False,
    node_propagation=False,reduced_cost_fixing=False,time_limit_s=5.)
print('callback_calls',len(calls));print('result',r)
assert len(calls)>1000
assert r[0]=='feasible',r
assert np.array_equal(r[1], [1.]), r
assert r[2] == -1., r
print('executed assertions: 5; BUG: all candidate points vetoed yet result contains an incumbent')
