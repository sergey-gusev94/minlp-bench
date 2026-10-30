from pathlib import Path
from collections import Counter
import csv,json,math,statistics,hashlib,zipfile

OUT=Path(__file__).resolve().parent
IN=OUT/'inputs'
FINITE=('solved','unverified')
num=lambda x: (float(x) if x not in (None,'') and math.isfinite(float(x)) else None)

def tol(x):return 1e-6+1e-4*max(1.,abs(x))

def classify(r,ref):
    st=r.get('status');k=bool(r.get('killed'))
    if st=='error' or (st is None and not k):return 'error','explicit error or absent nonkilled status'
    sign=-1 if ref.get('objsense')=='max' else 1
    pb,db=num(ref.get('primalbound')),num(ref.get('dualbound'))
    v,b=num(r.get('objective')),num(r.get('bound'))
    try:infeas=sign*float(ref.get('dualbound'))==math.inf
    except (TypeError,ValueError):infeas=False
    if st=='infeasible' and pb is not None:return 'wrong','infeasible despite finite feasible reference'
    if infeas and v is not None:return 'wrong','incumbent despite proven-infeasible reference'
    if pb is not None and b is not None and sign*b>sign*pb+tol(pb):return 'wrong','bound excludes reference feasible value'
    if db is not None and v is not None and sign*v<sign*db-tol(db):return 'wrong','incumbent better than reference bound'
    if st=='optimal':
        if pb is None:return ('limit' if k else 'unverified'),'optimal without finite feasible reference'
        if v is None or sign*v>sign*pb+tol(pb):return 'wrong','optimal value worse than finite feasible reference'
        return ('limit' if k else 'solved'),'verified scalar optimal status'
    if st=='infeasible':return ('limit' if k else 'solved' if infeas else 'unverified'),'infeasible status'
    return 'limit','unfinished status or killed'

def dist(a,b):
    if a is None or b is None:return 1.
    if abs(a-b)<=tol(b):return 0.
    return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))

def improve(a,b):
    if a is None or b is None:return int(a is None)-int(b is None)
    return 1 if b<a-tol(a) else -1 if b>a+tol(a) else 0

def sgm(xs):return math.exp(sum(math.log1p(x) for x in xs)/len(xs))-1 if xs else None

def write(name,obj):
    p=OUT/name;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')

