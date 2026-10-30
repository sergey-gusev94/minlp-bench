"""Exact small-instance checks plus complete crossdock fractional certificate.
No native solver; all arithmetic below uses Fraction or integer values.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from dataclasses import replace
import sys,json
D=Path(__file__).resolve().parents[1];sys.path.insert(0,str(D/'inputs/notes/solver_improvements/consolidated/features'))
from transport import center,monge,compile_plan,compile_model,verify_plan,projection,admits
from transport.model import Source,Row,Refusal,Work,evaluate

def require(p,message):
 if not p:raise ValueError(message)
def compositions(total,n):
 if n==1:yield (total,);return
 for i in range(total+1):
  for tail in compositions(total-i,n-1):yield(i,*tail)
def flows(a,b,allowed=None):
 r,s=len(a),len(b);allowed=set(product(range(r),range(s))) if allowed is None else set(allowed)
 def visit(i,remaining,rows):
  if i==r:
   if not any(remaining):yield tuple(rows)
   return
  for row in compositions(a[i],s):
   if all(v<=remaining[j] and (not v or (i,j) in allowed) for j,v in enumerate(row)):
    yield from visit(i+1,tuple(v-w for v,w in zip(remaining,row)),rows+[row])
 yield from visit(0,b,[])
def quantile(a,b):
 r,s=len(a),len(b);out=[[F(0)]*s for _ in a];aa=list(a);bb=list(b);i=j=0
 while i<r and j<s:
  q=min(aa[i],bb[j]);out[i][j]+=q;aa[i]-=q;bb[j]-=q
  if not aa[i]:i+=1
  if not bb[j]:j+=1
 return out
def cost(B,z):return sum(v*z[i][j] for i,row in enumerate(B) for j,v in enumerate(row))
def tail_formula(B,a,b):
 p,q,curv=monge(B);X=[sum(a[i+1:]) for i in range(len(a)-1)];Y=[sum(b[j+1:]) for j in range(len(b)-1)]
 boundary=sum(v*x for v,x in zip(p,a))+sum(v*y for v,y in zip(q,b))
 hypo=boundary+sum(d*min(X[i],Y[j]) for i,j,d in curv)
 absolute=boundary+sum((-d/F(2))*abs(X[i]-Y[j])+(d/F(2))*(X[i]+Y[j]) for i,j,d in curv)
 require(hypo==absolute,'two Monge formulations differ');return hypo

def main():
 results={}
 hall=0
 for mask in range(64):
  E={(i,j) for i,j in product(range(2),range(3)) if mask>>(3*i+j)&1};H=projection(2,3,E);zero=set(product(range(2),range(3)))-E
  for a,b in product(compositions(2,2),compositions(2,3)):
   feasible=next(flows(a,b,zero),None) is not None
   require(admits(a,b,H)==feasible,'Hall mismatch');hall+=1
 results['Hall_support_marginal_cases']=hall
 cases=0
 # Build rectangular Monge matrices independently from boundary and curvature.
 for ds in product((-3,-1,0),repeat=2):
  B=((F(2),F(-1),F(4)),(F(3),F(0)+ds[0],F(5)+ds[0]+ds[1]))
  for aa,bb in product(compositions(4,2),compositions(4,3)):
   a=tuple(F(v,4) for v in aa);b=tuple(F(v,4) for v in bb)
   full=min(cost(B,z) for z in flows(aa,bb))/4
   require(tail_formula(B,a,b)==full==cost(B,quantile(a,b)),'Monge/full mismatch');cases+=1
 results['rectangular_Monge_fixed_marginal_cases']=cases
 try:monge(((F(0),F(0)),(F(0),F(1))))
 except Refusal:results['positive_curvature_refused']=True
 else:raise ValueError('positive curvature accepted')
 # Counterexamples to missing Hall and crossing-cut extension.
 H=projection(2,2,((0,0),(1,1)))
 require(not admits((1,0),(1,0),H),'missing Hall counterexample');results['missing_Hall_counterexample']=True
 A=((0,0),(1,1));B=((0,1),(1,0));dist=tuple(tuple(F(sum(x!=y for x,y in zip(a,b))) for b in B) for a in A)
 require(min(cost(dist,z) for z in flows((1,1),(1,1)))/2==1,'crossing metric');results['crossing_cut_counterexample_cost']='1'
 # General fixed-cardinality centering including real slice (not transport).
 mat=((F(2),F(4),F(-1)),(F(1),F(7),F(3)));x=(F(3,2),F(1,2));y=(F(1,3),F(2,3),F(2))
 p,q,e=center(mat,1,2);rhs=sum(y)*sum(v*z for v,z in zip(p,x))+sum(x)*sum(v*z for v,z in zip(q,y))+sum(v*x[i]*y[j] for i,j,v in e)
 require(rhs==sum(mat[i][j]*x[i]*y[j] for i,j in product(range(2),range(3))),'centering identity');results['general_real_slice_centering']=True
 raw=json.loads((D/'inputs/corpus/crossdock_15x7/source.json').read_text())
 src=Source(tuple(raw['names']),tuple((tuple(m),F(v)) for m,v in raw['objective']),tuple(Row(r['sense'],tuple((tuple(m),F(v)) for m,v in r['polynomial'])) for r in raw['rows']))
 plan=compile_plan(src,form='monge');target=compile_model(src,plan);groups=plan.groups
 require(len(groups)==30 and all(g.cardinality==1 and len(g.indices)==7 for g in groups),'crossdock groups')
 require(set(i for g in groups for i in g.indices)==set(range(len(src.names))),'coverage')
 original_pairs=dict(src.objective);floor=F(0);metrics=[]
 for bl in plan.blocks:
  I,J=groups[bl.g].indices,groups[bl.h].indices
  mat=tuple(tuple(original_pairs.get(tuple(sorted((i,j))),F(0)) for j in J) for i in I)
  base=mat[0][0];require(all(v>=base for row in mat for v in row),'entrywise floor')
  require(all(mat[i][j]==base+(-bl.curvature[0][2]/2)*abs(i-j) for i,j in product(range(7),repeat=2)),'complete line cost')
  floor+=base;metrics.append(mat)
 # Uniform marginal satisfies EVERY original row and all domain bounds.
 uniform=tuple(F(1,7) for _ in src.names)
 residuals=[evaluate(r.polynomial,uniform) for r in src.rows]
 require(all(v==0 if r.sense=='==' else v<=0 if r.sense=='<=' else v>=0 for r,v in zip(src.rows,residuals)),'uniform original affine feasibility')
 transport=sum(cost(B,quantile((F(1,7),)*7,(F(1,7),)*7)) for B in metrics)
 require(transport==floor,'transport attainment')
 # Retained objective is entirely the 57 blocks: no omitted residual cost/constants.
 require(not plan.pairs and not dict(src.objective).get((),F(0)) and len(src.objective)==57*49,'full objective ownership')
 # One binary source-feasible point, checked against all rows; no optimum claim.
 point=[F(0)]*len(src.names)
 for half in (0,1):
  selected=groups[15*half:15*(half+1)];loads=[F(0)]*7
  weights={g.row:dict(src.rows[30+7*half].polynomial).get((g.indices[0],),F(0)) for g in selected}
  for g in sorted(selected,key=lambda g:(-weights[g.row],g.row)):
   label=min(range(7),key=lambda j:(loads[j],j));point[g.indices[label]]=F(1);loads[label]+=weights[g.row]
 value=src.check_point(point)
 # Compare changed target at true aux optimum for complete original integer point.
 expanded=list(point)
 for bl in plan.blocks:
  I,J=groups[bl.g].indices,groups[bl.h].indices
  expanded.extend(abs(sum(point[k] for k in I[i+1:])-sum(point[k] for k in J[j+1:])) for i,j,d in bl.curvature)
 require(evaluate(target.objective,expanded)==value,'integer objective reconstruction')
 require(all(evaluate(r.polynomial,expanded)<=0 if r.sense=='<=' else evaluate(r.polynomial,expanded)>=0 if r.sense=='>=' else evaluate(r.polynomial,expanded)==0 for r in target.rows),'target rows')
 # Plan tamper must fail even when dimensions/support do not change.
 bad=replace(plan,blocks=(replace(plan.blocks[0],row_offsets=tuple(v+1 for v in plan.blocks[0].row_offsets)),*plan.blocks[1:]))
 try:verify_plan(src,bad)
 except Refusal:results['same_support_coefficient_tamper_refused']=True
 else:raise ValueError('tamper accepted')
 lifted_nnz=sum(sum(bool(mon) for mon,v in r.polynomial) for r in target.rows[len(src.rows):])
 min_nnz=sum(len(groups[bl.g].indices)-i-1+len(groups[bl.h].indices)-j-1+2 for bl in plan.blocks for i,j,d in bl.curvature)
 results['crossdock']=dict(n=len(src.names),rows=len(src.rows),blocks=len(plan.blocks),pairs=len(src.objective),LP_floor=str(floor),uniform_marginal='1/7',all_original_affine_residuals=list(map(str,residuals)),original_binary_feasible_point=list(map(int,point)),original_binary_objective=str(value),added_columns=len(target.names)-len(src.names),added_rows=len(target.rows)-len(src.rows),absolute_lift_nonzeros=lifted_nnz,hypograph_lift_nonzeros=min_nnz,absolute_total_nonzeros=lifted_nnz+420,hypograph_total_nonzeros=min_nnz+420)
 # Integer-only coarea strengthening: authenticate original capacity pattern,
 # a connected 29-edge tree, all weights and a source-bound occupied-label count.
 edges=[]
 for bl in plan.blocks:
  f=-bl.curvature[0][2]/2
  edges.append((f,bl.g,bl.h))
 roots=list(range(30))
 def root(i):
  while roots[i]!=i:i=roots[i]
  return i
 tree=[]
 for f,g,h in sorted(edges,reverse=True):
  a,b=root(g),root(h)
  if a!=b:roots[a]=b;tree.append((f,g,h))
 require(len(tree)==29 and len({root(i) for i in range(30)})==1,'tree connectivity')
 bottleneck=min(f for f,g,h in tree)
 totals=[]
 for half in (0,1):
  weights=None
  for label in range(7):
   row=src.rows[30+7*half+label];coeff=dict(row.polynomial)
   require(row.sense=='<=' and coeff.pop((),F(0))==-302,'capacity sense/side')
   expected={(g.indices[label],) for g in groups[15*half:15*(half+1)]}
   require(set(coeff)==expected and all(v>0 for v in coeff.values()),'complete capacity ownership')
   current=tuple(coeff[(g.indices[label],)] for g in groups[15*half:15*(half+1)])
   if weights is None:weights=current
   require(current==weights,'weights must be label independent')
  totals.append(sum(weights))
 occupied=max((int(total)+301)//302 for total in totals)
 require(all(total.denominator==1 for total in totals),'integer capacity totals')
 integer_floor=floor+bottleneck*(occupied-1)
 require(totals==[1624,1624] and occupied==6 and bottleneck==20 and integer_floor==13092,'integer floor')
 # Independent tiny coarea/property check across ALL3^4 labelings of a connected graph.
 coarea_cases=0
 small_edges=[(F(3),0,1),(F(5),1,2),(F(4),2,3),(F(2),0,3)]
 for labels in product(range(3),repeat=4):
  energy=sum(f*abs(labels[g]-labels[h]) for f,g,h in small_edges)
  coarea=sum(sum(f for f,g,h in small_edges if (labels[g]>k)!=(labels[h]>k)) for k in range(2))
  require(energy==coarea and energy>=2*(max(labels)-min(labels)),'coarea/span bound');coarea_cases+=1
 results['integer_floor_certificate']=dict(authority='original INTEGER feasible set only; pair-transport LP still12992',side_total_weights=list(map(str,totals)),capacity='302',minimum_occupied_labels=occupied,span_lower=occupied-1,tree_edges=[[g,h,str(f)] for f,g,h in tree],tree_bottleneck=str(bottleneck),integer_floor=str(integer_floor),tiny_coarea_cases=coarea_cases)
 # Anchor elimination reconstruction on all small nonnegative couplings.
 anchors=0
 for aa,bb in product(compositions(2,3),repeat=2):
  for z in flows(aa,bb):
   x=tuple(F(v,2) for v in aa);y=tuple(F(v,2) for v in bb)
   for a,b in product(range(3),repeat=2):
    W={(i,j):F(z[i][j],2) for i,j in product(range(3),repeat=2) if i!=a and j!=b}
    zz=dict(W)
    zz.update({(i,b):x[i]-sum(W[i,j] for j in range(3) if j!=b) for i in range(3) if i!=a})
    zz.update({(a,j):y[j]-sum(W[i,j] for i in range(3) if i!=a) for j in range(3) if j!=b})
    zz[a,b]=x[a]+y[b]-1+sum(W.values())
    require(all(zz[i,j]==F(z[i][j],2) for i,j in product(range(3),repeat=2)),'anchor reconstruction');anchors+=1
 results['anchor_reconstructions']=anchors
 from transport.native import exact_float
 try:exact_float(F(2**53+1))
 except Refusal:results['nonrepresentable_export_refused']=True
 else:raise ValueError('rounded export')
 no=Source(('a','b'),(((0,0),F(3)),),())
 require(compile_model(no,compile_plan(no)).objective==no.objective,'nochange original square preservation')
 results['nochange_square_preserved']=True
 results['authority']='Exact rational checks and original-source LP certificate; NO source optimum/uniqueness/native speed qualification.'
 (D/'results/math-checks.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps({k:v for k,v in results.items() if k!='crossdock'},indent=2));print({k:v for k,v in results['crossdock'].items() if k not in ('all_original_affine_residuals','original_binary_feasible_point')})
if __name__=='__main__':main()
