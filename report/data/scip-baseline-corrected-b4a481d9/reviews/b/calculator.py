"""Reviewer B's fresh complete exact-data reader. Archived programs are never executed.

Only Python stdlib is imported. Reads the frozen actual report and archive in
memory; writes only this review directory. Classification and numerical rules
are independently expressed from the measured harness's documented semantics.
"""
import collections
import csv
import datetime
import hashlib
import io
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import tarfile
from fractions import Fraction
import zipfile
import zlib

OUT = Path(__file__).resolve().parent
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = R/'report/data/scip-baseline-corrected-b4a481d9'
EXPECTED_FRAME = '899ed7e86e41a7aadeaad343690104164edc1dd3b9ad14a99c78692ad037668c'
ARMS = ('base', 'cand')
CLASSES = ('solved', 'unverified', 'limit', 'wrong', 'error')
DONE = {'solved', 'unverified'}
FIELDS = ('status','objective','bound','nodes','rc','killed')
CHECKS = []
INPUTS = {}

def h(b): return hashlib.sha256(b).hexdigest()
def raw(p):
    b = p.read_bytes()
    INPUTS[str(p)] = {'bytes':len(b), 'sha256':h(b)}
    return b
def obj(p): return json.loads(raw(p))
def save(n, x):
    (OUT/n).write_text(json.dumps(x, indent=2, sort_keys=True, allow_nan=False)+'\n')
def check(label, value, details=None):
    CHECKS.append({'check':label, 'PASS':bool(value), 'details':details})
    if not value:
        save('failed-checks.json', CHECKS)
        raise AssertionError(label+': '+str(details))
def same(a,b, floating=False):
    if isinstance(a,dict) and isinstance(b,dict):
        return a.keys()==b.keys() and all(same(a[k],b[k],floating) for k in a)
    if isinstance(a,list) and isinstance(b,list):
        return len(a)==len(b) and all(same(x,y,floating) for x,y in zip(a,b))
    if floating and isinstance(a,(int,float)) and isinstance(b,(int,float)) and not isinstance(a,bool) and not isinstance(b,bool):
        return math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12)
    return type(a)==type(b) and a==b
def finite(v):
    try: f=float(v)
    except (ValueError,TypeError): return None
    return f if math.isfinite(f) else None
def epsilon(v): return 0.000001+0.0001*max(1.0,abs(v))
def classify(record, ref):
    st=record.get('status'); killed=record.get('killed',False)
    if st=='error' or st is None and not killed: return 'error'
    direction=-1.0 if ref.get('objsense')=='max' else 1.0
    primal=finite(ref.get('primalbound')); dual=finite(ref.get('dualbound'))
    incumbent=finite(record.get('objective')); bound=finite(record.get('bound'))
    try: proven_infeasible=direction*float(ref.get('dualbound'))==math.inf
    except (ValueError,TypeError): proven_infeasible=False
    contradictions=[st=='infeasible' and primal is not None,
                    proven_infeasible and incumbent is not None,
                    primal is not None and bound is not None and direction*(bound-primal)>epsilon(primal),
                    dual is not None and incumbent is not None and direction*(dual-incumbent)>epsilon(dual)]
    if any(contradictions):return 'wrong'
    if st=='optimal':
        if primal is None:return 'limit' if killed else 'unverified'
        if incumbent is None or direction*(incumbent-primal)>epsilon(primal):return 'wrong'
        return 'limit' if killed else 'solved'
    if st=='infeasible':return 'limit' if killed else ('solved' if proven_infeasible else 'unverified')
    return 'limit'
def delta_lower(b,c):
    if b is None and c is None:return None
    if b is None:return 1
    if c is None:return -1
    difference=c-b
    return -1 if difference>epsilon(b) else (1 if difference< -epsilon(b) else 0)
def relative_gap(a,b):
    if a is None or b is None:return 1.0
    if abs(a-b)<=epsilon(b):return 0.0
    if a*b<0:return 1.0
    return abs(a-b)/max(abs(a),abs(b))
def minimize(name,value):
    v=finite(value)
    return v if v is None or REF.get(name,{}).get('objsense')!='max' else -v
def sg(values):
    if not values:return None
    return math.exp(math.fsum(math.log(1.0+t) for t in values)/len(values))-1.0
