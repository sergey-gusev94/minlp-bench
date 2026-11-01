"""Independent exact checks of the frozen 33 forms. No saved program is imported."""
import ast, csv, hashlib, json, math
from fractions import Fraction as F
from pathlib import Path
OUT=Path(__file__).resolve().parent
C=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/live-next-wave-20261101/bounded-PSD-reach')
DD=C/'inputs/DD'
LIMIT=2**126-1
COUNTS={'integer_checks':0,'scalar_operations':0,'exports':0,'AST_node_visits':0,'row_point_identities':0,'max_integer_bits':0}
def check(*ints):
 for n in ints:
  assert isinstance(n,int)
  COUNTS['integer_checks']+=1
  COUNTS['max_integer_bits']=max(COUNTS['max_integer_bits'],abs(n).bit_length())
  if abs(n)>LIMIT: raise ArithmeticError('unreduced range')
def rat(n,d=1):
 check(n,d)
 if not d: raise ArithmeticError('zero denominator')
 return F(n,d)
def load(v):
 n,d=map(int,v); q=rat(n,d)
 assert d>0 and (n,d)==(q.numerator,q.denominator)
 return q
def add(a,b):
 COUNTS['scalar_operations']+=1
 u=a.numerator*b.denominator; v=b.numerator*a.denominator; d=a.denominator*b.denominator
 check(u,v,d)
 return rat(u+v,d)
def mul(a,b):
 COUNTS['scalar_operations']+=1
 return rat(a.numerator*b.numerator,a.denominator*b.denominator)
def div(a,b):
 COUNTS['scalar_operations']+=1
 return rat(a.numerator*b.denominator,a.denominator*b.numerator)
def total(xs):
 s=F(0)
 for x in xs: s=add(s,x)
 return s
def pair(q): return [str(q.numerator),str(q.denominator)]
def export(q):
 COUNTS['exports']+=1
 if q.denominator&(q.denominator-1): raise ValueError('nondyadic export')
 odd=abs(q.numerator)
 while odd and odd%2==0: odd//=2
 if odd.bit_length()>53: raise ValueError('precision export')
 v=float(q)
 if not math.isfinite(v) or F(v)!=q: raise ValueError('roundtrip export')
 return v.hex()
def read(p): return json.loads(p.read_text())
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def quadratic(q,x):
 return total(mul(mul(v,x[i]),x[j])*(1 if i==j else 2) for (i,j),v in q.items())
def form_value(f,x):
 return total([load(f['d'])]+[mul(load(v),x[i]) for i,v in f['c']]+[mul(mul(load(v),x[i]),x[j]) for i,j,v in f['h']])
def ast_values(d,x):
 vals=[]
 for k,node in enumerate(d['nodes']):
  args=node['args']; assert all(0<=j<k for j in args)
  a=[vals[j] for j in args]; op=node['op']
  if op=='n': v=load(node['value'])
  elif op=='v': assert not a; v=x[node['value']]
  elif op in ['0','54']: v=total(a)
  elif op=='1': assert len(a)==2; v=add(a[0],-a[1])
  elif op=='2': assert len(a)==2; v=mul(*a)
  elif op=='16': assert len(a)==1; v=-a[0]
  elif op=='5': assert len(a)==2 and a[1]==2; v=mul(a[0],a[0])
  else: raise AssertionError(op)
  vals.append(v); COUNTS['AST_node_visits']+=1
 return vals
def dense_schur(matrix):
 # Small abstract controls only. A complete elimination is never run on a new source.
 s=[[F(x) for x in row] for row in matrix]; n=len(s); piv=[]
 L=[[F(i==j) for j in range(n)] for i in range(n)]
 for k in range(n):
  p=s[k][k]
  if p<0: return {'status':'negative-pivot','column':k,'value':pair(p)}
  if p==0:
   if any(s[k][j] for j in range(k+1,n)): return {'status':'zero-pivot-nonzero-row','column':k}
   piv.append(p); continue
  piv.append(p)
  for i in range(k+1,n): L[i][k]=div(s[i][k],p)
  for i in range(k+1,n):
   for j in range(k+1,n): s[i][j]=add(s[i][j],-div(mul(s[i][k],s[k][j]),p))
 for i in range(n):
  for j in range(n): assert total(mul(mul(L[i][k],piv[k]),L[j][k]) for k in range(n))==matrix[i][j]
 return {'status':'PSD-certificate','pivots':[pair(p) for p in piv],'reconstruction':True}
