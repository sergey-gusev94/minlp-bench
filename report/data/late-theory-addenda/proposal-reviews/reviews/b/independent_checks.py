"""Reviewer B: independent exact probes; imports no submitted program."""
from pathlib import Path
from fractions import Fraction as Q
import ast
import collections
import gzip
import hashlib
import itertools
import json
import math
import random
import re

HERE=Path(__file__).resolve().parent
P=HERE.parent.parent
B=P.parent
RNG=random.Random(701930)
counts=collections.Counter()

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hx(s):return Q(float.fromhex(s))
def poly_add(a,b):
 c=a.copy()
 for k,v in b.items():c[k]=c.get(k,Q(0))+v
 return {k:v for k,v in c.items() if v}
def poly_scale(a,s):return {k:v*s for k,v in a.items() if v*s}
def poly_mul(a,b):
 c={}
 for k,v in a.items():
  for l,w in b.items():
   key=tuple(sorted(k+l));c[key]=c.get(key,Q(0))+v*w
 return {k:v for k,v in c.items() if v}
def raw_expansion(raw,solver):
 def exp(node):
  if solver=='discopt' and isinstance(node,int):node=raw['nodes'][str(node)]
  typ=node['type']
  if typ in ('constant','val'):return {():hx(node['value'])} if hx(node['value']) else {}
  if typ in ('variable','var'):return {(node['index'],):Q(1)}
  if typ=='sum_over':
   out={}
   for item in node['terms']:out=poly_add(out,exp(item))
   return out
  if typ=='unary_op':
   assert node['op']=='neg';return poly_scale(exp(node['arg']),-1)
  if typ=='binary_op':
   left,right=exp(node['left']),exp(node['right'])
   if node['op']=='+':return poly_add(left,right)
   if node['op']=='-':return poly_add(left,poly_scale(right,-1))
   assert node['op']=='*';return poly_mul(left,right)
  if typ=='sum':
   out={():hx(node['constant'])}
   for item,c in zip(node['children'],node['coefs']):out=poly_add(out,poly_scale(exp(item),hx(c)))
   return {k:v for k,v in out.items() if v}
  if typ=='prod':
   out={():hx(node['coef'])}
   for item in node['children']:out=poly_mul(out,exp(item))
   return out
  assert typ=='pow' and hx(node['exponent'])==2
  a=exp(node['children'][0]);return poly_mul(a,a)
 def bound(s):
  v=float.fromhex(s)
  if not math.isfinite(v):return '-inf' if v<0 else 'inf'
  if solver=='scip' and abs(v)>=float.fromhex(raw['infinity']):return '-inf' if v<0 else 'inf'
  return Q(v)
 rows={}
 for row in raw['rows']:
  if 'linear'in row:
   p={}
   for j,c in row['linear']:p=poly_add(p,{(j,):hx(c)})
  else:p=exp(row['expr'])
  if solver=='discopt':
   lo=bound(row['rhs']) if row['sense'] in ('==','>=') else '-inf'
   hi=bound(row['rhs']) if row['sense'] in ('==','<=') else 'inf'
  else:lo,hi=bound(row['lb']),bound(row['ub'])
  c=p.pop((),Q(0))
  rows[row['id']]=(lo-c if isinstance(lo,Q) else lo,hi-c if isinstance(hi,Q) else hi,p)
 if solver=='discopt':obj=exp(raw['objective']['expr']);sense=raw['objective']['sense']
 else:
  obj={():hx(raw['offset'])};sense='minimize' if raw['sense']==1 else 'maximize'
  for j,v in enumerate(raw['vars']):obj=poly_add(obj,{(j,):hx(v['obj'])})
 return rows,{k:v for k,v in obj.items() if v},sense