def divide(b,c):return c/b if b is not None and b>0 else None
def average(xs):return sum(xs)/len(xs) if xs else None
def canonical(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def write_lines(name, rows):
    data=b''.join(canonical(x) for x in rows)
    (OUT/name).write_bytes(data)
    return h(data)

frame_bytes=raw(D/'review-input-manifest.json')
check('Frozen input frame SHA256',h(frame_bytes)==EXPECTED_FRAME)
frame=json.loads(frame_bytes)
for rel, info in frame['files'].items():
    b=raw(R/rel)
    check('Frozen file: '+rel,h(b)==info['sha256'] and len(b)==info['bytes'])
identity_frame=obj(D/'review-identity-evidence.json')
for role, ref in identity_frame['evidence'].items():check('Evidence hash: '+role,h(raw(R/ref['path']))==ref['sha256'])
identity=identity_frame['identity']
check('No input acceptance or freeze',identity_frame['freeze'] is False and identity_frame['ROOT_acceptance'] is False)

with tarfile.open(D/'intake.tar.gz') as archive:
    contents={m.name.removeprefix('intake/'):archive.extractfile(m).read() for m in archive if m.isfile()}
def archived(name):
    b=contents[name]
    INPUTS['intake.tar.gz::'+name]={'bytes':len(b),'sha256':h(b)}
    return b
def aj(name):return json.loads(archived(name))
manifest=aj('MANIFEST.json')
check('Original intake manifest count and complete archive',manifest['file_count']==103 and len(manifest['files'])==103 and set(contents)==set(manifest['files'])|{'MANIFEST.json'})
for n,info in manifest['files'].items():check('Original intake: '+n,h(archived(n))==info['sha256'] and len(archived(n))==info['bytes'])
check('Manifest preservation exact',raw(D/'intake-MANIFEST.json')==archived('MANIFEST.json'))
for p in (D/'tables').iterdir():check('Exact copied table: '+p.name,raw(p)==archived('tables/'+p.name))
check('Exact author leaf and complete readable account',raw(D/'report-ready.tex')==archived('report-ready.tex') and raw(D/'self-evidence.md')==archived('self-evidence.md'))
receipt=aj('github/download-receipt.json')
api=aj('github/artifact.json')
check('API artifact identity/digest',api['id']==receipt['artifact_id']==13060592106 and api['name']==receipt['artifact_name']=='bench-41243606306' and api['digest']==receipt['api_digest']=='sha256:'+h(archived('github/original-artifact.zip')))
zip_results=[]
for zname,key,root,digestkey in [('original-artifact.zip','members','artifact/','zip_sha256'),('workflow-logs.zip','log_members','github/logs/','workflow_log_zip_sha256')]:
    zb=archived('github/'+zname)
    check('ZIP hash '+zname,h(zb)==receipt[digestkey])
    with zipfile.ZipFile(io.BytesIO(zb)) as z:
        check('ZIP all CRCs '+zname,z.testzip() is None)
        check('ZIP complete members '+zname,set(z.namelist())=={x['member'] for x in receipt[key]})
        for x in receipt[key]:
            b=z.read(x['member']); info=z.getinfo(x['member'])
            check('ZIP member '+zname+'::'+x['member'],len(b)==x['bytes'] and h(b)==x['sha256'] and zlib.crc32(b)==x['crc']==info.CRC and b==archived(root+x['member']))
            zip_results.append({'zip':zname,'member':x['member'],'bytes':len(b),'sha256':h(b),'CRC':info.CRC})
for n in ('run.json','summary.json','results.jsonl','report.md','instances.csv'):
    check('Exact canonical artifact '+n,raw(D/'41243606306'/n)==archived('artifact/'+n))
with tarfile.open(D/'accepted-freeze-tooling.tar.gz') as a:
    tools={m.name.removeprefix('accepted-freeze-tooling/'):a.extractfile(m).read() for m in a if m.isfile()}
tm=json.loads(raw(D/'accepted-freeze-tooling-MANIFEST.json'))
check('Accepted tooling custody only; no new source audit',len(tm['files'])==60 and set(tools)==set(tm['files'])|{'artifact-manifest.json'})
for n,info in tm['files'].items():check('Tooling custody '+n,h(tools[n])==info['sha256'] and len(tools[n])==info['bytes'])

run=aj('artifact/run.json'); old_run=aj('inputs/old-to-b4/run.json')
gh=aj('github/run.json'); request=aj('inputs/transition/self-dispatch-request.json')
check('Successful exact official workflow',gh['id']==41243606306 and gh['head_sha']==identity['profile']['bench_commit'] and gh['status']=='completed' and gh['conclusion']=='success' and gh['run_attempt']==1)
check('Complete real profile serialized types',same({k:run[k] for k in identity['profile']},identity['profile']))
check('Expected current full profile',same(identity['profile'],{'solver':'scip','set':'full','time_limit':60.0,'memory_mb':16000,'workers':24,'cpus':None,'shift':1.0,'bench_commit':'255831890a6a446257916e8f9e2df039976a9456','results_recipe':'ec76801e5129','host':'dantzig.ecn.purdue.edu','platform':'Linux-5.15.0-325.220.5.el9uek.x86_64-x86_64-with-glibc2.34'}))
check('Both arms exact source/options/build',all(run['arms'][a]['sha']==identity['commit']=='b4a481d944097755c652877421d4d40ba043f3fa' and run['arms'][a]['opts']=={} and run['arms'][a]['ref']=='baseline' for a in ARMS) and run['arms']['base']['build']==run['arms']['cand']['build']==old_run['arms']['cand']['build'])
check('Fresh BASE actual no reuse',request['inputs']['fresh_base'] is True and 'base_reused_from' in run and run['base_reused_from'] is None)
check('Real run directory/source window',run['dir'].endswith('/41243606306-scip-full') and datetime.datetime.fromisoformat(run['started'])<datetime.datetime.fromisoformat(run['finished']) and datetime.datetime.fromisoformat(run['started']).tzinfo is None and datetime.datetime.fromisoformat(run['finished']).tzinfo is None)
bindings=aj('inputs/bindings.json')
for i in bindings['inputs']:
    if 'copy' in i:check('Captured original binding '+i['copy'],h(archived(i['copy']))==i['sha256'] and len(archived(i['copy']))==i['bytes'])
    if 'git_commit' in i:
        b=subprocess.check_output(['git','show',i['git_commit']+':'+i['git_path']],cwd=R)
        check('Read-only Git object exact '+i['git_path'],b==archived(i['copy']))
harness=archived('inputs/harness/bench.py').decode()
workflow=archived('inputs/harness/.github/workflows/bench.yml').decode()
check('Measured ordinary profile contract tokens',all(s in harness for s in ['SCIP_PARSE = 2','SOPLEX_REF = "v8.1.0"','PAPILO_REF = "v3.0.2"','"lp/threads": 1','"parallel/maxnthreads": 1','hard = 1.5 * tl + 30','"OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"']) and '--fresh-base' in workflow)
source_judgment=aj('inputs/transition/ROOT-adoption-judgment.json'); old_judgment=aj('inputs/old-to-b4/ROOT-judgment.json'); moved=aj('inputs/transition/actual-moved-receipt.json')
check('Accepted exact-b4 source and old-to-fixed antecedents',source_judgment['new_baseline_commit']==identity['commit'] and old_judgment['candidate']==identity['commit'] and old_judgment['official_DATA_accepted'] is True and all(r['verdict']=='PASS' and r['full_scope'] for r in old_judgment['reviews'].values()) and moved['new_commit']==identity['commit'] and moved['new_annotated_tag_object']==identity['annotated_tag'] and moved['baseline_frozen'] is False)

reference_bytes=archived('inputs/instancedata.csv')
pinlines=archived('inputs/harness/data/minlplib.sha256').decode().splitlines()
pins={x.split()[1]:x.split()[0] for x in pinlines if x.strip()}
check('Reference data exact pinned digest',pins['instancedata.csv']==h(reference_bytes))
REF={r['name']:r for r in csv.DictReader(io.StringIO(reference_bytes.decode()),delimiter=';')}
full_list=[l.strip() for l in archived('inputs/harness/sets/full.txt').decode().splitlines() if l.strip() and not l.lstrip().startswith('#')]
names=sorted(full_list)
lines=archived('artifact/results.jsonl').decode().splitlines(); records=[json.loads(l) for l in lines]
rows={(r['name'],r['arm']):r for r in records}
check('Every original name and both arms',len(names)==len(set(names))==1609 and len(rows)==len(records)==3218 and set(rows)=={(n,a) for n in names for a in ARMS})
check('Every CPU null, valid wall, raw numeric finite',all(r['cpu'] is None and math.isfinite(r['wall']) and r['wall']>=0 and all(not isinstance(v,float) or math.isfinite(v) for v in r.values()) for r in records))
klass={key:classify(r,REF.get(key[0],{})) for key,r in rows.items()}
csv_rows=list(csv.DictReader(io.StringIO(archived('artifact/instances.csv').decode())))
check('CSV complete sorted names',len(csv_rows)==1609 and [r['instance'] for r in csv_rows]==names)
ci={r['instance']:r for r in csv_rows}
columns=['instance','ref_primal','ref_dual']+[a+'_'+k for a in ARMS for k in ['class','status','time','objective','bound','gap','nodes']]
generated=[]
for n in names:
    x={'instance':n,'ref_primal':REF.get(n,{}).get('primalbound'),'ref_dual':REF.get(n,{}).get('dualbound')}
    for a in ARMS:
        r=rows[n,a]
        for k,v in [('class',klass[n,a]),('status',r['status']),('time',round(r['wall'],2)),('objective',r['objective']),('bound',r['bound']),('gap',round(relative_gap(finite(r['objective']),finite(r['bound'])),6) if klass[n,a]=='limit' else None),('nodes',r['nodes'])]:x[a+'_'+k]=v
    check('Every CSV field '+n,all(ci[n][k]==('' if v is None else str(v)) for k,v in x.items()))
    generated.append(x)
s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=columns);w.writeheader();w.writerows(generated)
check('Byte-exact whole CSV independent reconstruction',s.getvalue().encode()==archived('artifact/instances.csv'))
(OUT/'instances-recalculated.csv').write_bytes(s.getvalue().encode())

