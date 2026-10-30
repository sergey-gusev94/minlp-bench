#!/usr/bin/env python3
"""Read-only audit of preserved measurements. All outputs are review-local. No solves."""
import collections,csv,hashlib,io,json,math,subprocess,sys,zipfile
from fractions import Fraction
from pathlib import Path
OUT=Path(__file__).resolve().parent
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report')
ROOT=OUT.parent
RAW=ROOT/'download/bench-40995788260'
CAN=REPORT/'report/data/discopt-book-star-cuts/40995788260'
REL=ROOT.parent/'release-87540072'
DATA=Path('/home/sgusev/minlp-bench-data/minlplib')
BASE=REPORT/'report/data/discopt-count-frontier/40616068911'
NOISE=REPORT/'report/data/discopt-baseline/40441271447'
BENCH='255831890a6a446257916e8f9e2df039976a9456'
SOLVER=Path('/home/sgusev/repo/discopt-dev')
FIN={'solved','unverified'}
CLASSES=('solved','unverified','limit','wrong','error')
manifest={}; checks=[]
def digest(b):return hashlib.sha256(b).hexdigest()
def file(p):
 p=Path(p);b=p.read_bytes();manifest[str(p)]={'sha256':digest(b),'bytes':len(b)};return b
def obj(repo,commit,p):
 b=subprocess.check_output(['git','-C',str(repo),'show',f'{commit}:{p}']);manifest[f'git:{repo}@{commit}:{p}']={'sha256':digest(b),'bytes':len(b)};return b
def js(p):return json.loads(file(p))
def record(name,ok,detail=None):
 checks.append({'check':name,'pass':bool(ok),'detail':detail});assert ok,(name,detail)
def dump(name,v):(OUT/name).write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def csvrows(p):return list(csv.DictReader(io.StringIO(file(p).decode(),newline='')))
def n(v):
 try:x=float(v)
 except (ValueError,TypeError):return None
 return x if math.isfinite(x) else None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def sgm(xs):return math.expm1(math.fsum(math.log1p(x) for x in xs)/len(xs)) if xs else None
def classify(r,ref):
 st=r.get('status');k=r.get('killed',False);sgn=-1 if ref.get('objsense')=='max' else 1
 p,d=n(ref.get('primalbound')),n(ref.get('dualbound'));o,b=n(r.get('objective')),n(r.get('bound'))
 try:inf=sgn*float(ref.get('dualbound'))==math.inf
 except (TypeError,ValueError):inf=False
 if st=='error' or (st is None and not k):return 'error'
 if (st=='infeasible' and p is not None) or (inf and o is not None):return 'wrong'
 if p is not None and b is not None and sgn*(b-p)>tol(p):return 'wrong'
 if d is not None and o is not None and sgn*(d-o)>tol(d):return 'wrong'
 if st=='optimal':
  if p is None:return 'limit' if k else 'unverified'
  if o is None or sgn*(o-p)>tol(p):return 'wrong'
  return 'limit' if k else 'solved'
 if st=='infeasible':return 'limit' if k else 'solved' if inf else 'unverified'
 return 'limit'
def change(b,c):
 if b is None or c is None:return (b is None)-(c is None)
 return 1 if c<b-tol(b) else -1 if c>b+tol(b) else 0
def metrics(rows):
 counts={a:{k:sum(r[a+'_class']==k for r in rows) for k in CLASSES} for a in ('base','cand')}
 both=[r for r in rows if r['base_class'] in FIN and r['cand_class'] in FIN]
 g=[r['instance'] for r in rows if r['cand_class'] in FIN and r['base_class'] not in FIN]
 l=[r['instance'] for r in rows if r['base_class'] in FIN and r['cand_class'] not in FIN]
 allsg={a:sgm([float(r[a+'_time']) if r[a+'_class'] in FIN else 60 for r in rows]) for a in ('base','cand')}
 bsg={a:sgm([float(r[a+'_time']) for r in both]) for a in ('base','cand')}
 border=sorted(r['instance'] for r in rows if r['instance'] in g+l and any(r[a+'_class'] in FIN and float(r[a+'_time'])>55 for a in ('base','cand')))
 slow=[r for r in rows if Fraction(r['cand_time'])>2*Fraction(r['base_time']) and Fraction(r['cand_time'])-Fraction(r['base_time'])>5]
 return {'instances':len(rows),'counts':counts,'finished':{a:sum(counts[a][k] for k in FIN) for a in counts},'sgm':allsg,'sgm_ratio':allsg['cand']/allsg['base'],'both_finished':len(both),'both_finished_sgm':bsg,'both_finished_sgm_ratio':bsg['cand']/bsg['base'],'gained':g,'lost':l,'net_finished':len(g)-len(l),'borderline_flips':border,'large_slowdowns':slow,'wrong':[r for r in rows if 'wrong' in (r['base_class'],r['cand_class'])],'new_wrong_class':[r['instance'] for r in rows if r['cand_class']=='wrong' and r['base_class']!='wrong'],'both_limit':sum(r['base_class']==r['cand_class']=='limit' for r in rows)}