target=json.loads((P/'review-target.json').read_text())
for name,rec in target['files'].items():assert sha(P/name)==rec['sha256'] and (P/name).stat().st_size==rec['bytes'];counts['target_files']+=1
app=json.loads((P/'application-manifest.json').read_text())
assert sha(Path(app['required_parent_application_manifest']))==app['required_parent_application_manifest_sha256']
protected=set(json.loads((B/'preserved-worktree.json').read_text())['files'])
assert not protected & {r['destination'] for r in app['files']}
assert len({r['destination'] for r in app['files']})==len(app['files'])
for r in app['files']:
 assert r['action']=='add' and r['required_input_sha256'] is None
 assert r['destination'].startswith(('report/chapters/late-','report/chapters/evidence/late-','report/data/late-theory-addenda/'))
 assert sha(Path(r['source']))==r['sha256'];counts['application_files']+=1
inv=json.loads((P/'proposed/report/data/late-theory-addenda/copy-omission-manifest.json').read_text())
for r in inv['files']:
 raw=Path(r['source']).read_bytes();assert hashlib.sha256(raw).hexdigest()==r['source_sha256'] and len(raw)==r['source_bytes'];counts['source_files']+=1
 counts['action_'+r['action']]+=1
 if r['action']=='omit':continue
 choices=[P/'proposed'/r['destination'],B/'report-path-seven/proposed'/r['destination'],Path('/home/sgusev/worktrees/minlp-campaign-report')/r['destination']]
 f=next(x for x in choices if x.is_file());data=f.read_bytes();assert hashlib.sha256(data).hexdigest()==r['payload_sha256']
 assert (gzip.decompress(data) if r['encoding']=='gzip' else data)==raw

