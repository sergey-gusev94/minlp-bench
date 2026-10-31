from pathlib import Path
import csv,json,math,collections,hashlib,subprocess,io,contextlib,datetime
D=Path(__file__).parent; F=D/'frozen'
H='255831890a6a446257916e8f9e2df039976a9456'
refs_path=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
refbytes=refs_path.read_bytes(); assert hashlib.sha256(refbytes).hexdigest()=='0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283'
(F/'instancedata.csv').write_bytes(refbytes)
refs={r['name']:r for r in csv.DictReader(io.StringIO(refbytes.decode()),delimiter=';')}
for name in ('bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/discopt-constraints.txt','solvers/toolchain.env','sets/full.txt','data/minlplib.sha256','PROTOCOL.md','.github/workflows/bench.yml'):
 p=F/'harness'/name; p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(subprocess.check_output(['git','show',H+':'+name]))
raw=[json.loads(l) for l in (F/'results.jsonl').read_text().splitlines()]
rows=list(csv.DictReader((F/'instances.csv').open())); by={(r['name'],r['arm']):r for r in raw}; names=sorted(r['instance'] for r in rows)
assert len(raw)==len(by)==3218 and len(names)==len(set(names))==1609
assert set(names)==set(n.strip() for n in (F/'harness/sets/full.txt').read_text().splitlines() if n.strip() and not n.startswith('#'))
def num(x):
 try: v=float(x);return v if math.isfinite(v) else None
 except (TypeError,ValueError):return None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def classify(r,ref):
 s=-1 if ref.get('objsense')=='max' else 1;pb=num(ref.get('primalbound'));db=num(ref.get('dualbound'));o=num(r.get('objective'));b=num(r.get('bound'));st=r.get('status');k=r.get('killed',False)
 try: inf=s*float(ref.get('dualbound'))==math.inf
 except (ValueError,TypeError):inf=False
 if st=='error' or (st is None and not k):return 'error'
 if (st=='infeasible' and pb is not None) or (inf and o is not None) or (pb is not None and b is not None and s*b>s*pb+tol(pb)) or (db is not None and o is not None and s*o<s*db-tol(db)):return 'wrong'
 if st=='optimal':
  if pb is None:return 'limit' if k else 'unverified'
  if o is None or s*o>s*pb+tol(pb):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if inf else 'unverified'
 return 'limit'
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def direction(a,b):
 if a is None or b is None:return 'missing' if a is b else 'better' if a is None else 'worse'
 return 'better' if b<a-tol(a) else 'worse' if b>a+tol(a) else 'same'
