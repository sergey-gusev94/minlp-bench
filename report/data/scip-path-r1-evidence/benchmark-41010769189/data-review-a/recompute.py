"""Independent saved-data arithmetic; never imports a solver or root calculator."""
from pathlib import Path
from collections import Counter
from fractions import Fraction
import csv, json, math, hashlib, subprocess, zipfile, io

OUT = Path(__file__).resolve().parent
RUN = OUT.parent / 'download/bench-41010769189'
ROOT = Path('/home/sgusev/worktrees/minlp-campaign-report')
BENCH = Path('/home/sgusev/repo/minlp-bench')
DATA = Path('/home/sgusev/minlp-bench-data/minlplib')
SELF = ROOT / 'report/data/scip-baseline-corrected-ab5d7f0d/40779254550'
COHORT = OUT.parent.parent / 'native-pilot/prospective.txt'
HEAD = '255831890a6a446257916e8f9e2df039976a9456'
REPORT = 'a0234554e6d7906b4a3f6e89085dc95883e3253a'
OUT.mkdir(parents=True, exist_ok=True)
(OUT/'inputs').mkdir(exist_ok=True)

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(n,d): (OUT/n).write_text(json.dumps(d,indent=2,allow_nan=False)+'\n')
def num(x):
    try: y=float(x)
    except (TypeError,ValueError): return None
    return y if math.isfinite(y) else None
def tolerance(x): return 1e-6 + 1e-4*max(1,abs(x))
def classify(r,f):
    s=r.get('status');k=r.get('killed',False)
    if s=='error' or (s is None and not k): return 'error'
    sign=-1 if f.get('objsense')=='max' else 1
    pb,db,obj,bnd=(num(x) for x in (f.get('primalbound'),f.get('dualbound'),r.get('objective'),r.get('bound')))
    try: infeasible=sign*float(f.get('dualbound'))==math.inf
    except (TypeError,ValueError): infeasible=False
    if s=='infeasible' and pb is not None: return 'wrong'
    if infeasible and obj is not None:return 'wrong'
    if pb is not None and bnd is not None and sign*bnd>sign*pb+tolerance(pb):return 'wrong'
    if db is not None and obj is not None and sign*obj<sign*db-tolerance(db):return 'wrong'
    if s=='optimal':
        if pb is None:return 'limit' if k else 'unverified'
        if obj is None or sign*obj>sign*pb+tolerance(pb):return 'wrong'
        return 'limit' if k else 'solved'
    if s=='infeasible':return 'limit' if k else 'solved' if infeasible else 'unverified'
    return 'limit'
def gap(a,b):
    if a is None or b is None:return 1.
    if abs(a-b)<=tolerance(b):return 0.
    if a*b<0:return 1.
    return abs(a-b)/max(abs(a),abs(b))
def compare(b,c):
    if b is None or c is None:return int(b is None)-int(c is None)
    return 1 if c<b-tolerance(b) else -1 if c>b+tolerance(b) else 0
def sgm(xs):return math.expm1(math.fsum(math.log1p(x) for x in xs)/len(xs)) if xs else None
def ratio(a,b):return b/a if a else None
def metrics(rows):
    finished=lambda r,a:r[a+'_class'] in ('solved','unverified')
    counts={a:dict(Counter(r[a+'_class'] for r in rows)) for a in ('base','cand')}
    both=[r for r in rows if all(finished(r,a) for a in ('base','cand'))]
    values={a:sgm([float(r[a+'_time']) if finished(r,a) else 60 for r in rows]) for a in ('base','cand')}
    common={a:sgm([float(r[a+'_time']) for r in both]) for a in ('base','cand')}
    gains=[r['instance'] for r in rows if finished(r,'cand') and not finished(r,'base')]
    losses=[r['instance'] for r in rows if finished(r,'base') and not finished(r,'cand')]
    borderline=[r['instance'] for r in rows if r['instance'] in gains+losses and any(finished(r,a) and float(r[a+'_time'])>55 for a in ('base','cand'))]
    slow=[r['instance'] for r in rows if Fraction(str(r['cand_time']))>2*Fraction(str(r['base_time'])) and Fraction(str(r['cand_time']))-Fraction(str(r['base_time']))>5]
    return {'instances':len(rows),'counts':counts,'finished':{a:sum(finished(r,a) for r in rows) for a in ('base','cand')},'sgm':values,'sgm_ratio':ratio(values['base'],values['cand']),'both_finished':len(both),'both_finished_sgm':common,'both_finished_sgm_ratio':ratio(common['base'],common['cand']),'gained':gains,'lost':losses,'net_finished':len(gains)-len(losses),'borderline_flips':borderline,'clear_losses':[n for n in losses if n not in borderline],'large_slowdowns':slow}

