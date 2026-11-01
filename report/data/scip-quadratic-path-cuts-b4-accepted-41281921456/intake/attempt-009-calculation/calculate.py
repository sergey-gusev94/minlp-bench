"""Fresh stdlib DATA reader. Pinned producers are read as data, never imported."""
from pathlib import Path
import json,csv,math,hashlib,io,collections,re,datetime
A=Path(__file__).parent;O=A.parent;D=O/'attempt-006-safe-extraction/benchmark';I=O/'attempt-008-custody';T=A/'tables';T.mkdir()
def save(n,x):
 p=A/n;p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('x') as f:json.dump(x,f,indent=2,allow_nan=False);f.write('\n')
def jl(n,x):
 with (T/n).open('x') as f:
  for r in x:f.write(json.dumps(r,sort_keys=True,allow_nan=False)+'\n')
def h(b):return hashlib.sha256(b).hexdigest()
def finite(v):
 try:x=float(v)
 except (TypeError,ValueError):return None
 return x if math.isfinite(x) else None
def tol(x):return 1e-6+1e-4*max(1.,abs(x))
def cls(r,f):
 st=r.get('status');k=bool(r.get('killed'));s=-1 if f.get('objsense')=='max' else 1;p=finite(f.get('primalbound'));d=finite(f.get('dualbound'));o=finite(r.get('objective'));b=finite(r.get('bound'))
 if st=='error' or (st is None and not k):return 'error'
 try:inf=s*float(f.get('dualbound'))==math.inf
 except (TypeError,ValueError):inf=False
 if st=='infeasible' and p is not None:return 'wrong'
 if inf and o is not None:return 'wrong'
 if p is not None and b is not None and s*b>s*p+tol(p):return 'wrong'
 if d is not None and o is not None and s*o<s*d-tol(d):return 'wrong'
 if st=='optimal':
  if p is None:return 'limit' if k else 'unverified'
  if o is None or s*o>s*p+tol(p):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if inf else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def direction(b,c):
 if b is None and c is None:return 'missing'
 if b is None:return 'better'
 if c is None:return 'worse'
 return 'better' if c<b-tol(b) else 'worse' if c>b+tol(b) else 'same'
def avg(x):return sum(x)/len(x) if x else None
def sgm(x):return math.exp(sum(math.log(v+1.) for v in x)/len(x))-1. if x else None
def metrics(b,c):
 x,y=avg(b),avg(c);u,v=sgm(b),sgm(c)
 return {'n':len(b),'BASE_mean':x,'CAND_mean':y,'mean_ratio':y/x if x else None,'BASE_SGM':u,'CAND_SGM':v,'SGM_ratio':v/u if u else None}
raw=(D/'results.jsonl').read_bytes();lines=raw.splitlines(keepends=True);records=[json.loads(l) for l in lines];R={};duplicates=[]
for r in records:
 key=(r['name'],r['arm'])
 if key in R:duplicates.append(key)
 R[key]=r
refs={r['name']:r for r in csv.DictReader((I/'self-archive-members/inputs/instancedata.csv').open(),delimiter=';')}
original=list(csv.DictReader((D/'instances.csv').open(newline='')));N=sorted({r['name'] for r in records});Cohort=(I/'prospective.txt').read_text().splitlines();cohort=set(Cohort);classes=['solved','unverified','limit','wrong','error'];arms=['base','cand'];finished={'solved','unverified'};run=json.loads((D/'run.json').read_text());checks={};checks['no_duplicates']=not duplicates
checks['3218_records_1609_pairs']=len(records)==3218 and len(N)==1609 and len(R)==3218 and all((n,a) in R for n in N for a in arms)
full=[l.strip() for l in (O/'attempt-007-inputs/pinned/sets/full.txt').read_text().splitlines() if l.strip() and not l.startswith('#')];checks['full_set']=set(full)==set(N) and len(full)==1609
checks['cohort_295_unique']=len(Cohort)==len(cohort)==295 and cohort<=set(N)
# Original declaration hashes the joined names without final LF (inspect and disclose exact bytes).
census=json.loads((I/'census.json').read_text());cn=[r['name'] for r in census['instances']];checks['cohort_census_order']=cn==Cohort
cohort_hashes={'file_bytes':h((I/'prospective.txt').read_bytes()),'joined_names_no_final_LF':h('\n'.join(Cohort).encode()),'recorded':'eec531a6cc5e783f4cbe8c5f06347928ed0e1919a4d628b3aa1b7e3b160a5e14'}
checks['cohort_recorded_canonicalization']=cohort_hashes['joined_names_no_final_LF']==cohort_hashes['recorded']
classmap={(n,a):cls(R[n,a],refs.get(n,{})) for n in N for a in arms}
def charge(n,a,view='raw'):
 c=classmap[n,a]
 return (R[n,a]['wall'] if view=='raw' else float(CSV[n][a+'_time'])) if c in finished else 60.
