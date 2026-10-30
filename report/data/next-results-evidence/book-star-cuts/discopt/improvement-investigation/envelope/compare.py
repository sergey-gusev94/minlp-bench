"""Standalone cached Discopt arithmetic comparison. Never imports a solver.

Production samples and accepted exact envelopes use the same authenticated
source maps, form menu, filtered positive literal list, ordering, fixed-reprice
and export boundaries. Timing is local diagnostic arithmetic only.
"""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from fractions import Fraction as F
from functools import cmp_to_key
from time import perf_counter
import ast,hashlib,importlib.util,json,math,subprocess
import diagnostic as dg
import validate as oracle
P=Path(__file__).resolve().parent
SOURCE=P.parent/'source'
OLD=P.parent.parent/'release-87540072'
SPEC=importlib.util.spec_from_file_location('frozen_book',SOURCE/'python/discopt/_relax/book_cuts.py')
book=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(book)

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(name,x):(P/name).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def qv(x):
 if not math.isfinite(x):raise ValueError('nonfinite capture')
 return F(x)
def evalrow(row,pt):return sum((v*(1 if k==-1 else pt[k]) for k,v in row.items()),F(0))
def add(out,k,v):out[k]=out.get(k,F(0))+v

def authenticate():
 capture=OLD/'diagnostic-points/nvs13-default.json';rec=json.loads(capture.read_text());call=rec['calls'][0];s=call['spec_and_options'];obs=call['observations'][0]
 assert rec['frozen_base_sha']=='8740242d1688072bd9b444cc106a5b2370ccad86'
 assert rec['kwargs']=={'threads':1,'deterministic':True,'max_nodes':1,'time_limit':600}
 assert rec['env']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0'} and 'book_cut_callback' not in s
 assert s['cut_rounds_root']==30 and s['cut_rounds_node']==3
 source_bind=json.loads((OLD/'source-audit/baseline-source-binding.json').read_text())
 for path,h in rec['files'].items():
  if path.endswith('solver.py'):assert h==source_bind['critical_source_sha256']['python/discopt/solver.py']
  elif path.endswith('spatial_producer.py'):assert h==source_bind['critical_source_sha256']['python/discopt/_relax/spatial_producer.py']
 for rel in ['python/discopt/solver.py','python/discopt/_relax/spatial_producer.py','crates/discopt-core/src/bnb/spatial_tree.rs','crates/discopt-python/src/spatial_bindings.rs']:
  raw=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',rec['frozen_base_sha']+':'+rel]);assert hashlib.sha256(raw).hexdigest()==source_bind['critical_source_sha256'][rel]
 assert s['n_orig']==5 and s['n_cols']==20 and len(obs['x'])==154
 assert len(obs['x'])>=s['n_cols'];point=list(map(qv,obs['x'][:s['n_cols']]))
 fixture=ast.parse((SOURCE/'python/tests/test_book_cuts.py').read_text())
 saved=next(ast.literal_eval(n.value) for n in fixture.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='POINT' for t in n.targets))
 assert saved==obs['x'][:s['n_cols']]
 audit=json.loads((OLD/'source-audit/audit-receipt.json').read_text())
 no_primal=[]
 for name in ['nvs13-default.json','nvs17-default.json']:
  p=OLD/'source-audit'/name;assert sha(p)==audit['files'][name];r=json.loads(p.read_text());assert all('x' not in o for c in r['calls'] for o in c['observations']);no_primal.append({'file':str(p),'sha256':sha(p),'usable_actual_point':False})
 assert sha(Path('/home/sgusev/minlp-bench-data/minlplib/nl/nvs13.nl'))==rec['nl_sha256']
 report={'capture':str(capture),'capture_sha256':sha(capture),'capture_script_sha256':sha(OLD/'diagnostic-points/capture_default.py'),'production_POINT_equal':True,'structural_columns':20,'observer_x_columns':154,'observer_matrix_m':obs['m'],'observer_matrix_n':obs['n'],'matrix_includes_separated_cuts':False,'stage':'actual final baseline node.x after 30 ordinary convex-cut rounds; no book callback in captured solve','baseline_python_sources_verified_by_git':True,'observer_binary_sha256':next(v for k,v in rec['files'].items() if k.endswith('.so')),'observer_binary_role':'separately hashed read-only diagnostic extension, not pristine baseline','diagnostic_build_source_receipt_limit':'capture self-records added observer x; no independent saved build manifest linking complete observer-only Rust source to this binary located. Stage corroborated by production POINT and immutable call ordering; do not claim fresh build authentication.','exact_option':'DISCOPT_BOOK_CUTS=1 is proposed replay option only; absent during capture','kwargs':rec['kwargs'],'env':rec['env'],'unusable_actual_point_captures':no_primal,'original_bounds':list(zip(s['global_lo'][:5],s['global_hi'][:5])),'input_nl_sha256':rec['nl_sha256']}
 dump('query-authentication.json',report)
 return s,point