refs={r['name']:r for r in csv.DictReader((DATA/'instancedata.csv').open(),delimiter=';')}
names=[s.strip() for s in (BENCH/'sets/full.txt').read_text().splitlines() if s.strip() and not s.startswith('#')]
assert len(names)==len(set(names))==1609
cohort=COHORT.read_text().splitlines();assert len(cohort)==len(set(cohort))==295 and set(cohort)<=set(names)
raw=[json.loads(l) for l in (RUN/'results.jsonl').read_text().splitlines()]
assert len(raw)==3218
by={(r['name'],r['arm']):r for r in raw};assert len(by)==3218
assert set(by)=={(n,a) for n in names for a in ('base','cand')}
csvrows=list(csv.DictReader((RUN/'instances.csv').open(newline='')))
assert [r['instance'] for r in csvrows]==sorted(names)
for row in csvrows:
    n=row['instance'];ref=refs.get(n,{})
    assert row['ref_primal']==ref.get('primalbound','') and row['ref_dual']==ref.get('dualbound',''),n
    for arm in ('base','cand'):
        r=by[n,arm];r['class']=classify(r,ref)
        assert row[arm+'_class']==r['class'],(n,arm)
        assert row[arm+'_status']==(r.get('status') or ''),(n,arm)
        assert float(row[arm+'_time'])==round(r['wall'],2),(n,arm)
        for key in ('objective','bound','nodes'):
            assert num(row[arm+'_'+key])==num(r.get(key)),(n,arm,key)
        expected=round(gap(num(r.get('objective')),num(r.get('bound'))),6) if r['class']=='limit' else None
        assert num(row[arm+'_gap'])==expected,(n,arm,'gap')
rawrows=[{'instance':n,**{a+'_'+k:(by[n,a]['wall'] if k=='time' else by[n,a].get(k)) for a in ('base','cand') for k in ('class','status','time','objective','bound','nodes')}} for n in sorted(names)]
selfrows=list(csv.DictReader((SELF/'instances.csv').open(newline='')))
assert {r['instance'] for r in selfrows}==set(names)
views={'full_csv':metrics(csvrows),'full_raw':metrics(rawrows),'affected295_csv':metrics([r for r in csvrows if r['instance'] in cohort]),'affected295_raw':metrics([r for r in rawrows if r['instance'] in cohort]),'self_full_csv':metrics(selfrows),'self_affected295_csv':metrics([r for r in selfrows if r['instance'] in cohort])}
save('metrics.json',views)

limit=[]
for n in sorted(names):
    b,c=by[n,'base'],by[n,'cand']
    if b['class']!= 'limit' or c['class']!='limit':continue
    ref=refs.get(n,{});sign=-1 if ref.get('objsense')=='max' else 1
    def val(r,k):
        v=num(r.get(k));return None if v is None else sign*v
    bo,co,bb,cb=val(b,'objective'),val(c,'objective'),val(b,'bound'),val(c,'bound')
    pb=num(ref.get('primalbound'));pb=None if pb is None else sign*pb
    inc=compare(bo,co);bound=compare(None if bb is None else -bb,None if cb is None else -cb)
    record={'instance':n,'affected':n in cohort,'sense':ref.get('objsense'),'base_objective':b.get('objective'),'cand_objective':c.get('objective'),'base_bound':b.get('bound'),'cand_bound':c.get('bound'),'incumbent_change':{1:'better',-1:'worse',0:'same'}[inc] if bo is not None or co is not None else 'missing','bound_change':{1:'better',-1:'worse',0:'same'}[bound] if bb is not None or cb is not None else 'missing','reference_min':pb,'base_final_gap':gap(bo,bb),'cand_final_gap':gap(co,cb),'base_primal_gap':gap(bo,pb) if pb is not None else None,'cand_primal_gap':gap(co,pb) if pb is not None else None,'base_dual_gap':gap(bb,pb) if pb is not None else None,'cand_dual_gap':gap(cb,pb) if pb is not None else None,'base_wall':b['wall'],'cand_wall':c['wall']}
    record['gap_increases']=[k for k in ('final_gap','primal_gap','dual_gap') if record['base_'+k] is not None and record['cand_'+k]>record['base_'+k]]
    limit.append(record)
