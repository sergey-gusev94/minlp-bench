"""New stdlib calculator, re-derived from frozen definitions read as data.
This is preliminary owner calculation, never an independent official DATA vote.
"""
from pathlib import Path
import csv,json,hashlib,math,collections,gzip,shutil,re,datetime,io
O=Path(__file__).resolve().parent; P=O/'inputs'; A=P/'identity/artifact'; R=Path('/home/sgusev/worktrees/minlp-campaign-report'); T=R/'report/data/discopt-onehot-transport-floor/41036228871/packet/intake'
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
source={}
for sub in ['reference','origin40616068911','canonical40616068911']:
 for f in sorted((T/sub).glob('*')):
  if not f.is_file():continue
  q=P/'cache-reference'/sub/f.name;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,q)
  source[str(q.relative_to(P))]={'original':str(f),'sha256':sha(f.read_bytes()),'bytes':f.stat().st_size}
for n in ['input-bindings.json','artifact-intake.json']:
 q=P/'cache-reference'/n;shutil.copyfile(T/n,q);source[str(q.relative_to(P))]={'original':str(T/n),'sha256':sha(q.read_bytes()),'bytes':q.stat().st_size}
refbytes=gzip.decompress((P/'cache-reference/reference/instancedata.csv.gz').read_bytes())
(P/'cache-reference/reference/instancedata.derived.csv').write_bytes(refbytes)
refs={r['name']:r for r in csv.DictReader(io.StringIO(refbytes.decode()),delimiter=';')}
run=json.loads((A/'run.json').read_text());orig=json.loads((T/'origin40616068911/run.json').read_text())
assert run['solver']=='discopt' and run['set']=='full' and run['time_limit']==60 and run['workers']==24 and run['cpus'] is None and run['shift']==1 and run['memory_mb']==16000
assert run['arms']['base']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86' and run['arms']['cand']['sha']=='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
assert all(a['opts']=={} for a in run['arms'].values()) and run['arms']['base']['build'] is None
assert run['bench_commit']=='255831890a6a446257916e8f9e2df039976a9456' and run['results_recipe']=='ef1da1dff85c'
assert run['base_reused_from']=={'run':orig['dir'],'measured':orig['finished']} and orig['base_reused_from'] is None
for k in ['solver','set','time_limit','workers','cpus','memory_mb','host','results_recipe','bench_commit']:assert run[k]==orig[k]
assert run['arms']['base']['sha']==orig['arms']['base']['sha'] and orig['arms']['base']['opts']=={}
meta=json.loads((P/'identity/run-metadata.json').read_text()); art=json.loads((P/'identity/artifacts.json').read_text())['artifacts'][0]
assert meta['id']==art['workflow_run']['id']==41205577690 and meta['head_sha']==run['bench_commit']==art['workflow_run']['head_sha']
assert meta['status']=='completed' and meta['conclusion']=='success' and art['digest']=='sha256:'+sha((P/'identity/benchmark-artifact.zip').read_bytes())
full=[n.strip() for n in (P/'harness/sets/full.txt').read_text().splitlines() if n.strip() and not n.startswith('#')]
assert len(full)==len(set(full))==1609 and sha((P/'harness/sets/full.txt').read_bytes())=='db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a'
raw=(A/'results.jsonl').read_bytes(); lines=raw.splitlines(keepends=True);rec={};bind=[];offset=0;required={'name','arm','cpu','wall','rc','killed','status','objective','bound','nodes'}
for i,b in enumerate(lines,1):
 r=json.loads(b);assert required<=r.keys() and r['arm'] in ('base','cand');key=r['name'],r['arm'];assert key not in rec
 assert r['name'] in full and math.isfinite(r['wall']) and r['wall']>=0 and type(r['killed']) is bool and r['cpu'] is None
 rec[key]=r;bind.append({'line':i,'offset':offset,'bytes':len(b),'sha256':sha(b),'name':r['name'],'arm':r['arm']});offset+=len(b)
