import numpy as np
from discopt.solvers import _deadline as D,lp_simplex as S
from discopt.solvers import SolveStatus


def test_final_contiguous_marshaling_precedes_final_native_budget_admission(monkeypatch):
    import discopt._rust as native
    now=[100.0];monkeypatch.setattr(D.time,'perf_counter',lambda:now[0])
    original=np.ascontiguousarray
    def marshal(*a,**kw):
        value=original(*a,**kw);now[0]=102.0;return value
    monkeypatch.setattr(np,'ascontiguousarray',marshal)
    calls=[]
    def backend(*a,**kw):
        calls.append((now[0],kw['time_limit_s']))
        return ('iter_limit',np.zeros(1),0,0,None,None,np.zeros(0),np.zeros(1))
    monkeypatch.setattr(native,'solve_lp_warm_csc_py',backend)
    result=S.solve_lp(np.ones(1),bounds=[(0,1)],time_limit=1)
    assert result.status==SolveStatus.TIME_LIMIT
    assert calls==[], f'Native call admitted after final argument marshaling expired owner: {calls}'