cohort_defs=aj('inputs/cohorts.json')
cohorts={'full':names}
for k,defn in cohort_defs.items():
    if k=='JC04-original':
        original=aj('inputs/cohorts/jc04-original-binding.json')
        ns=[n.removesuffix('.nl') for n in original['structural_expected_names']]
        check('JC04 original binding identity',defn['binding']['source_sha256']==h(archived('inputs/cohorts/jc04-original-binding.json')) and defn['binding']['structural_expected_names']==original['structural_expected_names'])
    else:
        declaration=archived('inputs/cohorts/'+k+'.txt')
        ns=[n.strip() for n in declaration.decode().splitlines() if n.strip() and not n.startswith('#')]
        check('Declared cohort digest '+k,h(declaration)==defn['sha256'])
    check('Exact declaration names '+k,ns==defn['names'] and len(ns)==len(set(ns))==defn['count'] and set(ns)<=set(names))
    cohorts[k]=ns
check('All seven declared cohort counts',dict((k,len(v)) for k,v in cohorts.items())=={'full':1609,'JC04-original':9,'binary-aliases':57,'boolean-lowreach':55,'grid-counts':6,'integer-energy':6,'integer-quadratic':15,'reflection-rescue':6})
def metrics(ns, rounded):
    common=[n for n in ns if all(klass[n,a] in DONE for a in ARMS)]
    def wall(n,a):return float(ci[n][a+'_time']) if rounded else rows[n,a]['wall']
    full_sgm=[sg([wall(n,a) if klass[n,a] in DONE else 60.0 for n in ns]) for a in ARMS]
    common_sgm=[sg([wall(n,a) for n in common]) for a in ARMS]
    gained=[n for n in ns if klass[n,'cand'] in DONE and klass[n,'base'] not in DONE]
    lost=[n for n in ns if klass[n,'base'] in DONE and klass[n,'cand'] not in DONE]
    return {'instances':len(ns),'classes':{a:{c:sum(klass[n,a]==c for n in ns) for c in CLASSES} for a in ARMS},'sgm':full_sgm,'ratio':divide(*full_sgm),'common_finished':len(common),'common_sgm':common_sgm,'common_ratio':divide(*common_sgm),'noise_absolute_ratio_minus_one':abs(divide(*full_sgm)-1) if divide(*full_sgm) is not None else None,'gained':gained,'lost':lost,'class_flips':[n for n in ns if klass[n,'base']!=klass[n,'cand']],'borderline_flips':[n for n in gained+lost if any(klass[n,a] in DONE and wall(n,a)>55 for a in ARMS)]}