cols=list(original[0]);recalc=[];mismatches=[];CSV={r['instance']:r for r in original}
for n in N:
 f=refs.get(n,{});row={'instance':n,'ref_primal':f.get('primalbound'),'ref_dual':f.get('dualbound')}
 for a in arms:
  r=R[n,a];c=classmap[n,a]
  row.update({a+'_class':c,a+'_status':r['status'],a+'_time':round(r['wall'],2),a+'_objective':r['objective'],a+'_bound':r['bound'],a+'_nodes':r['nodes'],a+'_gap':round(gap(finite(r['objective']),finite(r['bound'])),6) if c=='limit' else None})
 recalc.append(row)
buf=io.StringIO(newline='');w=csv.DictWriter(buf,fieldnames=cols);w.writeheader();w.writerows(recalc);outcsv=buf.getvalue().encode();(T/'instances-reconstructed.csv').write_bytes(outcsv)
checks['CSV_byte_exact']=outcsv==(D/'instances.csv').read_bytes()
for row in recalc:
 for k,v in row.items():
  if ('' if v is None else str(v))!=CSV[row['instance']][k]:mismatches.append({'name':row['instance'],'field':k,'expected':v,'actual':CSV[row['instance']][k]})
save('CSV-check.json',{'byte_exact':checks['CSV_byte_exact'],'raw_CRLF_count':(D/'instances.csv').read_bytes().count(b'\r\n'),'reconstructed_sha256':h(outcsv),'mismatches':mismatches})
# Original ownBASE equality, measured fields, ordered lines, reference CSV and genuine object identities.
selfraw=(I/'self/results.jsonl').read_bytes();selfrecords=[json.loads(l) for l in selfraw.splitlines()];B={r['name']:r for r in records if r['arm']=='base'};SB={r['name']:r for r in selfrecords if r['arm']=='base'}
canonical=lambda xs:b''.join((json.dumps(r,sort_keys=True,separators=(',',':'))+'\n').encode() for r in sorted(xs,key=lambda r:r['name']))
basebytes=b''.join(l for l in lines if json.loads(l)['arm']=='base');selfbase=b''.join(l for l in selfraw.splitlines(keepends=True) if json.loads(l)['arm']=='base')
basecols=[k for k in cols if k in ['instance','ref_primal','ref_dual'] or k.startswith('base_')];bb=io.StringIO(newline='');cw=csv.DictWriter(bb,fieldnames=basecols);cw.writeheader();cw.writerows({k:r[k] for k in basecols} for r in original);bcsv=bb.getvalue().encode()
(T/'BASE-original-order.jsonl').write_bytes(basebytes);(T/'BASE-canonical.jsonl').write_bytes(canonical(B.values()));(T/'BASE-reference.csv').write_bytes(bcsv)
checks['BASE_all_objects_equal']=B==SB;checks['BASE_ordered_original_LF_equal']=basebytes==selfbase
for label,b,expected in [('canonical',canonical(B.values()),'836656d868ea40e56ae7ce7eca631372bb0a1f292aa6047b78f525537ef696dc'),('LF',basebytes,'5776632c68f369a912047dd8947fb388078e987c8c87dad82dfe6f63374d43d6'),('referenceCSV',bcsv,'855f2e22737ab8e486e6909c69ab3c770b09b4c66082ed93b796a9288bf4b4a7')]:checks['BASE_'+label+'_golden']=h(b)==expected
selfrun=json.loads((I/'self/run.json').read_text());key={'solver':'scip','sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':{},'instances':N,'time_limit':60.,'workers':24,'memory_mb':16000,'cpus':None,'host':run['host'],'parse':2}
cache_id=h(json.dumps(key,sort_keys=True).encode())[:16];checks['reuse_measured_provenance']=run['base_reused_from']=={'run':selfrun['dir'],'measured':selfrun['finished']}
checks['run_profile']=all(run[k]==v for k,v in {'solver':'scip','set':'full','time_limit':60.,'workers':24,'memory_mb':16000,'cpus':None,'shift':1.,'results_recipe':'ec76801e5129','bench_commit':'255831890a6a446257916e8f9e2df039976a9456'}.items()) and run['arms']['base']['sha']=='b4a481d944097755c652877421d4d40ba043f3fa' and run['arms']['cand']['sha']=='15e2f70100d06a7789e16d08263f157efb90b3d9' and run['arms']['cand']['opts']=={'separating/pathcuts/enabled':'TRUE'} and run['arms']['base']['opts']=={}
checks['freeze_receipt_hash']=h((I/'self/actual-frozen-receipt.json').read_bytes())=='05f5b452a5f33cb6ee781991a3a63f03d562634a9bd0ab0dd185881967d1b681'
save('ownBASE.json',{'checks':{k:v for k,v in checks.items() if 'BASE' in k or 'reuse' in k or 'freeze' in k},'cache_key':key,'cache_id':cache_id,'source':run['base_reused_from'],'count_once':1609,'physical_remote_binary_qualified':False,'remote_cache_read':False,'noise':'One accepted side-by-side self comparison is descriptive only; no between-run noise distribution, significance or cause.'})
# Every original endpoint, status, rc, killed, optional fields, reference sense, tolerances and costs.
pairs=[]
for n in N:
 b,c=R[n,'base'],R[n,'cand'];f=refs.get(n,{});s=-1 if f.get('objsense')=='max' else 1
 def orient(v):v=finite(v);return None if v is None else s*v
 ob,oc=orient(b['objective']),orient(c['objective']);db,dc=orient(b['bound']),orient(c['bound']);ic=direction(ob,oc);bd=direction(None if db is None else -db,None if dc is None else -dc)
 availability=lambda x,y:('missing' if finite(x) is None else 'finite')+'->'+('missing' if finite(y) is None else 'finite')
 p={'name':n,'cohort':n in cohort,'BASE':b,'CAND':c,'reference':f,'sense':f.get('objsense','min'),'BASE_class':classmap[n,'base'],'CAND_class':classmap[n,'cand'],'charged_BASE':charge(n,'base'),'charged_CAND':charge(n,'cand'),'charged_delta':charge(n,'cand')-charge(n,'base'),'wall_delta':c['wall']-b['wall'],'wall_ratio':c['wall']/b['wall'] if b['wall'] else None,'incumbent_change':ic,'bound_change':bd,'incumbent_availability':availability(b['objective'],c['objective']),'bound_availability':availability(b['bound'],c['bound']),'incumbent_BASE_relative_tolerance':tol(ob) if ob is not None else None,'bound_BASE_relative_tolerance':tol(db) if db is not None else None,'changed_raw_fields':[k for k in sorted(set(b)|set(c)) if k!='arm' and (k not in b or k not in c or b[k]!=c[k])]}
 for a,r in [('base',b),('cand',c)]:
  p[a+'_final_gap']=gap(orient(r['objective']),orient(r['bound']))
  for k,field in [('primal_reference_gap','objective'),('dual_reference_primal_gap','bound')]:p[a+'_'+k]=gap(orient(r[field]),orient(f.get('primalbound'))) if finite(f.get('primalbound')) is not None else None
  p[a+'_supplemental_dual_reference_dual_gap']=gap(orient(r['bound']),orient(f.get('dualbound'))) if finite(f.get('dualbound')) is not None else None
 pairs.append(p)
