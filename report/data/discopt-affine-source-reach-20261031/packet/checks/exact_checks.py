"""Fresh stdlib math/data fixtures; no solver or historical program imported."""
from pathlib import Path
from fractions import Fraction as F
import json,itertools,hashlib
from decode import Reader,polynomial,native_affinity,total_domain,Refused
P=Path(__file__).resolve().parents[1];checks=[];fixtures=[]
def ok(name,value):
 checks.append({'name':name,'pass':bool(value)})
 assert value,name

def model(expr,bounds='0 0 1',n=1):
 return f'g3 0 1 0\n {n} 0 1 0 0\n 0 1\n 0 0\n 0 {n} 0\n 0 0 0 1\n 0 0 0 0 0\n 0 0\n 0 0\n 0 0 0 0 0\nb\n{bounds}\nO0 0\n{expr}\n'
def expr_fixture(name,expr,expected_poly,expected_total,expected_native):
 text=model(expr);d=Reader(text).run();p=polynomial(d['objective']['tree']);ok(name+' polynomial',p==expected_poly);ok(name+' child domain',d['all_original_domains_proved']==expected_total);ok(name+' structural affinity',d['objective']['native_structural_affine']==expected_native)
 fixtures.append({'name':name,'authority':'synthetic adverse/cancellation fixture, NOT official source','nl_text':text,'expected_polynomial':None if expected_poly is None else str(expected_poly),'total_domain':expected_total,'native_structural_affine':expected_native})
expr_fixture('ordered coefficient cancellation','o1\no0\no2\nn9007199254740992\nv0\nv0\no2\nn9007199254740992\nv0',{(0,):F(1)},True,True)
expr_fixture('tiny nonzero preserved','o2\nn1e-13\nv0',{(0,):F.from_float(1e-13)},True,True)
expr_fixture('nonlinear algebraic cancellation','o1\no2\nv0\nv0\no2\nv0\nv0',{},True,False)
expr_fixture('masked invalid log','o2\nn0\no43\nn-1',None,False,False)
expr_fixture('cancelled invalid sqrt','o1\no39\nn-1\no39\nn-1',None,False,False)
expr_fixture('zero power cannot erase invalid log','o5\no43\nn-1\nn0',{():F(1)},False,False)
expr_fixture('atanh opcode domain retained','o47\nn2',None,False,False)
expr_fixture('atan opcode total','o49\nv0',None,True,False)
expr_fixture('asinh opcode total','o50\nv0',None,True,False)
expr_fixture('zero-to-zero has no domain proof','o5\nn0\nn0',{():F(1)},False,False)
expr_fixture('variable-to-zero requires domain proof','o5\nv0\nn0',{():F(1)},False,False)
expr_fixture('nonzero constant-to-zero','o5\nn2\nn0',{():F(1)},True,False)
for name,expr in [('zero divisor','o3\nn0\nn0'),('unsupported floor','o13\nv0'),('unsupported conditional','o35\nn1\nn2\nn3')]:
 text=model(expr)
 try:Reader(text).run();passed=False
 except Refused:passed=True
 ok(name+' refused',passed);fixtures.append({'name':name,'nl_text':text,'authority':'synthetic adverse fixture','expected':'refusal'})
text='''g3 0 1 0
 2 3 1 1 1
 1 0
 0 0
 1 0 0
 0 0 0 1
 0 0 0 0 0
 1 1
 0 0
 1 0 0 0 0
V2 1 0
0 2
n3
b
0 0 1
3
r
4 7
0 -2 4
2 0
C0
v2
C1
n0
C2
n1
O0 1
o1
v2
n3
J1 1
1 -2
'''
d=Reader(text).run();ok('definition complete',len(d['definitions'])==1 and d['objective']['polynomial']==[{'columns':[0],'q':'2','strict_binary64_export':True,'native_range_final':True}]);ok('max preserved',d['objective']['sense']=='max');ok('range split map',[r['source_row'] for r in d['native_row_map']]==[0,1,1,2]);ok('constant row preserved',d['rows'][2]['polynomial'][0]['q']=='1');ok('constant reduced RHS',[r['structural_rhs'] for r in d['logical_layouts']['inequalities_only']]==['4','-2','4','-1']);ok('both logical layouts',[r['column'] for r in d['logical_layouts']['all_rows']]==[2,3,4,5] and [r['column'] for r in d['logical_layouts']['inequalities_only']]==[None,2,3,4]);fixtures.append({'name':'definitions/range/constant/max/both-layouts','authority':'synthetic schema fixture; NOT official NL','nl_text':text,'decoded':d})
# Exact identity check, not optimization or an experimental solve.
s=json.loads((P/'decoded/st_miqp1.json').read_text());po={tuple(x['columns']):F(x['q']) for x in s['objective']['polynomial']};reduced=[po.get((j,j),0)+po.get((j,),0) for j in range(5)];ok('binary square exact coefficients',reduced==list(map(F,['92','94','95','97','97.5'])));ok('integer NOT binary source type',all(v['type']=='integer' and v['lower']=='0' and v['upper']=='1' for v in s['variables']));ok('32 binary assignments objective identity',all(sum(c*F(x[k[0]])**len(k) for k,c in po.items())==sum(c*F(x[j]) for j,c in enumerate(reduced)) for x in itertools.product([0,1],repeat=5)))
ok('continuous counterexample to reduction',F(50)*F(1,2)**2+F(42)*F(1,2)!=F(92)*F(1,2));ok('integer wider domain counterexample',F(50)*4+F(42)*2!=F(92)*2)
L=2**126-1
ok('final rational range is insufficient for intermediate authority',F(1,2**64)+F(-1,2**64)==0 and (2**64)**2>L)
ok('unexportable affine coefficient',F.from_float(float(F(1,3)))!=F(1,3));ok('tiny binary64 rational range refusal',F.from_float(2.0**-126).denominator>L);ok('small matrix exact nonzero guard',0<F.from_float(1e-13)<=F.from_float(1e-12));ok('finite bound threshold strict',not abs(F(10**19))<10**19)
models=[json.loads(p.read_text()) for p in (P/'decoded').glob('*.json')];ok('all12 complete',len(models)==12 and all(d['complete_decode'] for d in models));ok('no12 whole affine',not any(d['whole_model_affine'] for d in models));ok('all rows affine with total domains',all(d['all_rows_affine'] and d['all_original_domains_proved'] for d in models));ok('official definitions all absent',all(not d['definitions'] for d in models));ok('official suffixes all absent',all(not d['suffixes'] for d in models))
(P/'checks/adverse-fixtures.json').write_text(json.dumps(fixtures,indent=2)+'\n');(P/'checks/results.json').write_text(json.dumps({'scope':'Fresh mathematical/schema/adverse data fixtures only; not production native execution or complete general NL parser qualification','checks':checks,'passed':len(checks),'failed':0,'binary_seed_reduced_objective':[str(x) for x in reduced]},indent=2)+'\n');print(len(checks),'checks passed')