noise={k:{'names':ns,'raw':metrics(ns,False),'csv':metrics(ns,True)} for k,ns in cohorts.items()}
check('All raw/CSV full/common cohort noise fields',same(noise,aj('tables/source-bound-noise.json'),True))
save('noise-recalculated.json',noise)

lim=[n for n in names if all(klass[n,a]=='limit' for a in ARMS)]
pairs=[]
for n in names:
    b,c=[rows[n,a] for a in ARMS]
    oc=[minimize(n,x['objective']) for x in [b,c]];bc=[minimize(n,x['bound']) for x in [b,c]]
    od=delta_lower(*oc); bd=delta_lower(*[None if v is None else -v for v in bc])
    d=c['wall']-b['wall']; flags=[]
    if klass[n,'base']!=klass[n,'cand']:flags+=['class_flip']
    for cls in ['wrong','error']:
        if cls in [klass[n,a] for a in ARMS]:flags.append(cls)
    if b['killed'] or c['killed']:flags.append('kill')
    if abs(d)>5:flags.append('absolute_wall_delta_over5s')
    if c['wall']>2*b['wall'] and d>5:flags.append('severe_raw_slowdown')
    rb,rc=[Fraction(ci[n][a+'_time']) for a in ARMS]
    if rc>2*rb and rc-rb>5:flags.append('severe_csv_slowdown')
    if od in [-1,1]:flags.append('incumbent_better' if od==1 else 'incumbent_worse')
    if bd in [-1,1]:flags.append('bound_better' if bd==1 else 'bound_worse')
    if any(x['status'] in ['unbounded','inf_or_unbd','memory_limit'] for x in [b,c]):flags.append('special_status')
    margins={}
    for a in ARMS:
        r=rows[n,a];sign=-1 if REF.get(n,{}).get('objsense')=='max' else 1
        p=finite(REF.get(n,{}).get('primalbound'));q=finite(REF.get(n,{}).get('dualbound'));o=finite(r['objective']);v=finite(r['bound'])
        margins[a]={'bound_excess_over_feasible_tolerance':None if v is None or p is None else sign*(v-p)-epsilon(p),'objective_below_dual_tolerance':None if q is None or o is None else sign*(q-o)-epsilon(q),'optimal_objective_excess_tolerance':None if o is None or p is None else sign*(o-p)-epsilon(p)}
    pairs.append({'name':n,'base':b,'cand':c,'base_class':klass[n,'base'],'cand_class':klass[n,'cand'],'reference':REF.get(n,{}),'both_limit':n in lim,'incumbent_change':od,'bound_change':bd,'wall_delta':d,'wall_ratio':c['wall']/b['wall'] if b['wall']>0 else None,'shifted_pair_ratio':(c['wall']+1)/(b['wall']+1),'nonclock_changed':[k for k in FIELDS if b.get(k)!=c.get(k)],'flags':flags,'checker_margins':margins})
