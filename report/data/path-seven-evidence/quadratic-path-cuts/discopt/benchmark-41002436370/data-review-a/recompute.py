"""Independent saved-evidence audit. Reads data and Git objects; never solves."""
import csv, collections, datetime, hashlib, importlib.util, io, json, math, platform, shutil, subprocess, sys, zipfile
from fractions import Fraction
from pathlib import Path
O=Path(__file__).resolve().parent
W=Path('/home/sgusev/work/minlp-theory-speed-20261030')
P=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=W/'quadratic-path-cuts/discopt/benchmark-41002436370'
R=W/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5'
A=D/'download/bench-41002436370'
BASE=P/'report/data/discopt-count-frontier/40616068911'
NOISE=P/'report/data/discopt-baseline/40441271447'
J=lambda p:json.loads(p.read_text())
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
F={'solved','unverified'}
def save(name,v): (O/name).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def finite(x):
 try: v=float(x)
 except (TypeError,ValueError): return None
 return v if math.isfinite(v) else None
def tolerance(x): return 1e-6+1e-4*max(1,abs(x))
def cls(r,f):
 s=r.get('status'); kill=r.get('killed',False)
 if s=='error' or (s is None and not kill): return 'error'
 sign=-1 if f.get('objsense')=='max' else 1
 pb,db,obj,bnd=[finite(v) for v in (f.get('primalbound'),f.get('dualbound'),r.get('objective'),r.get('bound'))]
 try: inf=sign*float(f.get('dualbound'))==math.inf
 except (ValueError,TypeError): inf=False
 if (s=='infeasible' and pb is not None) or (inf and obj is not None): return 'wrong'
 if pb is not None and bnd is not None and sign*bnd>sign*pb+tolerance(pb): return 'wrong'
 if db is not None and obj is not None and sign*obj<sign*db-tolerance(db): return 'wrong'
 if s=='optimal':
  if pb is None: return 'limit' if kill else 'unverified'
  if obj is None or sign*obj>sign*pb+tolerance(pb): return 'wrong'
  return 'limit' if kill else 'solved'
 if s=='infeasible': return 'limit' if kill else ('solved' if inf else 'unverified')
 return 'limit'
def compare(b,c):
 if b is None or c is None: return int(b is None)-int(c is None)
 return 1 if c<b-tolerance(b) else (-1 if c>b+tolerance(b) else 0)
def gap(a,b):
 if a is None or b is None: return 1.
 if abs(a-b)<=tolerance(b): return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def sgm(v): return math.expm1(math.fsum(math.log1p(x) for x in v)/len(v)) if v else None
def minim(n,v):
 x=finite(v)
 return x if x is None or refs[n]['objsense']!='max' else -x