refs={r['name']:r for r in csv.DictReader((IN/'reference/instancedata.csv').open(),delimiter=';')}
names=[x.strip() for x in (IN/'harness/sets/full.txt').read_text().splitlines() if x.strip() and not x.startswith('#')]
assert len(names)==len(set(names))==1609
cohort=(IN/'qualification/prospective.txt').read_text().splitlines()
assert len(cohort)==len(set(cohort))==295 and set(cohort)<=set(names)
zipchecks={}
for kind,dirname in [('current','current'),('self','self')]:
    archive=IN/(kind+'-artifact.zip')
    with zipfile.ZipFile(archive) as z:
        items={Path(n).name:n for n in z.namelist() if not n.endswith('/')}
        dest=IN/('remote-'+kind);dest.mkdir(exist_ok=True)
        for n in ('run.json','summary.json','instances.csv','report.md','results.jsonl'):
            data=z.read(items[n]);(dest/n).write_bytes(data)
            expected=IN/dirname/n
            if expected.exists():assert data==expected.read_bytes(),(kind,n)
    zipchecks[kind]={'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'all_inner_files_match':True}
write('remote-artifact-verification.json',zipchecks)

def rawread(path):
    rows=[json.loads(l) for l in path.read_text().splitlines()]
    d={(r['name'],r['arm']):r for r in rows}
    assert len(rows)==len(d)==3218 and {n for n,a in d}==set(names)
    assert set(a for n,a in d)=={'base','cand'}
    for n in names:
        for a in ('base','cand'):assert (n,a) in d
    return d

raw=rawread(IN/'current/results.jsonl')
selfraw=rawread(IN/'remote-self/results.jsonl')
assert all(raw[n,'base']==selfraw[n,'base'] for n in names)

csvrows={r['instance']:r for r in csv.DictReader((IN/'current/instances.csv').open())}
assert len(csvrows)==1609 and set(csvrows)==set(names)
classification={};wrong={};errors={}
for n in names:
    ref=refs.get(n,{})
    for a in ('base','cand'):
        r=raw[n,a];cl,why=classify(r,ref);classification[n,a]=cl
        c=csvrows[n]
        assert c[a+'_class']==cl,(n,a,'class',c[a+'_class'],cl)
        assert c[a+'_status']==(r.get('status') or ''),(n,a,'status')
        assert float(c[a+'_time'])==round(r['wall'],2),(n,a,'wall')
        for field in ('objective','bound','nodes'):
            assert num(c[a+'_'+field])==num(r.get(field)),(n,a,field)
        expect=round(dist(num(r.get('objective')),num(r.get('bound'))),6) if cl=='limit' else None
        assert num(c[a+'_gap'])==expect,(n,a,'gap')
        assert c['ref_primal']==str(ref.get('primalbound') or '') and c['ref_dual']==str(ref.get('dualbound') or ''),(n,'references')
        if cl=='wrong':wrong.setdefault(n,{'reference':ref,'arms':{}})['arms'][a]={'reason':why,'record':r,'tol_primal':tol(num(ref['primalbound'])) if num(ref.get('primalbound')) is not None else None,'tol_dual':tol(num(ref['dualbound'])) if num(ref.get('dualbound')) is not None else None}
        if cl=='error':errors.setdefault(n,{'arms':{}})['arms'][a]={'reason':why,'record':r}

def view(subset,precision='csv',records=raw):
    def cl(n,a):return classify(records[n,a],refs.get(n,{}))[0]
    def time(n,a):
        if precision=='csv':return round(records[n,a]['wall'],2)
        return records[n,a]['wall']
    finished=lambda n,a:cl(n,a) in FINITE
    both=[n for n in subset if finished(n,'base') and finished(n,'cand')]
    gain=[n for n in subset if not finished(n,'base') and finished(n,'cand')]
    loss=[n for n in subset if finished(n,'base') and not finished(n,'cand')]
    score=lambda n,a:time(n,a) if finished(n,a) else 60.
    means=[sgm([score(n,a) for n in subset]) for a in ('base','cand')]
    bothmeans=[sgm([time(n,a) for n in both]) for a in ('base','cand')]
    borderline=[n for n in gain+loss if any(finished(n,a) and time(n,a)>55 for a in ('base','cand'))]
    slow=[n for n in subset if time(n,'cand')>2*time(n,'base') and time(n,'cand')-time(n,'base')>5]
    return {'instances':len(subset),'counts':{a:{c:sum(cl(n,a)==c for n in subset) for c in ('solved','unverified','limit','wrong','error')} for a in ('base','cand')},'finished':{a:sum(finished(n,a) for n in subset) for a in ('base','cand')},'sgm':means,'sgm_ratio':means[1]/means[0],'both_finished':len(both),'both_finished_sgm':bothmeans,'both_finished_sgm_ratio':bothmeans[1]/bothmeans[0] if both else None,'gained':gain,'lost':loss,'net_finished':len(gain)-len(loss),'borderline_flips':borderline,'clear_gains':[n for n in gain if n not in borderline],'clear_losses':[n for n in loss if n not in borderline],'large_slowdowns':slow}

def quality(subset):
    result=[]
    for n in subset:
        if any(classification[n,a]!='limit' for a in ('base','cand')):continue
        sign=-1 if refs.get(n,{}).get('objsense')=='max' else 1
        val=lambda a,k:(None if num(raw[n,a].get(k)) is None else sign*num(raw[n,a].get(k)))
        p=num(refs.get(n,{}).get('primalbound'));p=None if p is None else sign*p
        o=[val(a,'objective') for a in ('base','cand')];b=[val(a,'bound') for a in ('base','cand')]
        inc=improve(*o);bound=improve(*[-x if x is not None else None for x in b])
        gaps={'final':[dist(o[i],b[i]) for i in (0,1)],'primal':[dist(o[i],p) for i in (0,1)],'dual':[dist(b[i],p) for i in (0,1)]}
        result.append({'name':n,'source_lead':n in cohort,'sense':refs.get(n,{}).get('objsense'),'primal_reference':p,'objective_minimization':o,'bound_minimization':b,'incumbent_change':inc,'bound_change':bound,'gaps':gaps,'increased_gap_distances':[k for k,v in gaps.items() if v[1]>v[0]],'base':raw[n,'base'],'cand':raw[n,'cand']})
    mean=lambda v:sum(v)/len(v) if v else None
    changes=lambda key:{'better':sum(r[key]==1 for r in result),'worse':sum(r[key]==-1 for r in result),'same':sum(r[key]==0 and not bothmissing(r,key) for r in result),'missing':sum(bothmissing(r,key) for r in result)}
    def bothmissing(r,key):return all(v is None for v in r['objective_minimization' if key=='incumbent_change' else 'bound_minimization'])
    known=[r for r in result if r['primal_reference'] is not None]
    summary={'instances':len(result),'with_reference':len(known),'incumbents':[sum(r['objective_minimization'][i] is not None for r in result) for i in (0,1)],'final_gap':[mean([r['gaps']['final'][i] for r in result]) for i in (0,1)],'primal_gap':[mean([r['gaps']['primal'][i] for r in known]) for i in (0,1)],'dual_gap':[mean([r['gaps']['dual'][i] for r in known]) for i in (0,1)],'incumbent_change':changes('incumbent_change'),'bound_change':changes('bound_change'),'directional_adverse_names':[r['name'] for r in result if -1 in (r['incumbent_change'],r['bound_change'])],'gap_distance_adverse_names':[r['name'] for r in result if r['increased_gap_distances']]}
    return summary,result

metrics={k:view(sorted(subset),p,recs) for k,subset,p,recs in [('full_csv',names,'csv',raw),('full_raw',names,'raw',raw),('affected_csv',cohort,'csv',raw),('affected_raw',cohort,'raw',raw),('self_full_csv',names,'csv',selfraw),('self_affected_csv',cohort,'csv',selfraw)]}
q,qr=quality(sorted(names));aq,ar=quality(sorted(cohort))
summary=json.loads((IN/'current/summary.json').read_text())
assert summary['wrong']==sorted(wrong) and summary['gained']==metrics['full_raw']['gained'] and summary['lost']==metrics['full_raw']['lost']
assert summary['limits']=={k:v for k,v in q.items() if k in summary['limits']}
assert summary['sgm']==metrics['full_raw']['sgm']
for c,v in summary['classes'].items():assert v==[metrics['full_raw']['counts'][a][c] for a in ('base','cand')]
loss_rows=[]
for n in metrics['full_raw']['lost']:
    loss_rows.append({'name':n,'in_prospective':n in cohort,'borderline':n in metrics['full_raw']['borderline_flips'],'base':raw[n,'base'],'cand':raw[n,'cand'],'reference':refs.get(n,{})})
process=[]
for n in sorted(names):
    if any(raw[n,a].get('killed') or raw[n,a].get('rc')!=0 for a in ('base','cand')):
        process.append({'name':n,'in_prospective':n in cohort,'base':raw[n,'base'],'cand':raw[n,'cand']})
def timing(a):
    return {'wall_sum':sum(raw[n,a]['wall'] for n in names),'wall_over60':sum(raw[n,a]['wall']>60 for n in names),'wall_over120':sum(raw[n,a]['wall']>120 for n in names),'killed':sum(bool(raw[n,a]['killed']) for n in names),'rc':dict(Counter(str(raw[n,a]['rc']) for n in names)),'status':dict(Counter(str(raw[n,a]['status']) for n in names)),'solver_time_available':sum(num(raw[n,a].get('solver_time')) is not None for n in names),'solver_time_sum':sum(num(raw[n,a].get('solver_time')) or 0 for n in names),'finished_over60':[n for n in names if classification[n,a] in FINITE and raw[n,a]['wall']>60],'wall_minus_solver_time':{'count':sum(num(raw[n,a].get('solver_time')) is not None for n in names),'sum':sum(raw[n,a]['wall']-num(raw[n,a]['solver_time']) for n in names if num(raw[n,a].get('solver_time')) is not None)}}
write('metrics.json',metrics);write('quality-summary.json',{'full':q,'affected':aq});write('paired-limit-rows.json',qr);write('affected-paired-limit-rows.json',ar);write('losses.json',loss_rows);write('process.json',process);write('wrong.json',wrong);write('errors.json',errors);write('timing.json',{a:timing(a) for a in ('base','cand')})
write('identity-checks.json',{'raw_records':3218,'unique_names':1609,'all_raw_CSV_fields_and_classes_match':True,'all_current_BASE_raw_records_equal_own_frozen_self_BASE':True,'summary_metrics_recomputed_exactly':True,'prospective_names':295,'new_wrong_names':sorted(n for n in wrong if 'base' not in wrong[n]['arms']),'new_error_names':sorted(n for n in errors if 'base' not in errors[n]['arms'])})
print(json.dumps({'full':metrics['full_csv'],'affected':metrics['affected_csv'],'directional_adverse':len(q['directional_adverse_names']),'self_full':metrics['self_full_csv']},indent=2))
