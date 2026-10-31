"""Independent domain, child, map, and integer-relaxation mathematical fixtures."""
import sys
sys.dont_write_bytecode=True
from independent_reader import run,P
from fractions import Fraction as Q
import json,math,hashlib,itertools
D=P/'reviews/adverse';D.mkdir(exist_ok=True)
def fixture(name,expr='o77\nv0',n=1,lb='0 0 1',types='0 0 0 0 1',nv=1,rows=(),tail='',g=''):
 m=len(rows);r=sum(z.startswith('0 ') for z,_,_ in rows);eq=sum(z.startswith('4 ') for z,_,_ in rows);nj=sum(len(p) for _,_,p in rows);ng=0 if not g else len(g.splitlines())
 lines=['g3 0 1 0',f'{n} {m} 1 {r} {eq}','0 1','0 0',f'0 {nv} 0','0 0 0 1',types,f'{nj} {ng}','0 0','0 0 0 0 0','b',lb]
 if m:lines+=['r']+[z for z,_,_ in rows]
 for j,(_,e,p) in enumerate(rows):lines += [f'C{j}',e]
 lines+=['O0 0',expr]
 for j,(_,e,p) in enumerate(rows):
  if p:lines += [f'J{j} {len(p)}']+p
 if g:lines += [f'G0 {ng}',g]
 if tail:lines+=[tail]
 b=('\n'.join(lines)+'\n').encode();(D/(name+'.nl')).write_bytes(b);res=run(b);return dict(name=name,sha256=hashlib.sha256(b).hexdigest(),result=res)
a=[]
a.append((fixture('integer_binary'),True))
a.append((fixture('negative_sign','o16\no77\nv0'),True))
a.append((fixture('fractional_endpoints',lb='0 -.25 1.25'),True))
a.append((fixture('integer_two',lb='0 0 2'),False))
a.append((fixture('empty_lattice',lb='0 .25 .75'),False))
a.append((fixture('continuous_square',types='0 0 0 0 0'),False))
a.append((fixture('mixed_affine_continuous','o0\no77\nv0\no2\nn3\nv1',n=2,nv=1,lb='0 0 1\n0 -2 4'),True))
a.append((fixture('mixed_continuous_square','o0\no77\nv0\no77\nv1',n=2,nv=2,lb='0 0 1\n0 -2 4',types='0 0 0 0 1'),False))
a.append((fixture('cross_term','o2\nv0\nv1',n=2,nv=2,lb='0 0 1\n0 0 1',types='0 0 0 0 2'),False))
a.append((fixture('masked_undefined_child','o2\nn0\no3\nn1\no1\nv0\nv0'),False))
a.append((fixture('masked_log_child','o2\nn0\no43\nv0'),False))
a.append((fixture('zero_power','o5\nv0\nn0'),False))
a.append((fixture('suffix_semantics',tail='S0 1 sosno\n0 1'),False))
a.append((fixture('external_function',expr='f0 1\nv0'),False))
a.append((fixture('inverted_range',rows=[('0 2 1','n0',['0 1'])]),False))
a.append((fixture('range_map',rows=[('0 -1 2','n.5',['0 1'])]),True))
a.append((fixture('equality_map',rows=[('4 1','n.5',['0 1'])]),True))
a.append((fixture('bound_mutation',lb='0 0 2'),False))
checks=[]
for r,expected in a:
 actual=r['result'].get('qualifying',False);assert actual==expected,(r['name'],r['result']);checks.append(dict(name=r['name'],expected_qualifying=expected,actual_qualifying=actual,status=r['result']['status'],sha256=r['sha256'],reason=r['result'].get('reason'),refusal_reasons=r['result'].get('refusal_reasons',[])))
# Elementary source and LP-relaxation map checks; no optimizer is run.
mathchecks=[]
def ck(name,c,detail):assert c,name;mathchecks.append(dict(name=name,detail=detail,passed=True))
x=Q(1,2);ck('fractional bound is integer-only',x*x<x,'For min x² on[0,1], a separate constraint x>=1/2 gives source real optimum1/4 but reduced LP optimum1/2. A reduced LP lower bound1/2 therefore need not bound the source real optimum; it does bound the source INTEGER optimum1.')
ck('negative sign is valid on binary lattice',all(-x*x==-x for x in [Q(0),Q(1)]),'Sign does not enter x²=x on{0,1}.')
ck('integer2 breaks identity',Q(2)**2!=Q(2),'2²=4 differs from2.')
ck('empty lattice does not admit',math.ceil(Q(1,4))>math.floor(Q(3,4)),'Nonempty-domain guard prevents vacuous acceptance.')
# General integer-affine coordinate allowed; do not enumerate a trillion values.
for acoef,bcoef in [(Q(-2),Q(3)),(Q(5,4),Q(-7,2))]:
 ck('mixed continuous symbolic identity '+str(acoef),all(acoef*x*x+bcoef*t==acoef*x+bcoef*t for x,t in itertools.product([Q(0),Q(1)],[Q(-2),Q(1,3),Q(4)])),'Continuous affine term cancels identically; it carries no integrality requirement.')
# Arbitrary y certificate and primal embedding into canonical <= rows.
x=(Q(1),Q(0));c=(Q(-3),Q(2));A=((Q(1),Q(1)),);b=(Q(1),);y=Q(-4)
r=tuple(c[j]-A[0][j]*y for j in range(2));L=b[0]*y+sum(min(Q(0),v) for v in r)
ck('dual arbitrary multiplier original-integer bound',all(L<=sum(c[j]*z[j] for j in range(2)) for z in itertools.product([Q(0),Q(1)],repeat=2) if sum(z)<=1),'Minimize reduced linear objective; <= row is normalized with a nonnegative slack. A separately qualified relaxation bound is valid for source integer feasible points by their equal-objective embedding.')
# Map adverse: source1/2 <= x+.5 <=2 -> lower -x<=0,upper x<=1.5.
ck('range map constants and signs',all((Q(1,2)<=t+Q(1,2)<=2)==(-t<=0 and t<=Q(3,2)) for t in [Q(-1),Q(0),Q(1),Q(2)]),'Subtract row constant then negate lower side; preserve both inequalities.')
out=dict(schema=1,fixtures=checks,mathematical_checks=mathchecks,native_execution=False,source_scope='Fresh independent fixture streams plus exact rational arithmetic. No production/native qualification.');(P/'reviews/independent-adverse.json').write_text(json.dumps(out,indent=2)+'\n');print('independent fixtures',len(checks),'math checks',len(mathchecks))
