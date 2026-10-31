import json,hashlib,itertools,pathlib
from fractions import Fraction as Q
from audit import Reader,P
# Independent synthetic source generator; real models retain their original byte streams.
def model(expr='o77\nv0',bounds=('0 0 1',),types=None,rows=(),sense=0,g=(),prefix='',common='0 0 0 0 0'):
 n=len(bounds); m=len(rows);types=types or ('0 0 0 0 '+str(n));nv=n-int(types.split()[0])-int(types.split()[1]) if types.split()[-1]!='0' else 0
 h=['g3 0 1 0',f'{n} {m} 1 {sum(b.startswith("0 ") for b,e,j in rows)} {sum(b.startswith("4 ") for b,e,j in rows)}','0 1','0 0',f'0 {nv} 0','0 0 0 1',types,f'{sum(len(j) for b,e,j in rows)} {len(g)}','0 0',common]
 body=['b',*bounds]
 if m:body+=['r',*[b for b,e,j in rows]]
 if prefix:body+=[prefix]
 for i,(b,e,j) in enumerate(rows):body += ['C'+str(i),e]
 body += ['O0 '+str(sense),expr]
 for i,(b,e,j) in enumerate(rows):
  if j:body += [f'J{i} {len(j)}',*[f'{v} {a}' for v,a in j]]
 if g:body += [f'G0 {len(g)}',*[f'{v} {a}' for v,a in g]]
 return ('\n'.join(h+body)+'\n').encode()
fixtures=[]
def check(name,b,status,reason=None):
 r=Reader(b).result();ok=r['disposition']==status and (reason is None or reason in str(r.get('reason',r.get('reasons'))));fixtures.append(dict(name=name,source=b.decode('ascii',errors='backslashreplace'),expected=status,expected_reason=reason,result=r,pass_check=ok));(P/'checks/adverse-results.json').write_text(json.dumps(dict(fixtures=fixtures,incomplete_run=True),indent=2)+'\n');assert ok,(name,r)
A='QUALIFIED_SOURCE_ONLY';N='COMPLETE_NONQUALIFYING';R='PARTIAL_REFUSAL'
check('positive_integer_square',model(),A)
check('negative_sign_max_offset',model('o0\nn3\no16\no77\nv0',sense=1),A)
check('integer2_reject',model(bounds=('0 0 2',)),N,'lacks original')
check('empty_lattice_reject',model(bounds=('0 0.2 0.8',)),N,'empty original')
check('singleton_lattice_accept',model(bounds=('0 0.2 1.8',)),A)
check('continuous_square_reject',model(types='0 0 0 0 0'),N,'lacks original')
check('mixed_continuous_affine_accept',model('o0\no77\nv1\no2\nn3\nv0',bounds=('0 -2 4','0 0 1'),types='0 0 0 0 1'),A)
check('mixed_continuous_nonlinear_reject',model('o0\no77\nv1\no77\nv0',bounds=('0 -2 4','0 0 1'),types='0 0 0 0 1'),N,'lacks original')
check('cross_reject',model('o2\nv0\nv1',bounds=('0 0 1','0 0 1')),N,'cross')
check('nonaffine_child_division_no_mask',model('o2\nn0\no3\nn0\nn0'),R,'denominator')
check('log_child_no_mask',model('o2\nn0\no43\nn-1'),R,'unsupported opcode')
check('zero_power_child_no_mask',model('o5\nv0\nn0'),R,'power/domain')
check('unknown_suffix',model()+b'S0 1 sosno\n0 1\n',R,'segment S')
check('external_function',model()+b'F0 0 1 foo\n',R,'segment F')
check('unknown_opcode',model('o99\nv0'),R,'unsupported opcode')
check('malformed_bound',model(bounds=('0 0',)),R,'bound arity')
check('out_of_range_reference',model('v1'),R,'index range')
check('trailing_unknown',model()+b'Z0\n',R,'segment Z')
check('duplicate_objective',model()+b'O0 0\nn0\n',R,'duplicate O')
check('complementarity',model(rows=(('5 1 1','n0',[(0,1)]),)),R,'bound/complementarity')
check('range_and_JG',model('o0\no77\nv0\nn2',rows=(('0 -1 2','n1',[(0,3)]),),g=((0,'-1'),)),A)
check('definition_expanded',model('v1',prefix='V1 1 0\n0 2\no77\nv0',common='0 0 1 0 0'),A)
check('fractional_export_reject',model('o0\no77\nv0\no2\nn1.1102230246251565e-16\nv0'),N,'strict final export')
check('tiny_matrix_reject',model(rows=(('1 1','n0',[(0,'1e-13')]),)),N,'small matrix')
check('finite_large_guard',model(bounds=('0 0 1', '0 0 1e19'),types='0 1 0 0 1'),N,'finite-side guard')
check('nonaffine_row',model(rows=(('1 1','o77\nv0',[]),)),N,'nonaffine original row')
check('cancelled_squared_child',model('o0\no1\no77\nv0\no77\nv0\no77\nv1',bounds=('0 0 2','0 0 1')),A)
check('inverted_original_row',model(rows=(('0 2 1','n0',[(0,1)]),)),N,'inverted original row')
check('negative_power',model('o5\nv0\nn-1'),R,'power/domain')
check('nonfinite_constant',model('ninf'),R,'nonfinite')
check('degree_cap',model('o5\no77\nv0\nn8'),R,'degree cap')
# Mathematical counterexamples are exact, no optimization.
math_checks=[]
def record(name,v):math_checks.append(dict(name=name,pass_check=bool(v)));assert v,name
record('fractional_positive_reduction_not_real_lower_bound',Q(1,2)>Q(1,2)**2)
record('fractional_negative_reduction_difference',-Q(1,2)!=-Q(1,2)**2)
record('integer2_identity_false',Q(2)**2!=Q(2))
record('negative_sign_integer_identity',all(-Q(i)**2==-Q(i) for i in (0,1)))
record('global_integer_bound_fixed_box_counterexample',min([0,1])<1)
# Immutable source hash binds the exact original domain. No mutated domain inherits the proof.
b=model();mut=model(bounds=('0 0 2',));record('bound_mutation_changes_identity',hashlib.sha256(b).digest()!=hashlib.sha256(mut).digest() and Reader(mut).result()['disposition']==N)
# Check every binary assignment for the FOUR real newly qualified models; st_test2 affine-only j5=0 or2.
real=[]
for n in ['st_test1','st_test2','st_test5','st_test6']:
 d=json.loads((P/'decoded'/ (n+'.json')).read_text());sq=d['squared_coordinates'];assert all(d['domains'][j]['binary_lattice'] for j in sq)
 def ev(poly,x):
  s=Q(0)
  for ids,a in poly:
   v=Q(a)
   for j in ids:v*=x[j]
   s+=v
  return s
 count=0
 for vals in itertools.product([Q(0),Q(1)],repeat=len(sq)):
  for a in [Q(0),Q(2)]:
   x=[a]*d['n']
   for j,v in zip(sq,vals):x[j]=v
   assert ev(d['original_objective'],x)==ev(d['reduced_objective'],x);count+=1
 real.append(dict(name=n,objective_equality_point_checks=count,not_feasibility_or_optimization=True))
(P/'checks/adverse-results.json').write_text(json.dumps(dict(fixtures=fixtures,mathematical_checks=math_checks,qualified_point_checks=real),indent=2)+'\n')
print(json.dumps(dict(fixtures=len(fixtures),mathematical_checks=len(math_checks),qualified_point_checks=real),indent=2))
