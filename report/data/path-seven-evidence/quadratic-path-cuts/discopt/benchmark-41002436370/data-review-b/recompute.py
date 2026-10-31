#!/usr/bin/env python3
"""Independent read-only DATA audit. No solver imports or executions."""
import collections, csv, hashlib, io, json, math, pathlib, platform, subprocess, sys, zipfile
P = pathlib.Path
OUT = P(__file__).resolve().parent
REPORT = P('/home/sgusev/worktrees/minlp-campaign-report')
TASK = P('/home/sgusev/work/minlp-theory-speed-20261030')
RUN = OUT.parent / 'download/bench-41002436370'
PACK = TASK / 'quadratic-path-cuts/discopt/release-35233f68/final-194824b5'
CAN = REPORT / 'report/data/discopt-quadratic-path-cuts/41002436370'
ORIGIN = P('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')
NOISE = REPORT / 'report/data/discopt-baseline/40441271447'
DATA = P('/home/sgusev/minlp-bench-data/minlplib')
HARNESS = '255831890a6a446257916e8f9e2df039976a9456'
HEAD = '194824b56f31a1a73c34911c09d44d0a73b7a6cd'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
inventory = {}
def digest(b): return hashlib.sha256(b).hexdigest()
def read(p):
    p=P(p); b=p.read_bytes(); inventory[str(p)]={'sha256':digest(b),'bytes':len(b)}; return b
def js(p): return json.loads(read(p))
def git(repo, ref, path):
    b=subprocess.check_output(['git','-C',str(repo),'show',ref+':'+path]); inventory[f'git:{repo}@{ref}:{path}']={'sha256':digest(b),'bytes':len(b)}; return b
def dump(name,x): (OUT/name).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def table(p): return list(csv.DictReader(io.StringIO(read(p).decode())))
def records(p): return [json.loads(l) for l in read(p).decode().splitlines() if l.strip()]
def finite(v):
    try: v=float(v)
    except (ValueError,TypeError): return None
    return v if math.isfinite(v) else None
def tolerance(v): return 1e-6+1e-4*max(1,abs(v))
def classify(r,ref):
    st=r.get('status'); killed=r.get('killed',False)
    if st=='error' or (st is None and not killed): return 'error'
    sign=-1 if ref.get('objsense')=='max' else 1
    pb,db=finite(ref.get('primalbound')),finite(ref.get('dualbound'))
    o,b=finite(r.get('objective')),finite(r.get('bound'))
    try: infeasible=sign*float(ref.get('dualbound'))==math.inf
    except (ValueError,TypeError): infeasible=False
    if (st=='infeasible' and pb is not None) or (infeasible and o is not None): return 'wrong'
    if pb is not None and b is not None and sign*(b-pb)>tolerance(pb): return 'wrong'
    if db is not None and o is not None and sign*(db-o)>tolerance(db): return 'wrong'
    if st=='optimal':
        if pb is None: return 'limit' if killed else 'unverified'
        if o is None or sign*(o-pb)>tolerance(pb): return 'wrong'
        return 'limit' if killed else 'solved'
    if st=='infeasible': return 'limit' if killed else ('solved' if infeasible else 'unverified')
    return 'limit'
def gap(a,b):
    if a is None or b is None: return 1.0
    if abs(a-b)<=tolerance(b): return 0.0
    return 1.0 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def cmp(a,b):
    if a is None and b is None: return 'missing'
    if a is None: return 'better'
    if b is None: return 'worse'
    return 'better' if b<a-tolerance(a) else 'worse' if b>a+tolerance(a) else 'same'