save('paired-limit-rows.json',limit)
adverse=[r for r in limit if 'worse' in (r['incumbent_change'],r['bound_change'])]
save('adverse-directional-rows.json',adverse)
save('adverse-gap-distance-rows.json',[r for r in limit if r['gap_increases']])
def quality(rows):
    known=[r for r in rows if r['reference_min'] is not None]
    mean=lambda xs:sum(xs)/len(xs) if xs else None
    return {'instances':len(rows),'with_reference':len(known),'incumbents':[sum(r[a+'_objective'] is not None for r in rows) for a in ('base','cand')],**{k:[mean([r[a+'_'+k] for r in (rows if k=='final_gap' else known)]) for a in ('base','cand')] for k in ('final_gap','primal_gap','dual_gap')},'incumbent_change':dict(Counter(r['incumbent_change'] for r in rows)),'bound_change':dict(Counter(r['bound_change'] for r in rows)),'directional_adverse_names':[r['instance'] for r in rows if 'worse' in (r['incumbent_change'],r['bound_change'])]}
q={'full':quality(limit),'affected295':quality([r for r in limit if r['affected']])}
save('quality.json',q)

special=[]
for n in sorted(names):
    b,c=by[n,'base'],by[n,'cand']
    if any(r['class'] in ('wrong','error','unverified') or r.get('killed') or r.get('rc')!=0 for r in (b,c)):
        special.append({'instance':n,'affected':n in cohort,'reference':refs.get(n,{}),'base':b,'cand':c})
save('correctness-process-rows.json',special)
save('completion-losses.json',[{'instance':n,'affected':n in cohort,'clear':n in views['full_csv']['clear_losses'],'reference':refs.get(n,{}),'base':by[n,'base'],'cand':by[n,'cand']} for n in views['full_csv']['lost']])
save('slowdowns.json',[{'instance':n,'affected':n in cohort,'base':by[n,'base'],'cand':by[n,'cand']} for n in views['full_csv']['large_slowdowns']])
process={a:{'rc':dict(Counter(str(r.get('rc')) for r in raw if r['arm']==a)),'killed':[r['name'] for r in raw if r['arm']==a and r.get('killed')],'nonkilled_nonzero':[r['name'] for r in raw if r['arm']==a and not r.get('killed') and r.get('rc')!=0],'wall_sum':sum(r['wall'] for r in raw if r['arm']==a),'solver_time_sum':sum(r.get('solver_time') or 0 for r in raw if r['arm']==a),'solver_time_present':sum(num(r.get('solver_time')) is not None for r in raw if r['arm']==a),'walls_above60':sum(r['wall']>60 for r in raw if r['arm']==a),'finished_over60':[r['name'] for r in raw if r['arm']==a and r['class'] in ('solved','unverified') and r['wall']>60]} for a in ('base','cand')}
save('process.json',process)
summary=json.loads((RUN/'summary.json').read_text())
assert summary['gained']==views['full_raw']['gained'] and summary['lost']==views['full_raw']['lost']
for a,i in [('base',0),('cand',1)]:
    assert abs(summary['sgm'][i]-views['full_raw']['sgm'][a])<1e-11
    assert all(summary['classes'][k][i]==views['full_raw']['counts'][a].get(k,0) for k in summary['classes'])
for k in ('instances','with_reference','incumbents','final_gap','primal_gap','dual_gap','incumbent_change','bound_change'):
    assert summary['limits'][k]==q['full'][k],k
assert summary['killed']==[len(process[a]['killed']) for a in ('base','cand')]
wrong=sorted({r['name'] for r in raw if r['class']=='wrong'});assert wrong==summary['wrong']

