"""Independent DATA reviewer B. Analysis only; never imports or runs a solver."""
from pathlib import Path
import collections, csv, hashlib, io, json, math, statistics, subprocess, zipfile
import contextlib

OUT = Path(__file__).resolve().parent
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report')
PACKET = OUT.parent
RAW = PACKET/'download/bench-40995788260'
RELEASE = PACKET.parent/'release-87540072'
SOLVER = Path('/home/sgusev/repo/discopt-dev')
BENCH = '255831890a6a446257916e8f9e2df039976a9456'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
HEAD = 'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c'
FIN = {'solved', 'unverified'}
CLASSES = ('solved', 'unverified', 'limit', 'wrong', 'error')
inputs = {}
checks = []

def digest(data): return hashlib.sha256(data).hexdigest()
def read(p):
    p=Path(p); b=p.read_bytes(); inputs[str(p)]={'sha256':digest(b),'bytes':len(b)}; return b
def js(p): return json.loads(read(p))
def save(name, x): (OUT/name).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def check(name, ok):
    checks.append({'check':name,'pass':bool(ok)})
    if not ok: raise AssertionError(name)
def obj(repo, commit, path):
    b=subprocess.check_output(['git','-C',str(repo),'show',commit+':'+path]); inputs[f'git:{repo}:{commit}:{path}']={'sha256':digest(b),'bytes':len(b)}; return b
def rows(p): return list(csv.DictReader(io.StringIO(read(p).decode(),newline='')))
def number(v):
    try: x=float(v)
    except (ValueError,TypeError): return None
    return x if math.isfinite(x) else None
def tolerance(v): return 1e-6 + 1e-4*max(1,abs(v))
def independent_class(r, ref):
    st=r.get('status'); killed=r.get('killed',False)
    if st=='error' or (st is None and not killed): return 'error'
    s=-1 if ref.get('objsense')=='max' else 1
    p,d=number(ref.get('primalbound')),number(ref.get('dualbound'))
    o,b=number(r.get('objective')),number(r.get('bound'))
    try: infeasible=s*float(ref.get('dualbound'))==math.inf
    except (ValueError,TypeError): infeasible=False
    wrong=(st=='infeasible' and p is not None) or (infeasible and o is not None)
    wrong |= p is not None and b is not None and s*(b-p)>tolerance(p)
    wrong |= d is not None and o is not None and s*(d-o)>tolerance(d)
    if wrong: return 'wrong'
    if st=='optimal':
        if p is None: return 'limit' if killed else 'unverified'
        if o is None or s*(o-p)>tolerance(p): return 'wrong'
        return 'limit' if killed else 'solved'
    if st=='infeasible': return 'limit' if killed else ('solved' if infeasible else 'unverified')
    return 'limit'
def gap(a,b):
    if a is None or b is None: return 1.0
    if abs(a-b)<=tolerance(b): return 0.0
    return 1.0 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def change(b,c):
    if b is None and c is None:return 'missing'
    if b is None:return 'better'
    if c is None:return 'worse'
    if c < b-tolerance(b):return 'better'
    if c > b+tolerance(b):return 'worse'
    return 'same'
