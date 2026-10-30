"""P0 literal consumer regressions. Authored only; imports/tests/native UNRUN.

These later tests need the selected Discopt importer, but never call solve.
Mocks below observe the consumer boundary; literal equivalence uses the actual
shared checker, not two agreeing imported polynomials.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import time
import pytest
from transport import Refusal
import transport.admission as admission

BASE=(Path(__file__).parent/'fixtures/lossy-oneof.nl').read_text()


def literal(*, coefficient='1.0000000000000002', negative=False,
            side='equality', gradient='-3', constant=None, domain_body=None):
    s=BASE
    if negative:
        s=s.replace('0 1.0000000000000002\n1 1\n','0 -1.0000000000000002\n1 -1\n')
    else:
        s=s.replace('0 1.0000000000000002\n', '0 '+coefficient+'\n')
    bounds={'equality':('4 -1' if negative else '4 1'),
            'upper':('1 -1' if negative else '1 1'),
            'lower':('2 -1' if negative else '2 1'),
            'ranged':('0 -1 0' if negative else '0 0 1')}
    s=s.replace('r\n4 1\n4 1\n','r\n'+bounds[side]+'\n4 1\n')
    ranges=int(side=='ranged'); equalities=2 if side=='equality' else 1
    s=s.replace('4 2 1 0 2\n',f'4 2 1 {ranges} {equalities}\n')
    s=s.replace('0 -3\n1 0\n2 0\n3 0\n','0 '+gradient+'\n1 0\n2 0\n3 0\n')
    old=s[s.index('O0 0\n')+len('O0 0\n'):s.index('r\n')]
    if constant is not None:
        s=s.replace('O0 0\n'+old,'O0 0\nn'+constant+'\n')
        s=s.replace('0 1\n0 0\n0 4 0\n','0 0\n0 0\n0 0 0\n',1)
        s=s.replace('0 0 0 0 4\n','0 4 0 0 0\n',1)
    elif domain_body is not None:
        s=s.replace('O0 0\n'+old,'O0 0\n'+domain_body)
        s=s.replace('0 4 0\n','0 2 0\n',1)
        s=s.replace('0 0 0 0 4\n','0 2 0 0 2\n',1)
    return s


def write_source(tmp_path, text, labels=('x0','x1','x2','x3')):
    path=tmp_path/'case.nl';path.write_text(text)
    path.with_suffix('.col').write_text('\n'.join(labels)+'\n')
    return path


def no_recognition(monkeypatch):
    calls=[]
    def forbidden(*args,**kwargs):
        calls.append('recognition/replacement')
        raise AssertionError('recognition ran before raw equivalence/class acceptance')
    monkeypatch.setattr(admission,'compile_plan',forbidden)
    monkeypatch.setattr(admission,'_build',forbidden)
    return calls


@pytest.mark.parametrize('side',['equality','upper','lower','ranged'])
@pytest.mark.parametrize('negative',[False,True])
def test_literal_near_unit_rows_refuse_before_recognition(tmp_path,monkeypatch,side,negative):
    path=write_source(tmp_path,literal(side=side,negative=negative))
    calls=no_recognition(monkeypatch)
    with admission.read_discopt(path,enabled=True,budget=10.) as read:
        assert read.status=='declined' and read.handle is None and read.mapping is None
        assert 'equivalence' in read.reason or 'exact' in read.reason
    assert calls==[]


@pytest.mark.parametrize('coefficient',['1.0000000000000002','-1.0000000000000002'])
def test_literal_near_unit_gradient_is_not_imported_source_authority(tmp_path,monkeypatch,coefficient):
    path=write_source(tmp_path,literal(coefficient='1',gradient=coefficient,constant='0'))
    calls=no_recognition(monkeypatch)
    with admission.read_discopt(path,enabled=True,budget=10.) as read:
        assert read.status=='declined' and read.handle is None
    assert calls==[]


def test_literal_tiny_O_plus_G_constant_and_original_counterexample(tmp_path,monkeypatch):
    path=write_source(tmp_path,literal(coefficient='1',constant='1e-16'))
    calls=no_recognition(monkeypatch)
    with admission.read_discopt(path,enabled=True,budget=10.) as read:
        assert read.status=='declined' and read.handle is None
    assert calls==[]
    # Independent raw expectation of the applied counterexample: no importer.
    a=F.from_float(1.0000000000000002)
    candidate=(1,0,1,0)
    assert a*candidate[0]+candidate[1]-1==F(1,2**52)
    feasible=[]
    for x0,x1,y0,y1 in product((0,1),repeat=4):
        if a*x0+x1==1 and y0+y1==1:
            feasible.append((x0*y0+2*x0*y1+2*x1*y0+x1*y1-3*x0,(x0,x1,y0,y1)))
    assert min(feasible)==(1,(0,1,0,1))


def test_literal_applied_counterexample_fails_shared_proof_on_both_routes(tmp_path,monkeypatch):
    import source_admission
    path=write_source(tmp_path,BASE)
    receipt=source_admission.admit_source(path,
        capabilities=source_admission.Capabilities(affine_rows=True,powers=True),
        deadline=time.perf_counter()+10)
    # The sole frozen import is an actual theorem model, not raw authority.
    theorem=admission._import_frozen(receipt,time.perf_counter()+10)
    with pytest.raises(source_admission.Refusal):
        source_admission.verify_imported_model(receipt,theorem,deadline=time.perf_counter()+10)
    calls=no_recognition(monkeypatch)
    # SCIP's ordinary object is opaque here: proof must reject BEFORE any SCIP
    # getters/audit. This is a raw-proof order test, not native SCIP exposure.
    closes=[]
    class Ordinary:
        def freeProb(self):closes.append(1)
        def __getattr__(self,name):raise AssertionError('native getter before raw proof: '+name)
    original=Ordinary()
    monkeypatch.setattr(admission,'_ordinary',lambda *args:original)
    with admission.read_scip(path,enabled=True,budget=10.) as read:
        assert read.model is original and read.status=='declined' and read.handle is None
    assert calls==[] and closes==[1]


@pytest.mark.parametrize('body',[
    'o2\nn0\no3\nv0\nv1\n',
    'o5\no3\nv0\nv1\nn0\n'])
def test_partial_domain_operands_under_zero_cannot_bypass_full_raw_check(tmp_path,monkeypatch,body):
    path=write_source(tmp_path,literal(coefficient='1',domain_body=body))
    calls=no_recognition(monkeypatch)
    try:
        read=admission.read_discopt(path,enabled=True,budget=10.)
    except (ValueError,Refusal):
        # An unsupported ordinary import may refuse too; no rewrite is valid.
        pass
    else:
        try:assert read.status=='declined' and read.handle is None
        finally:read.close()
    assert calls==[]


def test_faithful_affine_nonmatch_keeps_arbitrary_original_labels_and_ordinals(tmp_path,monkeypatch):
    import discopt.modeling as dm
    labels=('door-A','out[17]','truck.2','other-label')
    path=write_source(tmp_path,literal(coefficient='1',constant='0',gradient='2'),labels)
    # A faithful ordinary-reader stand-in still has to pass the ACTUAL full
    # checker. This establishes the ordinal contract without assuming that the
    # current lossy/opaque importer supports every nonlinear raw model.
    model=dm.Model('faithful_ordinal_control')
    x=[model.integer('x'+str(i),lb=0,ub=1) for i in range(4)]
    model.minimize(2*x[0]);model.subject_to(x[0]+x[1]==1);model.subject_to(x[2]+x[3]==1)
    monkeypatch.setattr(admission,'_ordinary',lambda *args:model)
    with admission.read_discopt(path,enabled=True,budget=10.) as read:
        assert read.status=='no_change' and read.model is model
        assert read.mapping.original_columns==labels
        assert read.mapping.original_to_model==(0,1,2,3)
        assert read.mapping.model_columns==('x0','x1','x2','x3')


def test_unverified_raw_table_and_maximization_never_create_transport_authority(tmp_path,monkeypatch):
    import source_admission
    path=write_source(tmp_path,literal(coefficient='1',constant='0',gradient='2'))
    deadline=time.perf_counter()+10
    receipt=source_admission.admit_source(path,capabilities=source_admission.Capabilities(affine_rows=True,powers=True),deadline=deadline)
    exact=source_admission.read_exact_source(receipt,deadline=deadline)
    with pytest.raises(Refusal,match='ordinal'):
        admission._source_from_exact(exact,receipt,deadline)
    path.write_text(path.read_text().replace('O0 0\n','O0 1\n'))
    calls=no_recognition(monkeypatch)
    with admission.read_discopt(path,enabled=True,budget=10.) as read:
        assert read.status=='declined' and read.handle is None
    assert calls==[]


def test_raw_authority_rechecks_actual_theorem_model_before_publication(tmp_path):
    import discopt.modeling as dm
    import source_admission
    path=write_source(tmp_path,literal(coefficient='1',constant='0',gradient='2'))
    deadline=time.perf_counter()+10
    receipt=source_admission.admit_source(path,capabilities=source_admission.Capabilities(affine_rows=True,powers=True),deadline=deadline)
    model=dm.Model('raw_authority_lifecycle')
    x=[model.integer('x'+str(i),lb=0,ub=1) for i in range(4)]
    model.minimize(2*x[0]);model.subject_to(x[0]+x[1]==1);model.subject_to(x[2]+x[3]==1)
    authority=admission._RawAuthority(receipt,model,deadline)
    authority.revalidate(deadline=deadline)
    model.minimize(3*x[0])
    with pytest.raises(Refusal,match='raw equivalence'):
        authority.revalidate(deadline=deadline)