auth_pairs=[json.loads(l) for l in archived('tables/all-pairs.jsonl').decode().splitlines()]
check('All 1609 full paired objects, references, classes, margins and flags',same(pairs,auth_pairs,True))
write_lines('all-pairs-recalculated.jsonl',pairs)
selections={'exceptions':[p for p in pairs if any(f in p['flags'] for f in ['wrong','error','kill','class_flip','special_status'])],'cost-over5s':[p for p in pairs if abs(p['wall_delta'])>5],'severe-slowdowns':[p for p in pairs if any(f.startswith('severe_') for f in p['flags'])],'quality-all-changes':[p for p in pairs if p['incumbent_change'] in [-1,1] or p['bound_change'] in [-1,1]],'paired-limits':[p for p in pairs if p['both_limit']],'nonclock-changes':[p for p in pairs if p['nonclock_changed']]}
for name,values in selections.items():
    check('Complete category table '+name,same(values,[json.loads(l) for l in archived('tables/'+name+'.jsonl').decode().splitlines()],True))
    write_lines(name+'-recalculated.jsonl',values)
known=[n for n in lim if minimize(n,REF.get(n,{}).get('primalbound')) is not None]
limits={'instances':len(lim),'with_reference':len(known),'incumbents':[sum(finite(rows[n,a]['objective']) is not None for n in lim) for a in ARMS],'final_gap':[average([relative_gap(minimize(n,rows[n,a]['objective']),minimize(n,rows[n,a]['bound'])) for n in lim]) for a in ARMS]}
for label,field in [('primal_gap','objective'),('dual_gap','bound')]:limits[label]=[average([relative_gap(minimize(n,rows[n,a][field]),minimize(n,REF[n]['primalbound'])) for n in known]) for a in ARMS]
for label in ['incumbent','bound']:
    vals=[p[label+'_change'] for p in pairs if p['both_limit']]
    limits[label+'_change']={'better':vals.count(1),'worse':vals.count(-1),'same':vals.count(0),'missing':vals.count(None)}
summary={'names':len(names),'wrong':[n for n in names if any(klass[n,a]=='wrong' for a in ARMS)],'gained':noise['full']['raw']['gained'],'lost':noise['full']['raw']['lost'],'classes':{c:[sum(klass[n,a]==c for n in names) for a in ARMS] for c in CLASSES},'killed':[sum(rows[n,a]['killed'] for n in names) for a in ARMS],'sgm':noise['full']['raw']['sgm'],'limits':limits}
check('Every summary field reconciles',same(summary,aj('artifact/summary.json'),True) and same(summary,aj('tables/summary-recalculated.json'),True))
save('summary-recalculated.json',summary)
quality_worse=[p['name'] for p in pairs if p['both_limit'] and (p['incumbent_change']==-1 or p['bound_change']==-1)]
check('Within-self conclusions independently established',not noise['full']['raw']['class_flips'] and summary['classes']=={'solved':[796,796],'unverified':[0,0],'limit':[802,802],'wrong':[4,4],'error':[7,7]} and summary['killed']==[6,6] and len(quality_worse)==77 and not selections['cost-over5s'] and not selections['severe-slowdowns'])

old_records=[json.loads(l) for l in archived('inputs/old-to-b4/results.jsonl').decode().splitlines()]
old={(r['name'],r['arm']):r for r in old_records}
oklass={k:classify(r,REF.get(k[0],{})) for k,r in old.items()}
historical={};author_hist=aj('tables/historical-b4-comparison.json')
for a in ARMS:
    flips=[];changed=[]
    for n in names:
        previous=old[n,'cand'];current=rows[n,a]
        fs=[k for k in FIELDS if previous.get(k)!=current.get(k)]
        if fs:changed.append({'name':n,'old_class':oklass[n,'cand'],'self_class':klass[n,a],'changed_fields':fs,'old_tuple':{k:previous.get(k) for k in FIELDS+('wall','solver_time')},'self_tuple':{k:current.get(k) for k in FIELDS+('wall','solver_time')}})
        if oklass[n,'cand']!=klass[n,a]:flips.append(n)
    historical[a]={'class_flips':flips,'lost':[n for n in names if oklass[n,'cand'] in DONE and klass[n,a] not in DONE],'gained':[n for n in names if oklass[n,'cand'] not in DONE and klass[n,a] in DONE],'changed_nonclock':changed}
    for k,v in historical[a].items():check('Historical exhaustive '+a+'/'+k,same(v,author_hist[a][k],True))
    check('Only historical borderline losses '+a,historical[a]['lost']==['blend480','fo8'] and not historical[a]['gained'] and flips==['blend480','fo8'] and all(old[n,'cand']['wall']>55 for n in flips))