jl('all-pairs.jsonl',pairs);jl('paired-limits.jsonl',[p for p in pairs if p['BASE_class']==p['CAND_class']=='limit']);jl('neither-finished.jsonl',[p for p in pairs if p['BASE_class'] not in finished and p['CAND_class'] not in finished])
for label,pred in [('positive-wall-cost',lambda p:p['wall_delta']>0),('wall-cost-over5s',lambda p:p['wall_delta']>5),('severe-slowdowns',lambda p:p['wall_delta']>5 and p['wall_ratio'] is not None and p['wall_ratio']>2),('charged-cost-over5s',lambda p:p['charged_delta']>5),('exceptions',lambda p:p['BASE_class'] in {'wrong','error'} or p['CAND_class'] in {'wrong','error'} or p['BASE']['killed'] or p['CAND']['killed']),('nonclock-changes',lambda p:any(k not in {'wall','solver_time'} for k in p['changed_raw_fields'])),('status-kill-rc-changes',lambda p:any(k in p['changed_raw_fields'] for k in ['status','killed','rc'])),('quality-adverse-union',lambda p:'worse' in [p['incumbent_change'],p['bound_change']]),('finish-gains',lambda p:p['BASE_class'] not in finished and p['CAND_class'] in finished),('finish-losses',lambda p:p['BASE_class'] in finished and p['CAND_class'] not in finished)]:jl(label+'.jsonl',[p for p in pairs if pred(p)])
summary_views={};quality={}
for group,ns in [('full',N),('cohort',[n for n in N if n in cohort]),('complement',[n for n in N if n not in cohort])]:
 pp=[p for p in pairs if p['name'] in set(ns)];jl(group+'-endpoints.jsonl',pp)
 # Readable complete endpoint table with full precision original tuples linked by JSONL.
 with (T/(group+'-endpoints.md')).open('x') as out:
  out.write('|Instance|BASE/CAND class|Wall seconds BASE/CAND|Nodes BASE/CAND|Incumbent change|Bound change|\n|---|---|---|---|---|---|\n')
  for p in pp:out.write('|'+p['name']+'|'+p['BASE_class']+'/'+p['CAND_class']+'|'+str(p['BASE']['wall'])+'/'+str(p['CAND']['wall'])+'|'+str(p['BASE']['nodes'])+'/'+str(p['CAND']['nodes'])+'|'+p['incumbent_change']+'|'+p['bound_change']+'|\n')
 for view in ['raw','originalCSV']:
  x={};x['n']=len(ns);x['classes']={cl:[sum(classmap[n,a]==cl for n in ns) for a in arms] for cl in classes};x['class_transitions']=dict(collections.Counter(classmap[n,'base']+'->'+classmap[n,'cand'] for n in ns));both=[n for n in ns if all(classmap[n,a] in finished for a in arms)];g=[n for n in ns if classmap[n,'base'] not in finished and classmap[n,'cand'] in finished];l=[n for n in ns if classmap[n,'base'] in finished and classmap[n,'cand'] not in finished];x.update(common_finished=both,gained=g,lost=l)
  x['borderline_gains']=[n for n in g if R[n,'cand']['wall']>55];x['borderline_losses']=[n for n in l if R[n,'base']['wall']>55];x['clear_gains']=[n for n in g if n not in x['borderline_gains']];x['clear_losses']=[n for n in l if n not in x['borderline_losses']]
  wall=lambda n,a:R[n,a]['wall'] if view=='raw' else float(CSV[n][a+'_time'])
  x['all_charged']=metrics([charge(n,'base',view) for n in ns],[charge(n,'cand',view) for n in ns]);x['all_wall']=metrics([wall(n,'base') for n in ns],[wall(n,'cand') for n in ns]);x['common_finished_time']=metrics([wall(n,'base') for n in both],[wall(n,'cand') for n in both]);x['finished_arm_levels']={a:{'n':sum(classmap[n,a] in finished for n in ns),'mean':avg([wall(n,a) for n in ns if classmap[n,a] in finished]),'SGM':sgm([wall(n,a) for n in ns if classmap[n,a] in finished])} for a in arms}
  x['numerical_default_ON_threshold']=bool((len(g)>len(l) and x['all_charged']['SGM_ratio']<=1.01) or (len(g)>=len(l) and (x['all_charged']['SGM_ratio']<=.98 or (group=='full' and summary_views.get('cohort/'+view,{}).get('all_charged',{}).get('SGM_ratio',math.inf)<=.98)) and x['all_charged']['SGM_ratio']<=1.01))
  summary_views[group+'/'+view]=x
 for context,pop in [('all',pp),('paired-limit',[p for p in pp if p['BASE_class']==p['CAND_class']=='limit']),('neither-finished',[p for p in pp if p['BASE_class'] not in finished and p['CAND_class'] not in finished])]:
  q={'n':len(pop),'with_reference_primal':sum(p['base_primal_reference_gap'] is not None for p in pop),'with_reference_dual':sum(p['base_supplemental_dual_reference_dual_gap'] is not None for p in pop)}
  for field in ['incumbent','bound']:
   q[field+'_change']={k:sum(p[field+'_change']==k for p in pop) for k in ['better','worse','same','missing']};q[field+'_availability']=dict(collections.Counter(p[field+'_availability'] for p in pop));q[field+'_adverse_names']=[p['name'] for p in pop if p[field+'_change']=='worse']
  q['adverse_overlap']=[p['name'] for p in pop if p['incumbent_change']==p['bound_change']=='worse'];q['adverse_union']=[p['name'] for p in pop if 'worse' in (p['incumbent_change'],p['bound_change'])]
  for field in ['final_gap','primal_reference_gap','dual_reference_primal_gap','supplemental_dual_reference_dual_gap']:
   q[field]={a:{'n':sum(p[a+'_'+field] is not None for p in pop),'mean':avg([p[a+'_'+field] for p in pop if p[a+'_'+field] is not None])} for a in arms}
  quality[group+'/'+context]=q
