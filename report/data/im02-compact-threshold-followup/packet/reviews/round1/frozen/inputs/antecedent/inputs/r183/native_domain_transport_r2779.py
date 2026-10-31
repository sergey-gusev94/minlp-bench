"""Matched reduced-full and support-only transportation lifts after centering."""
from fractions import Fraction as F
from pathlib import Path
from cross_group_centering_r2759 import compile_source,verify as verify_center
from closed_transport_projection_r2773 import compile_projection,verify as verify_projection
from cardinality_native_controls_r2746 import exact_float
from native_cross_group_r2762 import build_scip as base_scip,build_disc as base_disc
from exact_binary_quadratic_nl_r2736 import parse
from source_star_saturation_r1393 import polynomial

def prepare(source,arm):
 assert arm in ['transport_full','transport_sparse'];q=compile_source(source);assert verify_center(source,q);pairs={(i,j):F(v)for i,j,v in q['pairs']};plans=[];added=0;rows=0
 for block in q['blocks']:
  G,H=q['groups'][block['g']],q['groups'][block['h']]
  if G['k']!=1 or H['k']!=1:continue
  I,J=G['indices'],H['indices'];E={(i,j)for i,idx in enumerate(I)for j,jdx in enumerate(J)if tuple(sorted((idx,jdx)))in pairs};projection=compile_projection(len(I),len(J),E)
  if arm=='transport_sparse'and projection['status']!='certified_projection':continue
  if arm=='transport_sparse':assert verify_projection(len(I),len(J),E,projection)
  plan={'I':I,'J':J,'a':block['a'],'b':block['b'],'edges':[[i,j,str(pairs[tuple(sorted((I[i],J[j])))] )]for i,j in sorted(E)],'projection':projection if arm=='transport_sparse'else None};plans.append(plan)
  for i,j in E:pairs.pop(tuple(sorted((I[i],J[j]))))
  added+=len(E)if arm=='transport_sparse'else(len(I)-1)*(len(J)-1);rows+=(len({i for i,j in E})+len({j for i,j in E})+len(projection['cuts']))if arm=='transport_sparse'else len(I)+len(J)-1
 l=list(map(F,q['linear']));c=F(q['constant'])
 if plans:
  for v in l+list(pairs.values())+[c]+[F(e[2])for p in plans for e in p['edges']]:exact_float(v)
 return q,plans,l,pairs,c,{'transport_blocks':len(plans),'lift_variables':added,'lift_constraints':rows,'remaining_pairs':len(pairs)}

def lift(x,plans,arm,newvar,add):
 objective=0
 for t,p in enumerate(plans):
  I,J,a,b=p['I'],p['J'],p['a'],p['b'];r,s=len(I),len(J);E={(i,j):F(v)for i,j,v in p['edges']}
  if arm=='transport_full':
   W={(i,j):newvar(f'_tr_{t}_{i}_{j}')for i in range(r)for j in range(s)if i!=a and j!=b}
   for i in range(r):
    if i!=a:add(sum(W[i,j]for j in range(s)if j!=b)<=x[I[i]])
   for j in range(s):
    if j!=b:add(sum(W[i,j]for i in range(r)if i!=a)<=x[J[j]])
   add(sum(W.values())>=1-x[I[a]]-x[J[b]]);assert all(i!=a and j!=b for i,j in E)
  else:
   W={(i,j):newvar(f'_tr_{t}_{i}_{j}')for i,j in E};aa=[x[I[i]]-sum(v for(k,j),v in W.items()if k==i)for i in range(r)];bb=[x[J[j]]-sum(v for(i,k),v in W.items()if k==j)for j in range(s)]
   for i,val in enumerate(aa):
    if any(k==i for k,j in E):add(val>=0)
   for j,val in enumerate(bb):
    if any(k==j for i,k in E):add(val>=0)
   for S,N in p['projection']['cuts']:add(sum(aa[i]for i in S)<=sum(bb[j]for j in N))
  objective+=sum(exact_float(v)*W[i,j]for(i,j),v in E.items())
 return objective

def build_scip(source,arm):
 if arm not in ['transport_full','transport_sparse']:return base_scip(source,arm)
 from native_binary_qp_audit_r2745 import audit
 m,info=base_scip(source,'raw');q,plans,l,p,c,stats=prepare(source,arm);info.update(arm=arm,certificate=q,transport_plans=plans,**stats)
 if not plans:info['reduction_status']='no_change';return m,info
 x,z,epi,roots,dom,meta=audit(m,source);assert meta['input_sha256']==q['source_sha256'];assert not any(v.name.startswith('_tr_')for v in m.getVars(transformed=False));m.delCons(epi)
 expr=sum(exact_float(v)*x[i]for i,v in enumerate(l))+exact_float(c)+lift(x,plans,arm,lambda name:m.addVar(name,vtype='C',lb=0,ub=1),m.addCons)
 if p:m.addCons(sum(exact_float(v)*x[i]*x[j]for(i,j),v in p.items())<=z,name='_transport_residual_objective');m.setObjective(expr+z)
 else:m.setObjective(expr);m.chgVarLb(z,0);m.chgVarUb(z,0)
 info['reduction_status']='applied_'+arm;return m,info

def build_disc(source,arm):
 if arm not in ['transport_full','transport_sparse']:return base_disc(source,arm)
 import discopt.modeling as dm
 q,plans,l,p,c,stats=prepare(source,arm)
 if not plans:
  m,info=base_disc(source,'raw');info.update(arm=arm,reduction_status='no_change',certificate=q,**stats);return m,info
 roots,dom,meta=parse(source);assert meta['input_sha256']==q['source_sha256'];m=dm.Model('transport_lift');x={i:m.binary('x'+str(i))for i in dom}
 for row in roots[:-1]:
  poly=polynomial(row);assert all(len(mon)<=1 for mon in poly);v=sum(exact_float(c)*x[mon[0]]if mon else exact_float(c)for mon,c in poly.items());rhs=exact_float(F(row['rhs']));m.subject_to(v==rhs if row['sense']=='=='else v<=rhs if row['sense']=='<='else v>=rhs)
 obj=sum(exact_float(v)*x[i]for i,v in enumerate(l))+sum(exact_float(v)*x[i]*x[j]for(i,j),v in p.items())+exact_float(c)+lift(x,plans,arm,lambda name:m.continuous(name,lb=0,ub=1),m.subject_to);m.minimize(obj);return m,{'arm':arm,'reduction_status':'applied_'+arm,'source_sha256':meta['input_sha256'],'certificate':q,'transport_plans':plans,**stats}
