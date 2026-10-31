"""P1 mock regressions; R5 changes are UNRUN.

Root's sealed R4 batch recorded 113 passes and one failure. This owner ran no
tests/imports/native calls; these stand-ins do not qualify native activation.
"""
from fractions import Fraction as F
from types import ModuleType, SimpleNamespace as NS
import sys
import pytest
from transport import Source, Row, Refusal, compile_plan, compile_model
import transport.native as native


class Clock:
    now = 0.
    def __call__(self):return self.now


class Symbol:
    def __mul__(self, other):return self
    __rmul__ = __mul__
    def __add__(self, other):return self
    __radd__ = __add__
    def __le__(self, other):return self
    def __ge__(self, other):return self
    def __eq__(self, other):return self


def declared():
    return Source(('x','y'),(((0,),F(1)),((1,),F(2))),
                  (Row('<=',(((0,),F(1)),((),F(-1)))),
                   Row('<=',(((1,),F(1)),((),F(-1))))))


def install_factory(monkeypatch, consumer, model):
    if consumer=='scip':
        module=ModuleType('scip_runtime');module.new_model=lambda:model
        monkeypatch.setitem(sys.modules,'scip_runtime',module)
    else:
        package=ModuleType('discopt');package.__path__=[]
        module=ModuleType('discopt.modeling');module.Model=lambda name:model
        package.modeling=module
        monkeypatch.setitem(sys.modules,'discopt',package)
        monkeypatch.setitem(sys.modules,'discopt.modeling',module)


@pytest.mark.parametrize('consumer',['scip','discopt'])
@pytest.mark.parametrize('phase',['variable','row'])
def test_no_later_construction_after_first_mutation_expires(monkeypatch,consumer,phase):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    class Model:
        def __init__(self):self.variables=0;self.rows=0;self.objectives=0;self.closes=0
        def hideOutput(self):pass
        def variable(self,*args,**kwargs):
            self.variables+=1
            if phase=='variable':clock.now=2.
            return Symbol()
        addVar=variable;binary=variable;continuous=variable
        def row(self,*args,**kwargs):
            self.rows+=1
            if phase=='row':clock.now=2.
            return object()
        addCons=row;subject_to=row
        def objective(self,*args,**kwargs):self.objectives+=1
        setObjective=objective;minimize=objective
        def freeProb(self):self.closes+=1
    model=Model();install_factory(monkeypatch,consumer,model)
    build=native.build_scip if consumer=='scip' else native.build_discopt
    result=build(declared(),deadline=1.)
    assert result.status=='declined' and result.handle is None
    assert result.reason=='Refusal: transport work or deadline exhausted'
    assert model.variables==(1 if phase=='variable' else 2)
    assert model.rows==(0 if phase=='variable' else 1)
    assert model.objectives==0
    assert model.closes==(1 if consumer=='scip' else 0)


@pytest.mark.parametrize('consumer',['scip','discopt'])
def test_expiry_in_preflight_never_creates_native_model(monkeypatch,consumer):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    original=native.exact_float;calls=[]
    def conversion(value):
        calls.append(value);result=original(value);clock.now=2.;return result
    monkeypatch.setattr(native,'exact_float',conversion)
    class Forbidden:
        def __getattribute__(self,name):raise AssertionError('native model accessed after expired preflight')
    install_factory(monkeypatch,consumer,Forbidden())
    # A factory count also detects creation followed only by a readback refusal.
    count=[]
    if consumer=='scip':sys.modules['scip_runtime'].new_model=lambda:count.append(1)
    else:sys.modules['discopt.modeling'].Model=lambda name:count.append(1)
    build=native.build_scip if consumer=='scip' else native.build_discopt
    result=build(declared(),deadline=1.)
    assert result.status=='declined' and result.handle is None and len(calls)==1 and count==[]
    assert result.reason=='Refusal: transport work or deadline exhausted'