save('views.json',summary_views);save('quality.json',quality)
# Original summary reconstructed independently.
f=summary_views['full/raw'];lq=quality['full/paired-limit'];wrong=[n for n in N if any(classmap[n,a]=='wrong' for a in arms)]
summary={'names':len(N),'wrong':wrong,'gained':f['gained'],'lost':f['lost'],'classes':f['classes'],'killed':[sum(R[n,a]['killed'] for n in N) for a in arms],'sgm':[f['all_charged'][k+'_SGM'] for k in ['BASE','CAND']],'limits':{'instances':lq['n'],'with_reference':lq['with_reference_primal'],'incumbents':[sum(finite(R[n,a]['objective']) is not None for n in N if classmap[n,'base']==classmap[n,'cand']=='limit') for a in arms],'final_gap':[lq['final_gap'][a]['mean'] for a in arms],'primal_gap':[lq['primal_reference_gap'][a]['mean'] for a in arms],'dual_gap':[lq['dual_reference_primal_gap'][a]['mean'] for a in arms],'incumbent_change':lq['incumbent_change'],'bound_change':lq['bound_change']}}
checks['summary_all_values_exact']=summary==json.loads((D/'summary.json').read_text());checks['summary_bytes_exact']=json.dumps(summary,indent=1).encode()==(D/'summary.json').read_bytes();save('summary-reconstructed.json',summary)
# All original report data lines reconstructed; fixed narrative is pinned-source-bound separately.
report=(D/'report.md').read_text();expected_rows=[]
for r in recalc:expected_rows.append(f"| {r['instance']} | {r['base_class']} | {r['cand_class']} | {r['base_time']} | {r['cand_time']} | {r['base_objective']} | {r['cand_objective']} |")
checks['report_all_1609_rows_exact']=all(x in report.splitlines() for x in expected_rows)
checks['report_summary_SGM_text']=f"{summary['sgm'][0]:.2f} s → {summary['sgm'][1]:.2f} s, ratio **{summary['sgm'][1]/summary['sgm'][0]:.3f}**" in report
# Workflow candidate progression and complete exported report equality, with original timestamps retained.
log=(O/'attempt-006-safe-extraction/logs/0_bench.txt').read_text(encoding='utf-8-sig');ll=log.splitlines();progress=[];pm=[]
for line in ll:
 m=re.match(r'(\S+) \[(\d+)/(\d+)\] (\S+) (base|cand): (.*?) ([\d.]+)s$',line)
 if m:
  ts,k,total,n,a,st,wall=m.groups();r=R[n,a];v={'UTC_log':ts,'counter':int(k),'total':int(total),'name':n,'arm':a,'status_text':st,'wall_1dp':wall};progress.append(v)
  if st!=str(r['status']) or wall!=f"{r['wall']:.1f}" or a!='cand':pm.append(v)
