import pytest,json
from correlated_cases2212 import make as tied
from component_cases2201 import make as ordinary
from pointwise_component2221 import construct,verify

@pytest.mark.parametrize('n',[2,4,8,32])
@pytest.mark.parametrize('kind',['tied','ordinary'])
def test_direct_reduction(n,kind):
 m,p,z=(tied if kind=='tied'else ordinary)(n);out=construct(m,p,z);c=verify(m,json.loads(json.dumps(out,default=str)));assert c['fixings']==n-1 and c['no_scalar_minimization']and 'point'not in out and 'lower'not in out

def test_no_scalar_solver_called(monkeypatch):
 import polynomial_min1778 as poly
 def forbidden(*args,**kwargs):raise RuntimeError('unnecessary scalar solve')
 monkeypatch.setattr(poly,'solve',forbidden);m,p,z=tied();out=construct(m,p,z);assert verify(m,out)['fixings']==3

def test_forged_root_identity_rejected():
 m,p,z=tied();out=construct(m,p,z);i=next(iter(out['root_ids']));out['root_ids'][i][1]=out['root_ids'][i][0]
 with pytest.raises(AssertionError):verify(m,out)

def test_coherent_wrong_data_rejected():
 m,p,z=tied();out=construct(m,p,z);out['admission']['data']['blocks'][0]['c']-=1000
 with pytest.raises(AssertionError):verify(m,out)

def test_missing_pattern_rejected():
 m,p,z=tied();out=construct(m,p,z);out['candidates'].pop()
 with pytest.raises(AssertionError):verify(m,out)

def test_all_infeasible_declines():
 m,p,z=tied();m._variables[2].lb=1;m._variables[5].lb=1;assert construct(m,p,z)['status']=='not_certified'

def test_one_forced_product_fixes_other_patterns():
 m,p,z=tied();m._variables[2].lb=1;out=construct(m,p,z);c=verify(m,out);assert c['infeasible_patterns']==3 and c['fixings']==3