def main():
 table=read(DD/'source-bound-table.json'); byname={r['name']:r for r in table}
 selection=read(DD/'selection.json'); population=selection['population_records']
 losses=sorted((r for r in population if r['historical_loss']),key=lambda r:r['name'])[:20]
 taken={r['name'] for r in losses}
 selected=losses+sorted((r for r in population if r['name'] not in taken),key=lambda r:r['name'])[:20]
 assert len(population)==124 and selected==selection['selected'] and len(selected)==40
 assert sum(r['historical_loss'] for r in selected)==36
 oldbind=read(DD/'input-bindings.json')['sources']; newbind=read(C/'input-bindings.json')['original_bindings']
 histories={r['instance']:r for r in map(json.loads,(C/'inputs/context/10-paired-normalized.jsonl').read_text().splitlines())}
 for old,new,s in zip(oldbind,newbind,selected):
  assert old['name']==new['name']==s['name']
  assert old['history']==new['history']==histories[s['name']]
  assert old['original']['sha256']==new['sha256']==s['sha256']==digest(DD/'originals'/(s['name']+'.nl'))
  assert s['bytes']==(DD/'originals'/(s['name']+'.nl')).stat().st_size
 refused=read(C/'inherited-refusals.json')
 assert refused==[r for r in table if r['objective_grammar']!='pass'] and len(refused)==7
 assert len(list((DD/'decoded').glob('*.json')))==39
 sources=read(C/'source-results.json'); csvrows=list(csv.DictReader((C/'source-bound-table.csv').open()))
 assert len(sources)==len(csvrows)==33
 results=[]; total_certificate=0; max_certificate_entries=0
 for published,cv in zip(sources,csvrows):
  name=published['name']; r=read(DD/'results'/(name+'.json')); d=read(DD/'decoded'/(name+'.json')); a=r['analysis']; f=a['objective_form']; n=d['n']
  assert published['inherited_source_table']==byname[name]
  assert published['source_sha256']==r['sha256']==byname[name]['source_sha256']==digest(DD/'originals'/(name+'.nl'))
  assert n==r['n']==published['n'] and d['m']==published['original_rows']==r['original_m']
  assert d['sense']==r['sense']==published['sense']=='min'
  assert len(d['types'])==len(d['vbounds'])==len(d['effective'])==n
  assert a['all_source_children_total_in_proposed_grammar'] and a['affine_rows_authority']
  h={(i,j):load(v) for i,j,v in f['h']}; assert len(h)==len(f['h']) and list(h)==sorted(h)
  Q={(i,j):mul(F(2),v) if i==j else v for (i,j),v in h.items()}
  assert all(0<=i<=j<n and v for (i,j),v in Q.items())
  assert Q=={(i,j):load(v) for i,j,v in a['Q_upper']}=={(i,j):load(v) for i,j,v in published['Q_upper']}
  assert published['c']==f['c'] and published['d']==f['d']
  exp=a['Q_c_d_export']['value']
  assert exp['d_hex']==export(load(f['d']))
  assert exp['c_hex']==[[j,export(load(v))] for j,v in f['c']]
  assert exp['Q_upper_hex']==[[i,j,export(v)] for (i,j),v in Q.items()]
  delta=[Q.get((j,j),F(0)) for j in range(n)]
  for (i,j),v in Q.items():
   if i!=j: delta[i]=add(delta[i],-abs(v)); delta[j]=add(delta[j],-abs(v))
  assert [pair(v) for v in delta]==a['delta'] and [export(v) for v in delta]==a['delta_export']['value']
  row_slots=[]
  for rr in a['row_results']:
   assert rr['status']=='pass' and rr['form']['h']==[]
   export(load(rr['form']['d']))
   for _,v in rr['form']['c']: export(load(v))
  for slot in a['physical_rows']:
   ri=slot['source_row']; rf=a['row_results'][ri]['form']; bounds=d['rbounds'][ri]
   side='lo' if slot['sense']=='>=' else 'hi'
   if slot['sense']=='==': assert bounds['lo']==bounds['hi']
   shifted=add(load(bounds[side]),-load(rf['d']))
   assert shifted==load(slot['shifted_side'])
   assert export(shifted)==slot['export']['value']['side_hex']
   assert [[j,export(load(v))] for j,v in rf['c']]==slot['export']['value']['terms_hex']
   row_slots.append([ri,slot['sense'],pair(shifted)])
  cross=[(i,j,v) for (i,j),v in Q.items() if i!=j]
  assert len(cross)==published['cross_pairs']
  ps=published['PSD_screen']; assert ps['pivot_column']==0 and not ps['completed_pivots'] and not ps['elimination_columns']
  minor_records=[]
  if cross:
   assert not f['c'] and load(f['d'])==0 and all(Q.get((j,j),0)==0 for j in range(n))
   assert published['all_diagonal_zero'] and published['diagonal_support']==0
   assert ps['status']=='zero-pivot-nonzero-row'
   coupling=next((j,v) for (i,j),v in Q.items() if i==0 and j>0)
   assert ps['coupled_column']==coupling[0] and load(ps['off_diagonal'])==coupling[1]
   for i,j,v in cross:
    det=-mul(v,v); assert det<0
    minor_records.append([i,j,pair(det)])
   i,j,q=cross[-1]; own={i:F(1,2),j:-F(1,4) if q>0 else F(1,4)}
   conclusion='indefinite'
  else:
   assert Q[(0,0)]<0 and ps['status']=='negative-pivot' and load(ps['pivot'])==Q[(0,0)]
   i,q=next((i,v) for (i,j),v in reversed(list(Q.items())) if i==j and v<0)
   own={i:F(1,2)}; conclusion='not-PSD'
  v=[F(0)]*n
  for i,q in published['negative_direction']: v[i]=load(q)
  curvature=quadratic(Q,v); assert curvature<0 and pair(curvature)==published['negative_curvature']
  if cross:
   pos=list(v); pos[next(i for i in range(n-1,-1,-1) if pos[i])]*=-1
   assert quadratic(Q,pos)==-curvature==load(published['positive_curvature'])
  values=[]
  for x in [[F(0)]*n,v,[-t for t in v]]:
   vals=ast_values(d,x); fv=form_value(f,x)
   assert vals[d['obj']]==fv
   assert add(add(load(f['d']),total(mul(load(c),x[j]) for j,c in f['c'])),div(quadratic(Q,x),F(2)))==fv
   for rr in a['row_results']:
    assert vals[d['rows'][rr['source_row']]]==form_value(rr['form'],x)
    COUNTS['row_point_identities']+=1
   values.append(fv)
  assert [pair(z) for z in values]==published['original_AST_values_at_zero_v_minus_v']
  assert add(add(values[1],values[2]),-mul(F(2),values[0]))==curvature
  alt=[own.get(i,F(0)) for i in range(n)]; altvals=[]
  for x in [alt,[-t for t in alt]]:
   vals=ast_values(d,x); assert vals[d['obj']]==form_value(f,x); altvals.append(vals[d['obj']])
   for rr in a['row_results']:
    assert vals[d['rows'][rr['source_row']]]==form_value(rr['form'],x)
    COUNTS['row_point_identities']+=1
  altcur=quadratic(Q,alt)
  assert altcur<0 and add(add(*altvals),-mul(F(2),values[0]))==altcur
  finite=all(b['lo'] is not None and b['hi'] is not None for b in d['effective'])
  inrange=finite and all(abs(load(b[k]))<10**15 for b in d['effective'] for k in ['lo','hi'])
  assert finite==published['original_finite_box'] and inrange==published['original_box_in_range']
  crow=sum(i==0 and j>0 for i,j in Q)
  expected={'ops':n+3,'cumulative_modeled_entries':len(Q)+n+crow,'cumulative_modeled_payload_bytes':128*(len(Q)+n+crow)}
  assert expected==published['certificate_work_delta']
  total_certificate+=expected['ops']; max_certificate_entries=max(max_certificate_entries,expected['cumulative_modeled_entries'])
  w=published['total_research_work']; assert w['ops']<=1_000_000 and w['source_edges']<=65536 and w['cumulative_modeled_entries']<=262144
  assert w['cumulative_modeled_payload_bytes']==128*w['cumulative_modeled_entries']
  for k,z in cv.items():
   expected_value=ps['status'] if k=='PSD_status' else published[k]
   assert (ast.literal_eval(z)==expected_value if k in ['negative_direction','negative_curvature'] else z==str(expected_value)),(name,k)
  results.append({'name':name,'rank':published['rank'],'source_sha256':r['sha256'],'n':n,'conclusion':conclusion,'cross_pairs':len(cross),'all_negative_cross_principal_minors':minor_records,'published_negative_direction':published['negative_direction'],'curvature':pair(curvature),'second_difference':pair(curvature),'fresh_alternate_direction':[[i,pair(q)] for i,q in own.items()],'alternate_curvature':pair(altcur),'strict_exports':'PASS','row_count':d['m'],'physical_row_count':len(row_slots),'certificate_accounting':expected,'original_box_in_range':inrange,'actual_working_box':'UNKNOWN'})
 s=read(C/'summary.json')
 sums={'certificate_total_ops':total_certificate,'total_research_ops':sum(r['total_research_work']['ops'] for r in sources),'max_research_ops':max(r['total_research_work']['ops'] for r in sources),'max_research_entries':max(r['total_research_work']['cumulative_modeled_entries'] for r in sources),'max_integer_bits':max(r['total_research_work']['max_integer_bits'] for r in sources)}
 assert all(s[k]==v for k,v in sums.items()) and max_certificate_entries==904
 controls=[]
 for name,m,status in [('positive',[[2,1],[1,2]],'PSD-certificate'),('singular-non-DD',[[1,2],[2,4]],'PSD-certificate'),('true-zero-row',[[0,0],[0,1]],'PSD-certificate'),('zero-pivot-coupling',[[0,1],[1,0]],'zero-pivot-nonzero-row'),('negative-Schur',[[1,2],[2,1]],'negative-pivot')]:
  result=dense_schur(m); assert result['status']==status; controls.append({'name':name,'result':result})
 for name,fn,exception in [('unreduced-cancel',lambda:add(F(LIMIT,2),F(-LIMIT,2)),ArithmeticError),('zero-divisor',lambda:div(F(1),F(0)),ArithmeticError),('nondyadic',lambda:export(F(1,3)),ValueError),('overprecision',lambda:export(F(2**53+1)),ValueError)]:
  try: fn()
  except exception: controls.append({'name':name,'refusal':exception.__name__})
  else: raise AssertionError(name)
 clipq={(0,0):F(1),(0,1):F(2),(1,1):F(4)}; direction=[F(2),F(-1)]
 assert quadratic(clipq,direction)==0
 residual=dict(clipq); residual[(1,1)]-=2
 assert quadratic(residual,direction)==-2
 controls.append({'name':'safe-zero-versus-clipped','Q_PSD':'(x+2y)^2','D_zero_residual_curvature':0,'clipped_D':[0,2],'clipped_residual_curvature':-2})
 def support(g,lo,hi,x):
  if not g: return F(0)
  endpoint=lo if g>0 else hi
  return None if endpoint is None else mul(g,add(endpoint,-x))
 for args,expected in [((F(2),F(-3),F(5),F(1)),F(-8)),((F(-2),F(-3),F(5),F(1)),F(-8)),((F(0),None,None,F(1)),F(0)),((F(2),None,F(5),F(1)),None),((F(-2),F(-3),None,F(1)),None),((F(2),F(-3),None,F(1)),F(-8)),((F(-2),None,F(5),F(1)),F(-8))]: assert support(*args)==expected
 controls.append({'name':'linear-box-support','finite_infinite_zero_slope_cases':7,'infinity_representation':'None means minus infinity result or missing bound, according to position'})
 ready=read(C/'ready.json'); assert ready['decision']=='DEFER' and ready['ready_for_code'] is False and ready['production_seed'] is None
 assert all(ready[k] is False for k in ['native_admission_qualified','native_consumer_qualified','numerical_global_consumer_qualified','native_cost_qualified','performance_qualified','practical_baseline_ready','DATA_or_activation_qualified'])
 out={'status':'PASS','scope':'new PSD diagnostic; unchanged prior decoding and DD contracts reused','source_count':33,'cross_indefinite':26,'diagonal_not_PSD':7,'cross_principal_minors_checked':sum(len(r['all_negative_cross_principal_minors']) for r in results),'original_and_alternate_witnesses':66,'AST_point_evaluations':165,'counters':COUNTS,'sources':results,'selection_and_history':{'selected':40,'population':124,'unexamined':84,'historical_losses':36,'decoded':39,'refused_records_unchanged':7,'no_raw_redecode':True},'author_cost_sums_checked':sums,'max_certificate_modeled_entries':max_certificate_entries,'original_boxes_in_range':sum(r['original_box_in_range'] for r in results),'abstract_controls':controls,'historical_programs_executed':0,'native_calls_builds_new_corpus_screens':0}
 with (OUT/'independent-results.json').open('x') as f: json.dump(out,f,indent=2); f.write('\n')
 print(json.dumps({k:v for k,v in out.items() if k not in ['sources','abstract_controls']}))
if __name__=='__main__': main()