def adapter(s,point):
 n,nc=s['n_orig'],s['n_cols'];assert 5<=n<=32 and nc<=1024
 lo,hi=map(lambda a:list(map(qv,a[:n])),(s['global_lo'],s['global_hi']))
 sq={};ed={};outputs=s['term_out']+s['blf_w'];assert len(outputs)==len(set(outputs)) and len(outputs)<=1024
 for kind,i,col,power in zip(s['term_kind'],s['term_i'],s['term_out'],s['term_p']):
  assert n<=col<nc
  if kind==1 and power==2:assert i not in sq;sq[i]=col
 for z,col in enumerate(s['blf_w']):
  aa,ab=s['blf_a_ptr'][z:z+2];ba,bb=s['blf_b_ptr'][z:z+2]
  assert ab-aa==bb-ba==1
  assert s['blf_a_coeffs'][aa]==s['blf_b_coeffs'][ba]==1
  assert s['blf_a_const'][z]==s['blf_b_const'][z]==0
  i,j=s['blf_a_cols'][aa],s['blf_b_cols'][ba];assert i!=j and 0<=i<n and 0<=j<n
  key=tuple(sorted((i,j)));assert key not in ed;ed[key]=col
 means={i:(point[i]-lo[i])/(hi[i]-lo[i]) for i in sq if lo[i]<hi[i]}
 seconds={i:(point[sq[i]]-2*lo[i]*point[i]+lo[i]*lo[i])/(hi[i]-lo[i])**2 for i in means}
 products={(i,j):(point[col]-lo[i]*point[j]-lo[j]*point[i]+lo[i]*lo[j])/((hi[i]-lo[i])*(hi[j]-lo[j])) for (i,j),col in ed.items()}
 ranges={i:(lo[i],hi[i]) for i in means}
 for i in means:ranges[sq[i]]=(F(0) if lo[i]<=0<=hi[i] else min(lo[i]**2,hi[i]**2),max(lo[i]**2,hi[i]**2))
 for (i,j),col in ed.items():v=[a*b for a in (lo[i],hi[i]) for b in (lo[j],hi[j])];ranges[col]=(min(v),max(v))
 centers=[]
 for center in sorted(means):
  leaves=[i for i in sorted(means) if i!=center and tuple(sorted((i,center))) in ed]
  if len(leaves)<4:continue
  if all(s['integrality'][i] and lo[i]==0 and hi[i]==1 for i in [center]+leaves):continue
  centers.append((center,leaves[:16]))
 return lo,hi,sq,ed,ranges,centers,means,seconds,products