intake=js(ROOT/'artifact-intake.json')
for name,r in intake['files'].items():
 b=file(RAW/name);record('download '+name,digest(b)==r['sha256'] and len(b)==r['bytes'])
 if name!='results.jsonl':record('canonical '+name,file(CAN/name)==b)
run=js(RAW/'run.json');ready=js(REL/'ready.json');census=js(REL/'structural-census.json')
measured=obj(REPORT,BENCH,'bench.py');env={'__file__':str(OUT/'pinned_bench.py'),'__name__':'audit_pinned_bench'}
exec(compile(measured,'pinned_bench.py','exec'),env)
refs={r['name']:r for r in csv.DictReader(io.StringIO(file(DATA/'instancedata.csv').decode()),delimiter=';')}
pin=obj(REPORT,BENCH,'data/minlplib.sha256').decode()
for line in pin.splitlines():
 if line.strip():
  sha,name=line.split();record('pinned input '+name,digest(file(DATA/name))==sha)
official=[s for s in obj(REPORT,BENCH,'sets/full.txt').decode().splitlines() if s and not s.startswith('#')]
record('official unique full set',len(official)==len(set(official))==1609)
for p in ['solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt','.github/workflows/bench.yml']:
 obj(REPORT,BENCH,p)
for p in ['bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt']:
 obj(REPORT,'172fd5139b7ad508a3a459cbb5027ff51644623a',p)
# Verify pre-outcome seals. Exact source objects, never a solver checkout read.
record('source head/base',run['arms']['base']['sha']==ready['exact_base'] and run['arms']['cand']['sha']==ready['exact_head'])
record('exact option',run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'DISCOPT_BOOK_CUTS':'1'})
for p,expected in ready['source_files_sha256'].items():record('source '+p,digest(obj(SOLVER,ready['exact_head'],p))==expected)
for key in ['qualification','build','tests','off','solver_implementation_draft','remote_publication','structural_cohort']:
 r=ready[key];p=r.get('path',r.get('log'));record('ready seal '+key,digest(file(p))==r['sha256'])
for r in ready['activation']+ready['two_independent_final_whole_source_reviews']:
 record('ready attached seal '+r['path'],digest(file(r['path']))==r['sha256'])
for key,p in [('affected_list','affected.txt'),('raw_leads','raw-source-leads.txt')]:
 record('declaration '+p,digest(file(REL/p))==ready['structural_cohort'][key+'_sha256'])
record('all names retained by census',[r['name'] for r in census['rows']]==official)
leads=(REL/'raw-source-leads.txt').read_text().splitlines();affected=(REL/'affected.txt').read_text().splitlines()
record('full primary declaration',affected==official)
record('prospective leads',len(leads)==len(set(leads))==41 and set(leads)=={r['name'] for r in census['rows'] if r.get('raw_centers')})
# Authenticate every census hash against local source AND pinned NL archive, retaining refusals.
z=zipfile.ZipFile(DATA/'minlplib_nl.zip');members={Path(s).name[:-3]:s for s in z.namelist() if s.endswith('.nl')}
for r in census['rows']:
 b=(DATA/'nl'/(r['name']+'.nl')).read_bytes()
 record('NL '+r['name'],digest(b)==r['input_sha256'] and len(b)==r['bytes'] and b==z.read(members[r['name']]))