refs={r['name']:r for r in csv.DictReader(Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').open(),delimiter=';')}
full=[x for x in (O/'inputs/harness/sets/full.txt').read_text().splitlines() if x and not x.startswith('#')]
assert len(full)==len(set(full))==1609
rows=list(csv.DictReader((A/'instances.csv').open()))
assert len(rows)==len({r['instance'] for r in rows})==1609 and {r['instance'] for r in rows}==set(full)
raw=[json.loads(x) for x in (A/'results.jsonl').read_text().splitlines()]
counts=collections.Counter((r['name'],r['arm']) for r in raw)
assert len(raw)==3218 and set(counts)=={(n,a) for n in full for a in ['base','cand']} and set(counts.values())=={1}
rawmap={(r['name'],r['arm']):r for r in raw}
for r in raw:r['class']=cls(r,refs.get(r['name'],{}))
# Canonical and remote archive hashes.
intake=J(D/'artifact-intake.json'); hashes={}
for fn,item in intake['files'].items():
 p=Path(item['download']); q=Path(item['canonical']); assert p.read_bytes()==q.read_bytes() and H(p)==item['sha256'] and p.stat().st_size==item['bytes']
 hashes[fn]={'sha256':H(p),'bytes':p.stat().st_size,'canonical':str(q),'download':str(p)}
remote=O/'inputs/github-artifact.zip'
if not remote.exists():
 with remote.open('wb') as f: subprocess.run(['gh','api','repos/sergey-gusev94/minlp-bench/actions/artifacts/12955233814/zip'],stdout=f,check=True)
art=J(O/'inputs/github-artifacts.json')['artifacts'][0]
assert H(remote)==art['digest'].split(':')[1]
with zipfile.ZipFile(remote) as z:
 for fn in hashes: assert z.read(fn)==(A/fn).read_bytes()
# Input pins and census source byte checks.
pin={n:d for d,n in (line.split() for line in (O/'inputs/harness/data/minlplib.sha256').read_text().splitlines())}
for n,digest in pin.items(): assert H(Path('/home/sgusev/minlp-bench-data/minlplib')/n)==digest
census=J(R/'structural-census.json'); leads=(R/'raw-source-leads.txt').read_text().splitlines(); affected=(R/'affected.txt').read_text().splitlines()
assert len(leads)==len(set(leads))==45 and set(affected)==set(full) and len(affected)==1609
assert set(x['name'] for x in census['rows'])==set(full) and len(census['rows'])==1609
with zipfile.ZipFile('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip') as z:
 zm={Path(n).stem:n for n in z.namelist() if n.endswith('.nl')}
 for r in census['rows']:
  p=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(r['name']+'.nl'); assert H(p)==r['input_sha256'] and p.read_bytes()==z.read(zm[r['name']])
assert {r['name'] for r in census['rows'] if r.get('raw_nonbinary_path_lead')}==set(leads)
assert sum('scan_refusal' in r for r in census['rows'])==924 and not any('scan_error' in r for r in census['rows'])
shutil.copyfile(R/'structural-census.json',O/'inputs/structural-census.json')
shutil.copyfile(R/'declare_cohort.py',O/'inputs/declare_cohort.py')
# Compare every raw/CSV field, and references exactly as emitted by measured harness.
checks=0
for row in rows:
 n=row['instance']; f=refs[n]
 for k in ['primal','dual']: assert row['ref_'+k]==f[k+'bound']; checks+=1
 for arm in ['base','cand']:
  r=rawmap[n,arm]
  expected={'class':r['class'],'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'nodes':r['nodes'],'gap':round(gap(finite(r['objective']),finite(r['bound'])),6) if r['class']=='limit' else None}
  for k,v in expected.items(): assert row[arm+'_'+k]==('' if v is None else str(v)),(n,arm,k,v,row[arm+'_'+k]); checks+=1
# Authenticate base profile and all base CSV values (plus raw bytes from remote cache-origin artifact if locally present).
run=J(A/'run.json'); bm=J(BASE/'run.json'); nm=J(NOISE/'run.json')
for k in ['solver','set','time_limit','memory_mb','workers','cpus','shift','results_recipe','host','platform','bench_commit']:assert run[k]==bm[k],k
assert bm['base_reused_from'] is None and bm['finished']==run['base_reused_from']['measured'] and bm['dir']==run['base_reused_from']['run']
assert run['arms']['base']['sha']==bm['arms']['base']['sha'] and run['arms']['base']['opts']==bm['arms']['base']['opts']=={}
br=list(csv.DictReader((BASE/'instances.csv').open())); assert {r['instance'] for r in br}==set(full)
bmap={r['instance']:r for r in br}
assert all(all(row[k]==bmap[row['instance']][k] for k in row if k.startswith('base_') or k.startswith('ref_')) for row in rows)
# Rounded and raw metrics, all-class wall slowdown predicates.
def metrics(names,raw_precision=False):
 ns=sorted(names)
 def t(n,a): return rawmap[n,a]['wall'] if raw_precision else float(csvmap[n][a+'_time'])
 def c(n,a): return rawmap[n,a]['class']
 counts={a:{k:sum(c(n,a)==k for n in ns) for k in ['solved','unverified','limit','wrong','error']} for a in ['base','cand']}
 both=[n for n in ns if all(c(n,a) in F for a in ['base','cand'])]
 gains=[n for n in ns if c(n,'cand') in F and c(n,'base') not in F];loss=[n for n in ns if c(n,'base') in F and c(n,'cand') not in F]
 borderline=[n for n in gains+loss if any(c(n,a) in F and t(n,a)>55 for a in ['base','cand'])]
 allsg={a:sgm([t(n,a) if c(n,a) in F else 60 for n in ns]) for a in ['base','cand']}
 bsg={a:sgm([t(n,a) for n in both]) for a in ['base','cand']}
 slow=[]
 for n in ns:
  bwall=Fraction(t(n,'base')) if raw_precision else Fraction(csvmap[n]['base_time']);cwall=Fraction(t(n,'cand')) if raw_precision else Fraction(csvmap[n]['cand_time'])
  if cwall>2*bwall and cwall-bwall>5:slow.append(n)
 return {'instances':len(ns),'counts':counts,'finished':{a:counts[a]['solved']+counts[a]['unverified'] for a in counts},'sgm':allsg,'sgm_ratio':allsg['cand']/allsg['base'],'both_finished':len(both),'both_finished_sgm':bsg,'both_finished_sgm_ratio':bsg['cand']/bsg['base'],'gained':gains,'lost':loss,'net_finished':len(gains)-len(loss),'borderline_flips':borderline,'clear_gains':[n for n in gains if n not in borderline],'clear_losses':[n for n in loss if n not in borderline],'large_slowdowns':slow,'wrong':[n for n in ns if any(c(n,a)=='wrong' for a in ['base','cand'])],'both_limit':sum(c(n,'base')==c(n,'cand')=='limit' for n in ns)}
csvmap={r['instance']:r for r in rows}
views={'full_csv':metrics(full),'source_leads_csv':metrics(leads),'full_raw':metrics(full,True),'source_leads_raw':metrics(leads,True)}
# All paired-limit rows; retain every quality direction, not only adverse rows.
def limits(names):
 ns=sorted(n for n in names if rawmap[n,'base']['class']==rawmap[n,'cand']['class']=='limit')
 detail=[]
 for n in ns:
  f=refs[n]; p=minim(n,f['primalbound']);o={a:minim(n,rawmap[n,a]['objective']) for a in ['base','cand']};b={a:minim(n,rawmap[n,a]['bound']) for a in ['base','cand']}
  neg=lambda x: None if x is None else -x
  detail.append({'instance':n,'reference_primal':p,'reference_dual':minim(n,f['dualbound']),'sense':f['objsense'],'objective':o,'bound':b,'incumbent_change':compare(o['base'],o['cand']),'bound_change':compare(neg(b['base']),neg(b['cand'])),'final_gap':{a:gap(o[a],b[a]) for a in o},'primal_gap':{a:gap(o[a],p) for a in o},'dual_gap':{a:gap(b[a],p) for a in o}})
 mean=lambda xs:sum(xs)/len(xs) if xs else None
 changes=lambda field:{k:sum(d[field]==v and (d['objective' if field=='incumbent_change' else 'bound']['base'] is not None or d['objective' if field=='incumbent_change' else 'bound']['cand'] is not None) for d in detail) for k,v in [('better',1),('worse',-1),('same',0)]}|{'missing':sum(all(v is None for v in d['objective' if field=='incumbent_change' else 'bound'].values()) for d in detail)}
 stats={'instances':len(ns),'with_reference':sum(d['reference_primal'] is not None for d in detail),'incumbents':[sum(d['objective'][a] is not None for d in detail) for a in ['base','cand']],'final_gap':[mean([d['final_gap'][a] for d in detail]) for a in ['base','cand']],'primal_gap':[mean([d['primal_gap'][a] for d in detail if d['reference_primal'] is not None]) for a in ['base','cand']],'dual_gap':[mean([d['dual_gap'][a] for d in detail if d['reference_primal'] is not None]) for a in ['base','cand']],'incumbent_change':changes('incumbent_change'),'bound_change':changes('bound_change')}
 return stats,detail
lim,details=limits(full); ll,ld=limits(leads)
summary={'names':1609,'wrong':views['full_raw']['wrong'],'gained':views['full_raw']['gained'],'lost':views['full_raw']['lost'],'classes':{k:[views['full_raw']['counts'][a][k] for a in ['base','cand']] for k in views['full_raw']['counts']['base']},'killed':[sum(bool(rawmap[n,a]['killed']) for n in full) for a in ['base','cand']],'sgm':[views['full_raw']['sgm'][a] for a in ['base','cand']],'limits':lim}
def close(a,b):
 if isinstance(a,dict): return set(a)==set(b) and all(close(a[k],b[k]) for k in a)
 if isinstance(a,list): return len(a)==len(b) and all(close(x,y) for x,y in zip(a,b))
 if isinstance(a,float): return math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12)
 return a==b
assert close(summary,J(A/'summary.json'))
# Compare only now with official tool, not used to derive the values above.
sp=importlib.util.spec_from_file_location('measured_bench',O/'inputs/harness/bench.py');bench=importlib.util.module_from_spec(sp);sp.loader.exec_module(bench)
assert all(bench.classify(r,refs[r['name']])==r['class'] for r in raw)
recon=O/'canonical-reconstruction'; recon.mkdir(exist_ok=True)
for fn in ['run.json','results.jsonl']:shutil.copyfile(A/fn,recon/fn)
bench.reference=lambda:refs
with __import__('contextlib').redirect_stdout(io.StringIO()):bench.report(recon)
assert all((recon/fn).read_bytes()==(A/fn).read_bytes() for fn in ['summary.json','instances.csv','report.md'])
# Census annotations, raw timing/process records and missing references for all rows.
cm={r['name']:r for r in census['rows']}
adverse=set(views['full_csv']['lost']+views['full_csv']['large_slowdowns'])|{d['instance'] for d in details if d['incumbent_change']<0 or d['bound_change']<0}
records=[]
for n in sorted(full):
 records.append({'instance':n,'source_lead':n in leads,'source_census':cm[n],'reference':refs[n],'csv':csvmap[n],'raw':{a:rawmap[n,a] for a in ['base','cand']},'adverse':n in adverse})
process=[{'instance':n,'arm':a,'record':rawmap[n,a]} for n in sorted(full) for a in ['base','cand'] if rawmap[n,a]['killed'] or rawmap[n,a]['rc']!=0]
reference_stats={'absent_reference_rows':sorted(set(full)-refs.keys()),'missing_finite_primal':[n for n in sorted(full) if finite(refs[n]['primalbound']) is None],'missing_finite_dual':[n for n in sorted(full) if finite(refs[n]['dualbound']) is None],'unverified':[{ 'instance':n,'reference':refs[n],'records':{a:rawmap[n,a] for a in ['base','cand']}} for n in sorted(full) if any(rawmap[n,a]['class']=='unverified' for a in ['base','cand'])]}
timing={}
for a in ['base','cand']:
 rs=[rawmap[n,a] for n in full]; timing[a]={'wall_sum':sum(r['wall'] for r in rs),'wall_mean':sum(r['wall'] for r in rs)/len(rs),'max_wall':max(r['wall'] for r in rs),'wall_gt_60':sum(r['wall']>60 for r in rs),'wall_gt_120':sum(r['wall']>120 for r in rs),'finished_gt_60':[r['name'] for r in rs if r['class'] in F and r['wall']>60],'load_sum':sum(r.get('load_time',0) for r in rs),'solver_sum':sum(r.get('solver_time',0) for r in rs),'missing_load_time':[r['name'] for r in rs if 'load_time' not in r],'missing_solver_time':[r['name'] for r in rs if 'solver_time' not in r],'nonfinite_fields':[{'instance':r['name'],'field':k,'value':str(v)} for r in rs for k,v in r.items() if isinstance(v,float) and not math.isfinite(v)],'statuses':dict(collections.Counter(r['status'] for r in rs))}
# Independent historical-noise rounded metrics without borrowing feature raw records.
noise_rows=list(csv.DictReader((NOISE/'instances.csv').open())); assert len(noise_rows)==len({r['instance'] for r in noise_rows})==1609 and {r['instance'] for r in noise_rows}==set(full)
def historical(ns):
 rr=[r for r in noise_rows if r['instance'] in ns];both=[r for r in rr if all(r[a+'_class'] in F for a in ['base','cand'])];alls={a:sgm([float(r[a+'_time']) if r[a+'_class'] in F else 60 for r in rr]) for a in ['base','cand']};bs={a:sgm([float(r[a+'_time']) for r in both]) for a in ['base','cand']}
 return {'instances':len(rr),'sgm':alls,'sgm_ratio':alls['cand']/alls['base'],'both_finished':len(both),'both_finished_sgm':bs,'both_finished_sgm_ratio':bs['cand']/bs['base'],'class_changes':[r['instance'] for r in rr if r['base_class']!=r['cand_class']],'counts':{a:dict(collections.Counter(r[a+'_class'] for r in rr)) for a in ['base','cand']}}
views['historical_full_csv']=historical(set(full));views['historical_source_leads_csv']=historical(set(leads))
save('metrics.json',{'views':views,'full_limits':lim,'source_leads_limits':ll,'timing':timing,'reference_stats':reference_stats})
save('all-rows.json',records);save('paired-limit-rows.json',details);save('source-leads-paired-limit-rows.json',ld);save('process-terminations.json',process)
save('identity-checks.json',{'canonical':hashes,'remote_zip':{'sha256':H(remote),'artifact_id':art['id'],'bytes':remote.stat().st_size},'rows':{'unique_official_names':1609,'raw_records':len(raw),'per_name_per_arm':1,'raw_csv_field_checks':checks,'classification_matches_measured_harness':True,'canonical_reconstruction_byte_identical':['summary.json','instances.csv','report.md']},'base_cache':{'current_metadata':run,'origin_metadata':bm,'base_csv_all_fields_exact_match':True,'base_cache_source_timestamp_exact_match':True},'historical_metadata':nm,'declaration':{'ready_hash':H(R/'ready.json'),'qualification_hash':H(R/'qualification.json'),'census_hash':H(R/'structural-census.json'),'affected_hash':H(R/'affected.txt'),'source_leads_hash':H(R/'raw-source-leads.txt'),'refusal_count':924,'errors':0,'corpus_all_1609_bytes_equal_pinned_archive':True},'reference_pins':pin,'adverse_union':sorted(adverse)})
print(json.dumps({'views':views,'full_limits':lim,'timing':timing,'unverified':reference_stats['unverified'],'terminations':process},indent=2))