def mean_sgm(xs): return math.expm1(math.fsum(math.log1p(v) for v in xs)/len(xs)) if xs else None
def metrics(rr):
    counts={a:{c:sum(r[a+'_class']==c for r in rr) for c in CLASSES} for a in ('base','cand')}
    finished={a:sum(counts[a][c] for c in FIN) for a in counts}
    both=[r for r in rr if all(r[a+'_class'] in FIN for a in counts)]
    times={a:mean_sgm([float(r[a+'_time']) if r[a+'_class'] in FIN else 60 for r in rr]) for a in counts}
    bt={a:mean_sgm([float(r[a+'_time']) for r in both]) for a in counts}
    gains=[r['instance'] for r in rr if r['base_class'] not in FIN and r['cand_class'] in FIN]
    losses=[r['instance'] for r in rr if r['base_class'] in FIN and r['cand_class'] not in FIN]
    borderline=[r['instance'] for r in rr if r['instance'] in gains+losses and any(r[a+'_class'] in FIN and float(r[a+'_time'])>55 for a in counts)]
    from fractions import Fraction
    slow=[r for r in rr if Fraction(str(r['cand_time']))>2*Fraction(str(r['base_time'])) and Fraction(str(r['cand_time']))-Fraction(str(r['base_time']))>5]
    return dict(instances=len(rr),counts=counts,finished=finished,sgm=times,sgm_ratio=times['cand']/times['base'],both_finished=len(both),both_finished_sgm=bt,both_finished_sgm_ratio=bt['cand']/bt['base'] if bt['base'] else None,gained=gains,lost=losses,net_finished=len(gains)-len(losses),borderline_flips=sorted(borderline),large_slowdowns=slow,wrong=[r for r in rr if 'wrong' in (r['base_class'],r['cand_class'])],new_wrong_class=[r['instance'] for r in rr if r['cand_class']=='wrong' and r['base_class']!='wrong'],both_limit=sum(r['base_class']==r['cand_class']=='limit' for r in rr))

intake=js(PACKET/'artifact-intake.json')
for f,rec in intake['files'].items():
    b=read(rec['source']);check('intake '+f,digest(b)==rec['sha256'] and len(b)==rec['bytes'])
    if 'copy' in rec: check('canonical bytes '+f,read(rec['copy'])==b)
run=js(RAW/'run.json'); summary=js(RAW/'summary.json'); csvrows=rows(RAW/'instances.csv')
official=obj(REPORT,BENCH,'sets/full.txt').decode().splitlines()
check('official 1609 unique',len(official)==len(set(official))==1609)
check('CSV names/order', [r['instance'] for r in csvrows]==sorted(official))
check('exact source/options/profile',run['arms']['base']['sha']==BASE and run['arms']['cand']['sha']==HEAD and run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'DISCOPT_BOOK_CUTS':'1'} and all(run[k]==v for k,v in dict(solver='discopt',set='full',time_limit=60,memory_mb=16000,workers=24,cpus=None,shift=1,results_recipe='ef1da1dff85c',bench_commit=BENCH,host='dantzig.ecn.purdue.edu').items()))
records=[json.loads(s) for s in read(RAW/'results.jsonl').splitlines()]
check('raw records 3218 exact Cartesian product',len(records)==3218 and collections.Counter((r['name'],r['arm']) for r in records)==collections.Counter((n,a) for n in official for a in ['base','cand']))
recs={(r['name'],r['arm']):r for r in records}
check('automatic CPU all records',all(r['cpu'] is None for r in records))
check('raw complete process contract',all((r['rc']==-9 and r['killed'] and r['status'] in (None,'time_limit')) or (r['rc']==0 and not r['killed'] and r['milp_concurrent_cross']=='0' and r['discopt_version']=='0.9.1.dev0') for r in records))
pin=obj(REPORT,BENCH,'data/minlplib.sha256').decode()
DATA=Path('/home/sgusev/minlp-bench-data/minlplib')
for ln in pin.splitlines():
    sha,f=ln.split(); check('pinned '+f,digest(read(DATA/f))==sha)
refs={r['name']:r for r in csv.DictReader(io.StringIO(read(DATA/'instancedata.csv').decode()),delimiter=';')}
derived=[]
for n in sorted(official):
    ref=refs[n]; row={'instance':n,'ref_primal':ref.get('primalbound'),'ref_dual':ref.get('dualbound')}
    for a in ['base','cand']:
        r=recs[n,a];c=independent_class(r,ref)
        row.update({a+'_class':c,a+'_status':r['status'],a+'_time':round(r['wall'],2),a+'_objective':r['objective'],a+'_bound':r['bound'],a+'_nodes':r['nodes'],a+'_gap':round(gap(number(r['objective']),number(r['bound'])),6) if c=='limit' else None})
    derived.append(row)
stream=io.StringIO(newline=''); w=csv.DictWriter(stream,fieldnames=list(csvrows[0]));w.writeheader();w.writerows(derived)
check('independent CSV exact bytes all cells',stream.getvalue().encode()==read(RAW/'instances.csv'))