assert len(rec)==3218 and {n for n,a in rec}==set(full) and all((n,a) in rec for n in full for a in ['base','cand'])
# Authenticate cached BASE against an actual own-BASE origin (not another reuse).
oldraw=gzip.decompress((T/'origin40616068911/results.jsonl.gz').read_bytes());old=[json.loads(l) for l in oldraw.splitlines()];oldbase={r['name']:r for r in old if r['arm']=='base'}
assert len(oldbase)==1609 and all(oldbase[n]==rec[n,'base'] for n in full)
newbase=b''.join(b for b in lines if json.loads(b)['arm']=='base');oldbaselines=b''.join(b for b in oldraw.splitlines(keepends=True) if json.loads(b)['arm']=='base')
assert newbase==oldbaselines
# No physical server cache/binary attestation follows from local copies.
dump(O/'cache-check.json',{'origin_saved_own_BASE':orig,'all_1609_records_and_ordered_line_bytes_equal':True,'base_line_bytes':len(newbase),'base_line_sha256':sha(newbase),'physical_server_cache_key_recipe_lock_binary_packages_runtime_attested':False,'reference_decompressed_sha256':sha(refbytes),'source_files':source})

def finite(x):
 try:f=float(x)
 except (TypeError,ValueError):return None
 return f if math.isfinite(f) else None
def tol(x):return 1e-6+1e-4*max(1.0,abs(x))
def cls(r,f):
 s=r['status'];kill=r['killed'];sense=-1 if f.get('objsense')=='max' else 1;p=finite(f.get('primalbound'));d=finite(f.get('dualbound'));o=finite(r['objective']);b=finite(r['bound'])
 if s=='error' or (s is None and not kill):return 'error'
 try:inf=sense*float(f.get('dualbound'))==math.inf
 except (TypeError,ValueError):inf=False
 if (s=='infeasible' and p is not None) or (inf and o is not None) or (p is not None and b is not None and sense*b>sense*p+tol(p)) or (d is not None and o is not None and sense*o<sense*d-tol(d)):return 'wrong'
 if s=='optimal':
  if p is None:return 'limit' if kill else 'unverified'
  if o is None or sense*o>sense*p+tol(p):return 'wrong'
  return 'limit' if kill else 'solved'
 if s=='infeasible':return 'limit' if kill else ('solved' if inf else 'unverified')
 return 'limit'
def gap(a,b):
 a=finite(a);b=finite(b)
 if a is None or b is None:return 1.0
 if abs(a-b)<=tol(b):return 0.0
 return 1.0 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def lower(b,c):
 if b is None or c is None:return int(b is None)-int(c is None)
 return 1 if c<b-tol(b) else -1 if c>b+tol(b) else 0
def counts(ps):
 z=[lower(b,c) for b,c in ps if b is not None or c is not None];return dict(zip(['better','worse','same','missing'],[z.count(1),z.count(-1),z.count(0),len(ps)-len(z)]))
def sgm(xs):return math.exp(sum(math.log(x+1) for x in xs)/len(xs))-1 if xs else None
def mean(xs):return sum(xs)/len(xs) if xs else None
classes={k:cls(r,refs.get(k[0],{})) for k,r in rec.items()};finished=lambda n,a:classes[n,a] in ('solved','unverified')
names=sorted(full);gained=[n for n in names if finished(n,'cand') and not finished(n,'base')];lost=[n for n in names if finished(n,'base') and not finished(n,'cand')];both=[n for n in names if finished(n,'base') and finished(n,'cand')];lim=[n for n in names if classes[n,'base']==classes[n,'cand']=='limit'];neither=[n for n in names if not finished(n,'base') and not finished(n,'cand')]
def val(n,a,k):
 v=finite(rec[n,a][k]);return None if v is None else (-v if refs[n]['objsense']=='max' else v)
