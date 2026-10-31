"""New stdlib-only exact sanity and complete raw metadata readback."""
from pathlib import Path
from fractions import Fraction as F
import collections, hashlib, itertools, json, math
O=Path(__file__).resolve().parent;N=O.parent/'diagnostics/discopt-affine-native-acquisition'
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
numeric=0
def decoded(v):
 global numeric
 if isinstance(v,dict):
  if set(v)=={'decimal','hex'}:
   a=float(v['decimal']);b=float.fromhex(v['hex']);assert (math.isnan(a) and math.isnan(b)) or a.hex()==b.hex();numeric+=1;return a
  return {k:decoded(x) for k,x in v.items()}
 if isinstance(v,list):return [decoded(x) for x in v]
 return v
summary=[];events=0;calls=0;solves=0;raw={}
for p in sorted((N/'raw').iterdir()):
 if not p.is_dir():continue
 proc=json.loads((p/'process.json').read_bytes());es=[decoded(json.loads(l)) for l in (p/'events.jsonl').read_text().splitlines()];raw[p.name]=es;events+=len(es)
 for f in ('stdout','stderr'):(p/f).read_bytes()
 assert all(x['monotonic']<=y['monotonic'] for x,y in zip(es,es[1:]))
 starts=[e for e in es if e['event']=='explicit_call_start'];calls+=len(starts)
 count=collections.Counter(e['method'] for e in es if e['event']=='ordinary_callback_enter');returns=collections.Counter(e['method'] for e in es if e['event']=='ordinary_callback_return');assert count==returns
 if proc['program']=='solve.py':solves+=1
 assert proc['status']=='exited' and proc['wall_seconds']<90
 result=next((e['result'] for e in es if e['event']=='ordinary_solve_return'),None)
 if result:
  assert result['bound_valid'] is True
  if p.name.startswith('original'):assert result['status']=='optimal' and result['objective']==result['bound']==5000 and result['gap_certified'] is True
  else:assert result['status']=='feasible' and result['objective']==4000 and result['bound']==3885.618078900645 and result['gap_certified'] is False and result['node_count']==3
 summary.append({'name':p.name,'events':len(es),'explicit_calls':len(starts),'ordinary_solve':bool(result),'callbacks':dict(count),'process':proc,'result':result})
assert (len(summary),calls,solves,events,numeric)==(8,30,4,21068,128878)
def call(name,label):return next(e['result'] for e in raw[name] if e['event']=='explicit_call_return' and e['label']==label)
for label,last in [('exact4000',-1),('exact5000',0)]:
 assert call('acquire-original-tape',label+'/tape_all_rows')==[0,0,0,0,0,last]
 assert call('acquire-original-tape',label+'/tape_jacobian')[-1]==[0,-1,0,0,0,0]
 assert call('acquire-zero',label+'/tape_all_rows')==[0]*6
 assert call('acquire-zero',label+'/tape_jacobian')[-1]==[0]*6
 assert call('acquire-original-tape',label+'/verify_point')['ok']==(last==0)
 assert call('acquire-zero',label+'/verify_point')['ok'] is True
root=next(e['stats'] for e in raw['original-observed'] if e['event']=='ordinary_presolve_return')
assert root['bounds_lo']==root['bounds_hi']==[6,0,1,3,1,0] and root['bounds_optimality_derived'] is False
ds=[x for x in root['deltas'] if x['bounds_tightened']];assert [(x['pass_name'],x['bounds_tightened']) for x in ds[:2]]==[('implied_bounds',1),('probing',5)]
enum=[]
for x,y in itertools.product((3,6),repeat=2):
 a=int(x==3);M=2**53;exact=((F(M)*a+a)-F(M)*a)-a;floating=((float(M)*a+a)-float(M)*a)-a
 assert exact==0;enum.append({'lengths':[x,y],'budget_feasible':x+y<=9,'objective':str(F(6000,x)+F(12000,y)),'exact_row':str(exact),'floating_row':floating})
assert min(F(x['objective']) for x in enum if x['budget_feasible'])==4000
mins=[min(F(c,d)+455*d for d in (3,6)) for c in (6000,12000)];assert mins==[3365,4730] and sum(mins)-455*9==4000
returned=[F(6),F(0),F(1),F(float.fromhex('0x1.8000000000001p+1')),F(1),F(0)]
assert returned[3]-3==F(1,2**51)
assert F(6000)/returned[0]+F(12000)/returned[3]==F(6755399441055744200,1351079888211149)
write(O/'validation/independent-sanity.json',{'status':'PASS_BOUNDED_SANITY_ONLY','processes':summary,'events':events,'numeric_leaves':numeric,'explicit_calls':calls,'ordinary_solves':solves,'enumeration':enum,'dual_minima':list(map(str,mins)),'root_exclusion':root,'post_native_leaf_content_authenticated':False,'first_internal_destructive_inference':'UNKNOWN','source_approval_or_integration_vote':False,'saved_program_execution_or_native_calls':0})
print('PASS independent stdlib sanity: 8 processes, 4 solves, 30 explicit calls, 21068 events, 128878 numeric leaves; exact optimum 4000; no source/integration vote')