jl('workflow-progress.jsonl',progress);checks['progress_1609_cand']=len(progress)==1609 and {p['name'] for p in progress}==set(N) and {p['counter'] for p in progress}==set(range(1,1610)) and not pm
stripped=[re.sub(r'^\d{4}-\d\d-\d\dT\S+Z ','',l) for l in ll];start=next(i for i,l in enumerate(stripped) if l.startswith('## scip benchmark:'));export='\n'.join(stripped[start:start+len(report.splitlines())])+'\n';checks['workflow_report_export_byte_exact']=export==report;(T/'workflow-exported-report.md').write_text(export)
checks['catalog_digest']=json.loads((O/'attempt-002-artifact-catalog/body').read_text())['artifacts'][0]['digest']=='sha256:'+h((O/'attempt-005-benchmark-zip/body').read_bytes())
save('chronology.json',{'run_host_naive_started':run['started'],'run_host_naive_finished':run['finished'],'self_cache_measured_naive':run['base_reused_from']['measured'],'API_jobs':json.loads((O/'attempt-003-jobs/body').read_text()),'progress_first':progress[0],'progress_last':progress[-1],'warning':'API completion/artifact timestamps are about one hour later than late step/log stamps. Host run clock is naive during fall-back date; no timezone or fold is inferred. ZIP tuples are naive. Wall seconds use time.monotonic independently.','physical_remote_binary_hash_available':False,'server_build_log_not_in_archive':True,'per_instance_full_outputs_not_in_archive':True})
required={'name','arm','cpu','wall','rc','killed','status','objective','bound','nodes'};field_stats={};missing_required=[]
for i,r in enumerate(records):
 if not required<=set(r):missing_required.append({'line':i+1,'missing':sorted(required-set(r))})
 for k in sorted(set().union(*(set(r) for r in records))):
  c=field_stats.setdefault(k,collections.Counter());v=r.get(k)
  category='absent' if k not in r else 'null' if v is None else 'bool' if isinstance(v,bool) else 'finite_zero' if isinstance(v,(float,int)) and v==0 else 'finite_nonzero' if isinstance(v,(float,int)) and math.isfinite(v) else 'nonfinite' if isinstance(v,(float,int)) else type(v).__name__;c[category]+=1