def quality(ns):
    lim=[n for n in ns if all(independent_class(recs[n,a],refs[n])=='limit' for a in ['base','cand'])]
    qrows=[]
    for n in lim:
        s=-1 if refs[n].get('objsense')=='max' else 1
        vals={a:{k:(s*number(recs[n,a][k]) if number(recs[n,a][k]) is not None else None) for k in ['objective','bound']} for a in ['base','cand']}
        p=number(refs[n]['primalbound']);p=s*p if p is not None else None
        q={'instance':n,'sense':refs[n]['objsense'],'reference_primal':p}
        for a in ['base','cand']:
            o,b=vals[a]['objective'],vals[a]['bound']
            q[a]={**vals[a], 'raw_objective':recs[n,a]['objective'],'raw_bound':recs[n,a]['bound'],'nodes':recs[n,a]['nodes'],'final_gap':gap(o,b),'primal_gap':gap(o,p),'dual_gap':gap(b,p)}
        q['incumbent_change']=change(vals['base']['objective'],vals['cand']['objective'])
        q['bound_change']=change(-vals['base']['bound'] if vals['base']['bound'] is not None else None,-vals['cand']['bound'] if vals['cand']['bound'] is not None else None)
        q['gap_worsening']=[k for k in ['final_gap','primal_gap','dual_gap'] if q['cand'][k]>q['base'][k]]
        qrows.append(q)
    known=[q for q in qrows if q['reference_primal'] is not None]
    avg=lambda seq:sum(seq)/len(seq) if seq else None
    result={'instances':len(lim),'with_reference':len(known),'incumbents':[sum(q[a]['objective'] is not None for q in qrows) for a in ['base','cand']], 'final_gap':[avg([q[a]['final_gap'] for q in qrows]) for a in ['base','cand']], 'primal_gap':[avg([q[a]['primal_gap'] for q in known]) for a in ['base','cand']], 'dual_gap':[avg([q[a]['dual_gap'] for q in known]) for a in ['base','cand']]}
    for k in ['incumbent_change','bound_change']:result[k]=dict(collections.Counter(q[k] for q in qrows))
    return result,qrows
