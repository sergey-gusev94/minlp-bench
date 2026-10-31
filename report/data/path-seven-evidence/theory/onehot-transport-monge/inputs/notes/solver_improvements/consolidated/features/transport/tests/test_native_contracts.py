"""Authored mock lifecycle/readback tests; no solver or runtime import required.

These tests have NOT been run. Fake readers test observable refusal contracts;
actual consumer integration needs root's separate bounded native release.
"""
from fractions import Fraction as F
from types import ModuleType, SimpleNamespace as NS
import sys
import time
import pytest
from transport import Source, Row, compile_plan, compile_model, build_scip, Refusal
from transport.native import _scip_readback, _discopt_readback


def target():
    source=Source(('x','y'),(((0,),F(1)),),
                  (Row('<=',(((0,),F(1)),((),F(1,2)))),))
    return compile_model(source,compile_plan(source,form='monge'))


def test_scip_stored_constant_elimination_and_changed_objective(monkeypatch):
    class Variable:
        def __init__(self,name,obj):self.name,self.obj=name,obj
        def vtype(self):return 'BINARY'
        def getLbOriginal(self):return 0.
        def getUbOriginal(self):return 1.
        def getObj(self):return self.obj
    class Constraint:
        name='_transport_row_0'
        def isOriginal(self):return True
        def isLocal(self):return False
        def isModifiable(self):return False
        def isChecked(self):return True
        def isEnforced(self):return True
    class Model:
        def __init__(self):self.variables=[Variable('x',1.),Variable('y',0.)];self.hi=-.5
        def getVars(self,transformed=False):return self.variables
        def getConss(self,transformed=False):return [Constraint()]
        def getObjectiveSense(self):return 'minimize'
        def getObjoffset(self,original=True):return 0.
        def getParam(self,name):return False
        def isInfinity(self,v):return v==float('inf')
    class Parser:
        def __init__(self,model,*args,**kwargs):self.model=model
        def row(self,constraint):return {(0,):F(1)},float('-inf'),self.model.hi
    reader=ModuleType('scip_poly.reader');reader.Parser=Parser
    reader.Work=lambda *args,**kwargs:NS()
    package=ModuleType('scip_poly');package.__path__=[]
    monkeypatch.setitem(sys.modules,'scip_poly',package)
    monkeypatch.setitem(sys.modules,'scip_poly.reader',reader)
    model=Model();_scip_readback(model,target(),time.perf_counter()+10)
    model.hi=-.25  # All scalars are representable; the shifted row is wrong.
    with pytest.raises(Refusal,match='row semantics'):_scip_readback(model,target(),time.perf_counter()+10)
    model.hi=-.5;model.variables[0].obj=2.
    with pytest.raises(Refusal,match='objective'):_scip_readback(model,target(),time.perf_counter()+10)


def test_discopt_final_stored_row_rejects_changed_normalization(monkeypatch):
    core=ModuleType('discopt.modeling.core');core.ObjectiveSense=NS(MINIMIZE='minimize')
    parser=ModuleType('discopt._relax.exact_polynomial')
    parser.parse_expression=lambda model,expression,*args,**kwargs:expression
    for name in ('discopt','discopt.modeling','discopt._relax'):
        package=ModuleType(name);package.__path__=[];monkeypatch.setitem(sys.modules,name,package)
    monkeypatch.setitem(sys.modules,'discopt.modeling.core',core)
    monkeypatch.setitem(sys.modules,'discopt._relax.exact_polynomial',parser)
    model=NS(_objective=NS(sense='minimize',expression={(0,):F(1)}),_parameters={},
        _num_builder_constraint_rows=lambda:0,_complementarities=[],
        _gdp_factory_disjunctions=[],_gdp_factory_disjuncts=[])
    model._variables=[NS(name=name,var_type=NS(value='binary'),shape=(),model=model,_index=i,lb=0.,ub=1.)
                      for i,name in enumerate(('x','y'))]
    model._constraints=[NS(sense='<=',rhs=0.,body={(0,):F(1),():F(1,2)})]
    _discopt_readback(model,target(),time.perf_counter()+10)
    model._constraints[0].body[()]=F(1,4)
    with pytest.raises(Refusal,match='row semantics'):_discopt_readback(model,target(),time.perf_counter()+10)