def physical(row,center,leaves,ctx):
 lo,hi,sq,ed,*_=ctx;out={}
 add(out,-1,row.get('constant',0))
 for key,v in row.items():
  if key=='constant' or not v:continue
  if key in ('p','u'):i=center;kind=key
  else:i=leaves[int(key[1:])];kind=key[0]
  l,w=lo[i],hi[i]-lo[i]
  if kind in ('p','m'):add(out,i,v/w);add(out,-1,-v*l/w)
  elif kind in ('u','Q'):add(out,sq[i],v/w**2);add(out,i,-2*v*l/w**2);add(out,-1,v*l*l/w**2)
  elif kind=='V':
   lc,wc=lo[center],hi[center]-lo[center];den=w*wc
   add(out,ed[tuple(sorted((center,i)))],v/den);add(out,i,-v*lc/den);add(out,center,-v*l/den);add(out,-1,v*lc*l/den)
  else:raise AssertionError(key)
 return {k:v for k,v in out.items() if v}

def independent_export_check(exact,exported,point,ranges,square_cols):
 if exported is None:return None
 scale=max(abs(z) for z in exact.values());norm={k:v/scale for k,v in exact.items()}
 cols,coefs,rhs=exported
 actual={k:-F(a) for k,a in zip(cols,coefs)};floating_rhs=-F(rhs)
 assert all(actual.get(k,0)>=0 for k in square_cols)
 # Every coefficient-error term is bounded on the graph; positive squares
 # then extend this valid graph inequality to the upward epigraph rays.
 delta=sum(min((actual[k]-norm[k])*a,(actual[k]-norm[k])*b) for k,(a,b) in ranges.items() if k in actual)
 target=-norm.get(-1,F(0))+delta
 assert floating_rhs<=target
 reserve=floating_rhs-sum(a*point[k] for k,a in actual.items())
 activity=1+sum(abs(a*point[k]) for k,a in actual.items())
 assert reserve>F(1,100000)*activity
 return reserve/activity

def winners(roles,lits):
 diagrams=[dg.envelope(dg.Line(e*l.A-f*l.V,-e*l.A,l.Q,l) for l in lits) for d,e,f in roles]
 events=[(x,j,line) for j,diagram in enumerate(diagrams) for x,line in diagram]
 events.sort(key=cmp_to_key(lambda x,y:x[0].cmp(y[0])))
 active=[a[0][1] for a in diagrams];i=0;seen=set();out=[]
 while i<len(events):
  dg.checkpoint();x=events[i][0]
  while i<len(events) and events[i][0].cmp(x)==0:_,j,line=events[i];active[j]=line;i+=1
  key=tuple(line.identity() for line in active)
  if key not in seen:out.append(tuple(line.literal for line in active));seen.add(key)
 return out

