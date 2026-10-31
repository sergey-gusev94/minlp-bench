"""Observe unmodified Model.solve up to ordinary root bound propagation."""
from pathlib import Path
import json,time,sys,math,traceback,os
from functools import lru_cache
from fractions import Fraction as F
from discopt.modeling import from_nl
P=Path(__file__).resolve().parent
INPUT=P.parent.parent/'theory/nuclear-root-bounds/inputs/nl/nuclearva.nl'
def scalar(x):return float(x).hex()
def main():
 start=time.perf_counter();m=from_nl(str(INPUT));r=m._nl_repr
 nodes={}
 @lru_cache(None)
 def capture(i):
  n=r.get_node(i);nodes[str(i)]=n
  if n['type']=='sum_over':kids=n['terms']
  elif n['type']=='binary_op':kids=[n['left'],n['right']]
  elif n['type']=='unary_op':kids=[n['arg']]
  else:kids=[]
  for k in kids:capture(k)
 ids=list(r.constraint_ids());oid=r.objective_id()
 for i in ids+[oid]:capture(i)
 # JSON float has roundtrip fidelity; also write every constant explicitly as hex.
 for n in nodes.values():
  if n['type']=='constant':n['value']=scalar(n['value'])
 raw={'authority':'Discopt native original reader DAG; binary64 hex constants',
 'vars':[{'name':n,'lb':scalar(r.var_lb(i)[0]),'ub':scalar(r.var_ub(i)[0]),'type':r.var_types()[i]} for i,n in enumerate(r.var_names())],
 'nodes':nodes,'rows':[{'id':str(i),'expr':q,'sense':r.constraint_sense(i),'rhs':scalar(r.constraint_rhs(i))} for i,q in enumerate(ids)],
 'objective':{'expr':oid,'sense':r.objective_sense}}
 (P/'raw/discopt-original.json').write_text(json.dumps(raw,indent=2)+'\n')
 loaded=time.perf_counter();events=[];checkpoint={}
 class Captured(BaseException):pass
 def profile(frame,event,arg):
  if frame.f_code.co_name=='run_root_presolve' and frame.f_code.co_filename.endswith('/presolve_pipeline.py'):
   if event=='call':events.append({'event':'ordinary root presolve call','at_s':time.perf_counter()-loaded,'kwargs':{k:v for k,v in frame.f_locals.items() if isinstance(v,(bool,int,float,str))}})
   if event=='return':
    nr,stats=arg
    checkpoint['presolve_stats']=stats
    checkpoint['repr_bounds']=[{'name':n,'lb':scalar(nr.var_lb(i)[0]),'ub':scalar(nr.var_ub(i)[0])} for i,n in enumerate(nr.var_names())]
    events.append({'event':'ordinary root presolve return','at_s':time.perf_counter()-loaded})
  if event=='return' and frame.f_code.co_name=='propagate_bounds_to_model' and frame.f_code.co_filename.endswith('/presolve_pipeline.py'):
   sys.setprofile(None)
   checkpoint.update({'checkpoint':'after ordinary root propagation, before downstream routing/LP/search','at_s':time.perf_counter()-loaded,'propagated_elements':arg,'model_bounds':[{'name':v.name,'lb':scalar(v.lb.item()),'ub':scalar(v.ub.item())} for v in m._variables],'events':events,'load_and_raw_capture_s':loaded-start,'solve_kwargs':{'time_limit':60,'threads':1},'completed_solve':False,'search_executed_before_checkpoint':False})
   (P/'raw/discopt-checkpoint.json').write_text(json.dumps(checkpoint,indent=2,default=str)+'\n')
   raise Captured()
 sys.setprofile(profile)
 try:m.solve(time_limit=60,threads=1)
 except Captured:print('CAPTURED ordinary root propagation',checkpoint['at_s'],flush=True)
 finally:sys.setprofile(None)
 if not checkpoint.get('checkpoint'):raise RuntimeError('selected checkpoint not reached')
if __name__=='__main__':main()
