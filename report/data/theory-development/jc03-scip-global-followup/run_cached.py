"""Bounded complete finite-menu pricing of authenticated saved queries."""
from pathlib import Path
from fractions import Fraction as F
from time import monotonic
import sys,json,itertools
sys.dont_write_bytecode=True
import diagnostic as dg
import cached as ca
import validate as va
P=Path(__file__).resolve().parent

def run():
 validation=json.loads((P/'validation.json').read_text());assert validation['status']=='PASS'
 qs=json.loads((P/'queries.json').read_text());out=[];t0=monotonic();pts={}
 for qr in qs:
  name=qr['name']
  if name not in pts:pts[name]=ca.read_points(P/'inputs/logs'/f'{name}.log')
  pt=next(p for p in pts[name] if p['number']==qr['point'])
  qbase=dg.Query(F(qr['p']),F(qr['u']),tuple(tuple(map(F,l[1:])) for l in qr['leaves']))
  for th,constant,flipped in itertools.product(ca.MENU,(False,True),(False,True)):
   book=ca.form(th);query=dg.Query(qbase.p,qbase.u,qbase.leaves,constant)
   target=query.center_flip() if flipped else query
   rec={'query_id':qr['id'],'thresholds':th,'constant':constant,'flipped':flipped,'status':'UNKNOWN'}
   t=monotonic();budget=dg.Budget(seconds=10,checkpoints=2000000,bits=16384);dg.BUDGET=budget
   try:
    if monotonic()-t0>180:raise dg.Limit('whole batch 180s cap')
    cut=dg.separate(book,target,leaf_complements=True,center_complements=False)
    if cut is None:rec['status']='COMPLETE_NO_NEGATIVE_IN_TESTED_FAMILY'
    else:
     cut=dg.Cut(cut.alpha,cut.beta,cut.assignments,cut.gammas,flipped,constant)
     independent=[dg.Literal(*l) for l in va.literals(query,True,flipped)]
     assignment=tuple(None if lit is None else next(l for l in independent if l.index==lit.index and l.complement==lit.complement) for lit in cut.assignments)
     assert assignment==cut.assignments
     if all(l is None or l.Q>0 for l in assignment):
      value,x,gamma=ca.fixed_min(book,target,assignment)
      v2,x2,g2=va.fixed_min(book,query,[None if l is None else (l.index,l.complement,l.A,l.V,l.Q) for l in assignment],flipped)
      assert value==v2 and value<0
      cut=dg.Cut(1-x,x,assignment,gamma,flipped,constant)
      rec['independent_fixed_minimum']=str(value)
     va.check_cut(book,query,cut)
     row=cut.row(book);value=va.row_value(row,query);assert value<0
     assert row['u']>=0 and all(v>=0 for k,v in row.items() if k.startswith('Q'))
     phys=ca.physical(row,qr,pt);assert F(phys['value'])==value
     l1=sum(abs(v) for v in row.values());support=sorted({lit.index for lit,g in zip(cut.assignments,cut.gammas) if lit is not None and g>0})
     rec.update(status='NEGATIVE_EXACT_VALID_FAMILY_ROW',alpha=str(cut.alpha),beta=str(cut.beta),gamma=list(map(str,cut.gammas)),assignments=[None if l is None else {'leaf_index':l.index,'source_id':qr['leaves'][l.index][0],'complement':l.complement,'A':str(l.A),'B':str(l.V),'D':str(l.Q)} for l in cut.assignments],active_physical_leaves=len(support),support_source_ids=[qr['leaves'][i][0] for i in support],row={k:str(v) for k,v in row.items() if v},value=str(value),monomial_L1=str(l1),relative_reserve=str(-value/l1),physical=phys)
   except dg.Limit as e:rec['limit_reason']=str(e)
   finally:dg.BUDGET=None
   rec.update(elapsed_s=monotonic()-t,checkpoints=budget.count,max_checked_rational_bits=budget.max_bits);out.append(rec)
  ca.dump(P/'results.json',{'status':'RESEARCH_ONLY','coverage':'complete decisions only per recorded family, retained query leaf set and exact query; first negative per form/hub/orientation; not optimizer across rows','caps':{'max_leaves':128,'input_bits':4096,'checked_intermediate_bits':16384,'checkpoints_per_family':2000000,'wall_seconds_per_family':10,'whole_batch_seconds':180},'results':out})
  print(qr['id'],qr['mode'],name,'negative',sum(r['status'].startswith('NEGATIVE') for r in out[-16:]),'unknown',sum(r['status']=='UNKNOWN' for r in out[-16:]),flush=True)
 before=json.loads((P/'frozen-before.json').read_text());after={str(p.relative_to(ca.OLD)):ca.sha(p) for p in sorted(ca.OLD.rglob('*')) if p.is_file()};assert before==after
 ca.dump(P/'frozen-integrity.json',{'status':'PASS','file_count':len(before),'before_manifest_sha256':ca.sha(P/'frozen-before.json'),'after_identical':True})
if __name__=='__main__':run()
