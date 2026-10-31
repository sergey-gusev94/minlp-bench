"""Independent saved-record intake. No solver or campaign program is imported."""
from pathlib import Path
from collections import Counter
import csv
import datetime as dt
import gzip
import hashlib
import io
import json
import math
import re
import stat
import subprocess
import zipfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
RUN = B / 'benchmarks/discopt-jc01-41142523410'
OUT = RUN / 'intake/independent-20261031'
OLD = B / 'benchmarks/discopt-jc01-41125218340'
PREV = OLD / 'intake/independent-20261030'
HARNESS = '255831890a6a446257916e8f9e2df039976a9456'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
CAND = 'ef302b5661f42f420ff1c9c74d3448ab164ecce5'
FIN = {'solved', 'unverified'}
TL = 60.0
INPUTS = {}
FINDINGS = []
(OUT / 'captured').mkdir(exist_ok=True)
(OUT / 'registers').mkdir(exist_ok=True)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    path = Path(path)
    raw = path.read_bytes()
    INPUTS[str(path)] = {'bytes': len(raw), 'sha256': digest(raw)}
    return raw


def load(path):
    return json.loads(read(path))


def write(name, obj):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, indent=2, allow_nan=False) + '\n')


def capture(path, name):
    raw = read(path)
    dest = OUT / 'captured' / name
    dest.write_bytes(raw)
    return raw


def gitfile(commit, rel):
    raw = subprocess.check_output(['git', '-C', '/home/sgusev/repo/minlp-bench', 'show', commit + ':' + rel])
    INPUTS['git:/home/sgusev/repo/minlp-bench:' + commit + ':' + rel] = {'bytes': len(raw), 'sha256': digest(raw)}
    (OUT / 'captured' / (commit[:10] + '-' + rel.replace('/', '__'))).write_bytes(raw)
    return raw


def check(name, condition, detail=None):
    FINDINGS.append({'id': name, 'passed': bool(condition), 'detail': detail})


def number(v):
    try:
        x = float(v)
    except (TypeError, ValueError):
        return None
    return x if math.isfinite(x) else None


def tolerance(x):
    return 1e-6 + 1e-4 * max(1., abs(x))


def sense(ref):
    return -1 if ref.get('objsense') == 'max' else 1


def classify(rec, ref):
    status = rec.get('status')
    killed = bool(rec.get('killed'))
    if status == 'error' or (status is None and not killed):
        return 'error'
    sign = sense(ref)
    primal, dual = number(ref.get('primalbound')), number(ref.get('dualbound'))
    obj, bnd = number(rec.get('objective')), number(rec.get('bound'))
    try:
        infeas = sign * float(ref.get('dualbound')) == math.inf
    except (TypeError, ValueError):
        infeas = False
    violations = [status == 'infeasible' and primal is not None,
                  infeas and obj is not None,
                  primal is not None and bnd is not None and sign * (bnd - primal) > tolerance(primal),
                  dual is not None and obj is not None and sign * (dual - obj) > tolerance(dual)]
    if any(violations):
        return 'wrong'
    if status == 'optimal':
        if primal is None:
            return 'limit' if killed else 'unverified'
        if obj is None or sign * (obj - primal) > tolerance(primal):
            return 'wrong'
        return 'limit' if killed else 'solved'
    if status == 'infeasible':
        return 'limit' if killed else ('solved' if infeas else 'unverified')
    return 'limit'


def gap(a, b):
    if a is None or b is None:
        return 1.0
    if abs(a-b) <= tolerance(b):
        return 0.0
    return 1.0 if a*b < 0 else abs(a-b)/max(abs(a), abs(b))


def compare_low(base, cand):
    if base is None or cand is None:
        return int(base is None) - int(cand is None)
    return 1 if cand < base - tolerance(base) else (-1 if cand > base + tolerance(base) else 0)


def sgm(values):
    return math.exp(sum(math.log(x+1.) for x in values)/len(values))-1. if values else None


