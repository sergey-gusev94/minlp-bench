"""Reviewer A's new stdlib complete DATA reader. Archived code is never executed."""
import collections, csv, datetime, hashlib, io, json, math, re, subprocess, sys, tarfile, zipfile, zlib
from fractions import Fraction
from pathlib import Path

OUT=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=R/'report/data/scip-baseline-corrected-b4a481d9'
SRC='b4a481d944097755c652877421d4d40ba043f3fa'
BENCH='255831890a6a446257916e8f9e2df039976a9456'
ARMS=('base','cand')
CLASSES=('solved','unverified','limit','wrong','error')
DONE={'solved','unverified'}
checks=[]
def digest(b):return hashlib.sha256(b).hexdigest()
def parse(b):return json.loads(b)
def canon(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def put(n,x): (OUT/n).write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n')
def require(c,m):
    if not c: raise AssertionError(m)
def equal(x,y,label):
    if isinstance(x,dict) and isinstance(y,dict):
        require(x.keys()==y.keys(),label+' keys')
        for k in x:equal(x[k],y[k],label+'.'+k)
    elif isinstance(x,list) and isinstance(y,list):
        require(len(x)==len(y),label+' length')
        for i,(a,b) in enumerate(zip(x,y)):equal(a,b,label+'.'+str(i))
    elif type(x) is float and type(y) in (int,float):require(math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-12),label+': '+str((x,y)))
    else:require(x==y,label+': '+str((x,y)))
def checked(label):checks.append(label)
def finite(v):
    try:f=float(v)
    except (TypeError,ValueError):return None
    return f if math.isfinite(f) else None
def epsilon(v):return 0.000001+0.0001*max(1.0,abs(v))
def cls(r,f):
    s=r.get('status'); killed=bool(r.get('killed'))
    if s=='error' or (s is None and not killed):return 'error'
    sign=-1 if f.get('objsense')=='max' else 1
    p,b,o,d=map(finite,[f.get('primalbound'),f.get('dualbound'),r.get('objective'),r.get('bound')])
    try:infeas=sign*float(f.get('dualbound'))==math.inf
    except (ValueError,TypeError):infeas=False
    bad=(s=='infeasible' and p is not None) or (infeas and o is not None)
    bad=bad or (p is not None and d is not None and sign*(d-p)>epsilon(p))
    bad=bad or (b is not None and o is not None and sign*(b-o)>epsilon(b))
    if bad:return 'wrong'
    if s=='optimal':
        if p is None:return 'limit' if killed else 'unverified'
        if o is None or sign*(o-p)>epsilon(p):return 'wrong'
        return 'limit' if killed else 'solved'
    if s=='infeasible':return 'limit' if killed else ('solved' if infeas else 'unverified')
    return 'limit'
def distance(a,b):
    if a is None or b is None:return 1.0
    if abs(a-b)<=epsilon(b):return 0.0
    if a*b<0:return 1.0
    return abs(a-b)/max(abs(a),abs(b))
def direction(a,b):
    if a is None or b is None:return int(a is None)-int(b is None)
    if b<a-epsilon(a):return 1
    if b>a+epsilon(a):return -1
    return 0
def sg(vals):return math.expm1(math.fsum(math.log1p(v) for v in vals)/len(vals)) if vals else None
def ratio(a,b):return b/a if a is not None and a>0 else None
def signval(n,v):
    x=finite(v)
    return None if x is None else (-x if refs[n].get('objsense')=='max' else x)
def mean(v):return sum(v)/len(v) if v else None
def jl(b):return [parse(x) for x in b.splitlines() if x.strip()]
def table(n):return parse((D/'tables'/n).read_bytes())
def tablejl(n):return jl((D/'tables'/n).read_bytes())

