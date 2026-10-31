from types import SimpleNamespace
import numpy as np
import pytest
from discopt.solvers import _deadline as D, lp_simplex as S, lp_milp_highs as H, qp_pounce as Q
from discopt.solvers import SolveStatus


def test_simplex_does_not_forward_zero_after_expiry_crossing(monkeypatch):
    import discopt._rust as native
    ticks=iter([100,100,100,100,101,101,101])
    monkeypatch.setattr(D.time,'perf_counter',lambda:next(ticks,101))
    calls=[]
    def backend(*a, **kw):
        calls.append(kw['time_limit_s'])
        return ('iter_limit',np.zeros(1),0,0,None,None,np.zeros(0),np.zeros(1))
    monkeypatch.setattr(native,'solve_lp_warm_csc_py',backend)
    result=S.solve_lp(np.ones(1),bounds=[(0,1)],time_limit=0.1)
    assert result.status == SolveStatus.TIME_LIMIT
    assert calls == [], f'Native call started after expiry with budgets {calls}'


def test_simplex_does_not_publish_optimal_after_dual_assembly_expires(monkeypatch):
    import discopt._rust as native
    clock=[100.0]
    monkeypatch.setattr(D.time,'perf_counter',lambda:clock[0])
    original=np.isfinite
    def isfinite(*a, **kw):
        clock[0]=102.0
        return original(*a,**kw)
    def backend(*a,**kw):
        monkeypatch.setattr(np,'isfinite',isfinite)
        return ('optimal',np.zeros(1),0,0,None,None,np.zeros(0),np.zeros(1))
    monkeypatch.setattr(native,'solve_lp_warm_csc_py',backend)
    result=S.solve_lp(np.ones(1),bounds=[(0,1)],time_limit=1)
    assert result.status == SolveStatus.TIME_LIMIT, f'Late status {result.status}, wall_time {result.wall_time}'


def test_phase1_does_not_publish_new_ns_proof_after_expiry(monkeypatch):
    import scipy.sparse as sp
    clock=[100.0]
    monkeypatch.setattr(D.time,'perf_counter',lambda:clock[0])
    original=H.fbbt_box
    def fbbt(*a,**kw):
        value=original(*a,**kw);clock[0]=102;return value
    monkeypatch.setattr(H,'fbbt_box',fbbt)
    monkeypatch.setattr(H,'ns_bound',lambda *a,**k:10.0)
    sf=H.StdForm.from_arrays(np.ones(1),sp.csc_matrix([[1.0]]),np.array([2.0]),np.array([0.0]),np.array([1.0]))
    proof=H.phase1_infeasibility_proof(sf,time_limit=1)
    assert not proof[0], f'Late phase1 proof {proof}'


def test_expired_qp_setup_does_not_create_backend_problem(monkeypatch):
    import pounce
    clock=[100.0];monkeypatch.setattr(D.time,'perf_counter',lambda:clock[0])
    original=Q._stack_constraints
    def setup(*a,**kw):
        value=original(*a,**kw);clock[0]=102;return value
    monkeypatch.setattr(Q,'_stack_constraints',setup)
    monkeypatch.setattr(pounce,'Problem',lambda *a,**kw:pytest.fail('Constructed native Problem after owner expiry'))
    result=Q.solve_qp(np.eye(1),np.ones(1),time_limit=1)
    assert result.status == SolveStatus.TIME_LIMIT
