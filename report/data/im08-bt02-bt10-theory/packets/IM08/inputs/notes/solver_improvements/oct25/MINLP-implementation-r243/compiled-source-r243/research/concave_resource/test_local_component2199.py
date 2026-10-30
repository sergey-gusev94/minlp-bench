import pytest,json
from single_active_cases2115 import make
from local_component2198 import construct,verify,project
from full_model_guard2047 import fingerprint

def instance(n=4):
 m,_=make(n);private=list(range(1,3*n+1));z=m._variables[0]
 # A higher-degree outside term is unsupported by the whole-template reader,
 # but cancels exactly because identity replacement leaves the interface fixed.
 w=m.continuous('outside',lb=-2,ub=2);m.minimize(m._objective.expression+7*z**6+(w-z*z)**2+3*w**6);m.subject_to(z>=-.75);m.subject_to(w+z>=-1)
 return m,private,0

@pytest.mark.parametrize('n',[2,4,8,32])
def test_larger_objective_and_external_state_row(n):
 m,private,z=instance(n);before=fingerprint(m);p=construct(m,private,z,seconds=3.);c=verify(m,json.loads(json.dumps(p,default=str)))
 assert c['valid_dual_reductions']and c['fixings']==n-1 and fingerprint(m)==before

def test_private_extra_constraint_is_not_silently_omitted():
 m,private,z=instance();m.subject_to(m._variables[4]>=1);p=construct(m,private,z)
 assert p['status']=='not_certified'

def test_local_objective_is_not_full_original_bound():
 m,private,z=instance();p=construct(m,private,z);verify(m,p)
 assert 'lower'not in p and 'point'not in p

def test_forged_fixing_rejected():
 m,private,z=instance();p=construct(m,private,z);p['fix_zero'].append(3)
 with pytest.raises(AssertionError):verify(m,p)

def test_changed_outside_model_requires_rebinding():
 m,private,z=instance();p=construct(m,private,z);m.minimize(m._objective.expression+1)
 with pytest.raises(AssertionError):verify(m,p)

def test_forged_local_cost_data_rejected():
 m,private,z=instance();p=construct(m,private,z);p['local_proof']['admission']['data']['blocks'][0]['c']-=1000
 with pytest.raises(AssertionError):verify(m,p)

def test_removed_private_row_rejected():
 m,private,z=instance();p=construct(m,private,z);p['layout']['local_row_indices'].pop()
 with pytest.raises(AssertionError):verify(m,p)

def test_zero_resource_refused():
 m,_=make(4,kind='empty');assert construct(m,list(range(1,13)),0)['status']=='not_certified'

def test_bad_interface_refused():
 m,private,z=instance();assert construct(m,private,private[0])['status']=='not_certified'


def test_private_row_crossing_boundary_refused():
 m,private,z=instance();m.subject_to(m._variables[1]+m._variables[-1]>=0)
 assert construct(m,private,z)['status']=='not_certified'

def test_private_objective_crossing_boundary_refused():
 m,private,z=instance();m.minimize(m._objective.expression+m._variables[1]*m._variables[-1])
 assert construct(m,private,z)['status']=='not_certified'

def test_maximization_refused():
 m,private,z=instance();m.maximize(m._objective.expression)
 assert construct(m,private,z)['status']=='not_certified'
