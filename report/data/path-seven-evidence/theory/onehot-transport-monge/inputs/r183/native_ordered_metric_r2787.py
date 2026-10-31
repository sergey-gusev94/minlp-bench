from fractions import Fraction as F
from ordered_metric_compiler_r2786 import compile_source,verify
from native_domain_transport_r2779 import build_scip as base_scip,build_disc as base_disc
from cardinality_native_controls_r2746 import exact_float
from exact_binary_quadratic_nl_r2736 import parse
from source_star_saturation_r1393 import polynomial

def prepared(source):
 q=compile_source(source);assert verify(source,q);l=list(map(F,q['linear']));p={(i,j):F(v)for i,j,v in q['pairs']};c=F(q['constant'])
 if q['status']=='applied':
  for v in l+list(p.values())+[c]+[F(d)for b in q['blocks']for d in b['gaps']]:exact_float(v)
 return q,l,p,c

def lifted_objective(x,q,newvar,add):
 obj=0
 for t,b in enumerate(q['blocks']):
  I,J=q['groups'][b['g']]['indices'],q['groups'][b['h']]['indices']
  for k,gap in enumerate(map(F,b['gaps'])):
   if gap==0:continue
   assert gap>0;h=newvar(f'_metric_{t}_{k}');delta=sum(x[i]for i in I[k+1:])-sum(x[j]for j in J[k+1:]);add(h>=delta);add(h>=-delta);obj+=exact_float(gap)*h
 return obj

def build_scip(source,arm):
 if arm!='ordered_metric':return base_scip(source,arm)
 from native_binary_qp_audit_r2745 import audit
 m,info=base_scip(source,'raw');q,l,p,c=prepared(source);info.update(arm=arm,certificate=q)
 if q['status']=='no_change':info['reduction_status']='no_change';return m,info
 x,z,epi,roots,dom,meta=audit(m,source);assert meta['input_sha256']==q['source_sha256'];assert not any(v.name.startswith('_metric_')for v in m.getVars(transformed=False));m.delCons(epi);expr=sum(exact_float(v)*x[i]for i,v in enumerate(l))+exact_float(c)+lifted_objective(x,q,lambda name:m.addVar(name,vtype='C',lb=0,ub=1),m.addCons)
 if p:m.addCons(sum(exact_float(v)*x[i]*x[j]for(i,j),v in p.items())<=z,name='_metric_residual_objective');m.setObjective(expr+z)
 else:m.setObjective(expr);m.chgVarLb(z,0);m.chgVarUb(z,0)
 info['reduction_status']='applied_ordered_metric';return m,info

def build_disc(source,arm):
 if arm!='ordered_metric':return base_disc(source,arm)
 import discopt.modeling as dm
 q,l,p,c=prepared(source)
 if q['status']=='no_change':
  m,info=base_disc(source,'raw');info.update(arm=arm,reduction_status='no_change',certificate=q);return m,info
 roots,dom,meta=parse(source);assert meta['input_sha256']==q['source_sha256'];m=dm.Model('ordered_metric_lift');x={i:m.binary('x'+str(i))for i in dom}
 for row in roots[:-1]:
  poly=polynomial(row);assert all(len(mon)<=1 for mon in poly);v=sum(exact_float(c)*x[mon[0]]if mon else exact_float(c)for mon,c in poly.items());rhs=exact_float(F(row['rhs']));m.subject_to(v==rhs if row['sense']=='=='else v<=rhs if row['sense']=='<='else v>=rhs)
 obj=sum(exact_float(v)*x[i]for i,v in enumerate(l))+sum(exact_float(v)*x[i]*x[j]for(i,j),v in p.items())+exact_float(c)+lifted_objective(x,q,lambda name:m.continuous(name,lb=0,ub=1),m.subject_to);m.minimize(obj);return m,{'arm':arm,'source_sha256':meta['input_sha256'],'reduction_status':'applied_ordered_metric','certificate':q}