raw=[json.loads(s) for s in file(RAW/'results.jsonl').decode().splitlines()];rawmap={(r['name'],r['arm']):r for r in raw}
record('one raw per name/arm',len(raw)==len(rawmap)==3218 and set(rawmap)=={(s,a) for s in official for a in ('base','cand')})
record('raw automatic CPU',all(r['cpu'] is None for r in raw))
record('raw worker environment',all(r['milp_concurrent_cross']=='0' and r['discopt_version']=='0.9.1.dev0' for r in raw if not r['killed']))
rows=csvrows(CAN/'instances.csv');record('CSV official names',len(rows)==1609 and [r['instance'] for r in rows]==sorted(official))
for row in rows:
 name=row['instance'];ref=refs.get(name,{})
 for c,rk in [('ref_primal','primalbound'),('ref_dual','dualbound')]:record(name+' '+c,row[c]==(ref.get(rk) or ''))
 for a in ('base','cand'):
  r=rawmap[name,a];cls=classify(r,ref)
  record(name+' '+a+' classifier',cls==env['classify'](r,ref)==row[a+'_class'])
  expected={'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'nodes':r['nodes'],'gap':round(gap(n(r['objective']),n(r['bound'])),6) if cls=='limit' else None}
  for key,value in expected.items():record(name+' '+a+' '+key,row[a+'_'+key]==('' if value is None else str(value)))
summary=js(CAN/'summary.json');full=metrics(rows)
rawsg=[sgm([rawmap[r['instance'],a]['wall'] if r[a+'_class'] in FIN else 60 for r in rows]) for a in ('base','cand')]
limitrows=[r for r in rows if r['base_class']==r['cand_class']=='limit']
quality=[];vals={a:[] for a in ('base','cand')}
for row in limitrows:
 name=row['instance'];sgn=-1 if refs[name]['objsense']=='max' else 1
 p=n(refs[name]['primalbound']);p=None if p is None else sgn*p
 d={'instance':name,'reference_primal_min':p,'objective_sense':refs[name]['objsense']}
 for a in vals:
  r=rawmap[name,a];o,b=n(r['objective']),n(r['bound']);o=None if o is None else sgn*o;b=None if b is None else sgn*b
  d[a+'_objective_min']=o;d[a+'_bound_min']=b;d[a+'_gap']=gap(o,b)
  vals[a].append((o,b,p))
 d['incumbent_change']=change(d['base_objective_min'],d['cand_objective_min'])
 d['bound_change']=change(None if d['base_bound_min'] is None else -d['base_bound_min'],None if d['cand_bound_min'] is None else -d['cand_bound_min'])
 quality.append(d)
def changes(key,field):
 xs=[r[key] for r in quality if r['base_'+field] is not None or r['cand_'+field] is not None]
 return {'better':xs.count(1),'worse':xs.count(-1),'same':xs.count(0),'missing':len(quality)-len(xs)}
def mean(xs):return math.fsum(xs)/len(xs) if xs else None
limits={'instances':len(quality),'with_reference':sum(p is not None for o,b,p in vals['base']),'incumbents':[sum(o is not None for o,b,p in vals[a]) for a in vals],'final_gap':[mean([gap(o,b) for o,b,p in vals[a]]) for a in vals],'primal_gap':[mean([gap(o,p) for o,b,p in vals[a] if p is not None]) for a in vals],'dual_gap':[mean([gap(b,p) for o,b,p in vals[a] if p is not None]) for a in vals],'incumbent_change':changes('incumbent_change','objective_min'),'bound_change':changes('bound_change','bound_min')}
expected_summary={'names':1609,'wrong':[r['instance'] for r in full['wrong']],'gained':full['gained'],'lost':full['lost'],'classes':{k:[full['counts'][a][k] for a in vals] for k in CLASSES},'killed':[sum(r['killed'] for r in raw if r['arm']==a) for a in vals],'sgm':rawsg,'limits':limits}
def equal(x,y):
 if isinstance(x,dict):return x.keys()==y.keys() and all(equal(x[k],y[k]) for k in x)
 if isinstance(x,list):return len(x)==len(y) and all(equal(a,b) for a,b in zip(x,y))
 if isinstance(x,float):return math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-12)
 return x==y