def run(method,s,point,cap=256,seconds=1):
 started=perf_counter();stop=started+seconds;ctx=adapter(s,point);lo,hi,sq,ed,ranges,centers,means,second,products=ctx
 attempts=0;records=[];retained={};families=0;status='COMPLETE';budget=dg.Budget(seconds=seconds,checkpoints=2000000,bits=4096);dg.BUDGET=budget
 best_min=None
 try:
  for center,leaves in centers[:8]:
   for flip in (False,True):
    for constant in (False,True):
     query=dg.Query(means[center],second[center],tuple((means[i],second[i],products[tuple(sorted((i,center)))]) for i in leaves),constant)
     target=query.center_flip() if flip else query
     lits=[l for l in target.literals(True) if l.Q>0]
     if not lits:continue
     for bands in book.BANDS:
      (a,b,c),roles=book._form(bands);form=dg.Book(a,b,c,roles)
      if perf_counter()>=stop:raise dg.Limit('shared soft wall cap')
      if method=='sampled':
       aa=[];seen=set()
       for x in book.SAMPLES:
        ass=tuple(max(range(len(lits)),key=lambda k:max(F(0),-e*(1-x)*lits[k].A-f*x*lits[k].V)**2/(d*lits[k].Q)) for d,e,f in roles)
        if ass not in seen:aa.append(tuple(lits[k] for k in ass));seen.add(ass)
      else:aa=winners(roles,lits)
      families+=1
      for ass in aa:
       if attempts>=cap:raise dg.Limit('shared fixed repricing cap')
       if perf_counter()>=stop:raise dg.Limit('shared soft wall cap')
       attempts+=1
       # Use production exact repricing as proposal, then independent all-scale
       # oracle (separate implementation) for every proposed embedding.
       literals=[(F(0),F(0),F(1))]+[(l.A,l.V,l.Q) for l in ass if l is not None]
       idx=[];j=1
       for l in ass:
        if l is None:idx.append(0)
        else:idx.append(j);j+=1
       hp=dg.hub_poly(form,target);hub=(hp[2],hp[1],hp[0]);scales=book._reprice(hub,roles,literals,idx)
       independent=[None if l is None else (l.index,l.complement,l.A,l.V,l.Q) for l in ass]
       value,x,gamma=oracle.fixed_min(form,query,independent,flip)
       assert (scales is not None)==(value<0)
       if scales is not None:assert scales==(1-x,x,gamma)
       best_min=value if best_min is None else min(value,best_min)
       r={'center':center,'flip':flip,'constant':constant,'bands':bands,'assignment':[None if l is None else [leaves[l.index],l.complement] for l in ass],'minimum':str(value),'support':0,'exported':False}
       if scales:
        cut=dg.Cut(*scales[:2],ass,scales[2],flip,constant)
        assert oracle.check_cut(form,query,cut)==value
        normalized=cut.row(form);exact=physical(normalized,center,leaves,ctx);assert evalrow(exact,point)==value
        assert all(exact.get(k,0)>=0 for k in sq.values())
        exported=book._export(exact,point,ranges,set(sq.values()));score=independent_export_check(exact,exported,point,ranges,set(sq.values()))
        r.update(exported=exported is not None,support=len({l.index for l,g in zip(ass,gamma) if l is not None and g>0}),alpha=str(scales[0]),beta=str(scales[1]),gamma=list(map(str,gamma)),physical={str(k):str(v) for k,v in exact.items()})
        if exported is not None:
         r.update(score=str(score),score_float=float(score),export=exported)
         key=(tuple(exported[0]),tuple(exported[1]),exported[2]);retained[key]=r
       records.append(r)
 except (dg.Limit,book._Refuse) as e:status='PARTIAL';reason=str(e)
 finally:dg.BUDGET=None
 elapsed=perf_counter()-started
 keep=sorted(retained.values(),key=lambda r:F(r['score']),reverse=True)[:8]
 return {'method':method,'status':status,'limit_reason':locals().get('reason'),'caps':{'originals':32,'columns_descriptors':1024,'centers':8,'leaves':16,'fixed_repricings':cap,'soft_seconds':str(seconds),'input_and_checked_rational_bits':4096,'envelope_research_checkpoints':2000000},'elapsed_s':elapsed,'families_started':families,'fixed_repricings':attempts,'negative_embeddings':sum(F(r['minimum'])<0 for r in records),'exported_distinct_before_8_row_cap':len(retained),'retained':keep,'best_hub_sum_value':str(best_min),'records':records,'envelope_checkpoints':budget.count,'envelope_max_checked_bits':budget.max_bits,'timing_scope':'includes independent oracle/row/export verification; use kernel-cost.json for discovery-only costs; no solver timing'}