save('historical-recalculated.json',historical)
canary_names=sorted({n for n in names if any(klass[n,a] in ['wrong','error'] or oklass[n,a] in ['wrong','error'] for a in ARMS)})
canary_comparison=[]
auth_inherited=aj('tables/inherited-wrong-errors.json')
for n in canary_names:
    for a in ARMS:
        r=rows[n,a];entry={'name':n,'arm':a,'class':klass[n,a],'record':r,'against_old_to_b4':{}}
        for oa in ARMS:
            o=old[n,oa]
            entry['against_old_to_b4'][oa]={'old_class':oklass[n,oa],'old_record':o,'changed_fields':{k:{'old':o.get(k),'new':r.get(k)} for k in set(r)|set(o) if o.get(k)!=r.get(k)},'nonclock_changed':[k for k in FIELDS if o.get(k)!=r.get(k)],'tail_exact':o.get('output_tail')==r.get('output_tail')}
        canary_comparison.append(entry)
check('All inherited wrong/error comparisons every field/tail',same(canary_comparison,auth_inherited,True))
write_lines('inherited-canary-reconciliation.jsonl',canary_comparison)
canary_identity={a:{kind:{'old_to_b4':[n for n in names if oklass[n,a]==kind],'self':[n for n in names if klass[n,a]==kind],'new_in_self':[n for n in names if klass[n,a]==kind and oklass[n,a]!=kind]} for kind in ['wrong','error']} for a in ARMS}
check('Every canary identity',same(canary_identity,aj('tables/canary-identity.json')))
def normalize_tail(s):
    s=re.sub(r'/runs/\d+-scip-full/work/([^/]+)\.(base|cand)/',r'/runs/RUN/work/\1.ARM/',s or '')
    return '\n'.join(re.sub(r'^\s*(\*?)\d+(?:\.\d+)?s(?=\|)',r'\1TIME',line) for line in s.splitlines())
tail_checks=[]
for n in canary_names:
    for a in ARMS:
        check('Wrong/error exact inherited nonclock tuple '+n+'/'+a,all(rows[n,a].get(k)==old[n,'cand'].get(k) for k in FIELDS))
        if klass[n,a]=='error':
            previous=old[n,'cand'].get('output_tail','');current=rows[n,a].get('output_tail','')
            eq=normalize_tail(previous)==normalize_tail(current)
            check('Error tail only permitted path/clock differences '+n+'/'+a,eq)
            tail_checks.append({'name':n,'arm':a,'old_tail_sha256':h(previous.encode()),'self_tail_sha256':h(current.encode()),'equal_after_only_run_arm_path_and_progress_clock_removal':eq})
author_tail=aj('tables/error-tail-reconciliation.json')
check('Tail reconciliation table all fields',same(tail_checks,[{k:v for k,v in x.items() if k!='normalization'} for x in author_tail]))
save('error-tail-checks.json',tail_checks)
for a in ARMS:
    kills=[n for n in names if rows[n,a]['killed']]
    check('Kill identities equal old-to-b4 CAND '+a,kills==[n for n in names if old[n,'cand']['killed']])
    check('Every kill raw tuple '+a,all(rows[n,a]['rc']==-9 and klass[n,a]=='limit' and rows[n,a]['wall']>=120 and all(rows[n,a][k] is None for k in ['status','objective','bound','nodes']) and 'output_tail' in rows[n,a] for n in kills))
special={'status_counts':{a:dict(collections.Counter(str(rows[n,a]['status']) for n in names)) for a in ARMS},'process_counts':{a:dict(collections.Counter('rc='+str(rows[n,a]['rc'])+',killed='+str(rows[n,a]['killed']) for n in names)) for a in ARMS},'null_fields':{a:{k:sum(rows[n,a].get(k) is None for n in names) for k in ['cpu','status','objective','bound','nodes','solver_time']} for a in ARMS},'nonfinite_raw_fields':[]}
author_special=aj('tables/special-fields.json')
for k,v in special.items():check('Every special/raw-null/process field '+k,same(v,author_special[k]))
save('special-fields-recalculated.json',special)

base_sorted=b''.join(canonical(rows[n,'base']) for n in names)
base_order=('\n'.join(line for line in lines if json.loads(line)['arm']=='base')+'\n').encode()
base_columns=[c for c in columns if not c.startswith('cand_')]
s=io.StringIO(newline='');w=csv.DictWriter(s,fieldnames=base_columns);w.writeheader();w.writerows({k:r[k] for k in base_columns} for r in generated)
base_csv=s.getvalue().encode()
for n,b in [('BASE-canonical-raw.jsonl',base_sorted),('BASE-original-order.jsonl',base_order),('BASE-reference.csv',base_csv)]:
    check('Canonical BASE exact '+n,b==archived('tables/'+n));(OUT/n).write_bytes(b)