def sgm(v): return math.expm1(math.fsum(math.log1p(x) for x in v)/len(v)) if v else None
FIN={'solved','unverified'}
refs={r['name']:r for r in csv.DictReader(io.StringIO(read(DATA/'instancedata.csv').decode()),delimiter=';')}
names=[n for n in git(REPORT,HARNESS,'sets/full.txt').decode().splitlines() if n and not n.startswith('#')]
pins=dict(l.split()[::-1] for l in git(REPORT,HARNESS,'data/minlplib.sha256').decode().splitlines())
assert digest(read(DATA/'instancedata.csv'))==pins['instancedata.csv']
assert digest(read(DATA/'minlplib_nl.zip'))==pins['minlplib_nl.zip']
run=js(RUN/'run.json'); summ=js(RUN/'summary.json'); rows=table(RUN/'instances.csv'); raw=records(RUN/'results.jsonl')
assert len(names)==len(set(names))==len(rows)==1609
assert set(r['instance'] for r in rows)==set(names)
assert collections.Counter((r['name'],r['arm']) for r in raw)==collections.Counter((n,a) for n in names for a in ['base','cand'])
assert len(raw)==3218
copies={}
intake=js(OUT.parent/'artifact-intake.json')
for n in ['run.json','summary.json','instances.csv','report.md','results.jsonl']:
    b=read(RUN/n); assert b==read(CAN/n); assert digest(b)==intake['files'][n]['sha256']; copies[n]=inventory[str(RUN/n)]
R={(r['name'],r['arm']):r for r in raw}; CSV={r['instance']:r for r in rows}
for r in raw: r['class']=classify(r,refs.get(r['name'],{}))
assert run['arms']['base']['sha']==BASE and run['arms']['cand']['sha']==HEAD
assert run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'DISCOPT_QUADRATIC_PATH_CUTS':'1'}
assert run['solver']=='discopt' and run['set']=='full' and run['time_limit']==60 and run['shift']==1
assert run['workers']==24 and run['cpus'] is None and run['memory_mb']==16000 and run['bench_commit']==HARNESS
assert run['results_recipe']=='ef1da1dff85c'
diffs=[]
for n in sorted(names):
    ref=refs.get(n,{})
    for k in ['primal','dual']:
        if CSV[n]['ref_'+k] != ref.get(k+'bound',''): diffs.append((n,'ref_'+k))
    for a in ['base','cand']:
        r=R[n,a]
        for k in ['class','status','objective','bound','nodes','time','gap']:
            v=round(r['wall'],2) if k=='time' else (round(gap(finite(r['objective']),finite(r['bound'])),6) if r['class']=='limit' else None) if k=='gap' else r.get(k)
            if CSV[n][a+'_'+k] != ('' if v is None else str(v)): diffs.append((n,a,k,v,CSV[n][a+'_'+k]))
assert not diffs, diffs[:10]
def metrics(ns,rounded=False):
    ns=sorted(ns)
    tm=lambda n,a: float(CSV[n][a+'_time']) if rounded else R[n,a]['wall']
    classes={a:dict(collections.Counter(R[n,a]['class'] for n in ns)) for a in ['base','cand']}
    done=lambda n,a:R[n,a]['class'] in FIN
    both=[n for n in ns if done(n,'base') and done(n,'cand')]
    gained=[n for n in ns if done(n,'cand') and not done(n,'base')]
    lost=[n for n in ns if done(n,'base') and not done(n,'cand')]
    allsg=[sgm([tm(n,a) if done(n,a) else 60 for n in ns]) for a in ['base','cand']]
    bothsg=[sgm([tm(n,a) for n in both]) for a in ['base','cand']]
    return {'instances':len(ns),'classes':classes,'finished':{a:sum(done(n,a) for n in ns) for a in ['base','cand']},'sgm':allsg,'sgm_ratio':allsg[1]/allsg[0], 'both_finished':len(both),'both_finished_sgm':bothsg,'both_finished_sgm_ratio':bothsg[1]/bothsg[0], 'gained':gained,'lost':lost,'net_finished':len(gained)-len(lost),'borderline_flips':[n for n in gained+lost if any(done(n,a) and tm(n,a)>55 for a in ['base','cand'])],'large_slowdowns':[n for n in ns if tm(n,'cand')>2*tm(n,'base') and tm(n,'cand')-tm(n,'base')>5]}