q,qrows=quality(sorted(official))
rawderived=[{**r, **{a+'_time':recs[r['instance'],a]['wall'] for a in ['base','cand']}} for r in derived]
full=metrics(derived);rawfull=metrics(rawderived)
calcsummary=dict(names=len(official),wrong=[r['instance'] for r in derived if 'wrong' in (r['base_class'],r['cand_class'])],gained=full['gained'],lost=full['lost'],classes={c:[full['counts'][a][c] for a in ['base','cand']] for c in CLASSES},killed=[sum(recs[n,a]['killed'] for n in official) for a in ['base','cand']],sgm=[rawfull['sgm'][a] for a in ['base','cand']],limits=q)
def approx_equal(a,b):
    if isinstance(a,dict):return a.keys()==b.keys() and all(approx_equal(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(approx_equal(x,y) for x,y in zip(a,b))
    if isinstance(a,float):return math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12)
    return a==b
check('independent full summary all fields',approx_equal(calcsummary,summary))

ready=js(RELEASE/'ready.json');manifest=js(RELEASE/'ready-manifest.json')
check('pre-outcome ready timestamp',ready['recorded_utc']<'2026-10-30T03:10:02' and ready['exact_head']==HEAD and ready['exact_base']==BASE and ready['ready'])
for f,h in manifest['files_sha256'].items():check('release seal '+f,digest(read(RELEASE/f))==h)
for f,h in ready['source_files_sha256'].items():check('immutable solver '+f,digest(obj(SOLVER,HEAD,f))==h)
check('only sealed solver diff files',set(subprocess.check_output(['git','-C',str(SOLVER),'diff','--name-only',BASE,HEAD],text=True).splitlines())==set(ready['source_files_sha256']))
census=js(RELEASE/'structural-census.json');leads=read(RELEASE/'raw-source-leads.txt').decode().splitlines();affected=read(RELEASE/'affected.txt')
check('primary full exact bytes',affected==obj(REPORT,BENCH,'sets/full.txt'))
check('census official names once',len(census['rows'])==1609 and collections.Counter(r['name'] for r in census['rows'])==collections.Counter(official))
check('lead declaration reproduced from census',leads==[r['name'] for r in census['rows'] if r.get('raw_centers')] and len(leads)==41 and len(set(leads))==41)
with zipfile.ZipFile(DATA/'minlplib_nl.zip') as z:
    zn={Path(n).stem:n for n in z.namelist() if n.endswith('.nl')}
    for r in census['rows']:
        b=read(DATA/'nl'/(r['name']+'.nl')); check('official NL/census/archive '+r['name'], digest(b)==r['input_sha256'] and len(b)==r['bytes'] and b==z.read(zn[r['name']]))
save('census.json',{'scan_refusals':dict(collections.Counter(r.get('scan_refusal','none') for r in census['rows'])),'scan_errors':[r for r in census['rows'] if 'scan_error' in r],'rows':census['rows'],'raw_leads':leads})
for f in ['declare_cohort.py','seal_qualification.py','final-e6e0e0e8/run_checks.py','final-e6e0e0e8/check_one.py']:read(RELEASE/f)
qual=js(RELEASE/'final-e6e0e0e8/qualification.json')
for r in qual['activation']:
    check('local activation receipt '+r['name'],digest(read(r['path']))==r['sha256'])
check('local activation 3x8 rows',len(qual['activation'])==3 and all(r['exported_native_rows']==8 for r in qual['activation']))
pubroot=REPORT/'report/data/theory-development/jc03-solver-qualification'
pub=js(pubroot/'publication-manifest.json')
pc=0
for e in pub['entries']:
    if not e['publication_relative_path'].startswith('discopt/'):continue
    b=read(pubroot/e['publication_relative_path']); check('published '+e['publication_relative_path'],digest(b)==e['publication_sha256'] and len(b)==e['publication_bytes'])
    if e.get('encoding')=='identity':check('published original '+e['publication_relative_path'],b==read(e['source']))
    pc+=1

origin=REPORT/'report/data/discopt-count-frontier/40616068911'
originraw=Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')
originrun=js(origin/'run.json');originrows=rows(origin/'instances.csv');prior=[json.loads(s) for s in read(originraw/'results.jsonl').splitlines()];priorbase=[r for r in prior if r['arm']=='base'];nowbase=[r for r in records if r['arm']=='base']
check('BASE raw exact objects and original order',priorbase==nowbase and len(priorbase)==1609)
check('BASE raw serialized bytes',b''.join(s+b'\n' for s in read(originraw/'results.jsonl').splitlines() if json.loads(s)['arm']=='base')==b''.join(s+b'\n' for s in read(RAW/'results.jsonl').splitlines() if json.loads(s)['arm']=='base'))
check('BASE canonical CSV every base cell',all({k:v for k,v in r.items() if k.startswith('base_') or k.startswith('ref_') or k=='instance'}=={k:v for k,v in s.items() if k.startswith('base_') or k.startswith('ref_') or k=='instance'} for r,s in zip(csvrows,originrows)))
check('origin full source/profile/options matches',all(run[k]==originrun[k] for k in ['solver','set','time_limit','memory_mb','workers','cpus','shift','results_recipe','host','platform','bench_commit']) and originrun['arms']['base']['sha']==BASE and originrun['arms']['base']['opts']=={} and originrun['base_reused_from'] is None and run['base_reused_from']==dict(run=originrun['dir'],measured=originrun['finished']))
key={k:run[k] for k in ['solver','time_limit','workers','memory_mb','cpus','host']};key.update(sha=BASE,recipe=run['results_recipe'],opts={},instances=sorted(official));cachekey=digest(json.dumps(key,sort_keys=True).encode())[:16]

noise=REPORT/'report/data/discopt-baseline/40441271447';nr=js(noise/'run.json');ns=js(noise/'summary.json');nrows=rows(noise/'instances.csv');read(noise/'report.md')
check('noise same source and invariant fields',nr['arms']['base']['sha']==nr['arms']['cand']['sha']==BASE and all(nr[k]==run[k] for k in ['solver','set','time_limit','memory_mb','shift','host','platform']) and all(nr['arms'][a]['opts']=={} for a in ['base','cand']) and sorted(r['instance'] for r in nrows)==sorted(official))
check('noise approved historical profile',nr['workers']==48 and nr['cpus']==list(range(48)) and nr['results_recipe']=='c83b22f43a69' and nr['base_reused_from'] is None)
check('noise summary CSV class identities',all(ns['classes'][c]==[sum(r[a+'_class']==c for r in nrows) for a in ['base','cand']] for c in CLASSES))
noiseview=metrics(nrows);noiselead=metrics([r for r in nrows if r['instance'] in leads])
bs=[r for r in nrows if all(r[a+'_class'] in FIN for a in ['base','cand'])];diffs=sorted(abs(float(r['cand_time'])-float(r['base_time'])) for r in bs)
noiseextra={'common_finished_absolute_delta_median':statistics.median(diffs),'p95_nearest_rank':diffs[math.ceil(.95*len(diffs))-1],'max':max(diffs),'exact_status_differences':sum(r['base_status']!=r['cand_status'] for r in nrows),'exact_objective_differences':sum(r['base_objective']!=r['cand_objective'] for r in nrows),'exact_bound_differences':sum(r['base_bound']!=r['cand_bound'] for r in nrows),'exact_node_differences':sum(r['base_nodes']!=r['cand_nodes'] for r in nrows),'raw_summary_sgm':ns['sgm'],'raw_summary_ratio':ns['sgm'][1]/ns['sgm'][0]}

leadrows=[r for r in derived if r['instance'] in leads];leadq,leadqr=quality(sorted(leads))
views={'full':full,'primary_affected':full,'raw_source_leads':metrics(leadrows),'raw_precision_full':rawfull,'raw_precision_leads':metrics([r for r in rawderived if r['instance'] in leads]),'historical_noise_full':noiseview,'historical_noise_raw_leads':noiselead,'historical_noise_details':noiseextra,'full_paired_limit':q,'raw_leads_paired_limit':leadq}
save('independent-metrics.json',views)
save('paired-limit-all.json',qrows)
save('paired-limit-adverse.json',[q for q in qrows if q['incumbent_change']=='worse' or q['bound_change']=='worse' or q['gap_worsening']])
save('all-rows.json',derived)
save('completion-losses.json',[{'instance':n,'reference':refs[n],'base':recs[n,'base'],'cand':recs[n,'cand'],'csv':next(r for r in derived if r['instance']==n),'census':next(r for r in census['rows'] if r['name']==n)} for n in full['lost']])
save('raw-kills.json',[r for r in records if r['killed']])
save('finished-without-incumbent.json',[r for r in records if independent_class(r,refs[r['name']]) in FIN and number(r['objective']) is None])

def fieldstats(vs):return {'n':len(vs),'sum':sum(vs),'median':statistics.median(vs) if vs else None,'max':max(vs) if vs else None}
cost={}
for a in ['base','cand']:
    rr=[r for r in records if r['arm']==a];cost[a]={'wall':fieldstats([r['wall'] for r in rr]),'load_time':fieldstats([r['load_time'] for r in rr if 'load_time' in r]),'solver_time':fieldstats([r['solver_time'] for r in rr if 'solver_time' in r]),'residual_wall':fieldstats([r['wall']-r['load_time']-r['solver_time'] for r in rr if 'solver_time' in r and 'load_time' in r]),'wall_gt60':sum(r['wall']>60 for r in rr),'wall_gt120':sum(r['wall']>120 for r in rr),'solver_gt60':sum(r.get('solver_time',0)>60 for r in rr),'solver_gt120':sum(r.get('solver_time',0)>120 for r in rr),'finished_wall_gt60':[r['name'] for r in rr if r['wall']>60 and independent_class(r,refs[r['name']]) in FIN], 'raw_status_counts':dict(collections.Counter(str(r['status']) for r in rr)), 'missing_incumbents':sum(number(r['objective']) is None for r in rr),'missing_bounds':sum(number(r['bound']) is None for r in rr)}
cost['uncapped_increases_gt5']=[{'instance':n,'base':recs[n,'base'],'cand':recs[n,'cand'],'delta':recs[n,'cand']['wall']-recs[n,'base']['wall']} for n in sorted(official) if recs[n,'cand']['wall']-recs[n,'base']['wall']>5]
cost['every_wall_overrun']=[r for r in records if r['wall']>60]
cost['unverified']=[{'record':r,'reference':refs[r['name']]} for r in records if independent_class(r,refs[r['name']])=='unverified']
cost['slowdowns_raw']=rawfull['large_slowdowns'];cost['slowdowns_csv']=full['large_slowdowns']
cost['all_finished_deltas']=[{'instance':r['instance'],'raw_wall_delta':recs[r['instance'],'cand']['wall']-recs[r['instance'],'base']['wall'],'load_delta':recs[r['instance'],'cand'].get('load_time',0)-recs[r['instance'],'base'].get('load_time',0),'solve_delta':recs[r['instance'],'cand'].get('solver_time',0)-recs[r['instance'],'base'].get('solver_time',0),'base_nodes':r['base_nodes'],'cand_nodes':r['cand_nodes']} for r in derived if all(r[a+'_class'] in FIN for a in ['base','cand'])]
save('costs.json',cost)

# Reproduce using immutable harness only after independent calculations are saved.
benchbytes=obj(REPORT,BENCH,'bench.py');(OUT/'bench-measured.py').write_bytes(benchbytes)
scope={'__name__':'review_b_import','__file__':str(OUT/'bench-measured.py')};exec(compile(benchbytes,'bench-measured.py','exec'),scope);scope['DATA']=DATA
check('independent classification matches immutable harness every record',all(independent_class(r,refs[r['name']])==scope['classify'](r,refs[r['name']]) for r in records))
regen=OUT/'harness-regenerated';regen.mkdir(exist_ok=True)
for f in ['run.json','results.jsonl']:(regen/f).write_bytes(read(RAW/f))
with (OUT/'harness-report-stdout.txt').open('w') as log,contextlib.redirect_stdout(log):scope['report'](regen)
for f in ['instances.csv','summary.json','report.md']:check('immutable harness regenerated exact '+f,(regen/f).read_bytes()==read(RAW/f))

# Preserve shared initial dirty state read-only; no repository status/index writes.
preserved=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
presbad=[]
for f,h in preserved['files'].items():
    p=Path(preserved['root'])/f
    if not p.exists() or digest(p.read_bytes())!=h:presbad.append(f)
save('preservation-check.json',{'manifest':inputs['/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'],'count':len(preserved['files']),'mismatches':presbad,'note':'Read only. Concurrent coordinator may add files; no repository index command executed.'})
save('source-receipt.json',{'reviewer':{'identity':'independent DATA reviewer B; current T3 /root review-only task','model':'gpt-6.1-sol','reasoning_effort':'ultra','independent_of_author_and_parallel_DATA_reviewer':True,'consulted_parallel_DATA_or_cost_research':False},'source':{'base':BASE,'candidate':HEAD,'harness':BENCH,'recipe':run['results_recipe']},'profile':run,'cache':{'key':key,'key_sha256_prefix':cachekey,'origin':originrun,'raw_base_identity':True,'csv_base_identity':True,'remote_cache_file_read':False},'published_discopt_files_verified':pc,'inputs':inputs,'checks':checks,'all_pass':all(c['pass'] for c in checks)})
print(json.dumps({'full':full,'leads':views['raw_source_leads'],'noise':noiseview,'noise_details':noiseextra,'quality':q,'lead_quality':leadq,'cost_compact':{a:{k:v for k,v in cost[a].items()} for a in ['base','cand']},'uncapped_increases_gt5':[(r['instance'],r['delta']) for r in cost['uncapped_increases_gt5']],'adverse_quality_rows':sum(q['incumbent_change']=='worse' or q['bound_change']=='worse' or bool(q['gap_worsening']) for q in qrows),'cachekey':cachekey,'checks':len(checks),'preserved_mismatches':presbad},indent=2))