def close(a, b):
    if isinstance(a, dict) and isinstance(b, dict):
        return set(a) == set(b) and all(close(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(close(x, y) for x,y in zip(a,b))
    if isinstance(a, (float,int)) and isinstance(b, (float,int)):
        return math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12)
    return a == b


protected = load(B / 'preserved-worktree.json')
protected_before = {}
staged_before = set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for rel, expected in protected['files'].items():
    raw = (R/rel).read_bytes()
    protected_before[rel] = digest(raw)
check('protected_before_exact_unstaged', all(protected_before[k] == v and k not in staged_before for k,v in protected['files'].items()), {'files':len(protected_before)})
write('protected-files.json', {'expected':protected['files'], 'before':protected_before, 'perpetual_index_or_HEAD_lock':False})

run = load(RUN/'canonical/run.json')
summary = load(RUN/'canonical/summary.json')
rawbytes = read(RUN/'canonical/results.jsonl')
rawrecs = [json.loads(line) for line in rawbytes.splitlines()]
csvbytes = read(RUN/'canonical/instances.csv')
csvrows = list(csv.DictReader(io.StringIO(csvbytes.decode(),newline='')))
reportbytes = read(RUN/'canonical/report.md')
download = load(RUN/'acquisition/download-receipt.json')
workflow = load(RUN/'acquisition/workflow-run.json')
jobs = load(RUN/'acquisition/workflow-jobs.json')
arts = load(RUN/'acquisition/workflow-artifacts.json')
zipbytes = read(RUN/'acquisition/artifact-13021213044.zip')
logbytes = read(RUN/'acquisition/workflow-logs.zip')
check('workflow_complete_success', workflow['status']=='completed' and workflow['conclusion']=='success' and workflow['id']==41142523410)
check('workflow_harness_source', workflow['head_sha']==HARNESS)
check('artifact_digest', digest(zipbytes)=='85bd7e132e7e3b7cc13c2639fe32e8451b0ce303e7cf0a5a892bcba73fe0882f' and arts['artifacts'][0]['digest']=='sha256:'+digest(zipbytes))
zipmembers = []
with zipfile.ZipFile(io.BytesIO(zipbytes)) as z:
    for inf in z.infolist():
        rb = z.read(inf)
        check('artifact_member_'+inf.filename, rb==read(RUN/'canonical'/inf.filename))
        zipmembers.append({'name':inf.filename,'bytes':len(rb),'sha256':digest(rb),'date_time':inf.date_time,'external_attr':inf.external_attr,'CRC':inf.CRC})
check('artifact_exact_five_members', {x['name'] for x in zipmembers}=={'run.json','summary.json','instances.csv','report.md','results.jsonl'} and len(zipmembers)==5)
logmembers = []
benchmark_log = ''
with zipfile.ZipFile(io.BytesIO(logbytes)) as z:
    for inf in z.infolist():
        rb=z.read(inf)
        logmembers.append({'name':inf.filename,'bytes':len(rb),'sha256':digest(rb),'date_time':inf.date_time,'external_attr':inf.external_attr,'CRC':inf.CRC})
        if inf.filename.endswith('/3_Run benchmark.txt'):
            benchmark_log=rb.decode(errors='replace');(OUT/'captured/workflow-benchmark-log.txt').write_bytes(rb)
        if inf.filename.endswith('/2_Run actions_checkout@v4.txt'):
            (OUT/'captured/workflow-checkout-log.txt').write_bytes(rb)
write('captured/ZIP-member-manifests.json', {'artifact':zipmembers,'workflow_logs':logmembers})

sourcefiles=['bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt','data/minlplib.sha256','sets/full.txt','.github/workflows/bench.yml']
measured = {f:gitfile(HARNESS,f) for f in sourcefiles}
fullnames = [s.strip() for s in measured['sets/full.txt'].decode().splitlines() if s.strip() and not s.startswith('#')]
refgzip=capture(PREV/'captured/instancedata.csv.gz','instancedata.csv.gz')
refbytes=gzip.decompress(refgzip)
check('reference_matches_measured_pin', digest(refbytes)=='0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283')
refs={r['name']:r for r in csv.DictReader(io.StringIO(refbytes.decode()),delimiter=';')}
capture(R/'PROTOCOL.md','context-PROTOCOL.md')
capture(R/'report/tools/README.md','context-tools-README.md')
expectedprofile={'solver':'discopt','set':'full','time_limit':60.,'memory_mb':16000,'workers':24,'cpus':None,'shift':1.,'results_recipe':'ef1da1dff85c','bench_commit':HARNESS,'host':'dantzig.ecn.purdue.edu'}
check('measured_profile', all(run[k]==v for k,v in expectedprofile.items()), expectedprofile)
check('measured_exact_source_options',run['arms']['base']['sha']==BASE and run['arms']['base']['opts']=={} and run['arms']['cand']['sha']==CAND and run['arms']['cand']['ref']==CAND and run['arms']['cand']['opts']=={'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE':'1'})
check('reported_BASE_reuse_origin',run['base_reused_from']=={'run':'/local/scratch/a/sgusev/minlp-bench-data/runs/40616068911-discopt-full','measured':'2026-10-28T00:26:20.770985'} and run['arms']['base']['build'] is None)
check('worker_settings',all(x.get('cpu') is None for x in rawrecs) and all(x.get('milp_concurrent_cross')=='0' for x in rawrecs if 'milp_concurrent_cross' in x))
check('complete_distinct_pairs',len(rawrecs)==3218 and len({(x['name'],x['arm']) for x in rawrecs})==3218 and {x['name'] for x in rawrecs}==set(fullnames) and all(x['arm'] in ('base','cand') for x in rawrecs))
records={(x['name'],x['arm']):x for x in rawrecs}
names=sorted(fullnames)
for n in names:
    for arm in ('base','cand'):
        records[n,arm]['class']=classify(records[n,arm],refs.get(n,{}))
csvmap={x['instance']:x for x in csvrows}
check('all_raw_classifications_match_CSV',all(records[n,a]['class']==csvmap[n][a+'_class'] for n in names for a in ('base','cand')),{'classified':3218})

def quality(n):
    ref=refs.get(n,{})
    get=lambda arm,key: None if number(records[n,arm].get(key)) is None else sense(ref)*number(records[n,arm].get(key))
    ob,oc,bb,bc=get('base','objective'),get('cand','objective'),get('base','bound'),get('cand','bound')
    return {'incumbent':compare_low(ob,oc),'bound':compare_low(None if bb is None else -bb,None if bc is None else -bc),
            'base_final_gap':gap(ob,bb),'cand_final_gap':gap(oc,bc),'base_objective_min':ob,'cand_objective_min':oc,'base_bound_min':bb,'cand_bound_min':bc}


def metrics(subset, rounded=False, data=records):
    def cls(n,a):return data[n,a]['class']
    def wall(n,a):return round(data[n,a]['wall'],2) if rounded else data[n,a]['wall']
    charged=lambda n,a:wall(n,a) if cls(n,a) in FIN else TL
    both=[n for n in subset if cls(n,'base') in FIN and cls(n,'cand') in FIN]
    gains=[n for n in subset if cls(n,'base') not in FIN and cls(n,'cand') in FIN]
    losses=[n for n in subset if cls(n,'base') in FIN and cls(n,'cand') not in FIN]
    border=lambda n:any(cls(n,a) in FIN and wall(n,a)>55 for a in ('base','cand'))
    sm=[sgm([charged(n,a) for n in subset]) for a in ('base','cand')]
    cm=[sgm([wall(n,a) for n in both]) for a in ('base','cand')]
    return {'names':len(subset),'finished':[sum(cls(n,a) in FIN for n in subset) for a in ('base','cand')],
            'common_finished':len(both),'gains':gains,'losses':losses,'raw_net_finished':len(gains)-len(losses),
            'borderline_gains':[n for n in gains if border(n)],'borderline_losses':[n for n in losses if border(n)],
            'clear_net_context':sum(not border(n) for n in gains)-sum(not border(n) for n in losses),
            'sgm':sm,'full_ratio':sm[1]/sm[0] if sm[0] else None,'common_finished_sgm':cm,
            'common_finished_ratio':cm[1]/cm[0] if cm[0] else None,'wall_sum':[sum(wall(n,a) for n in subset) for a in ('base','cand')]}


rawmetrics=metrics(names);csvmetrics=metrics(names,True)
cohort=['stockcycle']
cohortraw=metrics(cohort);cohortcsv=metrics(cohort,True)
paired=[n for n in names if all(records[n,a]['class']=='limit' for a in ('base','cand'))]
anylimit=[n for n in names if any(records[n,a]['class']=='limit' for a in ('base','cand'))]
known=[n for n in paired if number(refs.get(n,{}).get('primalbound')) is not None]
change=lambda key: Counter(quality(n)[key] for n in paired if any(number(records[n,a].get('objective' if key=='incumbent' else 'bound')) is not None for a in ('base','cand')))
cnt={k:change(k) for k in ('incumbent','bound')}
limsummary={'instances':len(paired),'with_reference':len(known),'incumbents':[sum(number(records[n,a].get('objective')) is not None for n in paired) for a in ('base','cand')],
 'final_gap':[sum(quality(n)[a+'_final_gap'] for n in paired)/len(paired) for a in ('base','cand')],
 'primal_gap':[sum(gap(quality(n)[a+'_objective_min'],sense(refs[n])*number(refs[n]['primalbound'])) for n in known)/len(known) for a in ('base','cand')],
 'dual_gap':[sum(gap(quality(n)[a+'_bound_min'],sense(refs[n])*number(refs[n]['primalbound'])) for n in known)/len(known) for a in ('base','cand')],
 'incumbent_change':{'better':cnt['incumbent'][1],'worse':cnt['incumbent'][-1],'same':cnt['incumbent'][0],'missing':len(paired)-sum(cnt['incumbent'].values())},
 'bound_change':{'better':cnt['bound'][1],'worse':cnt['bound'][-1],'same':cnt['bound'][0],'missing':len(paired)-sum(cnt['bound'].values())}}
reconstructed={'names':len(names),'wrong':[n for n in names if any(records[n,a]['class']=='wrong' for a in ('base','cand'))],
 'gained':rawmetrics['gains'],'lost':rawmetrics['losses'],
 'classes':{cl:[sum(records[n,a]['class']==cl for n in names) for a in ('base','cand')] for cl in ('solved','unverified','limit','wrong','error')},
 'killed':[sum(bool(records[n,a].get('killed')) for n in names) for a in ('base','cand')],'sgm':rawmetrics['sgm'],'limits':limsummary}
check('entire_summary_reconstructed', close(reconstructed,summary))
write('reconstructed-summary.json',reconstructed)

cols=['instance','ref_primal','ref_dual']+[a+'_'+k for a in ('base','cand') for k in ('class','status','time','objective','bound','gap','nodes')]
stream=io.StringIO(newline='');writer=csv.DictWriter(stream,fieldnames=cols);writer.writeheader()
reconrows=[]
for n in names:
    row={'instance':n,'ref_primal':refs.get(n,{}).get('primalbound'),'ref_dual':refs.get(n,{}).get('dualbound')}
    for a in ('base','cand'):
        rec=records[n,a]
        row.update({a+'_class':rec['class'],a+'_status':rec['status'],a+'_time':round(rec['wall'],2),a+'_objective':rec.get('objective'),a+'_bound':rec.get('bound'),a+'_nodes':rec.get('nodes'),a+'_gap':round(gap(number(rec.get('objective')),number(rec.get('bound'))),6) if rec['class']=='limit' else None})
    reconrows.append(row);writer.writerow(row)
reconbytes=stream.getvalue().encode();(OUT/'reconstructed-instances.csv').write_bytes(reconbytes)
check('entire_CSV_byte_exact',reconbytes==csvbytes,{'rows':1609,'fields':len(cols)*1609,'bytes':len(csvbytes)})

origin=R/'report/data/discopt-onehot-transport-floor/41036228871/packet/intake/origin40616068911'
originrun=load(origin/'run.json');originraw=gzip.decompress(read(origin/'results.jsonl.gz'));origincsv=gzip.decompress(read(origin/'instances.csv.gz'))
originrecs=[json.loads(x) for x in originraw.splitlines()];originmap={x['name']:x for x in originrecs if x['arm']=='base'}
basebytes=b'\n'.join(x for x in rawbytes.splitlines() if json.loads(x)['arm']=='base')+b'\n'
originbase=b'\n'.join(x for x in originraw.splitlines() if json.loads(x)['arm']=='base')+b'\n'
(OUT/'captured/current-BASE-filtered.jsonl').write_bytes(basebytes)
check('origin_BASE_raw_exact',basebytes==originbase,{'origin_run':40616068911,'raw_BASE_sha256':digest(basebytes)})
ocsv=list(csv.DictReader(io.StringIO(origincsv.decode(),newline='')));omap={x['instance']:x for x in ocsv}
basecols=['instance','ref_primal','ref_dual']+[c for c in cols if c.startswith('base_')]
check('origin_BASE_CSV_exact',all({k:csvmap[n][k] for k in basecols}=={k:omap[n][k] for k in basecols} for n in names))
check('origin_profile_matches',all(originrun[k]==run[k] for k in ['solver','set','time_limit','memory_mb','workers','cpus','shift','results_recipe','host','bench_commit']) and originrun['arms']['base']['sha']==BASE and originrun['arms']['base']['opts']=={})
check('origin_descriptor_time_matches',run['base_reused_from']['measured']==originrun['finished'])
key={'solver':'discopt','sha':BASE,'recipe':run['results_recipe'],'opts':{},'instances':names,'time_limit':60.,'workers':24,'memory_mb':16000,'cpus':None,'host':run['host']}
cachehash=digest(json.dumps(key,sort_keys=True).encode())
write('cache-contract.json',{'key':key,'serialized_key_sha256':cachehash,'derived_cache_id':cachehash[:16],'reported_BASE_origin':run['base_reused_from'],'raw_BASE_sha256':digest(basebytes),'remote_cache_read':False,'evidence':'Measured fresh-write/cache contract plus exact retained origin BASE raw and CSV identity; no remote cache file read.'})

oldrun=load(OLD/'artifact-originals/run.json');oldraw=read(OLD/'artifact-originals/results.jsonl');oldrecs={(x['name'],x['arm']):x for x in map(json.loads,oldraw.splitlines())}
for n in names:
    for a in ('base','cand'):oldrecs[n,a]['class']=classify(oldrecs[n,a],refs.get(n,{}))
oldbase=b'\n'.join(x for x in oldraw.splitlines() if json.loads(x)['arm']=='base')+b'\n'
check('R1_and_R2_BASE_raw_exact',oldbase==basebytes)
check('R1_R2_profile_unchanged',all(oldrun[k]==run[k] for k in expectedprofile) and oldrun['arms']['base']==run['arms']['base'] and oldrun['base_reused_from']==run['base_reused_from'])
previousanalysis=load(PREV/'analysis.json');previousreceipt=load(PREV/'receipt.json');capture(PREV/'report.md','old-R1-intake-report.md')
history=OLD/'historical-noise-originals/canonical';hrun=load(history/'run.json');hraw=read(history/'results.jsonl');hrecords={(x['name'],x['arm']):x for x in map(json.loads,hraw.splitlines())}
for n in names:
    for a in ('base','cand'):hrecords[n,a]['class']=classify(hrecords[n,a],refs.get(n,{}))
hcsv=read(history/'instances.csv');hsummary=load(history/'summary.json')
capture(PREV/'captured/historical-to-measured-harness-diff.txt','historical-to-measured-harness-diff.txt')
check('historical_source_and_fixed_profile',hrun['arms']['base']['sha']==BASE and hrun['arms']['cand']['sha']==BASE and all(hrun[k]==run[k] for k in ['solver','set','time_limit','memory_mb','shift','host']))
check('historical_execution_profile_distinct',hrun['workers']==48 and hrun['cpus']==list(range(48)) and run['workers']==24 and run['cpus'] is None)

repair=B/'native-pilots/discopt-jc01-fallback-result-repair'
ready=load(repair/'ready.json');check('qualified_requested_source_ready',ready['head']==CAND and ready['base']==BASE and ready['cohort']==cohort and ready['default']=='OFF')
for rev in ready['reviews']:
    receipt=load(repair/rev['receipt']);check('source_receipt_'+rev['reviewer'],digest((repair/rev['receipt']).read_bytes())==rev['sha256'] and receipt.get('verdict')=='PASS')
rootdispatch=B/'jc01-repair-root-predispatch/root'
for f in ['ROOT-source-acceptance-and-repeat-release.json','dispatch-submission.json','repeat-dispatch-receipt.json','CLOSEOUT-MANIFEST.json']:
    capture(rootdispatch/f,'ROOT-'+f)
capture(B/'diagnostics/discopt-affine-native-acquisition/ready.json','ordinary-cancellation-diagnostic-ready.json')
capture(B/'diagnostics/discopt-affine-native-acquisition/diagnostic-disposition.json','ordinary-cancellation-diagnostic-disposition.json')

registers={}
allcases=[];qualityrows=[];r1comparisons=[];adverse=[];favorable=[];alltimes=[]
for n in names:
    br,cr=records[n,'base'],records[n,'cand'];q=quality(n)
    case={'name':n,'reference':{k:refs.get(n,{}).get(k) for k in ['objsense','primalbound','dualbound']},'base':br,'cand':cr,'CSV':csvmap[n],'quality':q}
    allcases.append(case)
    if n in paired:qualityrows.append(case)
    at=[];ft=[]
    if n in rawmetrics['losses']:at.append('completion_loss')
    if n in rawmetrics['gains']:ft.append('completion_gain')
    if q['incumbent']<0:at.append('worse_incumbent')
    if q['bound']<0:at.append('worse_bound')
    if q['incumbent']>0:ft.append('better_incumbent')
    if q['bound']>0:ft.append('better_bound')
    if cr['wall']>br['wall']:at.append('larger_raw_wall_descriptive')
    if cr['wall']<br['wall']:ft.append('smaller_raw_wall_descriptive')
    if cr.get('killed') and not br.get('killed'):at.append('candidate_only_kill')
    if br.get('killed') and not cr.get('killed'):ft.append('base_only_kill')
    if at:adverse.append({'name':n,'tags':at,'base':br,'cand':cr})
    if ft:favorable.append({'name':n,'tags':ft,'base':br,'cand':cr})
    old=oldrecs[n,'cand']
    r1comparisons.append({'name':n,'old_source':'bd5948afd2051bf44833dd07fbbbf405dbbea83c','new_source':CAND,'old_run':41125218340,'new_run':41142523410,'old_candidate':old,'new_candidate':cr,
                          'changed_fields':[k for k in ['class','status','objective','bound','nodes','rc','killed','wall','load_time','solver_time'] if old.get(k)!=cr.get(k)]})
    for arm,rec in [('base',br),('cand',cr)]:
        alltimes.append({'name':n,'arm':arm,'class':rec['class'],'status':rec.get('status'),'wall':rec['wall'],'load_time':rec.get('load_time'),'solver_time':rec.get('solver_time'),
                         'wall_minus_available_load_solve':rec['wall']-rec['load_time']-rec['solver_time'] if number(rec.get('load_time')) is not None and number(rec.get('solver_time')) is not None else None,
                         'cpu_identifier':rec.get('cpu'),'process_returncode':rec['rc'],'killed':rec.get('killed'),'output_tail':rec.get('output_tail')})

def cases(subset):return [next(x for x in allcases if x['name']==n) for n in subset]
registers['finish-gains']=cases(rawmetrics['gains']);registers['finish-losses']=cases(rawmetrics['losses'])
registers['strict-large-slowdowns']=[x for x in allcases if x['cand']['wall']>2*x['base']['wall'] and x['cand']['wall']-x['base']['wall']>5]
registers['strict-large-speedups']=[x for x in allcases if x['base']['wall']>2*x['cand']['wall'] and x['base']['wall']-x['cand']['wall']>5]
registers['wrong-error']=[x for x in allcases if any(x[a]['class'] in {'wrong','error'} for a in ('base','cand'))]
registers['unverified']=[x for x in allcases if any(x[a]['class']=='unverified' for a in ('base','cand'))]
registers['kills']=[x for x in allcases if any(x[a].get('killed') for a in ('base','cand'))]
registers['output-tails']=[x for x in allcases if any('output_tail' in x[a] for a in ('base','cand'))]
registers['overruns-exceptional']=[x for x in alltimes if x['wall']>TL or (number(x['solver_time']) is not None and x['solver_time']>TL) or x['process_returncode']!=0 or x['status'] is None or x['output_tail'] is not None]
registers['paired-limit-quality']=qualityrows;registers['any-limit']=cases(anylimit)
registers['all-adverse']=adverse;registers['all-favorable']=favorable
registers['reference-inversions']=[{'name':n,'reference':refs[n],'difference_min_dual_minus_primal':sense(refs[n])*(number(refs[n]['dualbound'])-number(refs[n]['primalbound'])),'primal_tolerance':tolerance(number(refs[n]['primalbound']))} for n in names if number(refs.get(n,{}).get('primalbound')) is not None and number(refs.get(n,{}).get('dualbound')) is not None and sense(refs[n])*(number(refs[n]['dualbound'])-number(refs[n]['primalbound']))>0]
registers['bound-objective-inversions']=[{'name':n,'arm':a,'record':records[n,a],'min_bound_minus_objective':sense(refs.get(n,{}))*(number(records[n,a]['bound'])-number(records[n,a]['objective'])),'objective_tolerance':tolerance(number(records[n,a]['objective']))} for n in names for a in ('base','cand') if number(records[n,a].get('bound')) is not None and number(records[n,a].get('objective')) is not None and sense(refs.get(n,{}))*(number(records[n,a]['bound'])-number(records[n,a]['objective']))>0]
registers['R1-R2-candidate-comparison']=r1comparisons
registers['all-case-comparisons']=allcases
registers['all-arm-timers']=alltimes
registers['declared-cohort']=cases(cohort)
index=[]
for name,items in registers.items():
    write('registers/'+name+'.json',items)
    index.append({'name':name,'rows':len(items),'JSON':'registers/'+name+'.json'})
write('register-index.json',index)

def timing(arm):
    rr=[records[n,arm] for n in names]
    result={}
    for key in ['wall','load_time','solver_time']:
        vals=[number(x.get(key)) for x in rr]
        result[key]={'available':sum(x is not None for x in vals),'missing':sum(x is None for x in vals),'sum_available':sum(x for x in vals if x is not None),'minimum':min(x for x in vals if x is not None),'maximum':max(x for x in vals if x is not None)}
    result['completely_empty_objective_bound_zero_nodes']=[n for n in names if records[n,arm].get('objective') is None and records[n,arm].get('bound') is None and records[n,arm].get('nodes')==0]
    result['cpu_identifiers']=dict(Counter(str(x.get('cpu')) for x in rr))
    result['CPU_seconds']='UNAVAILABLE';result['peak_RSS']='UNAVAILABLE';result['native_or_feature_time']='UNAVAILABLE'
    return result

empty={a:[n for n in paired if records[n,a].get('objective') is None and records[n,a].get('bound') is None and records[n,a].get('nodes')==0] for a in ('base','cand')}
qualitysets={k:[n for n in paired if quality(n)['incumbent' if 'incumbent' in k else 'bound']==(-1 if 'worse' in k else 1)] for k in ['incumbent_worse','incumbent_better','bound_worse','bound_better']}
qualitysets['adverse_union']=sorted(set(qualitysets['incumbent_worse'])|set(qualitysets['bound_worse']))
qualitysets['favorable_union']=sorted(set(qualitysets['incumbent_better'])|set(qualitysets['bound_better']))
qualitysets['adverse_both']=sorted(set(qualitysets['incumbent_worse'])&set(qualitysets['bound_worse']))
qualitysets['overlap_favorable_adverse']=sorted(set(qualitysets['adverse_union'])&set(qualitysets['favorable_union']))
wrong=registers['wrong-error'];unexplained=[x['name'] for x in registers['finish-losses']]
fullguard=csvmetrics['full_ratio']<=1.01
route1=csvmetrics['raw_net_finished']>0 and fullguard
route2=csvmetrics['raw_net_finished']>=0 and fullguard and (csvmetrics['full_ratio']<=.98 or cohortcsv['full_ratio']<=.98)
numeric='ON' if not wrong and not unexplained and (route1 or route2) else 'OFF'
historydiff={k:{'historical':hrun.get(k),'current':run.get(k)} for k in ['workers','cpus','results_recipe','bench_commit'] if hrun.get(k)!=run.get(k)}
r1empty={a:[n for n in names if oldrecs[n,a]['class']=='limit' and oldrecs[n,a].get('objective') is None and oldrecs[n,a].get('bound') is None and oldrecs[n,a].get('nodes')==0] for a in ('base','cand')}
analysis={'status':'PRELIMINARY_UNACCEPTED','official_DATA_vote':False,'ROOT_judgment_or_admission':False,'run':run,'workflow_identity':{k:workflow[k] for k in ['id','status','conclusion','html_url','head_sha','created_at','updated_at']},
 'raw_metrics':rawmetrics,'csv_metrics':csvmetrics,'declared_cohort':cohort,'cohort_raw_metrics':cohortraw,'cohort_csv_metrics':cohortcsv,'summary_reconstructed':reconstructed,
 'historical_noise_raw_full':metrics(names,data=hrecords),'historical_noise_csv_full':metrics(names,True,data=hrecords),'historical_noise_raw_cohort':metrics(cohort,data=hrecords),'historical_noise_csv_cohort':metrics(cohort,True,data=hrecords),
 'historical_profile_differences':historydiff,'historical_noise_scope':'Same source context under recorded approved worker/placement/comment-recipe exception; not current-profile variability or source/profile bridge.',
 'timers':{a:timing(a) for a in ('base','cand')},'paired_limit_quality_sets':qualitysets,'paired_limit_empty_objective_bound_nodes0':empty,'strict_large_slowdowns':[x['name'] for x in registers['strict-large-slowdowns']],
 'new_candidate_kills':[x['name'] for x in allcases if x['cand'].get('killed') and not x['base'].get('killed')],'base_only_kills':[x['name'] for x in allcases if x['base'].get('killed') and not x['cand'].get('killed')],
 'wrong_errors':[x['name'] for x in wrong],'unverified':[x['name'] for x in registers['unverified']],'numerical_default':numeric,'numerical_default_basis':{'no_new_flagged_wrong_error_in_saved_classification':not wrong,'losses_explained':False,'unexplained_losses':unexplained,'raw_net_finished':csvmetrics['raw_net_finished'],'clear_net_context':csvmetrics['clear_net_context'],'full_ratio_guard':fullguard,'route1':route1,'route2':route2,'official_recommendation':False},
 'broad_descriptive_adverse_cases':len(adverse),'broad_descriptive_favorable_cases':len(favorable),'broad_overlap':len({x['name'] for x in adverse}&{x['name'] for x in favorable}),
 'server_activation':'UNKNOWN; canonical artifact has no internal/native trace','actual_runtime_binary_dependency_closure':'UNKNOWN; metadata records requested/resolved SHA and paths, not binary/executable attestation',
 'BASE_raw_and_CSV_origin_identity':'PASS_RETAINED_40616068911','remote_cache_read':False,'derived_cache_id':cachehash[:16],
 'canonical_naive_host_window':{'started':run['started'],'finished':run['finished'],'duration_seconds':(dt.datetime.fromisoformat(run['finished'])-dt.datetime.fromisoformat(run['started'])).total_seconds(),'timezone':'UNSPECIFIED_NAIVE_HOST; not labelled UTC','arm_finish_times':'UNAVAILABLE'},
 'prior_R1_context':{'run':41125218340,'source':oldrun['arms']['cand']['sha'],'status':'PRELIMINARY_UNACCEPTED_UNCHANGED','raw_metrics_recomputed_for_historical_comparison':metrics(names,data=oldrecs),'empty_limit_rows':r1empty,'comparison_scope':'Distinct source/time windows; neither causal repair effect nor per-instance execution/discarded values inferred.'},
 'known_ordinary_baseline_cancellation':'Exact4000 versus false ordinary-certified5000 remains adverse and deferred; no global solver clearance or corpus exemption. PR28 clock repair absent from candidate.',
 'read_only_data_processing_only':True,'unresolved':['Two unexplained borderline completion losses','New candidate parabol_p hard kill; cause unknown','Server activation/ordinary routes and discarded internal values unavailable','Current-profile variability and competing load unavailable','Actual executable/build/runtime/cache closure and CPU/RSS unavailable','Official independent DATA review, actual full report and ROOT judgment/admission pending']}
write('analysis.json',analysis)
check('numerical_default_OFF',numeric=='OFF')
check('paired_quality_changes_match_summary',close(limsummary,summary['limits']))
check('report_summary_key_lines',b'No wrong results in either arm.' in reportbytes and all(n.encode() in reportbytes for n in names))
check('cohort_exact_local_qualification_only',cohort==ready['cohort'])
check('raw_vs_CSV_coherent',csvmetrics['gains']==rawmetrics['gains'] and csvmetrics['losses']==rawmetrics['losses'])
check('all_losses_borderline',set(rawmetrics['losses'])==set(rawmetrics['borderline_losses']))
check('no_candidate_wrong_or_error',not wrong)
check('all_reference_inversions_within_tolerance',all(x['difference_min_dual_minus_primal']<=x['primal_tolerance'] for x in registers['reference-inversions']))

# Standalone reference and endpoint audit is deliberately separate from claims of
# actual point validation or feature activation, neither of which the data provide.
write('findings.json',{'schema':1,'checks':FINDINGS,'passed':sum(x['passed'] for x in FINDINGS),'failed':sum(not x['passed'] for x in FINDINGS),'official_DATA_vote':False})
write('input-manifest.json',INPUTS)
print(json.dumps({'checks':len(FINDINGS),'failed':[x for x in FINDINGS if not x['passed']],'raw':rawmetrics,'csv':csvmetrics,'paired_adverse':len(qualitysets['adverse_union']),'paired_favorable':len(qualitysets['favorable_union']),'strict_slowdowns':analysis['strict_large_slowdowns'],'new_candidate_kills':analysis['new_candidate_kills']},indent=2))
