import csv, json, math, hashlib, pathlib, collections, shutil, importlib.util, contextlib, io

O=pathlib.Path(__file__).resolve().parent
F=O/'frozen'
R=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/benchmark-41036228871/intake/reference/instancedata.csv')
rb=R.read_bytes(); assert hashlib.sha256(rb).hexdigest()=='0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283'
(F/'instancedata.csv').write_bytes(rb)
ref={r['name']:r for r in csv.DictReader(io.StringIO(rb.decode()),delimiter=';')}
rows=list(csv.DictReader((F/'instances.csv').open()))
lines=(F/'results.jsonl').read_text().splitlines(); raw=[json.loads(s) for s in lines]
P={(r['name'],r['arm']):r for r in raw}; names=sorted(r['instance'] for r in rows)
assert len(raw)==len(P)==3218 and len(names)==len(set(names))==1609
assert set(names)==set(s for s in (F/'harness/sets/full.txt').read_text().splitlines() if s and not s.startswith('#'))
assert set(P)=={(n,a) for n in names for a in ('base','cand')}
def val(x):
 try: v=float(x); return v if math.isfinite(v) else None
 except (ValueError,TypeError): return None
def tol(x): return 1e-6+1e-4*max(1,abs(x))
def sense(n,x):
 v=val(x); return v if v is None or ref[n]['objsense']!='max' else -v
def classify(r):
 n=r['name']; rr=ref[n]; s=-1 if rr['objsense']=='max' else 1
 st=r['status']; killed=r['killed']; pb=val(rr['primalbound']); db=val(rr['dualbound']); obj=val(r['objective']); bd=val(r['bound'])
 if st=='error' or (st is None and not killed): return 'error'
 try: infeas=s*float(rr['dualbound'])==math.inf
 except (ValueError,TypeError): infeas=False
 if st=='infeasible' and pb is not None: return 'wrong'
 if infeas and obj is not None: return 'wrong'
 if pb is not None and bd is not None and s*bd>s*pb+tol(pb): return 'wrong'
 if db is not None and obj is not None and s*obj<s*db-tol(db): return 'wrong'
 if st=='optimal':
  if pb is None: return 'limit' if killed else 'unverified'
  if obj is None or s*obj>s*pb+tol(pb): return 'wrong'
  return 'limit' if killed else 'solved'
 if st=='infeasible': return 'limit' if killed else 'solved' if infeas else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None: return 1.
 if abs(a-b)<=tol(b): return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def cmp(b,c):
 if b is None or c is None: return (b is None)-(c is None)
 return 1 if c<b-tol(b) else -1 if c>b+tol(b) else 0
def neg(v): return None if v is None else -v
def label(b,c):
 return 'missing_both' if b is None and c is None else {1:'better',-1:'worse',0:'same'}[cmp(b,c)]
