"""Recheck every saved tolerant negative, including nonwinning four-leaf rows."""
import sys
sys.dont_write_bytecode=True
import json
from fractions import Fraction as F
from pathlib import Path
import diagnostic as d
import cached as c
import validate as v
P=Path(__file__).resolve().parent

def run():
 queries=json.loads((P/'queries.json').read_text());out=[];pts={}
 for qr in (q for q in queries if q['mode']=='tolerant'):
  if qr['name'] not in pts:pts[qr['name']]=c.read_points(P/'inputs/logs'/f"{qr['name']}.log")
  pt=next(p for p in pts[qr['name']] if p['number']==qr['point'])
  for old in qr['original_record']['negative']:
   book=c.form(old['thresholds']);constant=bool(old['constant']);flip=bool(old['flip']);q=d.Query(F(qr['p']),F(qr['u']),tuple(tuple(map(F,l[1:])) for l in qr['leaves']),constant);target=q.center_flip() if flip else q
   literals=target.literals(True)
   assignments=tuple(next(l for l in literals if qr['leaves'][l.index][0]==i and l.complement==bool(comp)) for i,comp in old['embedding'])
   value,x,gamma=c.fixed_min(book,target,assignments);assert value==F(old['value'])
   independent=[(l.index,l.complement,l.A,l.V,l.Q) for l in assignments];assert value==v.fixed_min(book,q,independent,flip)[0]
   cut=d.Cut(1-x,x,assignments,gamma,flip,constant);v.check_cut(book,q,cut);row=cut.row(book);l1=sum(abs(z) for z in row.values());assert l1==F(old['normalized_L1'])
   phys=c.physical(row,qr,pt);assert F(phys['value'])==value
   support=sorted({l.index for l,g in zip(assignments,gamma) if g>0})
   out.append({'query_id':qr['id'],'thresholds':old['thresholds'],'constant':constant,'flipped':flip,'alpha':str(1-x),'beta':str(x),'gamma':list(map(str,gamma)),'embedding':old['embedding'],'active_physical_leaves':len(support),'value':str(value),'row':{k:str(z) for k,z in row.items() if z},'monomial_L1':str(l1),'relative_reserve':str(-value/l1),'physical':phys})
 assert len(out)==887
 c.dump(P/'historical-repriced.json',{'status':'PASS','scope':'all 887 prior saved tolerant embeddings independently repriced, expanded and graph-rounding-probed; no production export qualification','records':out})
if __name__=='__main__':run()