key={'solver':run['solver'],'sha':identity['commit'],'recipe':run['results_recipe'],'opts':{},'instances':names,'time_limit':run['time_limit'],'workers':run['workers'],'memory_mb':run['memory_mb'],'cpus':run['cpus'],'host':run['host'],'parse':2}
cache_id=h(json.dumps(key,sort_keys=True).encode())[:16]
own_desc=aj('tables/own-BASE-descriptor.json')
check('Canonical BASE all three digests',own_desc['BASE_canonical_raw_sha256']==h(base_sorted) and own_desc['BASE_original_order_lines_final_newline_sha256']==h(base_order) and own_desc['BASE_reference_CSV_sha256']==h(base_csv))
check('Exact cache key/origin contract',same(key,own_desc['cache_key']) and cache_id==own_desc['derived_cache_id']=='e8e8b327e3606675' and own_desc['source_json_expected']=={'run':run['dir'],'measured':run['finished']} and own_desc['inferred_remote_cache_directory']==run['dir'].split('/runs/')[0]+'/baselines/scip/'+cache_id and own_desc['remote_cache_file_read'] is False and own_desc['physical_binary_hash_available'] is False and own_desc['remote_lock_available'] is False)
own=obj(D/'own-base.json');envelope=obj(D/'self-noise.json')
check('Factual own BASE envelope exact bindings',same(own['identity'],identity) and own['run']==identity_frame['evidence']['run.json'] and own['raw']==identity_frame['evidence']['results.jsonl'] and own['csv']==identity_frame['evidence']['instances.csv'] and own['run_directory']==run['dir'] and own['measured']==run['finished'] and own['base_reused_from'] is None and same(own['canonical_BASE'],own_desc) and own['acceptance'] is False and own['freeze'] is False)
check('Factual noise envelope exact bindings/results',same(envelope['identity'],identity) and envelope['run']==own['run'] and envelope['own_base']==identity_frame['evidence']['own-base.json'] and envelope['raw']==own['raw'] and envelope['csv']==own['csv'] and same(envelope['results'],noise,True) and envelope['acceptance'] is False and envelope['freeze'] is False)
save('BASE-cache-provenance-recalculated.json',{'canonical_raw_sha256':h(base_sorted),'original_order_sha256':h(base_order),'reference_CSV_sha256':h(base_csv),'cache_key':key,'cache_id':cache_id,'source_json_expected':{'run':run['dir'],'measured':run['finished']},'server_file_read':False,'physical_binary_hash':False})

logs='\n'.join(archived(n).decode(errors='replace') for n in contents if n.startswith('github/logs/'))
progress=re.findall(r'\[(\d+)/3218\] (\S+) (base|cand): (\S+) ([\d.]+)s',logs)
unique={}
for count,n,a,st,wall in progress:
    check('Workflow native tuple '+count+'/'+n+'/'+a,rows[n,a]['status'] is None and st=='None' or str(rows[n,a]['status'])==st)
    check('Workflow wall '+count+'/'+n+'/'+a,wall==format(rows[n,a]['wall'],'.1f'))
    unique[(int(count),n,a)]=wall
check('All 3218 actual workflow progress tuples',len(unique)==3218 and {k[0] for k in unique}==set(range(1,3219)) and {(k[1],k[2]) for k in unique}==set(rows))
check('Workflow fresh request and no old reuse message',('FRESH_BASE: true' in logs or 'FRESH_BASE=true' in logs) and 'reusing base results from' not in logs.lower())
write_lines('workflow-progress-reconciliation.jsonl',[{'count':c,'name':n,'arm':a,'printed_wall':v} for (c,n,a),v in sorted(unique.items())])
windows=aj('tables/execution-windows.json')
check('Execution windows roles exact',windows['run_started_host_naive']==run['started'] and windows['run_finished_host_naive']==run['finished'] and windows['github_run_created_UTC']==gh['created_at'] and windows['github_run_updated_UTC']==gh['updated_at'] and same(windows['jobs'],aj('github/jobs.json')) and windows['per_arm_finish_exported'] is False)

native=archived('artifact/report.md').decode()
for row in generated:
    line='| '+str(row['instance'])+' | '+str(row['base_class'])+' | '+str(row['cand_class'])+' | '+str(row['base_time'])+' | '+str(row['cand_time'])+' | '+str(row['base_objective'])+' | '+str(row['cand_objective'])+' |'
    check('Native report complete row '+row['instance'],line in native)
for cls,counts in summary['classes'].items():check('Native report class '+cls,f'| {cls} | {counts[0]} | {counts[1]} |' in native)
for n in summary['wrong']:
    b,c=rows[n,'base'],rows[n,'cand'];ref=REF.get(n,{})
    desc=lambda r:klass[r['name'],r['arm']]+': '+str(r['status'])+', obj '+str(r['objective'])+', bound '+str(r['bound'])
    line='| '+n+' | '+desc(b)+' | '+desc(c)+' | '+str(ref.get('primalbound'))+' / '+str(ref.get('dualbound'))+' |'
    check('Native report full wrong tuple '+n,line in native)