def sgm(xs): return math.expm1(math.fsum(math.log1p(x) for x in xs)/len(xs)) if xs else None
classes={k:classify(r) for k,r in P.items()}; finished={'solved','unverified'}
audit=[]; differences=[]
for row in rows:
 n=row['instance']; b=P[n,'base']; c=P[n,'cand']; rr=ref[n]
 assert row['ref_primal']==rr['primalbound'] and row['ref_dual']==rr['dualbound']
 for a,r in [('base',b),('cand',c)]:
  expected={'class':classes[n,a],'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'nodes':r['nodes'],'gap':round(gap(val(r['objective']),val(r['bound'])),6) if classes[n,a]=='limit' else None}
  for k,v in expected.items():
   got=row[a+'_'+k]; ev='' if v is None else str(v)
   if got!=ev: differences.append({'name':n,'field':a+'_'+k,'expected':ev,'actual':got})
 obj=[sense(n,r['objective']) for r in (b,c)]; bd=[sense(n,r['bound']) for r in (b,c)]
 gs=[gap(x,y) for x,y in zip(obj,bd)]; pref=sense(n,rr['primalbound'])
 item={'name':n,'reference_sense':rr['objsense'],'reference_primal':pref,'base':b,'cand':c,'classes':[classes[n,'base'],classes[n,'cand']],'incumbent':label(*obj),'bound':label(*map(neg,bd)),'final_gap':label(*gs),'gaps':gs,'primal_gaps':[gap(v,pref) for v in obj],'dual_gaps':[gap(v,pref) for v in bd],'base_objective_present':obj[0] is not None,'cand_objective_present':obj[1] is not None,'uncapped_delta_seconds':c['wall']-b['wall'],'strict_slowdown':c['wall']>2*b['wall'] and c['wall']-b['wall']>5,'uncapped_over5_increase':c['wall']-b['wall']>5,'node_delta':None if b['nodes'] is None or c['nodes'] is None else c['nodes']-b['nodes']}
 audit.append(item)
assert not differences,differences
def metrics(ns):
 ns=set(ns); ar=[r for r in audit if r['name'] in ns]
 both=[r for r in ar if set(r['classes'])<=finished]
 lim=[r for r in ar if r['classes']==['limit','limit']]
 known=[r for r in lim if r['reference_primal'] is not None]
 sg=[sgm([r[a]['wall'] if classes[r['name'],a] in finished else 60 for r in ar]) for a in ('base','cand')]
 csv_sg=[sgm([float(row[a+'_time']) if classes[row['instance'],a] in finished else 60 for row in rows if row['instance'] in ns]) for a in ('base','cand')]
 bothsg=[sgm([r[a]['wall'] for r in both]) for a in ('base','cand')]
 gained=[r['name'] for r in ar if r['classes'][0] not in finished and r['classes'][1] in finished]
 lost=[r['name'] for r in ar if r['classes'][0] in finished and r['classes'][1] not in finished]
 quality={k:dict(collections.Counter(r[k] for r in lim)) for k in ('incumbent','bound','final_gap')}
 quality['missing_incumbent_lost']=[r['name'] for r in lim if r['base_objective_present'] and not r['cand_objective_present']]
 quality['missing_incumbent_gained']=[r['name'] for r in lim if not r['base_objective_present'] and r['cand_objective_present']]
 quality['incumbent_bound_directional_union']=[r['name'] for r in lim if any(r[k] in ('better','worse') for k in ('incumbent','bound'))]
 quality['incumbent_bound_adverse_union']=[r['name'] for r in lim if any(r[k]=='worse' for k in ('incumbent','bound'))]
 quality['including_gap_directional_union']=[r['name'] for r in lim if any(r[k] in ('better','worse') for k in ('incumbent','bound','final_gap'))]
 quality['including_gap_adverse_union']=[r['name'] for r in lim if any(r[k]=='worse' for k in ('incumbent','bound','final_gap'))]
 return {'n':len(ar),'classes':{a:dict(collections.Counter(classes[n,a] for n in ns)) for a in ('base','cand')},'raw_sgm':sg,'raw_ratio':sg[1]/sg[0],'csv_sgm':csv_sg,'csv_ratio':csv_sg[1]/csv_sg[0],'both_finished':len(both),'both_raw_sgm':bothsg,'both_raw_ratio':bothsg[1]/bothsg[0] if bothsg[0] else None,'gained':gained,'lost':lost,'both_limit':len(lim),'with_reference':len(known),'incumbents':[sum(r[a+'_objective_present'] for r in lim) for a in ('base','cand')],'mean_final_gap':[sum(r['gaps'][i] for r in lim)/len(lim) for i in (0,1)],'mean_primal_gap':[sum(r['primal_gaps'][i] for r in known)/len(known) for i in (0,1)],'mean_dual_gap':[sum(r['dual_gaps'][i] for r in known)/len(known) for i in (0,1)],'quality':quality,'strict_slowdowns':[r['name'] for r in ar if r['strict_slowdown']],'uncapped_over5_increases':[r['name'] for r in ar if r['uncapped_over5_increase']]}
M=metrics(names)
(O/'independent-all1609.json').write_text(json.dumps(audit,indent=2)+'\n')
(O/'independent-full-metrics.json').write_text(json.dumps(M,indent=2)+'\n')
resource={'statuses':{a:dict(collections.Counter(str(P[n,a]['status']) for n in names)) for a in ('base','cand')},'return_codes':{a:dict(collections.Counter(P[n,a]['rc'] for n in names)) for a in ('base','cand')},'killed':{a:[P[n,a] for n in names if P[n,a]['killed']] for a in ('base','cand')},'missing_fields':{a:{k:sum(k not in P[n,a] for n in names) for k in ['solver_time','load_time','discopt_version','milp_concurrent_cross']} for a in ('base','cand')},'null_cpu':sum(r['cpu'] is None for r in raw),'RSS_observed':any(any('rss' in k.lower() for k in r) for r in raw),'raw_CSV_differences':differences,'finished_above60':{a:[P[n,a] for n in names if classes[n,a] in finished and P[n,a]['wall']>60] for a in ('base','cand')}}
(O/'independent-resources.json').write_text(json.dumps(resource,indent=2)+'\n')
# Replay only the immutable reporting function, with the pinned reference and isolated output.
spec=importlib.util.spec_from_file_location('measured_harness',F/'harness/bench.py'); h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
assert all(h.classify(r,ref[r['name']])==classes[r['name'],r['arm']] for r in raw)
replay=O/'harness-replay';replay.mkdir(exist_ok=True)
for name in ('run.json','results.jsonl'): shutil.copyfile(F/name,replay/name)
h.reference=lambda:ref
with contextlib.redirect_stdout(io.StringIO()): h.report(replay)
match={name:(F/name).read_bytes()==(replay/name).read_bytes() for name in ('summary.json','instances.csv','report.md')};assert all(match.values()),match
(O/'independent-derivation-receipt.json').write_text(json.dumps({'stage':'completed before author analysis or intake claims were read','raw_records':len(raw),'pairs':len(names),'reference_sha256':hashlib.sha256(rb).hexdigest(),'all_classes_independently_match_measured_harness':True,'raw_csv_differences':differences,'harness_report_byte_matches':match},indent=2)+'\n')
print(json.dumps({k:v for k,v in M.items() if k!='quality'},indent=2)); print('quality',{k:len(v) if isinstance(v,list) else v for k,v in M['quality'].items()}); print('resources',{k:v for k,v in resource.items() if k not in ('killed','finished_above60')})
