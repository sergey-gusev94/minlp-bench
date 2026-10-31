"""Current diagnostic contracts only. No solver imports or saved-program execution."""
import json,pathlib,hashlib
from fractions import Fraction as Q
B=pathlib.Path(__file__).resolve().parent
T={'root_time_s','node_lp_s','lp_s','hook_s','incumbent_extension_s','bound_extension_s'}
def load(p):return json.loads((B/p).read_text())
def no_time(x):
 if isinstance(x,dict):return {k:no_time(v) for k,v in x.items() if not (k.endswith(('_s','_ms')) or k in T)}
 if isinstance(x,list):return [no_time(v) for v in x]
 return x
def equal_controls(a,b):
 for k in ('result','spec_and_options'):assert no_time(a['calls'][0][k])==no_time(b['calls'][0][k]),k
 assert no_time(a['outcome'])==no_time(b['outcome'])
for name in ('nvs13','nvs18'):
 equal_controls(load(name+'-reference-'+('1' if name=='nvs13' else '0')+'.json'),load(name+'-observer-control.json'))
equal_controls(load('nvs13-reference-1.json'),load('nvs13-reference-2.json'))
checks=[]
for name in ('nvs13','nvs18'):
 base=load(name+'-observer-control.json');bo=base['calls'][0]['observations'][0]
 path=B/(name+'-probe.json')
 records=[bo] if not path.exists() else [bo,*load(path.name)['calls'][0]['observations']]
 for o in records:
  m,n=o['m'],o['n'];k=o['source_n_cols'];assert n==m+k
  assert len(o['x'])==n==len(o['l'])==len(o['u'])==len(o['c'])==len(o['end_col_status'])
  assert len(o['b'])==m==len(o['dual'])==len(o['end_basic_vars'])
  assert len(set(o['end_basic_vars']))==m
  assert {j for j,s in enumerate(o['end_col_status']) if s==1}==set(o['end_basic_vars'])
  assert len(o['col_ptr'])==n+1 and o['col_ptr'][-1]==len(o['row_idx'])==len(o['vals'])
  # All recorded actual dynamic rows occur in the CSC suffix and own unit slacks.
  cuts=o['cut_rows'];start=m-len(cuts)
  for t,(cols,coeffs,rhs) in enumerate(cuts):
   row=start+t;assert rhs==o['b'][row]
   actual={j:sum(o['vals'][z] for z in range(o['col_ptr'][j],o['col_ptr'][j+1]) if o['row_idx'][z]==row) for j in range(k)}
   assert {j:v for j,v in actual.items() if v!=0}=={j:a for j,a in zip(cols,coeffs) if a!=0}
  for row in range(m):
   j=k+row;s,e=o['col_ptr'][j:j+2];assert o['row_idx'][s:e]==[row] and o['vals'][s:e]==[1.0]
  # Backward errors are recorded, not used as exact certification of optimality.
  activity=[0.0]*m
  for j in range(n):
   for z in range(o['col_ptr'][j],o['col_ptr'][j+1]):activity[o['row_idx'][z]]+=o['vals'][z]*o['x'][j]
  checks.append({'name':name,'checkpoint':o['checkpoint'],'m':m,'n':n,'max_row_residual':max(abs(v-b) for v,b in zip(activity,o['b'])),'bound':o['bound'],'obj':o['obj'],'reported_solves':o['checkpoint_lp_solves'],'pivots':o['checkpoint_pivots'],'stages':o['probe_stages']})
 if path.exists():
  before,after=load(path.name)['calls'][0]['observations'];assert no_time(before)|{'checkpoint':bo['checkpoint']}==no_time(bo)
  for cert in after['probe_certificates']:
   i,j,c,u,v,cols,coef,rhs=cert;assert abs(c)<=2**26 and abs(u)<=2**16 and abs(v)<=2**16
   expected=[Q(-2*c*u,2**32),Q(-u*u,2**32)]
   if j is not None:expected += [Q(-2*c*v,2**32),Q(-v*v,2**32),Q(-2*u*v,2**32)]
   assert list(map(Q,coef))==expected and Q(rhs)==Q(c*c,2**32)
   gap=sum(Q(a)*Q(before['x'][col]) for col,a in zip(cols,coef))-Q(rhs)
   assert gap>Q('1e-9')*(1+abs(Q(rhs)))
  paid_lp,paid_pv=after['probe_paid_work']
  assert after['checkpoint_lp_solves']-before['checkpoint_lp_solves']==paid_lp
  assert after['checkpoint_pivots']-before['checkpoint_pivots']==paid_pv
  assert after['bound']>=before['bound']
  assert after['probe_stages'][2]<=8
(B/'checks.json').write_text(json.dumps({'fresh_controls_equal':True,'nvs13_same_build_repeat_equal':True,'checkpoints':checks,'native_imports_or_solves':0},indent=2)+'\n')
print('PASS',len(checks),'complete current checkpoints; exact fresh controls')