check('Native report SGM full/common',f"{summary['sgm'][0]:.2f} s → {summary['sgm'][1]:.2f} s, ratio **{divide(*summary['sgm']):.3f}**" in native and f"{noise['full']['raw']['common_sgm'][0]:.2f} s → {noise['full']['raw']['common_sgm'][1]:.2f} s, ratio **{noise['full']['raw']['common_ratio']:.3f}**" in native)
check('Native report limits/gaps/directional counts',all(f'| {label} | {limits[key][0]:.4f} | {limits[key][1]:.4f} |' in native for key,label in [('final_gap','Mean final gap'),('primal_gap','Mean primal gap to reference'),('dual_gap','Mean dual gap to reference')]) and all(f"better on {limits[k]['better']}, worse on {limits[k]['worse']}, same on {limits[k]['same']}, missing in both on {limits[k]['missing']}" in native for k in ['incumbent_change','bound_change']))
author=archived('self-evidence.md').decode()
fmt=lambda x:'null' if x is None else str(x)
for p in selections['quality-all-changes']:
    n=p['name'];b,c=p['base'],p['cand']
    line='| '+n+' | '+fmt(b['objective'])+' → '+fmt(c['objective'])+' | '+fmt(p['incumbent_change'])+' | '+fmt(b['bound'])+' → '+fmt(c['bound'])+' | '+fmt(p['bound_change'])+' | '+str(p['both_limit'])+' |'
    check('Readable full quality row '+n,line in author)
for k,ns in cohorts.items():
    if k=='full':continue
    for n in ns:
        b,c=rows[n,'base'],rows[n,'cand']
        line='| '+n+' | '+klass[n,'base']+'/'+fmt(b['status'])+' | '+klass[n,'cand']+'/'+fmt(c['status'])+' | '+fmt(b['wall'])+'/'+fmt(c['wall'])+' | '+fmt(b['objective'])+'/'+fmt(c['objective'])+' | '+fmt(b['bound'])+'/'+fmt(c['bound'])+' | '+fmt(b['nodes'])+'/'+fmt(c['nodes'])+' | '+str(b['rc'])+','+str(b['killed'])+'/'+str(c['rc'])+','+str(c['killed'])+' |'
        check('Readable complete cohort row '+k+'/'+n,line in author)
leaf=raw(D/'report-ready.tex').decode()
labels={'full':'Full','boolean-lowreach':'Boolean','grid-counts':'Grid','binary-aliases':'Binary aliases','integer-quadratic':'Integer quadratic','integer-energy':'Integer energy','reflection-rescue':'Reflection','JC04-original':'JC04 original'}
for k,label in labels.items():
    v=noise[k]['csv'];line=f"{label} & {len(cohorts[k])} & {v['common_finished']} & {v['ratio']:.9f} & {v['common_ratio']:.9f}"
    check('Exact report leaf cohort row '+k,line in leaf)
pdf_file=R/'report/main.pdf';pdf_text=subprocess.check_output(['pdftotext','-f','20','-l','22','-layout',str(pdf_file),'-'],text=True)
(OUT/'affected-PDF20-22.txt').write_text(pdf_text)
flat=''.join(pdf_text.split())
check('Actual frozen PDF fidelity',h(raw(pdf_file))==frame['PDF_sha256'])
check('Actual PDF numerical facts and status',all(x in flat for x in ['DATAPRELIMINARY_UNACCEPTED','41243606306','796finishes','77cases','blend480','fo8','0.999775488','1.161290323']) and 'noacceptance/freeze' in flat)
check('Actual PDF explicit provenance/causality limits',all(x in flat for x in ['notaphysicalbinaryhash','noUTCconversion','Causesremainunknown','Noratioestablishesspeedimprovement']))
save('reconciliation-summary.json',{'verdict':'PASS','records':len(records),'pairs':len(pairs),'CSV_fields_checked':len(names)*len(columns),'workflow_unique_records':len(unique),'summary':summary,'noise':{k:{'count':len(cohorts[k]),'common':v['csv']['common_finished'],'csv_full_ratio':v['csv']['ratio'],'csv_common_ratio':v['csv']['common_ratio'],'raw_full_ratio':v['raw']['ratio'],'raw_common_ratio':v['raw']['common_ratio']} for k,v in noise.items()},'category_counts':{k:len(v) for k,v in selections.items()},'quality_deterioration_names':quality_worse,'historical_losses':{a:historical[a]['lost'] for a in ARMS},'cache_id':cache_id,'largest_wall_increase':max(pairs,key=lambda p:p['wall_delta'])['name'],'largest_wall_decrease':min(pairs,key=lambda p:p['wall_delta'])['name'],'all_required_checks_passed':True,'checks':len(CHECKS),'source_audit_reused':True,'ROOT_acceptance':False,'baseline_freeze':False})
save('checks.json',CHECKS)
save('input-hashes.json',INPUTS)
save('ZIP-member-verification.json',zip_results)
print(json.dumps({'verdict':'PASS','checks':len(CHECKS),'records':3218,'pairs':1609,'scope':'complete-official-DATA','output_directory':str(OUT)},indent=2))
