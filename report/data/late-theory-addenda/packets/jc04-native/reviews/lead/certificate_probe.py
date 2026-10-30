from pathlib import Path
from fractions import Fraction as Q
import itertools,json,hashlib
R=Path(__file__).resolve().parents[2]
def readh(x):return Q(float.fromhex(x))
d=json.loads((R/'offline-results.json').read_text());matrices=0;export_vertices=0;epigraph_counterexamples=0
for z in d['records']:
 h,k,l=map(Q,z['matrix']);det=h*l-k*k;assert det==Q(z['determinant'])
 if z['status']=='PSD_nonviolated':assert h>=0 and l>=0 and det>=0;continue
 u,w=map(Q,z['direction']);c=list(map(Q,z['polynomial']));a,b=map(Q,z['loaded_box']);m,v,t=map(Q,z['values']);s=Q(z['exact_slack']);assert u*u*h+2*u*w*k+w*w*l==s<0
 # Independently expand the shifted square at endpoints and rational interior points.
 for x in [a,b,(a+b)/2,(2*a+b)/3,(a+2*b)/3]:
  val=sum(ci*x**i for i,ci in enumerate(c));fac=((x-a) if z['side']=='A' else (b-x))*(u+w*x)**2;assert val==fac>=0
 matrices+=1
 if c[2]<0:
  x=(a+b)/2;physical=sum(ci*x**i for i,ci in enumerate(c));slack=physical/(-c[2])+1
  assert c[0]+c[1]*x+c[2]*(x*x+slack)+c[3]*x**3<0;epigraph_counterexamples+=1
 if 'final_coefficients_hex' not in z:continue
 coeff={n:readh(q) for n,q in z['final_coefficients_hex'].items()};B=readh(z['final_rhs_hex']);scale=max(abs(ci) for ci in c[1:]);exact={}
 aliases=z['active_aliases']
 for alias,ci in zip(aliases,c[1:]):exact[alias]=exact.get(alias,Q(0))-ci/scale
 exact={alias:ci for alias,ci in exact.items() if ci}
 # Recover each original finite box directly from checkpoint raw metadata.
 raw=(R/f"scip-checkpoint-{z['checkpoint']}.txt").read_text().splitlines();boxes={}
 for original,alias in zip(z['names'],aliases):
  line=next(s for s in raw if s.startswith('ORIG '+original+' '));kv=dict(s.split('=',1) for s in line.split() if '=' in s);lo,hi=readh(kv['lb']),readh(kv['ub']);boxes[alias]=(min(boxes[alias][0],lo),max(boxes[alias][1],hi)) if alias in boxes else (lo,hi)
 allowance=max(sum((coeff[n]-exact[n])*x for n,x in zip(exact,vertex)) for vertex in itertools.product(*(boxes[n] for n in exact)))
 assert allowance==Q(z['exact_compensation']) and B>=c[0]/scale+allowance
 export_vertices+=2**len(exact)
manifest=json.loads((R/'content-manifest.json').read_text());assert all(hashlib.sha256((R/p).read_bytes()).hexdigest()==v['sha256'] for p,v in manifest['files'].items())
print(json.dumps({'status':'PASS','independent_matrix_polynomial_rejections':matrices,'final_row_box_vertices':export_vertices,'negative_square_slack_counterexamples':epigraph_counterexamples,'payload_manifest_sha256':hashlib.sha256((R/'content-manifest.json').read_bytes()).hexdigest()},indent=2))