def quality(ns):
 known=[n for n in ns if finite(refs[n]['primalbound']) is not None]
 return {'instances':len(ns),'with_reference':len(known),'incumbents':[sum(val(n,a,'objective') is not None for n in ns) for a in ['base','cand']],
 'finite_bounds':[sum(val(n,a,'bound') is not None for n in ns) for a in ['base','cand']],
 'final_gap':[mean([gap(val(n,a,'objective'),val(n,a,'bound')) for n in ns]) for a in ['base','cand']],
 'primal_gap':[mean([gap(val(n,a,'objective'),(-1 if refs[n]['objsense']=='max' else 1)*finite(refs[n]['primalbound'])) for n in known]) for a in ['base','cand']],
 'dual_gap':[mean([gap(val(n,a,'bound'),(-1 if refs[n]['objsense']=='max' else 1)*finite(refs[n]['primalbound'])) for n in known]) for a in ['base','cand']],
 'incumbent_change':counts([(val(n,'base','objective'),val(n,'cand','objective')) for n in ns]),
 'bound_change':counts([(None if val(n,'base','bound') is None else -val(n,'base','bound'),None if val(n,'cand','bound') is None else -val(n,'cand','bound')) for n in ns])}
q=quality(lim);q.pop('finite_bounds');summ={'names':len(names),'wrong':[n for n in names if 'wrong' in [classes[n,a] for a in ['base','cand']]],'gained':gained,'lost':lost,'classes':{c:[sum(classes[n,a]==c for n in names) for a in ['base','cand']] for c in ['solved','unverified','limit','wrong','error']},'killed':[sum(rec[n,a]['killed'] for n in names) for a in ['base','cand']],'sgm':[sgm([rec[n,a]['wall'] if finished(n,a) else 60 for n in names]) for a in ['base','cand']],'limits':q}
sup=json.loads((A/'summary.json').read_text());assert summ==sup
csvrows=list(csv.DictReader((A/'instances.csv').open()));assert len(csvrows)==1609
out=[];bindmap={(b['name'],b['arm']):b for b in bind};report=(A/'report.md').read_text();reportrows=[line for line in report.splitlines() if line.startswith('| ')][21:]
for old in csvrows:
 n=old['instance'];f=refs[n];s=-1 if f['objsense']=='max' else 1
 p={'instance':n,'sense':f['objsense'],'reference_primal':f['primalbound'],'reference_dual':f['dualbound'],'reference_primal_finite':finite(f['primalbound']) is not None,'reference_dual_finite':finite(f['dualbound']) is not None,'loss':n in lost,'gain':n in gained,'both_finished':n in both,'both_limit':n in lim,'neither_finished':n in neither,'borderline_flip':n in gained+lost and any(finished(n,a) and rec[n,a]['wall']>55 for a in ['base','cand'])}
 assert old['ref_primal']==f['primalbound'] and old['ref_dual']==f['dualbound']
 for a in ['base','cand']:
  r=rec[n,a];c=classes[n,a];o=finite(r['objective']);b=finite(r['bound']);bl=bindmap[n,a]
  expected={'class':c,'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'gap':round(gap(o,b),6) if c=='limit' else None,'nodes':r['nodes']}
  for k,v in expected.items():assert old[f'{a}_{k}']==('' if v is None else str(v)),(n,a,k,old[f'{a}_{k}'],v)
  p.update({a+'_'+k:v for k,v in expected.items()});p.update({a+'_'+k:v for k,v in r.items() if k not in ['name','arm']})
  p.update({a+'_class':c,a+'_time_csv':round(r['wall'],2),a+'_penalized_time':r['wall'] if finished(n,a) else 60,a+'_imputed_cap':not finished(n,a),a+'_line':bl['line'],a+'_line_sha256':bl['sha256'],a+'_final_gap_all':gap(o,b),a+'_primal_gap':gap(o,finite(f['primalbound'])),a+'_dual_gap_to_primal_reference':gap(b,finite(f['primalbound'])),a+'_objective_missing':r['objective'] is None,a+'_objective_nonfinite':r['objective'] is not None and o is None,a+'_bound_missing':r['bound'] is None,a+'_bound_nonfinite':r['bound'] is not None and b is None,a+'_warning':bool(re.search('warning',r.get('output_tail',''),re.I)),a+'_error_cause':'not_an_error' if c!='error' else ('escaped_exception' if r.get('error') or r.get('traceback') else 'returned_error_reason_not_exported'),a+'_known_unsupported':False,a+'_unsupported_reason_unknown':c=='error' and not r.get('error'),a+'_time_limit_status':r['status']=='time_limit',a+'_wall_over_60':r['wall']>60})
  p[a+'_normalized_objective']=val(n,a,'objective');p[a+'_normalized_bound']=val(n,a,'bound')
 p['incumbent_change']={1:'better',-1:'worse',0:'same' if val(n,'base','objective') is not None else 'missing_both'}[lower(val(n,'base','objective'),val(n,'cand','objective'))]
 p['bound_change']={1:'better',-1:'worse',0:'same' if val(n,'base','bound') is not None else 'missing_both'}[lower(None if val(n,'base','bound') is None else -val(n,'base','bound'),None if val(n,'cand','bound') is None else -val(n,'cand','bound'))]
 p['raw_slowdown_gt2_cost_gt5']=rec[n,'cand']['wall']>2*rec[n,'base']['wall'] and rec[n,'cand']['wall']-rec[n,'base']['wall']>5
 p['adverse']=p['loss'] or p['cand_class'] in ['error','wrong','limit'] or p['incumbent_change']=='worse' or p['bound_change']=='worse'
 out.append(p)
 expectedrow=f"| {n} | {classes[n,'base']} | {classes[n,'cand']} | {round(rec[n,'base']['wall'],2)} | {round(rec[n,'cand']['wall'],2)} | {rec[n,'base']['objective']} | {rec[n,'cand']['objective']} |"
 assert report.splitlines().count(expectedrow)==1,(n,'md row')
# Reconcile each supplied aggregate statement (display precision), not only the favorable view.
assert f'Finished only by the candidate ({len(gained)}): '+(', '.join(gained) or 'none') in report
assert f'Finished only by the base ({len(lost)}): '+(', '.join(lost) or 'none') in report
assert f"{summ['sgm'][0]:.2f} s → {summ['sgm'][1]:.2f} s, ratio **{summ['sgm'][1]/summ['sgm'][0]:.3f}**" in report
assert 'Finished by both' not in report and 'No wrong results in either arm.' in report
for c,v in summ['classes'].items():assert f'| {c} | {v[0]} | {v[1]} |' in report
for k,label in [('final_gap','Mean final gap'),('primal_gap','Mean primal gap to reference'),('dual_gap','Mean dual gap to reference')]:assert f'| {label} | {q[k][0]:.4f} | {q[k][1]:.4f} |' in report
for k,which in [('incumbent_change','incumbent'),('bound_change','bound')]:
 z=q[k];assert f"{which} better on {z['better']}, worse on {z['worse']}, same on {z['same']}, missing in both on {z['missing']}" in report
assert f"Killed at the hard time limit: base {summ['killed'][0]}, candidate {summ['killed'][1]}" in report
assert '| With an incumbent | 4 | 4 |' in report and '4 instances, 4 of them with a reference feasible value.' in report
# Bind all log progress records to each candidate, keeping UTC independent of naive local run times.
logs=(P/'workflow-members/0_bench.txt').read_text();progress=re.findall(r'^([^\s]+) \[(\d+)/1609\] (\S+) (base|cand): (\S+) ([\d.]+)s$',logs,re.M)
assert len(progress)==1609 and {int(x[1]) for x in progress}==set(range(1,1610))
for ts,i,n,a,s,w in progress:assert a=='cand' and s==str(rec[n,a]['status']) and float(w)==float(f"{rec[n,a]['wall']:.1f}")
logflags=[]
for p in sorted((P/'workflow-members').rglob('*.txt')):
 for i,l in enumerate(p.read_text().splitlines(),1):
  if re.search(r'warning|exception|traceback|\[error\]|building|recipe|package|reused|killed',l,re.I):logflags.append({'path':str(p.relative_to(P)),'line':i,'text':l})
# Additional descriptive quality is labelled with its actual population.
extra={'disposition':'PRELIMINARY_UNACCEPTED','both_finished':len(both),'both_finished_sgm':[None,None],'all_raw_sgm':[sgm([rec[n,a]['wall'] for n in names]) for a in ['base','cand']],'raw_wall_sum':[sum(rec[n,a]['wall'] for n in names) for a in ['base','cand']],'raw_slowdown_gt2_cost_gt5':[r['instance'] for r in out if r['raw_slowdown_gt2_cost_gt5']],'borderline_losses':[r['instance'] for r in out if r['loss'] and r['borderline_flip']],'quality_all_pairs':quality(names),'quality_neither_finished':quality(neither),'quality_both_limit':quality(lim),'transitions':dict(collections.Counter(classes[n,'base']+' -> '+classes[n,'cand'] for n in names)),'reference_senses':dict(collections.Counter(refs[n]['objsense'] for n in names)),'reference_fields':{k:{'finite':sum(finite(refs[n][k]) is not None for n in names),'missing':sum(refs[n][k]=='' for n in names),'nonfinite_or_unparseable_nonempty':sum(refs[n][k]!='' and finite(refs[n][k]) is None for n in names)} for k in ['primalbound','dualbound']},'arms':{}}
for a in ['base','cand']:
 rr=[rec[n,a] for n in names];extra['arms'][a]={'status':dict(collections.Counter(str(r['status']) for r in rr)),'rc':dict(collections.Counter(str(r['rc']) for r in rr)),'key_counts':dict(collections.Counter(k for r in rr for k in r)),'nonfinite':{k:sum(r[k] is not None and finite(r[k]) is None for r in rr) for k in ['objective','bound','nodes','wall']},'nulls':{k:sum(r[k] is None for r in rr) for k in ['objective','bound','nodes']},'warning_tails':sum(bool(re.search('warning',r.get('output_tail',''),re.I)) for r in rr),'exceptions':sum('error' in r or 'traceback' in r for r in rr),'unknown_returned_errors':sum(r['status']=='error' and not r.get('error') for r in rr),'raw_wall_over_60':sum(r['wall']>60 for r in rr),'raw_wall_range':[min(r['wall'] for r in rr),max(r['wall'] for r in rr)],'load_time_sum':sum(r.get('load_time',0) for r in rr),'solver_time_sum':sum(r.get('solver_time',0) for r in rr)}
extra['sgm_ratio']=summ['sgm'][1]/summ['sgm'][0];extra['csv_rounded_sgm']=[sgm([float(r[a+'_time']) if r[a+'_class'] in ['solved','unverified'] else 60 for r in csvrows]) for a in ['base','cand']]
extra['local_naive_elapsed_s']=(datetime.datetime.fromisoformat(run['finished'])-datetime.datetime.fromisoformat(run['started'])).total_seconds()
dump(O/'summary-recomputed.json',summ);dump(O/'metrics.json',extra);dump(O/'raw-arm-bindings.json',{'file_sha256':sha(raw),'bindings':bind});dump(O/'log-flags.json',logflags);dump(O/'workflow-progress.json',progress)
for fn,rows in [('paired-normalized.jsonl',out),('adverse-all.jsonl',[r for r in out if r['adverse']]),('losses.jsonl',[r for r in out if r['loss']]),('quality-exceptions.jsonl',[r for r in out if r['incumbent_change'] in ['worse','missing_both'] or r['bound_change'] in ['worse','missing_both']])]:
 (O/fn).write_text(''.join(json.dumps(r,allow_nan=False)+'\n' for r in rows))
cols=sorted(set().union(*(r.keys() for r in out)))
with (O/'paired-normalized.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=['instance']+[k for k in cols if k!='instance']);w.writeheader();w.writerows(out)
dump(O/'calculation-checks.json',{'unique_pairs':1609,'raw_arms':3218,'mandatory_fields_all_present':True,'summary_all_fields_exact':True,'instances_all_cells_exact':True,'report_all_1609_rows_and_aggregate_values_exact':True,'log_all_1609_candidate_progress_events_exact':True,'no_scientific_program_execution':True,'official_DATA_vote':False,'all_quality_and_adverse_pairs_preserved':True})
print(json.dumps({k:extra[k] for k in ['transitions','quality_all_pairs','quality_neither_finished','borderline_losses','raw_slowdown_gt2_cost_gt5','reference_senses','reference_fields','arms','all_raw_sgm','raw_wall_sum','local_naive_elapsed_s','csv_rounded_sgm']},indent=2))