# Authenticate metadata independently and capture immutable numerics/documents.
run=json.loads((RUN/'run.json').read_text()); sr=json.loads((SELF/'run.json').read_text())
for k,v in {'solver':'scip','set':'full','time_limit':60,'memory_mb':16000,'workers':24,'cpus':None,'shift':1,'host':'dantzig.ecn.purdue.edu','results_recipe':'ec76801e5129','bench_commit':HEAD}.items():assert run[k]==sr[k]==v,k
assert run['arms']['base']['sha']==sr['arms']['base']['sha']==sr['arms']['cand']['sha']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert run['arms']['base']['opts']==sr['arms']['base']['opts']==sr['arms']['cand']['opts']=={}
assert run['arms']['cand']['sha']=='9db9517c01fca08d866fc548565f6a3dfd37fe5e'
assert run['arms']['cand']['opts']=={'separating/pathcuts/enabled':'TRUE'}
assert run['base_reused_from']['measured']==sr['finished'] and run['base_reused_from']['run']==sr['dir']
selfraw=SELF/'results.jsonl'
cache={}
if selfraw.is_file():
    srows=[json.loads(l) for l in selfraw.read_text().splitlines()]
    smap={r['name']:r for r in srows if r['arm']=='base'}
    assert all({k:v for k,v in by[n,'base'].items() if k!='class'}==smap[n] for n in names)
    cache={'raw_BASE_records_equal_self_BASE':1609,'raw_available':True}
else:
    old={r['instance']:r for r in selfrows}
    assert all(all(r['base_'+k]==old[r['instance']]['base_'+k] for k in ('class','status','time','objective','bound','gap','nodes')) for r in csvrows)
    cache={'CSV_BASE_fields_equal_self_BASE':1609,'raw_available':False,'limitation':'No direct current-to-old raw cache identity check; matching metadata and every canonical BASE field.'}
inputs={}
for origin,paths,commit in [(BENCH,['bench.py','data/minlplib.sha256','sets/full.txt','.github/workflows/bench.yml','solvers/build_scip.sh','solvers/build_soplex.sh','solvers/build_papilo.sh'],HEAD),(ROOT,['PROTOCOL.md','report/tools/analyze_run.py','report/baselines/current-scip-self.tex','report/data/scip-baseline-transition/frozen-ab5-self/wrong-canaries.tex','report/data/scip-baseline-transition/frozen-ab5-self/error-canaries.tex'],REPORT)]:
    for n in paths:
        rawbytes=subprocess.check_output(['git','-C',str(origin),'show',commit+':'+n])
        dest=OUT/'inputs'/(commit[:8]+'-'+n.replace('/','__'));dest.write_bytes(rawbytes)
        inputs[str(dest.relative_to(OUT))]={'git':str(origin),'commit':commit,'path':n,'sha256':sha(dest)}
pins=dict(line.split()[::-1] for line in (BENCH/'data/minlplib.sha256').read_text().splitlines() if line.strip())
for n,h in pins.items():assert sha(DATA/n)==h,n
z=zipfile.ZipFile(DATA/'minlplib_nl.zip');zm={Path(n).stem:n for n in z.namelist() if n.endswith('.nl')}
corpus={}
for n in names:
    b=(DATA/'nl'/(n+'.nl')).read_bytes();assert b==z.read(zm[n]),n;corpus[n]=hashlib.sha256(b).hexdigest()
save('corpus-hashes.json',corpus)
canonical=ROOT/'report/data/scip-quadratic-path-cuts/41010769189'
files={n:{'sha256':sha(RUN/n),'bytes':(RUN/n).stat().st_size} for n in ('run.json','summary.json','instances.csv','report.md','results.jsonl')}
assert all((RUN/n).read_bytes()==(canonical/n).read_bytes() for n in files)
save('authentication.json',{'run':run,'self_run':sr,'cache':cache,'five_files':files,'canonical':str(canonical),'pinned_data':pins,'captured_git_inputs':inputs,'names':len(names),'raw_records':len(raw),'CSV_fields_checked':len(names)*2*7+len(names)*2,'prospective_count':len(cohort),'prospective_sha256':sha(COHORT),'independent_summary_reconciliation':'PASS','independent_metrics_before_root_calculator':True})
print(json.dumps({'full':views['full_csv'],'affected':views['affected295_csv'],'quality_adverse':len(adverse),'process':process},indent=2))