record('independent summary',equal(expected_summary,summary))
# Actual cache origin, full raw equality and CSV base columns.
baserun=js(BASE/'run.json');baserows=csvrows(BASE/'instances.csv');baseby={r['instance']:r for r in baserows}
base_raw_path=Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911/results.jsonl')
base_raw=[json.loads(s) for s in file(base_raw_path).decode().splitlines()];priorbase=[r for r in base_raw if r['arm']=='base']
record('origin raw base byte sequence',''.join(json.dumps(r)+'\n' for r in raw if r['arm']=='base')==''.join(json.dumps(r)+'\n' for r in priorbase))
record('origin complete raw base equality',len(priorbase)==1609 and {(r['name'],r['arm']):r for r in priorbase}=={k:r for k,r in rawmap.items() if k[1]=='base'})
record('cache source descriptor',run['base_reused_from']=={'run':baserun['dir'],'measured':baserun['finished']} and baserun['base_reused_from'] is None)
for k in ['solver','set','time_limit','workers','cpus','memory_mb','host','results_recipe','bench_commit','shift']:record('current base profile '+k,run[k]==baserun[k])
for r in rows:record('origin CSV base '+r['instance'],all(r[k]==baseby[r['instance']][k] for k in r if k.startswith('base_') or k.startswith('ref_')))
cachekey={'solver':run['solver'],'sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':{},'instances':sorted(official),'time_limit':60.,'workers':24,'memory_mb':16000,'cpus':None,'host':run['host']}
noiserun=js(NOISE/'run.json');noiserows=csvrows(NOISE/'instances.csv')
for k in ['solver','set','time_limit','memory_mb','host','shift']:record('noise invariant '+k,run[k]==noiserun[k])
record('noise source',noiserun['arms']['base']['sha']==noiserun['arms']['cand']['sha']==run['arms']['base']['sha'])
record('noise empty options',all(noiserun['arms'][a]['opts']=={} for a in ('base','cand')))
record('noise names',len(noiserows)==1609 and {r['instance'] for r in noiserows}==set(official))
# Every adverse row, every refusal and every raw timing are retained in review artifacts.
adverse_names=set(full['lost'])|{r['instance'] for r in full['large_slowdowns']}
adverse={name:{'csv':next(r for r in rows if r['instance']==name),'raw':{a:rawmap[name,a] for a in vals},'census':next(r for r in census['rows'] if r['name']==name),'reference':refs[name]} for name in sorted(adverse_names)}
dump('adverse-rows.json',adverse)
dump('paired-limit-quality.json',quality)
dump('census-refusals.json',[r for r in census['rows'] if 'scan_refusal' in r or 'scan_error' in r])
# Raw timing summaries are descriptive only, cached and later arms were not contemporaneous.
timing={}
for a in vals:
 rr=[r for r in raw if r['arm']==a];timing[a]={}
 for field in ['wall','load_time','solver_time']:
  xs=[r[field] for r in rr if r.get(field) is not None]
  timing[a][field]={'present':len(xs),'sum':math.fsum(xs),'mean':mean(xs),'median':sorted(xs)[len(xs)//2],'max':max(xs)}
 timing[a]['wall_over_60']=[{'instance':r['name'],'wall':r['wall'],'status':r['status'],'killed':r['killed']} for r in rr if r['wall']>60]
 timing[a]['solver_time_over_60']=[{'instance':r['name'],'solver_time':r['solver_time'],'wall':r['wall']} for r in rr if r.get('solver_time',0)>60]
 timing[a]['killed']=[r for r in rr if r['killed']]
 timing[a]['missing_incumbent']=sum(n(r['objective']) is None for r in rr)
 timing[a]['missing_bound']=sum(n(r['bound']) is None for r in rr)
 timing[a]['status_counts']=dict(collections.Counter(r['status'] for r in rr))
 timing[a]['process_rc_counts']=dict(collections.Counter(str(r['rc']) for r in rr))
dump('raw-timing.json',timing)
independent={'full':full,'primary_affected':metrics([r for r in rows if r['instance'] in affected]),'prospective_raw_leads':metrics([r for r in rows if r['instance'] in leads]),'historical_noise_full':metrics(noiserows),'historical_noise_raw_leads':metrics([r for r in noiserows if r['instance'] in leads]),'raw_summary_recomputed':expected_summary,'raw_sgm_ratio':rawsg[1]/rawsg[0],'cache_key':cachekey,'cache_key_hash16':digest(json.dumps(cachekey,sort_keys=True).encode())[:16],'census_refusals':dict(collections.Counter(r.get('scan_refusal','scanned') for r in census['rows'])),'census_errors':[r for r in census['rows'] if 'scan_error' in r],'unverified_rows':[r for r in rows if 'unverified' in (r['base_class'],r['cand_class'])],'raw_only_slowdowns':[{'instance':name,'base_wall':rawmap[name,'base']['wall'],'cand_wall':rawmap[name,'cand']['wall']} for name in sorted(official) if rawmap[name,'cand']['wall']>2*rawmap[name,'base']['wall'] and rawmap[name,'cand']['wall']-rawmap[name,'base']['wall']>5 and name not in {r['instance'] for r in full['large_slowdowns']}],'nonzero_rc_not_killed':[r for r in raw if r['rc']!=0 and not r['killed']]}
dump('independent-metrics.json',independent)
dump('checks.json',checks);dump('input-hashes.json',manifest)
print(json.dumps({k:v for k,v in independent.items() if k in ['full','prospective_raw_leads','historical_noise_full','historical_noise_raw_leads','cache_key_hash16','census_refusals','raw_only_slowdowns','unverified_rows']},indent=2))
print('PASS',len(checks),'checks; independent calculations saved before generated-output comparison')