leads=read(PACK/'raw-source-leads.txt').decode().splitlines()
affected=read(PACK/'affected.txt').decode().splitlines()
assert affected==names and len(leads)==len(set(leads))==45 and set(leads)<=set(names)
full=metrics(names); fullcsv=metrics(names,True); subset=metrics(leads); subsetcsv=metrics(leads,True)
paired=[]
for n in sorted(names):
    if not all(R[n,a]['class']=='limit' for a in ['base','cand']): continue
    ref=refs.get(n,{}); sign=-1 if ref.get('objsense')=='max' else 1
    val=lambda v: None if finite(v) is None else sign*finite(v)
    o=[val(R[n,a]['objective']) for a in ['base','cand']]; b=[val(R[n,a]['bound']) for a in ['base','cand']]; p=val(ref.get('primalbound'))
    neg=lambda x:None if x is None else -x
    paired.append({'name':n,'sense':ref.get('objsense'),'reference_primal':finite(ref.get('primalbound')),'reference_dual':finite(ref.get('dualbound')),'base':R[n,'base'],'cand':R[n,'cand'],'incumbent_change':cmp(*o),'bound_change':cmp(*map(neg,b)),'final_gap':[gap(o[i],b[i]) for i in [0,1]],'primal_gap':[gap(o[i],p) for i in [0,1]] if p is not None else None,'dual_gap':[gap(b[i],p) for i in [0,1]] if p is not None else None})
known=[r for r in paired if r['reference_primal'] is not None]
lim={'instances':len(paired),'with_reference':len(known),'incumbents':[sum(finite(r[a]['objective']) is not None for r in paired) for a in ['base','cand']], 'final_gap':[sum(r['final_gap'][i] for r in paired)/len(paired) for i in [0,1]], 'primal_gap':[sum(r['primal_gap'][i] for r in known)/len(known) for i in [0,1]], 'dual_gap':[sum(r['dual_gap'][i] for r in known)/len(known) for i in [0,1]], 'incumbent_change':dict(collections.Counter(r['incumbent_change'] for r in paired)), 'bound_change':dict(collections.Counter(r['bound_change'] for r in paired))}
expected={'names':1609,'wrong':[n for n in sorted(names) if any(R[n,a]['class']=='wrong' for a in ['base','cand'])], 'gained':full['gained'],'lost':full['lost'],'classes':{c:[full['classes'][a].get(c,0) for a in ['base','cand']] for c in ['solved','unverified','limit','wrong','error']},'killed':[sum(R[n,a]['killed'] for n in names) for a in ['base','cand']],'sgm':full['sgm'],'limits':lim}
def equal(a,b):
    if isinstance(a,dict): return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    if isinstance(a,list): return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    if isinstance(a,float): return math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12)
    return a==b
assert equal(expected,summ),(expected,summ)
originrun=js(ORIGIN/'run.json'); originraw=records(ORIGIN/'results.jsonl')
originB=[r for r in originraw if r['arm']=='base']; currentB=[{k:v for k,v in r.items() if k!='class'} for r in raw if r['arm']=='base']
assert originB==currentB
originbytes=b''.join(l+b'\n' for l in read(ORIGIN/'results.jsonl').splitlines() if json.loads(l)['arm']=='base')
currentbytes=b''.join(l+b'\n' for l in read(RUN/'results.jsonl').splitlines() if json.loads(l)['arm']=='base')
assert originbytes==currentbytes
origincanon=REPORT/'report/data/discopt-count-frontier/40616068911'
for n in ['run.json','summary.json','report.md','instances.csv']: assert read(ORIGIN/n)==read(origincanon/n)
oc={r['instance']:r for r in table(origincanon/'instances.csv')}
assert all(all(CSV[n][k]==oc[n][k] for k in CSV[n] if k.startswith('base_') or k.startswith('ref_')) for n in names)
assert run['base_reused_from']=={'run':originrun['dir'],'measured':originrun['finished']}
for k in ['solver','set','time_limit','memory_mb','workers','cpus','shift','results_recipe','host','platform','bench_commit']: assert run[k]==originrun[k]
assert originrun['base_reused_from'] is None
key={'solver':'discopt','sha':BASE,'recipe':run['results_recipe'],'opts':{},'instances':sorted(names),'time_limit':60.0,'workers':24,'memory_mb':16000,'cpus':None,'host':run['host']}
cachekey=digest(json.dumps(key,sort_keys=True).encode())[:16]
ready=js(PACK/'ready.json'); manifest=js(PACK/'manifest.json')
seal=[]
for rel,h in manifest['files_sha256'].items():
    actual=digest(read(PACK/rel));
    if actual!=h: seal.append({'path':rel,'expected':h,'actual':actual})