def run():
    frozen=D/'review-input-manifest.json'
    require(digest(frozen.read_bytes())=='899ed7e86e41a7aadeaad343690104164edc1dd3b9ad14a99c78692ad037668c','frozen manifest SHA')
    fm=parse(frozen.read_bytes())
    for p,m in fm['files'].items():
        b=(R/p).read_bytes();require(digest(b)==m['sha256'] and len(b)==m['bytes'],'frozen input '+p)
    require(digest((R/'report/main.pdf').read_bytes())==fm['PDF_sha256'],'actual PDF')
    with tarfile.open(D/'intake.tar.gz') as tar:
        intake={m.name.removeprefix('intake/'):tar.extractfile(m).read() for m in tar.getmembers() if m.isfile()}
    def ab(n):return intake[n]
    def aj(n):return parse(ab(n))
    m=aj('MANIFEST.json');require(m['file_count']==len(m['files'])==103,'original103')
    require(set(intake)==set(m['files'])|{'MANIFEST.json'},'archive exact intake inventory')
    for n,meta in m['files'].items():require(len(ab(n))==meta['bytes'] and digest(ab(n))==meta['sha256'],'intake '+n)
    require(ab('MANIFEST.json')==(D/'intake-MANIFEST.json').read_bytes(),'manifest original exact')
    receipt=aj('github/download-receipt.json');api=aj('github/artifact.json');gh=aj('github/run.json')
    require(api['id']==receipt['artifact_id']==13060592106 and api['name']==receipt['artifact_name']=='bench-41243606306','artifact identity')
    require(api['digest']==receipt['api_digest']=='sha256:'+digest(ab('github/original-artifact.zip')),'API digest')
    zip_checks=[]
    for n,key,prefix in [('original-artifact.zip','members','artifact/'),('workflow-logs.zip','log_members','github/logs/')]:
        with zipfile.ZipFile(io.BytesIO(ab('github/'+n))) as z:
            require(z.testzip() is None,'ZIP integrity')
            require(set(z.namelist())=={x['member'] for x in receipt[key]},'ZIP member set')
            for v in receipt[key]:
                b=z.read(v['member']);zi=z.getinfo(v['member'])
                require(digest(b)==v['sha256'] and len(b)==v['bytes'] and zlib.crc32(b)==zi.CRC==v['crc'],'ZIP member '+v['member'])
                require(b==ab(prefix+v['member']),'unpacked original '+v['member'])
                if prefix=='artifact/':require(b==(D/'41243606306'/v['member']).read_bytes(),'canonical member')
        zip_checks.append({'file':n,'sha256':digest(ab('github/'+n)),'members_checked':len(receipt[key])})
    require(digest(ab('github/workflow-logs.zip'))==receipt['workflow_log_zip_sha256'],'log ZIP hash')
    require(digest(ab('github/original-artifact.zip'))==receipt['zip_sha256'],'artifact ZIP hash')
    checked('Frozen actual frame and all files; complete original103; both ZIPs, all CRCs/API digest/canonical five')
    # The accepted tooling is custody evidence, not another SOURCE audit.
    with tarfile.open(D/'accepted-freeze-tooling.tar.gz') as tar:
        tools={m.name.removeprefix('accepted-freeze-tooling/'):tar.extractfile(m).read() for m in tar.getmembers() if m.isfile()}
    tm=parse(tools['artifact-manifest.json']);require(len(tm['files'])==60,'tooling60')
    for n,meta in tm['files'].items():require(digest(tools[n])==meta['sha256'] and len(tools[n])==meta['bytes'],'tooling custody '+n)
    require(all(parse(tools['reviews/'+k+'.json'])['verdict']=='PASS' for k in ['a','b']),'accepted tooling SOURCE receipts')
    bindings=aj('inputs/bindings.json')
    for row in bindings['inputs']:
        if 'copy' not in row:continue
        b=ab(row['copy']);require(digest(b)==row['sha256'] and len(b)==row['bytes'],'captured input binding')
        if row.get('git_commit'):
            blob=subprocess.check_output(['git','show',row['git_commit']+':'+row['git_path']],cwd=R)
            require(blob==b,'measured harness Git object '+row['git_path'])
    bench=ab('inputs/harness/bench.py').decode()
    require('SCIP_PARSE = 2' in bench and 'SOPLEX_REF = "v8.1.0"' in bench and 'PAPILO_REF = "v3.0.2"' in bench,'measured parser/dependency contract')
    pins={x.split()[1]:x.split()[0] for x in ab('inputs/harness/data/minlplib.sha256').decode().splitlines() if x.strip()}
    require(digest(ab('inputs/instancedata.csv'))==pins['instancedata.csv'],'reference pin')
    global refs
    refs={r['name']:r for r in csv.DictReader(io.StringIO(ab('inputs/instancedata.csv').decode()),delimiter=';')}
    expected=[x.strip() for x in ab('inputs/harness/sets/full.txt').decode().splitlines() if x.strip() and not x.startswith('#')]
    require(len(expected)==len(set(expected))==1609,'full original names')
    names=sorted(expected)
    native=aj('artifact/run.json');oldrun=aj('inputs/old-to-b4/run.json');dispatch=aj('inputs/transition/self-dispatch-request.json')
    profile={'solver':'scip','set':'full','time_limit':60.0,'memory_mb':16000,'workers':24,'cpus':None,'shift':1.0,'bench_commit':BENCH,'results_recipe':'ec76801e5129','host':'dantzig.ecn.purdue.edu','platform':'Linux-5.15.0-325.220.5.el9uek.x86_64-x86_64-with-glibc2.34'}
    require(all(canon(native[k])==canon(v) for k,v in profile.items()),'exact native profile types')
    require(native['base_reused_from'] is None,'actual no reuse')
    require(native['dir']=='/local/scratch/a/sgusev/minlp-bench-data/runs/41243606306-scip-full','run dir')
    require(dispatch['inputs']['fresh_base'] is True,'fresh request')
    require(gh['id']==41243606306 and gh['head_sha']==BENCH and gh['conclusion']=='success' and gh['status']=='completed' and gh['run_attempt']==1,'workflow identity')
    require(all(native['arms'][a]['sha']==SRC and native['arms'][a]['ref']=='baseline' and native['arms'][a]['opts']=={} for a in ARMS),'same b4 empty options')
    require(native['arms']['base']['build']==native['arms']['cand']['build']==oldrun['arms']['cand']['build'],'same reported build identity')
    st,fi=[datetime.datetime.fromisoformat(native[k]) for k in ['started','finished']]
    require(st<fi and st.tzinfo is fi.tzinfo is None,'native naive clocks')
    records=jl(ab('artifact/results.jsonl'));idx={(r['name'],r['arm']):r for r in records}
    require(len(records)==len(idx)==3218 and set(idx)=={(n,a) for n in expected for a in ARMS},'complete raw3218')
    require(all(r['cpu'] is None and finite(r['wall']) is not None and r['wall']>=0 for r in records),'raw CPU/wall')
    require(not [r for r in records for v in r.values() if type(v) is float and not math.isfinite(v)],'no JSON nonfinite')
    classification={k:cls(r,refs.get(k[0],{})) for k,r in idx.items()}
    csvdata=list(csv.DictReader(io.StringIO(ab('artifact/instances.csv').decode())));csvmap={r['instance']:r for r in csvdata}
    require(len(csvdata)==len(csvmap)==1609 and list(csvmap)==names,'complete CSV names/order')
    rebuilt=[]
    for n in names:
        row={'instance':n,'ref_primal':refs.get(n,{}).get('primalbound'),'ref_dual':refs.get(n,{}).get('dualbound')}
        for a in ARMS:
            r=idx[n,a];c=classification[n,a]
            row.update({a+'_class':c,a+'_status':r['status'],a+'_time':round(r['wall'],2),a+'_objective':r['objective'],a+'_bound':r['bound'],a+'_nodes':r['nodes'],a+'_gap':round(distance(finite(r['objective']),finite(r['bound'])),6) if c=='limit' else None})
        require(all(csvmap[n][k]==('' if v is None else str(v)) for k,v in row.items()),'every CSV field '+n)
        rebuilt.append(row)
    out=io.StringIO(newline='');writer=csv.DictWriter(out,fieldnames=list(csvdata[0]));writer.writeheader();writer.writerows(rebuilt)
    require(out.getvalue().encode()==ab('artifact/instances.csv'),'CSV byte reconstruction')
    (OUT/'recalculated-instances.csv').write_bytes(out.getvalue().encode())
    checked('Measured harness Git blobs/reference pin, exact profile/fresh build/clock/export identity, all3218 raw and1609 CSV rows/bytes')
    def counts(ns,a):return {c:sum(classification[n,a]==c for n in ns) for c in CLASSES}
    def metrics(ns,rounded):
        def wall(n,a):return float(csvmap[n][a+'_time']) if rounded else idx[n,a]['wall']
        common=[n for n in ns if all(classification[n,a] in DONE for a in ARMS)]
        gained=[n for n in ns if classification[n,'cand'] in DONE and classification[n,'base'] not in DONE]
        lost=[n for n in ns if classification[n,'base'] in DONE and classification[n,'cand'] not in DONE]
        full=[sg([wall(n,a) if classification[n,a] in DONE else 60.0 for n in ns]) for a in ARMS]
        cm=[sg([wall(n,a) for n in common]) for a in ARMS]
        rr=ratio(*full)
        return {'instances':len(ns),'classes':{a:counts(ns,a) for a in ARMS},'sgm':full,'ratio':rr,'common_finished':len(common),'common_sgm':cm,'common_ratio':ratio(*cm),'noise_absolute_ratio_minus_one':abs(rr-1) if rr else None,'gained':gained,'lost':lost,'class_flips':[n for n in ns if classification[n,'base']!=classification[n,'cand']],'borderline_flips':[n for n in gained+lost if any(classification[n,a] in DONE and wall(n,a)>55 for a in ARMS)]}
    cohorts=aj('inputs/cohorts.json');views={'full':names}
    for k,c in cohorts.items():
        if k=='JC04-original':
            binding=aj('inputs/cohorts/jc04-original-binding.json');declared=[n.removesuffix('.nl') for n in binding['structural_expected_names']]
            require(c['binding']['source_sha256']==digest(ab('inputs/cohorts/jc04-original-binding.json')),'JC04 binding exact')
        else:
            source=ab('inputs/cohorts/'+k+'.txt');require(digest(source)==c['sha256'],'cohort declaration hash '+k)
            declared=[x.strip() for x in source.decode().splitlines() if x.strip() and not x.startswith('#')]
        require(c['names']==declared and c['count']==len(declared)==len(set(declared)) and set(declared)<=set(names),'cohort original names '+k)
        views[k]=declared
    noises={k:{'raw':metrics(ns,False),'csv':metrics(ns,True),'names':ns} for k,ns in views.items()}
    equal(noises,table('source-bound-noise.json'),'all raw/CSV full+cohort noise')
    put('noise-recalculated.json',noises)
    pairs=[]
    fields=['status','objective','bound','nodes','rc','killed']
    for n in names:
        b,c=idx[n,'base'],idx[n,'cand'];ob,oc=[signval(n,r['objective']) for r in [b,c]];db,dc=[signval(n,r['bound']) for r in [b,c]]
        inc=direction(ob,oc) if ob is not None or oc is not None else None
        bnd=direction(None if db is None else -db,None if dc is None else -dc) if db is not None or dc is not None else None
        delta=c['wall']-b['wall'];flags=[]
        for condition,name in [(classification[n,'base']!=classification[n,'cand'],'class_flip'),(any(classification[n,a]=='wrong' for a in ARMS),'wrong'),(any(classification[n,a]=='error' for a in ARMS),'error'),(b['killed'] or c['killed'],'kill'),(abs(delta)>5,'absolute_wall_delta_over5s'),(c['wall']>2*b['wall'] and delta>5,'severe_raw_slowdown'),(Fraction(csvmap[n]['cand_time'])>2*Fraction(csvmap[n]['base_time']) and Fraction(csvmap[n]['cand_time'])-Fraction(csvmap[n]['base_time'])>5,'severe_csv_slowdown')]:
            if condition:flags.append(name)
        if inc in (1,-1):flags.append('incumbent_better' if inc==1 else 'incumbent_worse')
        if bnd in (1,-1):flags.append('bound_better' if bnd==1 else 'bound_worse')
        if any(r['status'] in ('unbounded','inf_or_unbd','memory_limit') for r in (b,c)):flags.append('special_status')
        margins={};sgn=-1 if refs[n].get('objsense')=='max' else 1
        pb,dbref=map(finite,[refs[n].get('primalbound'),refs[n].get('dualbound')])
        for a,r in zip(ARMS,(b,c)):
            o,d=map(finite,[r['objective'],r['bound']])
            margins[a]={'bound_excess_over_feasible_tolerance':sgn*(d-pb)-epsilon(pb) if d is not None and pb is not None else None,'objective_below_dual_tolerance':sgn*(dbref-o)-epsilon(dbref) if dbref is not None and o is not None else None,'optimal_objective_excess_tolerance':sgn*(o-pb)-epsilon(pb) if o is not None and pb is not None else None}
        pairs.append({'name':n,'reference':refs[n],'base':b,'cand':c,'base_class':classification[n,'base'],'cand_class':classification[n,'cand'],'nonclock_changed':[k for k in fields if b.get(k)!=c.get(k)],'wall_delta':delta,'wall_ratio':c['wall']/b['wall'] if b['wall']>0 else None,'shifted_pair_ratio':(c['wall']+1)/(b['wall']+1),'incumbent_change':inc,'bound_change':bnd,'both_limit':all(classification[n,a]=='limit' for a in ARMS),'flags':flags,'checker_margins':margins})
    equal(pairs,tablejl('all-pairs.jsonl'),'all1609 entire paired objects and margins')
    (OUT/'all-pairs-independent.jsonl').write_bytes(b''.join(canon(p) for p in pairs))
    categories={'exceptions':[p for p in pairs if any(f in p['flags'] for f in ('wrong','error','kill','class_flip','special_status'))],'cost-over5s':[p for p in pairs if abs(p['wall_delta'])>5],'severe-slowdowns':[p for p in pairs if any(f.startswith('severe_') for f in p['flags'])],'quality-all-changes':[p for p in pairs if p['incumbent_change'] in (1,-1) or p['bound_change'] in (1,-1)],'paired-limits':[p for p in pairs if p['both_limit']],'nonclock-changes':[p for p in pairs if p['nonclock_changed']]}
    for k,ps in categories.items():equal(ps,tablejl(k+'.jsonl'),'complete category '+k)
    lim=[p['name'] for p in pairs if p['both_limit']];known=[n for n in lim if signval(n,refs[n].get('primalbound')) is not None]
    limits={'instances':len(lim),'with_reference':len(known),'incumbents':[sum(finite(idx[n,a]['objective']) is not None for n in lim) for a in ARMS],'final_gap':[mean([distance(signval(n,idx[n,a]['objective']),signval(n,idx[n,a]['bound'])) for n in lim]) for a in ARMS]}
    for label,field in [('primal_gap','objective'),('dual_gap','bound')]:limits[label]=[mean([distance(signval(n,idx[n,a][field]),signval(n,refs[n]['primalbound'])) for n in known]) for a in ARMS]
    for label in ['incumbent','bound']:
        vals=[p[label+'_change'] for p in pairs if p['both_limit']];limits[label+'_change']={'better':vals.count(1),'worse':vals.count(-1),'same':vals.count(0),'missing':vals.count(None)}
    summary={'names':len(names),'wrong':[n for n in names if any(classification[n,a]=='wrong' for a in ARMS)],'gained':noises['full']['raw']['gained'],'lost':noises['full']['raw']['lost'],'classes':{c:[counts(names,a)[c] for a in ARMS] for c in CLASSES},'killed':[sum(idx[n,a]['killed'] for n in names) for a in ARMS],'sgm':noises['full']['raw']['sgm'],'limits':limits}
    equal(summary,aj('artifact/summary.json'),'native summary all fields');equal(summary,table('summary-recalculated.json'),'author summary')
    put('summary-recalculated.json',summary)
    md=ab('artifact/report.md').decode()
    for r in rebuilt:
        line=f"| {r['instance']} | {r['base_class']} | {r['cand_class']} | {r['base_time']} | {r['cand_time']} | {r['base_objective']} | {r['cand_objective']} |"
        require(line in md,'native report every row '+r['instance'])
    for c,ns in summary['classes'].items():require(f'| {c} | {ns[0]} | {ns[1]} |' in md,'native report class')
    require(f"{summary['sgm'][0]:.2f} s → {summary['sgm'][1]:.2f} s, ratio **{ratio(*summary['sgm']):.3f}**" in md,'native SGM full')
    checked('All full/cohort raw+CSV noise, every paired object/margin/flag/category, all summary fields/native report rows')
    old=jl(ab('inputs/old-to-b4/results.jsonl'));oldidx={(r['name'],r['arm']):r for r in old};oldclass={k:cls(r,refs[k[0]]) for k,r in oldidx.items()}
    require(len(oldidx)==3218 and oldrun['arms']['cand']['sha']==SRC,'historical comparison exact b4 CAND')
    historic={};history_exhaustive=[]
    for a in ARMS:
        changes=[];flips=[]
        for n in names:
            before=oldidx[n,'cand'];now=idx[n,a]
            changed=[k for k in fields if before.get(k)!=now.get(k)]
            if changed:changes.append({'name':n,'old_class':oldclass[n,'cand'],'self_class':classification[n,a],'changed_fields':changed,'old_tuple':{k:before.get(k) for k in fields+['wall','solver_time']},'self_tuple':{k:now.get(k) for k in fields+['wall','solver_time']}})
            if oldclass[n,'cand']!=classification[n,a]:flips.append(n)
            history_exhaustive.append({'name':n,'arm':a,'old_b4_CAND':before,'self':now,'old_class':oldclass[n,'cand'],'self_class':classification[n,a],'changed_fields':changed})
        saved=table('historical-b4-comparison.json')[a]
        equal(changes,saved['changed_nonclock'],'every historical change '+a);equal(flips,saved['class_flips'],'every historical class '+a)
        gained=[n for n in names if classification[n,a] in DONE and oldclass[n,'cand'] not in DONE];lost=[n for n in names if oldclass[n,'cand'] in DONE and classification[n,a] not in DONE]
        equal(gained,saved['gained'],'historical gains');equal(lost,saved['lost'],'historical losses')
        historic[a]={'class_flips':flips,'lost':lost,'gained':gained,'nonclock_changed_count':len(changes),'borderline_losses':[n for n in lost if oldidx[n,'cand']['wall']>55]}
    (OUT/'historical-all-records.jsonl').write_bytes(b''.join(canon(r) for r in history_exhaustive))
    canaries=sorted({n for n in names if any(classification[n,a] in ('wrong','error') or oldclass[n,a] in ('wrong','error') for a in ARMS)})
    inherited=table('inherited-wrong-errors.json');require(len(inherited)==len(canaries)*2,'complete inherited table')
    for h in inherited:
        n,a=h['name'],h['arm'];require(h['record']==idx[n,a] and h['class']==classification[n,a],'inherited native record')
        for oa,v in h['against_old_to_b4'].items():
            oldr=oldidx[n,oa];now=idx[n,a]
            require(v['old_record']==oldr and v['old_class']==oldclass[n,oa],'inherited historical raw')
            equal(v['nonclock_changed'],[k for k in fields if oldr.get(k)!=now.get(k)],'inherited field delta')
            equal(v['changed_fields'],{k:{'old':oldr.get(k),'new':now.get(k)} for k in set(oldr)|set(now) if oldr.get(k)!=now.get(k)},'inherited all changed fields')
            require(v['tail_exact']==(oldr.get('output_tail')==now.get('output_tail')),'tail exact marker')
    for a in ARMS:
        for c in ['wrong','error']:
            row=table('canary-identity.json')[a][c]
            equal(row['self'],[n for n in names if classification[n,a]==c],'canary self set')
            equal(row['old_to_b4'],[n for n in names if oldclass[n,a]==c],'canary old set')
            equal(row['new_in_self'],[n for n in names if classification[n,a]==c and oldclass[n,a]!=c],'canary new')
    def normalize_tail(t):
        t=re.sub(r'/runs/\d+-scip-full/work/([^/]+)\.(base|cand)/',r'/runs/RUN/work/\1.ARM/',t or '')
        return '\n'.join(re.sub(r'^\s*(\*?)\d+(?:\.\d+)?s(?=\|)',r'\1TIME',ln) for ln in t.splitlines())
    tailchecks=table('error-tail-reconciliation.json');require(len(tailchecks)==14,'all error tails')
    for x in tailchecks:
        n,a=x['name'],x['arm'];before=oldidx[n,'cand'].get('output_tail','');now=idx[n,a].get('output_tail','')
        require(x['old_tail_sha256']==digest(before.encode()) and x['self_tail_sha256']==digest(now.encode()),'tail hashes')
        require(normalize_tail(before)==normalize_tail(now)==normalize_tail(now),'restricted error tail normalization')
        require(x['equal_after_only_run_arm_path_and_progress_clock_removal'] is True,'normalized tail assertion')
    special=table('special-fields.json')
    for a in ARMS:
        require(special['status_counts'][a]==dict(collections.Counter(str(idx[n,a]['status']) for n in names)),'status distribution')
        require(special['process_counts'][a]==dict(collections.Counter(f"rc={idx[n,a]['rc']},killed={idx[n,a]['killed']}" for n in names)),'process distribution')
        for k,v in special['null_fields'][a].items():require(v==sum(idx[n,a].get(k) is None for n in names),'null field '+k)
    require(special['nonfinite_raw_fields']==[],'nonfinite table')
    checked('Every historical native record and directional/class change; inherited wrong/error tables, exact and normalized tails; special/null/process fields')
    log='\n'.join(ab(n).decode(errors='replace') for n in intake if n.startswith('github/logs/'))
    progress=re.findall(r'\[(\d+)/3218\] (\S+) (base|cand): (\S+) ([\d.]+)s',log);seen=set()
    for count,n,a,st,wall in progress:
        r=idx[n,a];require(st==str(r['status']) and wall==f"{r['wall']:.1f}",'progress tuple');seen.add((int(count),n,a))
    require(len(seen)==3218 and {v[0] for v in seen}==set(range(1,3219)) and {(n,a) for _,n,a in seen}==set(idx),'complete workflow3218')
    require('FRESH_BASE: true' in log or 'FRESH_BASE=true' in log,'fresh workflow')
    basecanon=b''.join(canon(idx[n,'base']) for n in names)
    original=b'\n'.join(x for x in ab('artifact/results.jsonl').splitlines() if parse(x)['arm']=='base')+b'\n'
    cols=['instance','ref_primal','ref_dual']+[k for k in csvdata[0] if k.startswith('base_')]
    bs=io.StringIO(newline='');bw=csv.DictWriter(bs,fieldnames=cols);bw.writeheader();bw.writerows({k:r[k] for k in cols} for r in csvdata)
    for n,b in [('BASE-canonical-raw.jsonl',basecanon),('BASE-original-order.jsonl',original),('BASE-reference.csv',bs.getvalue().encode())]:require((D/'tables'/n).read_bytes()==b,'canonical BASE '+n)
    desc=table('own-BASE-descriptor.json')
    require(desc['BASE_canonical_raw_sha256']==digest(basecanon) and desc['BASE_original_order_lines_final_newline_sha256']==digest(original) and desc['BASE_reference_CSV_sha256']==digest(bs.getvalue().encode()),'all canonical BASE hash definitions')
    key={'solver':'scip','sha':SRC,'recipe':native['results_recipe'],'opts':{},'instances':names,'time_limit':native['time_limit'],'workers':native['workers'],'memory_mb':native['memory_mb'],'cpus':native['cpus'],'host':native['host'],'parse':2}
    cache=digest(json.dumps(key,sort_keys=True).encode())[:16]
    require(desc['cache_key']==key and desc['derived_cache_id']==cache=='e8e8b327e3606675','derived cache identity')
    require(desc['source_json_expected']=={'run':native['dir'],'measured':native['finished']},'source.json expected')
    require(desc['remote_cache_file_read'] is desc['physical_binary_hash_available'] is desc['remote_lock_available'] is False,'provenance gap retained')
    frame=parse((D/'review-identity-evidence.json').read_bytes());identity=frame['identity'];evidence=frame['evidence']
    require(canon(identity)==canon({'solver':'scip','commit':SRC,'annotated_tag':'94246651ae80fcfcb631fc4b68049caf3f1d30c7','self_run':'41243606306','profile':profile}),'exact identity')
    for n,v in evidence.items():require(Path(v['path']).name==n and digest((R/v['path']).read_bytes())==v['sha256'],'receipt evidence '+n)
    own=parse((D/'own-base.json').read_bytes());noise=parse((D/'self-noise.json').read_bytes())
    require(canon(own['identity'])==canon(noise['identity'])==canon(identity),'origin/noise identity types')
    require(own['run']==noise['run']==evidence['run.json'] and own['raw']==noise['raw']==evidence['results.jsonl'] and own['csv']==noise['csv']==evidence['instances.csv'] and noise['own_base']==evidence['own-base.json'],'origin/noise refs')
    require(own['run_directory']==native['dir'] and own['measured']==native['finished'] and own['base_reused_from'] is None,'origin native fields')
    equal(own['canonical_BASE'],desc,'own canonical facts');equal(noise['results'],noises,'noise envelope full results')
    require(own['acceptance'] is own['freeze'] is noise['acceptance'] is noise['freeze'] is False,'preliminary envelope no acceptance')
    move=aj('inputs/transition/actual-moved-receipt.json');adopt=aj('inputs/transition/ROOT-adoption-judgment.json');oldjudge=aj('inputs/old-to-b4/ROOT-judgment.json')
    require(move['new_commit']==adopt['new_baseline_commit']==SRC and move['new_annotated_tag_object']==identity['annotated_tag'],'bounded accepted move SOURCE antecedent')
    require(oldjudge['official_DATA_accepted'] is True and oldjudge['candidate']==SRC and str(oldjudge['run'])=='41167673425','accepted historical DATA antecedent')
    require(move['baseline_frozen'] is False,'move is not freeze')
    checked('All3218 workflow progress entries; canonical BASE bytes/hash definitions, cache/source.json contract, exact provenance identity/evidence envelopes and accepted antecedents')
    # Confirm affected actual PDF independently; preserve this review's extraction.
    subprocess.run(['pdftotext','-f','20','-l','22','-layout',str(R/'report/main.pdf'),str(OUT/'affected-PDF-text.txt')],check=True)
    pdftext=(OUT/'affected-PDF-text.txt').read_text()
    for token in ['PRELIMINARY_UNACCEPTED','796','802','77 cases','blend480','fo8','0.999775488','1.161290323','ROOT','fresh BASE without reuse']:
        require(token in pdftext,'actual PDF factual token '+token)
    require((D/'report-ready.tex').read_bytes()==ab('report-ready.tex') and (D/'self-evidence.md').read_bytes()==ab('self-evidence.md'),'author text exact')
    affected=collections.OrderedDict((p['name'],p) for p in pairs if p['both_limit'] and (p['incumbent_change']==-1 or p['bound_change']==-1))
    require(len(affected)==77,'adverse paired-limit union')
    require(all(summary['classes'][c]==v for c,v in {'solved':[796,796],'limit':[802,802],'wrong':[4,4],'error':[7,7],'unverified':[0,0]}.items()),'reported outcomes verified')
    require(summary['gained']==summary['lost']==[] and summary['killed']==[6,6],'no within self flip/kills')
    require(all(v['lost']==['blend480','fo8'] and v['gained']==[] and v['borderline_losses']==v['lost'] for v in historic.values()),'historical losses separate and borderline')
    require(len(categories['severe-slowdowns'])==len(categories['cost-over5s'])==0,'no strict severe/absolute5s')
    for p,m in fm['files'].items():require(digest((R/p).read_bytes())==m['sha256'],'postreview frozen input '+p)
    checked('Exact author text and actual affected PDF facts; adverse unions/strict slowdown rules; frozen frame revalidated after complete calculation')
    results={'status':'PASS','complete':True,'checks':checks,'raw_records':3218,'pairs':1609,'every_CSV_field_and_byte':True,'every_summary_field':True,'every_paired_object_margin_flag':True,'complete_category_counts':{k:len(v) for k,v in categories.items()},'summary':summary,'history':historic,'adverse_paired_limit_names':list(affected),'zip_checks':zip_checks,'workflow_progress_distinct':len(seen),'BASE_hashes':{'canonical_raw':digest(basecanon),'original_order':digest(original),'reference_csv':digest(bs.getvalue().encode())},'cache_id':cache,'cohorts':{k:{'names':ns,'count':len(ns)} for k,ns in views.items()},'runtime':{'python':sys.version,'dependencies':'Python stdlib and pdftotext read-only PDF extraction','archived_programs_executed':False,'solver_runs':0,'source_audit':False},'input_manifest_sha256':digest(frozen.read_bytes()),'PDF_sha256':fm['PDF_sha256']}
    put('results.json',results)
    put('input-hashes.json',{'frozen_manifest_sha256':digest(frozen.read_bytes()),'files':fm['files'],'archive_member_sha256':{n:digest(b) for n,b in sorted(intake.items())},'tooling_archive_members_sha256':{n:digest(b) for n,b in sorted(tools.items())}})
    print(json.dumps({'status':'PASS','checks':checks,'raw_records':3218,'pairs':1609,'adverse_paired_limits':len(affected),'cache_id':cache},indent=2))

if __name__=='__main__':
    try:run()
    except Exception as e:
        stamp=datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        put('failure-'+stamp+'.json',{'status':'FAIL_CALCULATOR_ATTEMPT','error':repr(e),'completed_checks':checks,'calculator_sha256':digest(Path(__file__).read_bytes())})
        raise
