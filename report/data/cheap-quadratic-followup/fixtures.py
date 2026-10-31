"""Boundary and counterexample checks, separate from native saved evidence."""
from fractions import Fraction as F
from pathlib import Path
import json,copy,math
from study import direction,pair_proposal,maps,row,Q,D,O

def main():
 count=0;neg=0
 for ai in range(-6,7):
  for bi in range(-9,10):
   for di in range(-6,7):
    a,b,d=F(ai,3),F(bi,4),F(di,3);v,reason=direction(a,b,d)
    expected=a<0 or d<0 or a*d<b*b
    assert (v is not None)==expected
    if v is not None:assert a*v[0]**2+2*b*v[0]*v[1]+d*v[1]**2<0;neg+=1
    count+=1
 boundary=[]
 for a,b,d in [(1,3,8),(0,1,4),(0,1,0),(1,1,1),(0,0,0),(-1,0,1)]:
  a,b,d=map(F,[a,b,d]);v,reason=direction(a,b,d)
  boundary.append({'a':str(a),'b':str(b),'d':str(d),'pm_min':str(min(a+d-2*b,a+d+2*b)),'v':None if v is None else list(map(str,v)),'reason':reason})
 assert direction(F(1),F(3),F(8))[0] is not None
 # Fixed dyadic proposals are incomplete: sufficiently narrow negative cone can round away.
 a=F(1);b=F(1,3);d=b*b-F(1,2**100);v=pair_proposal(a,b,d);q=[F(round(t*65536),65536) for t in v]
 assert a*q[0]**2+2*b*q[0]*q[1]+d*q[1]**2>=0
 refusals=[]
 cap=json.loads((D/'native/nvs13-default.json').read_text());s=cap['calls'][0]['spec_and_options']
 for title,mutate in [('output_alias',lambda z:z['term_out'].__setitem__(0,z['blf_w'][0])),('fixed_original',lambda z:z['global_hi'].__setitem__(0,z['global_lo'][0])),('sentinel_original',lambda z:z['global_hi'].__setitem__(0,1e20))]:
  z=copy.deepcopy(s);mutate(z)
  try:maps(z)
  except ValueError as e:refusals.append({'case':title,'reason':str(e)})
  else:raise AssertionError(title)
 z=copy.deepcopy(s);z['blf_a_const'][0]=1.;assert len(maps(z)[1])==len(maps(s)[1])-1
 # Declared carrier limits do not bound upward slack. Graph ranges ignore those limits.
 z=copy.deepcopy(s);z['global_hi'][s['term_out'][0]]=math.inf;assert maps(z)==maps(s)
 for title,value in [('nonfinite',math.inf),('bit_cap',F(1,2**4097))]:
  try:Q(value)
  except ValueError as e:refusals.append({'case':title,'reason':str(e)})
  else:raise AssertionError(title)
 # Opposite-sign product coefficient: unrestricted positive product slack breaks the row.
 assert F(0)+F(0)-2*F(1)<0
 # Bare alias coalescing is valid only with authenticated identities; no blind alias admission.
 # A binary diagonal x^2=x is sound on {0,1}, fails at x=1/2; narrow scope declines it.
 assert F(1,2)**2!=F(1,2)
 integer_chords=[]
 for name in ['nvs13','nvs18']:
  cap=json.loads((D/f'native/{name}-default.json').read_text());call=cap['calls'][0];spec=call['spec_and_options'];square,_,_=maps(spec);xx=list(map(F,call['observations'][0]['x']))
  for i,w in square.items():
   assert spec['integrality'][i]==1
   k=xx[i].numerator//xx[i].denominator;theta=xx[i]-k
   chord=(2*k+1)*xx[i]-k*(k+1);tangent=xx[i]**2
   assert chord-tangent==theta*(1-theta) and 0<=chord-tangent<=F(1,4)
   assert all((F(j)-k)*(F(j)-k-1)>=0 for j in range(k-5,k+7))
   integer_chords.append({'name':name,'original':i,'floor':k,'extra_raw_query_violation':str(chord-tangent)})
 out={'status':'PASS','integer_chords':integer_chords,'rational_matrix_grid':count,'negative':neg,'boundary_cases':boundary,'refusals':refusals,'unsupported_affine_edge_skipped':True,'free_declared_square_bound_not_used':True,'dyadic16_incomplete_counterexample':{'a':str(a),'b':str(b),'d':str(d),'proposal':list(map(str,q))},'product_slack_counterexample':'x=y=sx=sy=0, product slack=1 gives (x-y)^2 lift=-2','limits':'Fixtures corroborate algebra, not native activation or speed.'}
 (O/'fixture-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','matrix_cases':count,'refusals':len(refusals)}))
if __name__=='__main__':main()