@pytest.mark.parametrize('consumer',['scip','discopt'])
@pytest.mark.parametrize('quadratic',[False,True])
def test_build_forwards_rows_and_epigraph_before_successful_readback(monkeypatch,consumer,quadratic):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    source=declared()
    if quadratic:source=Source(source.names,(((0,),F(1)),((0,1),F(2))),source.rows)
    class Model:
        def __init__(self):self.variables=[];self.rows=[];self.objectives=0;self.closed=0
        def hideOutput(self):pass
        def variable(self,name,**kwargs):self.variables.append(name);return Symbol()
        addVar=variable;binary=variable;continuous=variable
        def addCons(self,constraint,*,name):self.rows.append(name)
        def subject_to(self,constraint):self.rows.append(None)
        def infinity(self):return 1e20
        def objective(self,*args):self.objectives+=1
        setObjective=objective;minimize=objective
        def freeProb(self):self.closed+=1
    model=Model();install_factory(monkeypatch,consumer,model)
    seen=[]
    def readback(actual,target,deadline):
        assert actual is model and deadline==1.
        assert len(target.rows)==2 and target.binary_count==2
        assert model.objectives==1
        seen.append(target)
    monkeypatch.setattr(native,'_'+consumer+'_readback',readback)
    build=native.build_scip if consumer=='scip' else native.build_discopt
    result=build(source,deadline=1.)
    assert result.reason=='exact source plan and final stored model checked'
    assert result.status=='no_change' and result.handle is not None and len(seen)==1
    expected=['_transport_row_0','_transport_row_1'] if consumer=='scip' else [None,None]
    if consumer=='scip' and quadratic:expected.append('_transport_epigraph')
    assert model.rows==expected
    assert model.variables==list(source.names)+(['_transport_objective'] if consumer=='scip' and quadratic else [])
    result.handle.close()
    assert model.closed==(1 if consumer=='scip' else 0)


@pytest.mark.parametrize('consumer',['scip','discopt'])
def test_expired_readback_never_imports_reader_or_touches_getter(monkeypatch,consumer):
    source=declared();target=compile_model(source,compile_plan(source))
    clock=Clock();clock.now=2.;monkeypatch.setattr(native.time,'perf_counter',clock)
    class Trap:
        def __getattribute__(self,name):raise AssertionError('expired native getter was accessed')
    check=native._scip_readback if consumer=='scip' else native._discopt_readback
    with pytest.raises(Refusal,match='deadline'):check(Trap(),target,1.)
    with pytest.raises(Refusal,match='finite'):check(Trap(),target,None)


@pytest.mark.parametrize('consumer',['scip','discopt'])
@pytest.mark.parametrize('operation',['revalidate','solve'])
def test_expired_owner_is_not_revived_before_getters(monkeypatch,consumer,operation):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    source=declared();plan=compile_plan(source);target=compile_model(source,plan)
    closes=[]
    class Trap:
        def freeProb(self):closes.append(1)
        def __getattr__(self,name):raise AssertionError('expired owner performed native work: '+name)
    owner=native.Native(Trap(),consumer,source,plan,target,0.,deadline=1.)
    clock.now=2.
    with pytest.raises(Refusal):
        owner.revalidate() if operation=='revalidate' else owner.solve(time_limit=10.)
    assert owner.model is None and owner._closed
    assert closes==([1] if consumer=='scip' else [])


@pytest.mark.parametrize('phase',['integer','time'])
def test_scip_parameter_expiry_starts_no_optimize(monkeypatch,phase):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    source=declared();plan=compile_plan(source);target=compile_model(source,plan)
    class Model:
        def __init__(self):self.integer=0;self.time=0;self.optimizes=0;self.closed=0
        def setIntParam(self,*args):
            self.integer+=1
            if phase=='integer':clock.now=2.
        def setRealParam(self,*args):self.time+=1;clock.now=2.
        def optimize(self):self.optimizes+=1
        def freeProb(self):self.closed+=1
    model=Model();owner=native.Native(model,'scip',source,plan,target,0.,deadline=1.)
    monkeypatch.setattr(native.Native,'revalidate',lambda self,**kwargs:None)
    with pytest.raises(Refusal):owner.solve(time_limit=1.)
    assert model.integer==1 and model.time==(0 if phase=='integer' else 1)
    assert model.optimizes==0 and model.closed==1