assert not seal,seal
assert digest(read(PACK/'ready.json'))==manifest['ready_sha256']
for rel,h in ready['source_files_sha256'].items():
    b=git('/home/sgusev/repo/discopt-dev',HEAD,rel); assert digest(b)==h and b==read(PACK/'sources'/rel)
bindings=[]
def checkrefs(x,trail='ready'):
    if isinstance(x,dict):
        if 'path' in x and 'sha256' in x:
            p=P(x['path']); item={'field':trail,'path':str(p),'expected':x['sha256']}
            if p.exists(): item['actual']=digest(read(p));item['status']='PASS' if item['actual']==x['sha256'] else 'MISMATCH'
            elif p.name=='remote-pr.json' and (PACK/'remote-pr.json').exists(): raise AssertionError()
            else: item['status']='MISSING'
            bindings.append(item)
        for k,v in x.items(): checkrefs(v,trail+'.'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x): checkrefs(v,trail+f'[{i}]')
checkrefs(ready)
census=js(PACK/'structural-census.json'); corpus=js(PACK/'corpus-verification.json')
assert len(census['rows'])==1609 and set(r['name'] for r in census['rows'])==set(names)
assert [r['name'] for r in census['rows'] if r.get('raw_nonbinary_path_lead')]==leads
assert sum('scan_refusal' in r for r in census['rows'])==924 and sum('scan_error' in r for r in census['rows'])==0
with zipfile.ZipFile(DATA/'minlplib_nl.zip') as z:
    zipped={P(n).stem:n for n in z.namelist() if n.endswith('.nl')}
    for r in census['rows']:
        b=read(DATA/'nl'/(r['name']+'.nl')); assert digest(b)==r['input_sha256']==corpus['input_sha256'][r['name']] and len(b)==r['bytes']; assert b==z.read(zipped[r['name']])
noise=js(NOISE/'run.json'); noiserows=table(NOISE/'instances.csv'); noisesummary=js(NOISE/'summary.json');read(NOISE/'report.md')
assert {r['instance'] for r in noiserows}==set(names)
assert noise['arms']['base']['sha']==noise['arms']['cand']['sha']==BASE
assert noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={}
for k in ['solver','set','time_limit','memory_mb','host','shift']: assert run[k]==noise[k]
def csvmetrics(rs):
    finish=lambda r,a:r[a+'_class'] in FIN
    bs=[r for r in rs if all(finish(r,a) for a in ['base','cand'])]
    s=[sgm([float(r[a+'_time']) if finish(r,a) else 60 for r in rs]) for a in ['base','cand']]
    both=[sgm([float(r[a+'_time']) for r in bs]) for a in ['base','cand']]
    return {'instances':len(rs),'finished':[sum(finish(r,a) for r in rs) for a in ['base','cand']], 'classes':{a:dict(collections.Counter(r[a+'_class'] for r in rs)) for a in ['base','cand']},'sgm':s,'sgm_ratio':s[1]/s[0],'both_finished':len(bs),'both_finished_sgm':both,'both_finished_sgm_ratio':both[1]/both[0], 'flips':[r['instance'] for r in rs if finish(r,'base')!=finish(r,'cand')]}