def primary_exceptional(s,point,positive_only=False):
 ctx=adapter(s,point);lo,hi,sq,ed,ranges,centers,means,second,products=ctx;records=[]
 for center,leaves in centers[:8]:
  for constant in (False,True):
   for flip in (False,True):
    query=dg.Query(means[center],second[center],tuple((means[i],second[i],products[tuple(sorted((i,center)))]) for i in leaves),constant)
    for bands in book.BANDS:
     (a,b,c),roles=book._form(bands);form=dg.Book(a,b,c,roles)
     target=query.center_flip() if flip else query
     if positive_only:
      class PositiveTarget:
       p,u,leaves,constant=target.p,target.u,target.leaves,target.constant
       def literals(self,complements):return [l for l in target.literals(complements) if l.Q>0]
      pricing_target=PositiveTarget()
     else:pricing_target=target
     cut=dg.separate(form,pricing_target,True,False)
     if cut is None:records.append({'center':center,'constant':constant,'flip':flip,'bands':bands,'cut':False});continue
     # Core target is already flipped. Rebind cut to original normalization.
     cut=dg.Cut(cut.alpha,cut.beta,cut.assignments,cut.gammas,flip,constant)
     if all(l is None or l.Q>0 for l in cut.assignments):
      ass=[None if l is None else (l.index,l.complement,l.A,l.V,l.Q) for l in cut.assignments]
      minimum,x,gamma=oracle.fixed_min(form,query,ass,flip)
      assert minimum<0
      cut=dg.Cut(1-x,x,cut.assignments,gamma,flip,constant)
     value=oracle.check_cut(form,query,cut);exact=physical(cut.row(form),center,leaves,ctx);assert evalrow(exact,point)==value
     exported=book._export(exact,point,ranges,set(sq.values()));score=independent_export_check(exact,exported,point,ranges,set(sq.values()))
     support={l.index for l,g in zip(cut.assignments,cut.gammas) if l is not None and g>0}
     records.append({'center':center,'constant':constant,'flip':flip,'bands':bands,'cut':True,'value':str(value),'support':len(support),'uses_nonpositive_square':any(l.Q<=0 for l,g in zip(cut.assignments,cut.gammas) if l is not None and g>0),'exported':exported is not None,'score':None if score is None else str(score),'score_float':None if score is None else float(score),'physical':{str(k):str(v) for k,v in exact.items()},'export':exported})
 return records

def kernel_cost(s,point):
 # Same form/leaf families; compare only proposal generation plus production
 # repricing (no independent oracle/row construction in measured interval).
 ctx=adapter(s,point);*_,centers,means,second,products=ctx
 jobs=[]
 for center,leaves in centers[:8]:
  for flip in (False,True):
   for constant in (False,True):
    q=dg.Query(means[center],second[center],tuple((means[i],second[i],products[tuple(sorted((i,center)))]) for i in leaves),constant);q=q.center_flip() if flip else q
    for bands in book.BANDS:jobs.append((q,bands))
 def one(method):
  count=0;negative=0;start=perf_counter()
  for q,bands in jobs:
   (a,b,c),roles=book._form(bands);ls=[l for l in q.literals(True) if l.Q>0]
   form=dg.Book(a,b,c,roles);hp=dg.hub_poly(form,q);hub=(hp[2],hp[1],hp[0])
   if method=='sampled':
    aa=[];seen=set()
    for x in book.SAMPLES:
     ass=tuple(max(range(len(ls)),key=lambda k:max(F(0),-e*(1-x)*ls[k].A-f*x*ls[k].V)**2/(d*ls[k].Q)) for d,e,f in roles)
     if ass not in seen:aa.append(tuple(ls[k] for k in ass));seen.add(ass)
   else:aa=winners(roles,ls)
   for ass in aa:
    literals=[(F(0),F(0),F(1))]+[(l.A,l.V,l.Q) for l in ass if l is not None];idx=[];j=1
    for l in ass:
     if l is None:idx.append(0)
     else:idx.append(j);j+=1
    count+=1;negative+=book._reprice(hub,roles,literals,idx) is not None
  return {'elapsed_s':perf_counter()-start,'families':len(jobs),'fixed_repricings':count,'negative':negative}
 out=[]
 for repeat in range(3):
  methods=('sampled','envelope') if repeat%2==0 else ('envelope','sampled')
  for method in methods:out.append({'method':method,'repeat':repeat,**one(method)})
 return out