checks['all_required_fields']=not missing_required
save('fields.json',{'required':sorted(required),'missing_required':missing_required,'field_categories':field_stats,'optional':['solver_time','output_tail'],'status_counts':{a:dict(collections.Counter(str(R[n,a].get('status')) for n in N)) for a in arms},'returncode_counts':{a:dict(collections.Counter(str(R[n,a]['rc']) for n in N)) for a in arms},'tail_present':{a:[n for n in N if 'output_tail' in R[n,a]] for a in arms},'infeasible_solved':{a:[n for n in N if classmap[n,a]=='solved' and R[n,a]['status']=='infeasible'] for a in arms},'reference_missing':[n for n in N if n not in refs]})
checks['exceptions_inherited_classes']=all(classmap[n,'cand']==cls(SB[n],refs.get(n,{})) for n in N if classmap[n,'cand'] in {'wrong','error'})
save('checks.json',{'status':'RECONCILED_UNACCEPTED','checks':checks,'false_checks':[k for k,v in checks.items() if not v],'cohort_hashes':cohort_hashes,'numerical_advice':'OFF: no finish gains and neither full nor cohort charged SGM ratio reaches 0.98. No accuracy/SOURCE/DATA/ROOT certificate issued.','DATA_review':False,'ROOT_judgment':False,'admission':False,'actual_integration':False,'publication':False})
print(json.dumps({'checks':checks,'views':{k:{'n':v['n'],'all_charged':v['all_charged'],'common_finished_time':v['common_finished_time']} for k,v in summary_views.items()},'quality':{k:{z:v[z] for z in ['n','incumbent_change','bound_change']} for k,v in quality.items()}},indent=2))