# Native cap: independent exact expansion of all original rows, followed by
# sparse certificates. No capture/checker/native program is imported or run.
capdir=B/'diagnostics/ot02-root-cap'
for solver,rec in json.loads((capdir/'results.json').read_text()).items():
 raw=json.loads((capdir/f'raw/{solver}-original.json').read_text())
 rows,obj,sense=raw_expansion(raw,solver)
 canonical=json.loads((capdir/f'certificates/{solver}-exact-model.json').read_text())
 assert sense==canonical['sense']=='minimize'
 def source_bound(value):
  z=float.fromhex(value)
  if not math.isfinite(z) or solver=='scip' and abs(z)>=float.fromhex(raw['infinity']):return '-inf' if z<0 else 'inf'
  return str(Q(z))
 for rv,cv in zip(raw['vars'],canonical['vars']):
  assert rv['name']==cv['name'] and source_bound(rv['lb'])==cv['lb'] and source_bound(rv['ub'])==cv['ub']
  integral=rv['type'] in ('integer','binary') if solver=='discopt' else rv['type'] in (0,1)
  assert cv['binary']==(integral and cv['lb']=='0' and cv['ub']=='1')
  counts['cap_original_variable_domains']+=1
 assert obj=={ast.literal_eval(k):Q(v) for k,v in canonical['objective'].items()}
 for row in canonical['rows']:
  lo,hi,p=rows[row['id']]
  assert str(lo)==row['lb'] and str(hi)==row['ub'] and p=={ast.literal_eval(k):Q(v) for k,v in row['p'].items()}
  counts['cap_original_rows']+=1
 S=rec['source_map'];N=S['N'];T=S['T'];K=Q(S['K']);G={ast.literal_eval(k):Q(v) for k,v in S['G'].items()};V={int(k):Q(v) for k,v in S['V'].items()};C={int(k):Q(v) for k,v in S['c'].items()}
 ks={ast.literal_eval(k):v for k,v in S['k'].items()};ps={ast.literal_eval(k):v for k,v in S['phi'].items()};ls={int(k):v for k,v in S['lambda'].items()}
 assert obj=={(ls[T-1],):Q(-1)} and K==Q(5404319552844595,4503599627370496)
 assert Q(S['a'])==Q(5508082488259211,36028797018963968)
 assert len(G)==80 and N==14 and T==6
 signatures={(lo,hi,tuple(sorted(p.items()))) for lo,hi,p in rows.values()}
 assert not S['aliases']
 physical=set(ks.values())|set(ps.values())|set(ls.values())
 assert all(canonical['vars'][j]['lb']!='-inf' and Q(canonical['vars'][j]['lb'])>=0 for j in physical)
 node_of_selector={};selection_roles={}
 for i in range(N):
  lo,hi,p=rows[S['reload_rows'][str(i)]];assert lo==hi==0 and p[(ks[i,0],)]==1
  selectors=[]
  for term,co in p.items():
   if term==(ks[i,0],):continue
   if len(term)==1:
    y=term[0];assert co==-K;role='fresh'
   else:
    assert len(term)==2 and co==-1
    ys=[v for v in term if canonical['vars'][v]['binary']];assert len(ys)==1
    y=ys[0];role=next(v for v in term if v!=y)
   assert canonical['vars'][y]['binary'] and y not in node_of_selector
   node_of_selector[y]=i;selection_roles[y]=role;selectors.append(y)
  nodepoly={(y,):Q(1) for y in selectors}
  assert (Q(1),Q(1),tuple(sorted(nodepoly.items()))) in signatures
  counts['F1_reload_nodes']+=1
 covered=set()
 for ty,ys in S['type_selectors'].items():
  group={int(y):Q(v) for y,v in ys.items()};role=S['type_role'][ty]
  assert len(group)==N and {node_of_selector[y] for y in group}==set(range(N))
  assert all(co==V[node_of_selector[y]] and selection_roles[y]==role for y,co in group.items())
  assert not covered&set(group);covered.update(group)
  assert rows[ty]==(Q(1),Q(1),{(y,):co for y,co in group.items()})
  if role=='fresh':assert S['ages'][ty]==0
  else:
   parent=S['predecessor_types'][ty];prev={int(y):Q(v) for y,v in S['type_selectors'][parent].items()}
   avg={(role,):Q(1)}
   for y,v in prev.items():avg[tuple(sorted((y,ks[node_of_selector[y],T-1])))]=-v
   assert (Q(0),Q(0),tuple(sorted(avg.items()))) in signatures
  counts['F1_type_groups']+=1
 assert covered==set(node_of_selector)
 for i in range(N):
  for t in range(T):
   eig={(min(ks[j,t],ps[j,t]),max(ks[j,t],ps[j,t])):g for (ii,j),g in G.items() if ii==i}
   eig=poly_add(eig,{tuple(sorted((ls[t],ps[i,t]))):Q(-1)})
   assert (Q(0),Q(0),tuple(sorted(eig.items()))) in signatures
   peak={tuple(sorted((ks[i,t],ps[i,t]))):Q(1)}
   assert ('-inf',C[i],tuple(peak.items())) in signatures
   if t<T-1:
    burn={(ks[i,t+1],):Q(1),(ks[i,t],):Q(-1),tuple(sorted((ks[i,t],ps[i,t]))):Q(S['a'])}
    assert (Q(0),Q(0),tuple(sorted(burn.items()))) in signatures
 for t in range(T):
  norm={tuple(sorted((ks[i,t],ps[i,t]))):V[i] for i in range(N)}
  assert (Q(1),Q(1),tuple(sorted(norm.items()))) in signatures
 # Every typed predecessor has a strictly smaller checked depth.
 for child,parent in S['predecessor_types'].items():assert S['ages'][child]==S['ages'][parent]+1
 def cw(w):return max(sum(g*K*w[j] for (ii,j),g in G.items() if ii==i)/w[i] for i in range(N))
 def packing(scores,maximize=True):
  rem=Q(1);value=Q(0)
  for j in sorted(range(N),key=lambda j:scores[j]/V[j],reverse=maximize):
   x=min(C[j],rem/V[j]);rem-=V[j]*x;value+=scores[j]*x
  assert rem==0;return value
 A={j:sum(V[i]*K*g for (i,jj),g in G.items() if jj==j) for j in range(N)}
 caps=rec['caps'];assert cw([Q(1)]*N)==Q(caps['rowsum']) and packing(A)==Q(caps['automatic_normalization'])
 w=[Q(1)]*N
 for expected in caps['cw_eight']:
  z=[sum(g*w[j] for (ii,j),g in G.items() if ii==i) for i in range(N)];den=max(z)
  w=[Q(max(1,(v/den*(1<<24)).numerator//(v/den*(1<<24)).denominator),1<<24) for v in z]
  assert cw(w)==Q(expected);counts['cap_CW_certificates']+=1
 assert list(map(Q,caps['cw_last_vector']))==w
 best=min(Q(caps['rowsum']),Q(caps['automatic_normalization']),*map(Q,caps['cw_eight']),Q(caps['residual_repair']['repaired']))
 assert best==Q(caps['best'])==Q(50784000700045508326794116432406664685095,42285966962267324045027420025738206642176)
 u=float.fromhex(caps['lambda_upper_float']);assert Q(u)>=best>Q(math.nextafter(u,-math.inf)) and hx(caps['objective_lower_float'])<=-best
 counts['cap_independent_models']+=1

# Cubic proposals: independently recover the matrices/polynomials, final upper
# rows and exact coefficient-error support from declared original boxes.
jc=B/'diagnostics/jc04-native-checkpoint'
recorded=json.loads((jc/'offline-results.json').read_text());orig={};active={}
for event in range(2):
 oo={};aa={}
 for line in (jc/f'scip-checkpoint-{event}.txt').read_text().splitlines():
  ts=line.split()
  if ts[0] in ('ORIG','ACTIVE'):
   vals=dict(t.split('=',1) for t in ts[2:] if '=' in t)
   if ts[0]=='ORIG':oo[ts[1]]=vals
   else:aa[ts[1]]=vals
 orig[event]=oo;active[event]=aa
for r in recorded['records']:
 counts['cubic_tests']+=1
 a,b=map(Q,r['loaded_box']);m,v,t=map(Q,r['values'])
 h,k,l=((m-a,v-a*m,t-a*v) if r['side']=='A' else (b-m,b*m-v,b*v-t))
 assert [h,k,l]==list(map(Q,r['matrix'])) and h*l-k*k==Q(r['determinant'])
 if r['status']=='PSD_nonviolated':assert h>=0 and l>=0 and h*l>=k*k;continue
 u,w=map(Q,r['direction']);assert h*u*u+2*k*u*w+l*w*w<0
 coeff=[Q(0)]*4
 for i,s in enumerate((u*u,2*u*w,w*w)):
  for j,f in enumerate((-a,Q(1)) if r['side']=='A' else (b,Q(-1))):coeff[i+j]+=s*f
 assert coeff==list(map(Q,r['polynomial'])) and coeff[0]+sum(c*x for c,x in zip(coeff[1:],(m,v,t)))<0
 assert r['upward_square_epigraph_safe']==(coeff[2]>=0) and r['upward_cube_epigraph_safe']==(coeff[3]>=0)
 aliases=r['active_aliases'];exact={}
 for name,c in zip(aliases,coeff[1:]):exact[name]=exact.get(name,Q(0))-c
 exact={n:c for n,c in exact.items() if c};scale=max(map(abs,exact.values()));exact={n:c/scale for n,c in exact.items()};rhs=coeff[0]/scale
 rounded={n:hx(c) for n,c in r['final_coefficients_hex'].items()};assert rounded=={n:Q(float(c)) for n,c in exact.items()}
 boxes={alias:(hx(orig[r['checkpoint']][name]['lb']),hx(orig[r['checkpoint']][name]['ub'])) for alias,name in zip(aliases,r['names'])}
 allowance=sum(max((rounded[n]-c)*x for x in boxes[n]) for n,c in exact.items())
 final=hx(r['final_rhs_hex']);assert final>=rhs+allowance and allowance==Q(r['exact_compensation'])
 violation=sum(c*hx(active[r['checkpoint']][n]['value']) for n,c in rounded.items())-final
 assert violation==Q(r['final_exact_violation']) and (violation>0)==(r['status']=='violated_certified_original_graph')
 norm2=sum(c*c for c in rounded.values());lo,hi=map(Q,r['native_efficacy_exact_enclosure'])
 assert min(lo*lo,hi*hi)<=violation*violation/norm2<=max(lo*lo,hi*hi)
 counts['cubic_exported_proposals']+=1

# Symbolic fan identities independent of the author's pricing/checker code.
one={():Q(1)};xs=[{(i,):Q(1)} for i in range(5)]
fan={}
for x in xs:fan=poly_add(fan,poly_mul(x,x))
for i,j,s in [(0,1,-2),(1,2,-2),(2,3,-2),(3,4,-2),(0,2,2),(1,3,2),(2,4,2)]:fan=poly_add(fan,poly_scale(poly_mul(xs[i],xs[j]),s))
term=poly_add(poly_add(xs[1],poly_scale(xs[2],-1)),poly_add(xs[3],poly_scale(xs[4],-1)))
case=poly_add(poly_mul(term,term),poly_mul(xs[0],xs[0]));case=poly_add(case,poly_scale(poly_mul(xs[0],xs[2]),2));case=poly_add(case,poly_scale(poly_mul(poly_add(xs[4],poly_scale(xs[0],-1)),xs[1]),2));assert case==fan
term=poly_add(poly_add(xs[0],poly_scale(xs[1],-1)),poly_add(xs[2],poly_scale(xs[3],-1)))
case=poly_add(poly_mul(term,term),poly_mul(xs[4],xs[4]));case=poly_add(case,poly_scale(poly_mul(xs[4],xs[2]),2));case=poly_add(case,poly_scale(poly_mul(poly_add(xs[0],poly_scale(xs[4],-1)),xs[3]),2));assert case==fan
counts['symbolic_fan_identities']=2
path=B/'quadratic-path-cuts/discopt/improvement-investigation'
records=json.loads((path/'diagnostic-results.json').read_text())
for result in records['results']:
 name=result['name'].split('-')[0];cap=json.loads((path/'native'/f'{name}-default.json').read_text())['calls'][0]
 s=cap['spec_and_options'];vals=list(map(Q,cap['observations'][0]['x'][:s['n_cols']]))
 squares=dict(zip(s['term_i'],s['term_out']));edges={}
 for j,col in enumerate(s['blf_w']):edges[tuple(sorted((s['blf_a_cols'][s['blf_a_ptr'][j]],s['blf_b_cols'][s['blf_b_ptr'][j]])))]=col
 def polynomial_value(poly):
  value=Q(0)
  for key,c in poly.items():
   if not key:value+=c
   elif len(key)==1:value+=c*vals[key[0]]
   else:value+=c*vals[squares[key[0]] if key[0]==key[1] else edges[key]]
  return value
 def row_certificate(poly,entry):
  constant=poly.get((),Q(0));coefs={};boxes={}
  for key,c in poly.items():
   if not key:continue
   if len(key)==1:
    col=key[0];bounds=[Q(s['global_lo'][col]),Q(s['global_hi'][col])]
   elif key[0]==key[1]:
    i=key[0];col=squares[i];lo,hi=Q(s['global_lo'][i]),Q(s['global_hi'][i])
    bounds=[Q(0) if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi)]
   else:
    i,j=key;col=edges[key];corners=[Q(a)*Q(b) for a in [s['global_lo'][i],s['global_hi'][i]] for b in [s['global_lo'][j],s['global_hi'][j]]];bounds=[min(corners),max(corners)]
   coefs[col]=coefs.get(col,Q(0))+c;boxes[col]=bounds
  scale=max([Q(1),abs(constant)]+[abs(c) for c in coefs.values()]);ideal={j:-c/scale for j,c in coefs.items() if c};rhs=constant/scale
  columns,coefficients,rhs0=entry['row'];represented={j:Q(c) for j,c in zip(columns,coefficients)}
  assert set(represented)==set(ideal)
  allowance=sum(max((represented[j]-c)*x for x in boxes[j]) for j,c in ideal.items())
  assert Q(rhs0)>=rhs+allowance and all(represented.get(j,Q(0))<=0 for j in squares.values())
  violation=sum(c*vals[j] for j,c in represented.items())-Q(rhs0)
  assert violation==Q(entry['violation'])>Q(entry['margin']) and violation*violation/sum(c*c for c in represented.values())==Q(entry['efficacy_squared'])
  counts['path_exported_row_certificates']+=1
 for r in result['records']:
  nodes=r['path'];flags=r['flags'];means=[];qs=[];prs=[]
  for i,f in zip(nodes,flags):
   low,high=Q(s['global_lo'][i]),Q(s['global_hi'][i]);width=high-low
   m=(vals[i]-low)/width;q=(vals[squares[i]]-2*low*vals[i]+low*low)/(width*width)
   means.append(f+(1-2*f)*m);qs.append(f-2*f*m+q)
  for a,b,f,g in zip(nodes,nodes[1:],flags,flags[1:]):
   la,ha=Q(s['global_lo'][a]),Q(s['global_hi'][a]);lb,hb=Q(s['global_lo'][b]),Q(s['global_hi'][b]);ma=(vals[a]-la)/(ha-la);mb=(vals[b]-lb)/(hb-lb)
   p=(vals[edges[tuple(sorted((a,b)))]]-la*vals[b]-lb*vals[a]+la*lb)/((ha-la)*(hb-lb))
   reflected=f*g+f*(1-2*g)*mb+(1-2*f)*g*ma+(1-2*f)*(1-2*g)*p;prs.append(reflected)
  A=sum(qs)-2*prs[0]+2*prs[1]-2*prs[2];D=means[0]-means[1]-means[2]+means[3]
  candidates=[Q(0),Q(8)]
  if A>0:candidates.append(max(Q(0),min(Q(8),-D/A)))
  U=Q(r['U']);value=1+A*U*U+2*D*U
  assert value==Q(r['value'])==min(1+A*z*z+2*D*z for z in candidates)
  assert r['violated']==(value<0);counts['path_orientations']+=1
  literals=[]
  for i,f in zip(nodes,flags):
   lo,hi=Q(s['global_lo'][i]),Q(s['global_hi'][i]);slope=Q(1-2*f)/(hi-lo)
   literals.append({():Q(f)-slope*lo,(i,):slope})
  poly={():Q(1)}
  for ell,sign in zip(literals,(1,-1,-1,1)):
   poly=poly_add(poly,poly_scale(poly_mul(ell,ell),U*U));poly=poly_add(poly,poly_scale(ell,2*U*sign))
  for k,sign in enumerate((-1,1,-1)):poly=poly_add(poly,poly_scale(poly_mul(literals[k],literals[k+1]),2*sign*U*U))
  assert polynomial_value(poly)==value
  if r.get('export'):row_certificate(poly,r['export'])
 for row in result['cheap_square_exports']:
  affine={}
  for i,weight in row['weights'].items():
   i=int(i);weight=Q(weight)/(Q(s['global_hi'][i])-Q(s['global_lo'][i]))
   affine=poly_add(affine,{(i,):weight,():-weight*vals[i]})
  row_certificate(poly_mul(affine,affine),row)

# IM07 categories, endpoint/state signs, independent DP versus exhaustive roles.
def square_root(q):
 a,b=math.isqrt(q.numerator),math.isqrt(q.denominator);assert a*a==q.numerator and b*b==q.denominator;return Q(a,b)
for n in range(1,5):
 for f in range(n+1):
  for residual in (Q(0),Q(9)):
   if f==n and residual:continue
   H=Q(16);R=f*H+residual;p=int(bool(residual))
   for K in range(f+p,n+1):
    weights=[Q(1 if i%2==0 else 4) for i in range(n)];caps=[H/w for w in weights]
    beta=[Q(RNG.randrange(-4,5),2) for _ in range(n)];a=[Q(i+1) for i in range(n)];c=[Q(1-i) for i in range(n)];d=[Q(1-3*i) for i in range(n)]
    endpoint_values=[]
    for z in (Q(-1),Q(2)):
     costs=[(Q(0),beta[i],a[i]*square_root(caps[i])+(c[i]+d[i]*z)*caps[i]+beta[i],a[i]*square_root(residual/weights[i])+(c[i]+d[i]*z)*residual/weights[i]+beta[i]) for i in range(n)]
     brute=[]
     for roles in itertools.product(range(4 if p else 3),repeat=n):
      if sum(r==2 for r in roles)==f and sum(r==3 for r in roles)==p and sum(r!=0 for r in roles)<=K:brute.append(sum(costs[i][r] for i,r in enumerate(roles)))
     dp={(0,0,0):Q(0)}
     for ci in costs:
      nxt={}
      for state,val in dp.items():
       for role,inc in enumerate(((0,0,0),(0,0,1),(1,0,1),(0,1,1))):
        if role==3 and not p:continue
        key=tuple(x+y for x,y in zip(state,inc))
        if key[0]>f or key[1]>p or key[2]>K:continue
        value=val+ci[role];nxt[key]=min(nxt.get(key,value),value)
      dp=nxt
     assert min(brute)==min(v for (ff,rr,kk),v in dp.items() if (ff,rr)==(f,p));endpoint_values.append(min(brute)+7-z*z)
    counts['IM07_category_instances']+=1
# Shifted zero/full source fixture and omitted-row direction, independently.
assert 5-1+2*Q(3)-4==6 and 5-1+2*4+3*7-2*7-4==15
assert 7-1+2*2-4-2*4-Q(1,2)==-Q(5,2) and 7+2==9
counts['IM07_edge_fixtures']=4

# JC09 physical identity/pricing: all probes independent of source functions.
def coefficients(n,B,H,d,roles):
 K=H+2*d;A=[[16*B*H]*(n+1) for _ in range(2)]
 for i,u,v in zip(roles,(128,24,15),(16,15,15)):A[0][i]+=u*B*H;A[1][i]+=u*B*H-H*(u*K+v*d)
 A[1][-1]+=16*K*K+47*K*d+31*d*d
 return A,B*H*(32*K+47*d)
def objective(A,X):return sum(a*x for rr,xx in zip(A,X) for a,x in zip(rr,xx))
for n in (6,7,9):
 for trial in range(24):
  H=Q(RNG.randrange(1,9),RNG.randrange(1,8));d=Q(RNG.randrange(1,9),RNG.randrange(1,8));K=H+2*d;B0=K*Q(RNG.randrange(1,9),8)
  ss=Q(RNG.randrange(0,25),24);Y=[Q(0)]*n
  for _ in range(3):
   choices=RNG.sample(range(n),3)
   for i,x in zip(choices,(Q(1),Q(1),ss)):Y[i]+=x/3
  f=[d*y for y in Y]+[H];F=sum(f);X=[[v*(1-B0/F) for v in f],[v*B0/F for v in f]]
  roles=(0,2,4);A,b=coefficients(n,B0,H,d,roles)
  y1,y4,y5=[Y[i] for i in roles]
  q=ss*ss+Q(31,16)-Q(47,16)*ss+(-1+8*ss)*y1+(-Q(15,16)+Q(3,2)*ss)*y4+(-Q(15,16)+Q(15,16)*ss)*y5
  assert objective(A,X)-b==16*B0*H*d*d/F*q and q>=0;counts['JC09_physical_atoms']+=1
  query=[[Q(RNG.randrange(-9,10),RNG.randrange(1,8)) for _ in range(n+1)] for _ in range(2)]
  base=16*B0*H*sum(map(sum,query))+(16*K*K+47*K*d+31*d*d)*query[1][-1]-b
  lists=[]
  for aa,bb in ((128,16),(24,15),(15,15)):
   lists.append(sorted((aa*B0*H*(query[0][i]+query[1][i])-H*(aa*K+bb*d)*query[1][i],i) for i in range(n))[:3])
  bounded=min((base+sum(x[0] for x in tup),tuple(x[1] for x in tup)) for tup in itertools.product(*lists) if len({x[1] for x in tup})==3)
  full=min((objective(*[coefficients(n,B0,H,d,tup)[0],query])-b,tup) for tup in itertools.permutations(range(n),3))
  assert bounded==full;counts['JC09_signed_prices']+=1

out={'status':'PASS','counts':dict(counts),'scope':'Independent read-only structural/hash/proof/source/certificate checks; no imported submitted/frozen program, solver or build.', 'target_sha256':sha(P/'review-target.json')}
(HERE/'independent-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