process={}
for a in ['base','cand']:
    rs=[R[n,a] for n in sorted(names)]
    process[a]={'status_counts':dict(collections.Counter(str(r['status']) for r in rs)), 'rc_counts':dict(collections.Counter(str(r['rc']) for r in rs)), 'cpu_counts':dict(collections.Counter(str(r['cpu']) for r in rs)), 'killed':[r for r in rs if r['killed']], 'nonzero_rc':[r for r in rs if r['rc']!=0], 'unverified':[r for r in rs if r['class']=='unverified'], 'missing_objective':sum(finite(r['objective']) is None for r in rs),'missing_bound':sum(finite(r['bound']) is None for r in rs),'wall_sum':sum(r['wall'] for r in rs),'wall_sgm_uncapped_all':sgm([r['wall'] for r in rs]),'over60':[r for r in rs if r['wall']>60], 'finished_over60':[r for r in rs if r['class'] in FIN and r['wall']>60], 'finished_over55':[r for r in rs if r['class'] in FIN and r['wall']>55], 'timing_fields':{k:{'present':sum(k in r for r in rs),'sum':sum(r.get(k,0) for r in rs)} for k in ['load_time','solver_time']},'missing_timing':[r['name'] for r in rs if not all(k in r for k in ['load_time','solver_time'])], 'negative_residual':[r['name'] for r in rs if 'solver_time' in r and r['wall']-r['load_time']-r['solver_time']<0]}
adverse=[r for r in paired if r['incumbent_change']=='worse' or r['bound_change']=='worse']
refstats={'missing_metadata':[n for n in names if n not in refs], 'finite_primal':sum(finite(refs[n].get('primalbound')) is not None for n in names),'finite_dual':sum(finite(refs[n].get('dualbound')) is not None for n in names),'missing_finite_primal':[n for n in names if finite(refs[n].get('primalbound')) is None], 'missing_finite_dual':[n for n in names if finite(refs[n].get('dualbound')) is None]}
for n in ['PROTOCOL.md','report/tools/analyze_run.py','README.md','report/chapters/quadratic-path-qualified.tex','report/chapters/evidence/jc02-discopt-draft.tex','report/topics/theory/quadratic-path-cuts.tex','report/data/next-results-evidence/copy-omission-manifest.json']:read(REPORT/n)
for n in ['bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt','.github/workflows/bench.yml']:git(REPORT,HARNESS,n)
read(TASK/'protocol-preflight.md');read(TASK/'handoffs/path-discopt-data-r1.md')
before=js('/tmp/minlp-before-task.json'); preserved=[]
for p,h in before['dirty'].items():
    b=read(REPORT/p)
    if digest(b)!=h:preserved.append(p)
dump('preservation-check.json',{'manifest':'/tmp/minlp-before-task.json','files':len(before['dirty']),'mismatches':preserved})
assert not preserved
dump('metrics.json',{'full_raw':full,'full_csv':fullcsv,'prospective45_raw':subset,'prospective45_csv':subsetcsv,'limits':lim,'noise_full_csv':csvmetrics(noiserows),'noise_prospective45_csv':csvmetrics([r for r in noiserows if r['instance'] in leads]),'reference':refstats})
dump('paired-limit-all.json',paired);dump('paired-limit-adverse.json',adverse);dump('process.json',process)
dump('identity.json',{'run':run,'canonical_download':copies,'raw_records':len(raw),'unique_pairs':len(R),'csv_cell_mismatches':diffs,'summary_matches':True,'base_origin':originrun,'base_raw_subset_sha256':digest(currentbytes),'base_raw_subset_bytes':len(currentbytes),'base_raw_byte_identity':True,'base_csv_identity':True,'cache_key':key,'cache_key_digest':cachekey,'historical_noise':noise,'seal_files':len(manifest['files_sha256']),'seal_mismatches':seal,'ready_bindings':bindings,'source_hashes':ready['source_files_sha256'],'census':{k:v for k,v in census.items() if k!='rows'}, 'runtime':{'python':sys.version,'platform':platform.platform()}})
dump('row-evidence.json',[{'name':n,'raw_source_lead':n in leads,'census':next(r for r in census['rows'] if r['name']==n),'reference':refs[n],'base':R[n,'base'],'cand':R[n,'cand']} for n in sorted(set(full['lost']+full['large_slowdowns']+['nvs13','nvs18','cvxnonsep_pcon40']))])
dump('source-inventory.json',inventory)
print(json.dumps({'full':full,'prospective45':subset,'limits':lim,'noise':csvmetrics(noiserows),'bindings_not_pass':[r for r in bindings if r['status']!='PASS'],'adverse_rows':len(adverse),'process':{a:{k:v for k,v in x.items() if k not in ['over60','finished_over55','killed','nonzero_rc','unverified']} for a,x in process.items()}},indent=2))