def targeted_checks():
 # Fresh narrow checks of adapter limits and normalized winner enumeration.
 checks=[]
 for constant in (False,True):
  for flip in (False,True):
   query=dg.Query(F(3,7),F(2,5),((F(1,3),F(2,5),F(1,9)),(F(3,5),F(2,3),F(1,6))),constant)
   target=query.center_flip() if flip else query
   for bands in book.BANDS:
    (a,b,c),roles=book._form(bands);form=dg.Book(a,b,c,roles);ls=target.literals(True)
    from itertools import product
    min_winner=min(oracle.fixed_min(form,query,[None if l is None else (l.index,l.complement,l.A,l.V,l.Q) for l in aa],flip)[0] for aa in winners(roles,ls))
    expected=min(oracle.fixed_min(form,query,aa,flip)[0] for aa in product([None]+oracle.literals(query,True,flip),repeat=4))
    assert min_winner==expected
    checks.append({'constant':constant,'flip':flip,'bands':bands,'exhaustive_assignments':625,'minimum':str(expected)})
 # Explicit exceptional literals, zero hubs, reflected/opposite repeated roles.
 for constant in (False,True):
  form=dg.Book(*book._form(book.BANDS[0])[0],book._form(book.BANDS[0])[1])
  for q in [dg.Query(F(0),F(0),((F(0),F(0),F(0)),),constant),dg.Query(F(1,2),F(1,4),((F(0),-F(1,10),F(0)),),constant),dg.Query(F(1,2),F(1,4),((F(1,2),F(0),F(0)),),constant)]:
   cut=dg.separate(form,q,True,True)
   expected,_,_=oracle.exhaustive(form,q,True,True);assert (cut is not None)==expected
   if cut:oracle.check_cut(form,q,cut)
 for b in [dg.Budget(seconds=-1),dg.Budget(checkpoints=0),dg.Budget(bits=1)]:
  dg.BUDGET=b
  try:winners(form.roles,dg.Query(F(1,2),F(1,3),((F(1,3),F(1,4),F(1,5)),)).literals(True))
  except dg.Limit:pass
  else:raise AssertionError('missing cap refusal')
  finally:dg.BUDGET=None
 return {'status':'PASS','winner_global_minimum_checks':checks,'ordered_exhaustive_assignments':7500,'exceptional_cases':6,'explicit_cap_refusals':3,'inherited_complete_boundaries':'published validation.json (288 configurations/26000 assignments) and envelope-validation.json authenticated byte-for-byte; this task does not rerun certificate or broad validation'}

def main():
 s,point=authenticate();dump('targeted-checks.json',targeted_checks())
 results=[]
 # Complete workload first exposes whether 256 is itself limiting. No wall
 # completeness claim; caps remain explicit and bounded.
 for method in ('sampled','envelope'):results.append(run(method,s,point,256,30))
 for method in ('sampled','envelope'):results.append(run(method,s,point,256,1))
 dump('comparison.json',{'scope':'one cached authenticated structural point only; all production finite forms and both hubs/reflections; positive literals only to match production admission','results':results})
 dump('primary-complete-family.json',{'scope':'accepted complete first-negative decision on all literal squares, outside current production positive-square policy; not global normalized efficacy optimization','records':primary_exceptional(s,point)})
 dump('complete-positive-three-form.json',run('envelope',s,point,1024,30))
 original_bands=book.BANDS
 book.BANDS=((1,2,3,4),(1,2,4,5),(1,2,4,6),(1,3,4,6))
 dump('four-form-extension.json',{'scope':'accepted extra form12345; outside production menu; separate discovery diagnosis, no production selection claim','results':[run('sampled',s,point,1024,30),run('envelope',s,point,1024,30)]})
 book.BANDS=original_bands
 dump('first-negative-positive.json',{'scope':'complete first-negative detector restricted to same admitted positive literals, then all-scale independently repriced and unchanged physical export; this does not optimize efficacy','records':primary_exceptional(s,point,True)})
 dump('kernel-cost.json',{'scope':'local pure arithmetic on the same60 retained family jobs, without cap truncation; neither native solver time nor a production replacement benchmark','records':kernel_cost(s,point)})
 print(json.dumps([{'method':r['method'],'seconds':r['caps']['soft_seconds'],'status':r['status'],'repriced':r['fixed_repricings'],'exported':r['exported_distinct_before_8_row_cap'],'elapsed':r['elapsed_s'],'best_score':max((r0['score_float'] for r0 in r['retained']),default=None)} for r in results],indent=2))
if __name__=='__main__':main()