def sgm(vals):return math.expm1(math.fsum(math.log1p(v) for v in vals)/len(vals))
finished={'solved','unverified'}; mismatches=[];derived=[]
for row in rows:
 n=row['instance'];ref=refs[n];s=-1 if ref.get('objsense')=='max' else 1; rr={'name':n,'sense':ref.get('objsense'),'reference_primal':num(ref.get('primalbound')),'reference_dual':num(ref.get('dualbound'))}
 for k,key in [('ref_primal','primalbound'),('ref_dual','dualbound')]:
  if row[k]!=ref.get(key):mismatches.append([n,k,row[k],ref.get(key)])
 for a in ('base','cand'):
  r=by[n,a];cl=classify(r,ref);g=gap(num(r['objective']),num(r['bound']))
  rr[a]={**r,'class':cl,'final_gap':g,'primal_gap':gap(s*num(r['objective']) if num(r['objective']) is not None else None,s*num(ref['primalbound']) if num(ref['primalbound']) is not None else None),'dual_gap':gap(s*num(r['bound']) if num(r['bound']) is not None else None,s*num(ref['primalbound']) if num(ref['primalbound']) is not None else None)}
  expected={'class':cl,'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'gap':round(g,6) if cl=='limit' else None,'nodes':r['nodes']}
  for k,v in expected.items():
   if row[a+'_'+k]!=('' if v is None else str(v)):mismatches.append([n,a,k,row[a+'_'+k],v])
 def signed(a,k,neg=False):
  v=num(rr[a][k]);return None if v is None else v*s*(-1 if neg else 1)
 rr['incumbent_direction']=direction(signed('base','objective'),signed('cand','objective'))
 rr['bound_direction']=direction(signed('base','bound',True),signed('cand','bound',True))
 rr['gap_direction']=direction(rr['base']['final_gap'],rr['cand']['final_gap'])
 rr['wall_delta']=rr['cand']['wall']-rr['base']['wall'];rr['node_delta']=None if rr['base']['nodes'] is None or rr['cand']['nodes'] is None else rr['cand']['nodes']-rr['base']['nodes']
 derived.append(rr)
assert not mismatches,mismatches[:10]
def metrics(ds,rounded=False):
 def wall(r,a):return round(r[a]['wall'],2) if rounded else r[a]['wall']
 both=[r for r in ds if all(r[a]['class'] in finished for a in ('base','cand'))];ss={a:sgm([wall(r,a) if r[a]['class'] in finished else 60 for r in ds]) for a in ('base','cand')};bs={a:sgm([wall(r,a) for r in both]) for a in ('base','cand')}
 return {'instances':len(ds),'classes':{a:dict(collections.Counter(r[a]['class'] for r in ds)) for a in ('base','cand')},'sgm':ss,'ratio':ss['cand']/ss['base'],'both_finished':len(both),'both_sgm':bs,'both_ratio':bs['cand']/bs['base'],'gained':[r['name'] for r in ds if r['base']['class'] not in finished and r['cand']['class'] in finished],'lost':[r['name'] for r in ds if r['base']['class'] in finished and r['cand']['class'] not in finished]}
lim=[r for r in derived if r['base']['class']==r['cand']['class']=='limit'];known=[r for r in lim if r['reference_primal'] is not None]
limits={'instances':len(lim),'with_reference':len(known),'incumbents':[sum(r[a]['objective'] is not None for r in lim) for a in ('base','cand')],**{k:[sum(r[a][k] for r in (lim if k=='final_gap' else known))/len(lim if k=='final_gap' else known) for a in ('base','cand')] for k in ('final_gap','primal_gap','dual_gap')},**{k:dict(collections.Counter(r[k] for r in lim)) for k in ('incumbent_direction','bound_direction','gap_direction')}}
report={'independent_before_author_analysis_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'classification_tolerance':{'absolute':1e-6,'relative':1e-4},'raw_records':len(raw),'unique_pairs':len(by),'csv_rows':len(rows),'csv_mismatches':mismatches,'raw':metrics(derived),'rounded_csv':metrics(derived,True),'limits':limits,'raw_statuses':{a:dict(collections.Counter(str(r[a]['status']) for r in derived)) for a in ('base','cand')},'raw_return_codes':{a:dict(collections.Counter(str(r[a]['rc']) for r in derived)) for a in ('base','cand')},'killed':{a:[r['name'] for r in derived if r[a]['killed']] for a in ('base','cand')},'unverified':[r['name'] for r in derived if any(r[a]['class']=='unverified' for a in ('base','cand'))],'strict_slowdowns_raw':[r['name'] for r in derived if r['cand']['wall']>2*r['base']['wall'] and r['wall_delta']>5],'uncapped_gt5_increases':[r['name'] for r in derived if r['wall_delta']>5],'missing_worker_fields':{a:dict(collections.Counter(k for r in derived for k in ('discopt_version','milp_concurrent_cross','load_time','solver_time') if k not in r[a])) for a in ('base','cand')},'null_cpu':{a:sum(r[a]['cpu'] is None for r in derived) for a in ('base','cand')},'output_tails':[{'name':r['name'],'arm':a,'tail':r[a]['output_tail']} for r in derived for a in ('base','cand') if 'output_tail' in r[a]],'limit_direction_union':sum(any(r[k] in ('better','worse') for k in ('incumbent_direction','bound_direction','gap_direction')) for r in lim),'limit_any_adverse':sum(any(r[k]=='worse' for k in ('incumbent_direction','bound_direction','gap_direction')) for r in lim)}
(D/'independent-derivation.json').write_text(json.dumps(report,indent=2)+'\n');(D/'all-paired-derived.json').write_text(json.dumps(derived,indent=2)+'\n')
# Replay only reporting; no solver/native invocation.
ns={'__name__':'review_measured_harness','__file__':str(F/'harness/bench.py')};exec(compile((F/'harness/bench.py').read_bytes(),str(F/'harness/bench.py'),'exec'),ns)
ns['reference']=lambda:refs
replay=D/'harness-replay';replay.mkdir()
for n in ('run.json','results.jsonl'):(replay/n).write_bytes((F/n).read_bytes())
with contextlib.redirect_stdout(io.StringIO()):ns['report'](replay)
checks={n:(replay/n).read_bytes()==(F/n).read_bytes() for n in ('summary.json','instances.csv','report.md')}
assert all(checks.values()),checks
(D/'harness-replay-check.json').write_text(json.dumps({'harness_commit':H,'exact_byte_equality':checks},indent=2)+'\n')
print(json.dumps(report,indent=2))