def test_discopt_remaining_is_recomputed_and_postcheck_uses_same_deadline(monkeypatch):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    source=declared();plan=compile_plan(source);target=compile_model(source,plan)
    deadlines=[];limits=[]
    def revalidate(self,*,deadline=None):
        deadlines.append(deadline)
        if len(deadlines)==1:clock.now=.4
    monkeypatch.setattr(native.Native,'revalidate',revalidate)
    result=NS(status='time_limit',objective=None,bound=None,bound_valid=False,x={},
              constraint_duals=None,bound_duals_lower=None,bound_duals_upper=None,
              kkt=None,solve_report=None,infeasibility_certificate=None)
    class Model:
        def solve(self,**options):limits.append(options['time_limit']);return result
    owner=native.Native(Model(),'discopt',source,plan,target,0.,deadline=1.)
    answer=owner.solve(time_limit=1.)
    assert limits==[pytest.approx(.6)] and deadlines==[1.,1.]
    assert answer['source_authority']=='declared_exact_problem'
    with pytest.raises(Refusal,match='one solve'):owner.solve(time_limit=10.)


def test_native_call_finishing_late_does_not_start_result_getters_or_renew_budget(monkeypatch):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    source=declared();plan=compile_plan(source);target=compile_model(source,plan)
    calls=[]
    class Result:
        def __getattribute__(self,name):calls.append(name);raise AssertionError('late result getter')
    class Model:
        def solve(self,**options):clock.now=2.;return Result()
    owner=native.Native(Model(),'discopt',source,plan,target,0.,deadline=1.)
    monkeypatch.setattr(native.Native,'revalidate',lambda self,**kwargs:None)
    with pytest.raises(Refusal):owner.solve(time_limit=1.)
    assert calls==[] and owner.model is None


@pytest.mark.parametrize('value,valid,expected',[(5.,False,None),(5.,True,5.),(None,True,None),(None,False,None)])
def test_discopt_bound_contract_supplies_explicit_owning_validity(monkeypatch,value,valid,expected):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    source=declared();plan=compile_plan(source);target=compile_model(source,plan)
    result=NS(status='time_limit',objective=None,bound=value,bound_valid=valid,x={},
              constraint_duals=None,bound_duals_lower=None,bound_duals_upper=None,
              kkt=None,solve_report=None,infeasibility_certificate=None)
    class Model:
        def solve(self,**options):return result
    owner=native.Native(Model(),'discopt',source,plan,target,0.,deadline=1.)
    monkeypatch.setattr(native.Native,'revalidate',lambda self,**kwargs:None)
    answer=owner.solve(time_limit=1.)
    assert answer['native_dual_bound']==expected
    assert answer['native_bound_valid']==(expected is not None)
    assert answer['rounded_source_assignment'] is None


@pytest.mark.parametrize('consumer',['scip','discopt'])
def test_first_getter_finishing_late_prevents_next_getter(monkeypatch,consumer):
    clock=Clock();monkeypatch.setattr(native.time,'perf_counter',clock)
    source=declared();target=compile_model(source,compile_plan(source));calls=[]
    class Variable:
        @property
        def name(self):calls.append('name');raise AssertionError('late variable getter')
    if consumer=='scip':
        reader=ModuleType('scip_poly.reader');reader.Work=lambda *a,**kw:NS()
        reader.Parser=lambda *a,**kw:(_ for _ in ()).throw(AssertionError('late reader construction'))
        package=ModuleType('scip_poly');package.__path__=[]
        monkeypatch.setitem(sys.modules,'scip_poly',package)
        monkeypatch.setitem(sys.modules,'scip_poly.reader',reader)
        class Model:
            def getVars(self,**kw):calls.append('variables');clock.now=2.;return [Variable(),Variable()]
    else:
        for name in ('discopt','discopt.modeling','discopt._relax'):
            package=ModuleType(name);package.__path__=[];monkeypatch.setitem(sys.modules,name,package)
        core=ModuleType('discopt.modeling.core');core.ObjectiveSense=NS(MINIMIZE='minimize')
        parser=ModuleType('discopt._relax.exact_polynomial');parser.parse_expression=lambda *a,**kw:None
        monkeypatch.setitem(sys.modules,'discopt.modeling.core',core)
        monkeypatch.setitem(sys.modules,'discopt._relax.exact_polynomial',parser)
        class Model:
            @property
            def _variables(self):calls.append('variables');clock.now=2.;return [Variable(),Variable()]
            @property
            def _objective(self):calls.append('objective');raise AssertionError('late objective getter')
    check=native._scip_readback if consumer=='scip' else native._discopt_readback
    with pytest.raises(Refusal,match='deadline'):check(Model(),target,1.)
    assert calls==['variables']