def test_ambiguous_partial_private_scip_state_is_discarded(monkeypatch):
    class Partial:
        closed=0
        def hideOutput(self):pass
        def addVar(self,*args,**kwargs):raise RuntimeError('ambiguous partial native construction')
        def freeProb(self):self.closed+=1
    model=Partial();runtime=ModuleType('scip_runtime');runtime.new_model=lambda:model
    monkeypatch.setitem(sys.modules,'scip_runtime',runtime)
    result=build_scip(Source(('x',),(((0,),F(1)),)),deadline=time.perf_counter()+10)
    assert result.status=='declined' and result.handle is None and model.closed==1


def test_admitted_nonmatch_keeps_ordinary_model_under_optimized_python():
    import os
    from pathlib import Path
    import subprocess
    features=Path(__file__).resolve().parents[2]
    code='''from fractions import Fraction as F
from types import ModuleType
import sys
from transport import Source
import transport.admission as a
ordinary=object()
s=Source(('x','y'),(((0,1),F(1,10)),),())
receipt=object()
utility=ModuleType('source_admission')
utility.Capabilities=lambda **kw:kw
utility.admit_source=lambda *args,**kw:receipt
utility.revalidate_source=lambda received,**kw:None
sys.modules['source_admission']=utility
a._ordinary=lambda *args:ordinary
# This unit stubs raw/native admission; it does not test raw equivalence.
theorem=object()
boundaries=[]
def frozen(received,deadline):
    if received is not receipt:raise RuntimeError('wrong theorem receipt')
    boundaries.append('import')
    return theorem
def authority(received,model,deadline):
    if received is not receipt or model is not theorem:raise RuntimeError('wrong theorem authority inputs')
    boundaries.append('authority')
    return type('MockAuthority',(),{'source':s,'mapping':None,'revalidate':lambda self,**kw:None})()
a._import_frozen=frozen
a._RawAuthority=authority
a._check_scip_original=lambda *args:None
def forbidden(*args,**kwargs):raise RuntimeError('nonmatch attempted replacement')
a._build=forbidden
r=a.read_scip('mock-admitted.nl',enabled=True,form='monge',budget=1)
if r.model is not ordinary or r.status!='no_change' or r.handle is not None:raise RuntimeError('ordinary model was changed')
if boundaries!=['import','authority']:raise RuntimeError('mock theorem boundary was skipped')
'''
    environment={**os.environ,'PYTHONPATH':str(features),'PYTHONDONTWRITEBYTECODE':'1'}
    # Authored only, awaiting root's release; mocks do not test the NL parser.
    subprocess.run([sys.executable,'-O','-c',code],env=environment,check=True,timeout=10)


def test_raw_admission_refusal_never_enters_transport_capture(monkeypatch):
    import transport.admission as admission
    utility=ModuleType('source_admission')
    utility.Capabilities=lambda **kwargs:kwargs
    def refuse(*args,**kwargs):raise ValueError('unsupported raw record')
    utility.admit_source=refuse;utility.revalidate_source=lambda *args,**kwargs:None
    monkeypatch.setitem(sys.modules,'source_admission',utility)
    original=object();monkeypatch.setattr(admission,'_ordinary',lambda *args:original)
    def forbidden(*args):raise AssertionError('transport capture without raw admission')
    monkeypatch.setattr(admission,'_RawAuthority',forbidden)
    result=admission.read_scip('unsupported.nl',enabled=True)
    assert result.model is original and result.status=='declined' and result.handle is None
