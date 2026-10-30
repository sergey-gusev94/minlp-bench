"""Check every merged-envelope winning assignment, under explicit cost caps.

For positive literal squares this also minimizes the hub-sum-normalized query
value over the adopted repeated family. It does NOT maximize row efficacy or
reserve divided by row norm. Nonpositive literals are explicitly refused here;
the primary decision diagnostic handles them completely.
"""
import sys
sys.dont_write_bytecode=True
from fractions import Fraction as F
from pathlib import Path
from time import monotonic
from functools import cmp_to_key
from itertools import product
import json
import diagnostic as d
import cached as c
import validate as v
P=Path(__file__).resolve().parent

def assignments(book,target):
 ls=target.literals(True)
 if any(l.Q<=0 for l in ls):raise d.Limit('supplementary positive-square-only contract')
 diagrams=[d.envelope(d.Line(e*l.A-f*l.V,-e*l.A,l.Q,l) for l in ls) for _,e,f in book.roles]
 events=[(x,j,line) for j,diagram in enumerate(diagrams) for x,line in diagram]
 events.sort(key=cmp_to_key(lambda x,y:x[0].cmp(y[0])))
 active=[a[0][1] for a in diagrams];i=0;seen=set();out=[]
 while i<len(events):
  d.checkpoint();x=events[i][0]
  while i<len(events) and events[i][0].cmp(x)==0:
   _,j,line=events[i];active[j]=line;i+=1
  key=tuple(line.identity() for line in active)
  if key not in seen:out.append(tuple(line.literal for line in active));seen.add(key)
 return out

def verify():
 checks=0;oracle_assignments=0
 for th,constant,flip in product(c.MENU,(False,True),(False,True)):
  book=c.form(th);q=d.Query(F(3,7),F(2,5),((F(1,3),F(2,5),F(1,9)),(F(3,5),F(2,3),F(1,6))),constant);target=q.center_flip() if flip else q
  actual=min(c.fixed_min(book,target,a)[0] for a in assignments(book,target))
  ls=[None]+v.literals(q,True,flip)
  expected=min(v.fixed_min(book,q,a,flip)[0] for a in product(ls,repeat=4))
  oracle_assignments+=len(ls)**4;assert actual==expected;checks+=1
 c.dump(P/'envelope-validation.json',{'status':'PASS','complete_minimum_comparisons':checks,'exhaustive_assignments':oracle_assignments,'includes_both_hubs_center_leaf_reflections':True,'scope':'positive-square merged winner enumeration compared with independent exhaustive minimum'})

def run():
 verify();qs=json.loads((P/'queries.json').read_text());records=[];start=monotonic();pts={}
 for qr in (q for q in qs if q['mode']=='tolerant'):
  if qr['name'] not in pts:pts[qr['name']]=c.read_points(P/'inputs/logs'/f"{qr['name']}.log")
  pt=next(p for p in pts[qr['name']] if p['number']==qr['point'])
  for th,constant,flip in product(c.MENU,(False,True),(False,True)):
   book=c.form(th);q=d.Query(F(qr['p']),F(qr['u']),tuple(tuple(map(F,l[1:])) for l in qr['leaves']),constant);target=q.center_flip() if flip else q
   rec={'query_id':qr['id'],'thresholds':th,'constant':constant,'flipped':flip,'status':'UNKNOWN','repriced':0,'best_by_support':{}}
   budget=d.Budget(seconds=5,checkpoints=2000000,bits=16384);d.BUDGET=budget;t=monotonic();minimum=None
   try:
    if monotonic()-start>180:raise d.Limit('whole supplementary batch 180s cap')
    aa=assignments(book,target);rec['winner_assignments']=len(aa)
    for a in aa:
     d.checkpoint()
     if rec['repriced']>=512:raise d.Limit('512 fixed repricings per family cap')
     value,x,gamma=c.fixed_min(book,target,a);ind=[None if l is None else (l.index,l.complement,l.A,l.V,l.Q) for l in a]
     assert value==v.fixed_min(book,q,ind,flip)[0]
     rec['repriced']+=1
     if minimum is None or value<minimum:minimum=value
     if value>=0:continue
     cut=d.Cut(1-x,x,a,gamma,flip,constant);v.check_cut(book,q,cut)
     row=cut.row(book);assert v.row_value(row,q)==value;l1=sum(abs(z) for z in row.values());support=sorted({l.index for l,g in zip(a,gamma) if l is not None and g>0});s=str(len(support));reserve=-value/l1
     if s in rec['best_by_support'] and F(rec['best_by_support'][s]['relative_reserve'])>=reserve:continue
     phys=c.physical(row,qr,pt);assert F(phys['value'])==value
     rec['best_by_support'][s]={'value':str(value),'alpha':str(1-x),'beta':str(x),'gamma':list(map(str,gamma)),'assignments':[None if l is None else [l.index,qr['leaves'][l.index][0],l.complement] for l in a],'support_source_ids':[qr['leaves'][i][0] for i in support],'row':{k:str(z) for k,z in row.items() if z},'monomial_L1':str(l1),'relative_reserve':str(reserve),'physical':phys}
    rec['status']='COMPLETE_POSITIVE_SQUARE_GLOBAL_VALUE_MINIMUM';rec['minimum']=str(minimum)
   except d.Limit as e:rec['limit_reason']=str(e)
   finally:d.BUDGET=None
   rec.update(elapsed_s=monotonic()-t,checkpoints=budget.count,max_checked_rational_bits=budget.max_bits);records.append(rec)
  c.dump(P/'tolerant-envelope-results.json',{'scope':'all merged-envelope winners; complete positive-square global value minimum only where marked; retained best reserve per actual support among these winners, not all rows','caps':{'seconds_per_family':5,'whole_batch_seconds':180,'checkpoints':2000000,'checked_intermediate_bits':16384,'repricings_per_family':512},'records':records})
  print(qr['id'],qr['name'],sum(r['repriced'] for r in records[-16:]),flush=True)
if __name__=='__main__':run()
