"""Independent read-only-source/stdlib evidence checks, no solver import or calls."""
import json, pathlib, hashlib
from fractions import Fraction as F
B=pathlib.Path(__file__).resolve().parents[2]
O=pathlib.Path(__file__).resolve().parent

def frac(v):return F.from_float(v) if isinstance(v,float) else F(v)
def ref(p):
 b=p.read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def untimed(x):
 if isinstance(x,dict):return {k:untimed(v) for k,v in x.items() if not k.endswith('_s') and 'time' not in k}
 if isinstance(x,list):return [untimed(v) for v in x]
 return x

def owners(k):
 sq={};products={};used=set()
 for kind,i,j,out,p in zip(k['term_kind'],k['term_i'],k['term_j'],k['term_out'],k['term_p']):
  assert out>=k['n_orig'] and out not in used;used.add(out)
  if kind==1 and p==2:assert i not in sq;sq[i]=out
  elif kind==0:products[tuple(sorted((i,j)))]=out
  else:raise AssertionError('unsupported')
 for t,out in enumerate(k['blf_w']):
  assert out>=k['n_orig'] and out not in used;used.add(out)
  a,b=k['blf_a_ptr'][t:t+2];c,d=k['blf_b_ptr'][t:t+2]
  assert b-a==d-c==1
  assert k['blf_a_coeffs'][a:b]==k['blf_b_coeffs'][c:d]==[1.0]
  assert k['blf_a_const'][t]==k['blf_b_const'][t]==0.0
  i,j=k['blf_a_cols'][a],k['blf_b_cols'][c]
  assert i<k['n_orig'] and j<k['n_orig'] and i!=j
  products[tuple(sorted((i,j)))]=out
 return sq,products

def snapshot(o,k):
 m,n=o['m'],o['n'];ns=k['n_cols']
 assert n==ns+m
 assert len(o['x'])==len(o['l'])==len(o['u'])==len(o['c'])==len(o['end_col_status'])==n
 assert len(o['b'])==len(o['dual'])==len(o['end_basic_vars'])==m
 assert len(o['col_ptr'])==n+1 and o['col_ptr'][0]==0
 assert o['col_ptr'][-1]==len(o['row_idx'])==len(o['vals'])
 bv=o['end_basic_vars'];assert len(set(bv))==m and set(bv)=={i for i,v in enumerate(o['end_col_status']) if v==1}
 assert all(0<=i<n for i in bv) and all(0<=i<m for i in o['row_idx'])
 rows=[{} for _ in range(m)]
 for j in range(n):
  for z in range(o['col_ptr'][j],o['col_ptr'][j+1]):rows[o['row_idx'][z]][j]=frac(o['vals'][z])
 for i in range(m):assert rows[i].get(ns+i)==1
 cuts=o['cut_rows']
 for ri,(cols,vals,rhs) in enumerate(cuts,m-len(cuts)):
  assert frac(o['b'][ri])==frac(rhs)
  expect={col:frac(val) for col,val in zip(cols,vals) if val!=0};expect[ns+ri]=F(1)
  assert rows[ri]==expect,(ri,rows[ri],expect)
 maxres=max(abs(sum(v*frac(o['x'][j]) for j,v in row.items())-frac(o['b'][i])) for i,row in enumerate(rows))
 return {'rows':m,'cols':n,'dynamic_cuts':len(cuts),'basis_length':len(bv),'max_exact_equation_residual':str(maxres)}

result={'native_work':0,'checks':[]}
for name in ('nvs13','nvs18'):
 files=sorted(B.glob(name+'-*.json'))
 data=[]
 for p in files:
  x=json.loads(p.read_text())
  if 'calls' in x and 'outcome' in x:data.append((p,x))
 controls=[(p,x) for p,x in data if 'reference' in p.name]
 for p,x in data:
  assert len(x['calls'])==1
  k=x['calls'][0]['spec_and_options'];obs=x['calls'][0]['observations'];sq,products=owners(k)
  if not 'reference' in p.name:
   states=[snapshot(o,k) for o in obs]
   item={'path':p.name,'snapshots':states}
   if len(obs)==2:
    pre,post=obs
    assert pre['checkpoint']=='actual_post_oa_before_probe' and post['checkpoint']=='actual_after_probe'
    certs=post['probe_certificates'];assert len(certs)<=8
    cert_results=[]
    for i,j,ci,vi,vj,cols,vals,rhs in certs:
     assert abs(ci)<=2**26 and abs(vi)<=2**16 and abs(vj)<=2**16
     expect={i:F(-2*ci*vi,2**32),sq[i]:F(-vi*vi,2**32)}
     if j is not None:expect.update({j:F(-2*ci*vj,2**32),sq[j]:F(-vj*vj,2**32),products[tuple(sorted((i,j)))]:F(-2*vi*vj,2**32)})
     assert dict(zip(cols,map(frac,vals)))==expect
     assert frac(rhs)==F(ci*ci,2**32)
     assert all(expect.get(s,F(0))<=0 for s in sq.values())
     gap=sum(frac(a)*frac(pre['x'][col]) for col,a in zip(cols,vals))-frac(rhs)
     assert gap>F(1,10**9)*(1+abs(frac(rhs)))
     cert_results.append({'i':i,'j':j,'exact_violation':str(gap),'zero_reserve':True})
    paid=post['probe_paid_work']
    assert post['checkpoint_lp_solves']-pre['checkpoint_lp_solves']==paid[0]
    assert post['checkpoint_pivots']-pre['checkpoint_pivots']==paid[1]
    if post['probe_disposition']=='committed_decided':
     assert len(post['cut_rows'])==len(pre['cut_rows'])+len(certs)
     assert post['bound']>=pre['bound']
     assert post['actual_start_col_status']==pre['end_col_status']+[1]*len(certs)
     assert post['actual_start_basic_vars']==pre['end_basic_vars']+list(range(pre['n'],pre['n']+len(certs)))
    item['certificates']=cert_results
   result['checks'].append(item)
for a,b in [('nvs13-reference-1.json','nvs13-reference-2.json')]:
 assert untimed(json.loads((B/a).read_text())['calls'])==untimed(json.loads((B/b).read_text())['calls'])
result['reference_nvs13_repeat_nontime_exact']=True
(O/'check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'records_checked':len(result['checks']),'reference_repeat':True,'native_work':0}))
