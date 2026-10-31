"""Saved-data-only diagnostic reassessment; no solver, harness or report imports."""
from pathlib import Path
from fractions import Fraction
from datetime import datetime
import csv, json, math, hashlib, collections

WORK = Path('/home/sgusev/work/minlp-campaign')
DATA = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data')
SHA = 'a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
DIAG = DATA/'scip-baseline-diagnostic/40555497107'
SELF = DATA/'scip-baseline/40077599340'
RAW = WORK/'downloads/40555497107/bench-40555497107/results.jsonl'
FILES = [DIAG/'run.json',DIAG/'instances.csv',SELF/'run.json',SELF/'instances.csv',RAW,
         WORK/'baseline-diagnostic-plan.json',WORK/'baseline-audit/diagnostic-job-metadata.json']

def read(path): return list(csv.DictReader(path.open()))
def sgm(rows, arm):
    return math.expm1(sum(math.log1p(float(r[arm+'_time']) if r[arm+'_class'] in {'solved','unverified'} else 60) for r in rows)/len(rows))
def metrics(rows):
    common=[r for r in rows if r['base_class'] in {'solved','unverified'} and r['cand_class'] in {'solved','unverified'}]
    flips=[]
    for r in rows:
        b=r['base_class'] in {'solved','unverified'}; c=r['cand_class'] in {'solved','unverified'}
        if b!=c:
            flips.append({'instance':r['instance'],'direction':'loss' if b else 'gain',
                          'borderline':Fraction(r[('base' if b else 'cand')+'_time'])>55})
    return {'n':len(rows),'counts':{a:dict(collections.Counter(r[a+'_class'] for r in rows)) for a in ['base','cand']},
            'full_sgm':{a:sgm(rows,a) for a in ['base','cand']},'full_ratio':sgm(rows,'cand')/sgm(rows,'base'),
            'common_n':len(common),'common_ratio':sgm(common,'cand')/sgm(common,'base'),
            'flips':flips,'severe_actual_all_class': [r['instance'] for r in rows if Fraction(r['cand_time'])>2*Fraction(r['base_time']) and Fraction(r['cand_time'])-Fraction(r['base_time'])>5]}

meta=json.loads((DIAG/'run.json').read_text()); frozen=json.loads((SELF/'run.json').read_text())
plan=json.loads((WORK/'baseline-diagnostic-plan.json').read_text())
jobs=json.loads((WORK/'baseline-audit/diagnostic-job-metadata.json').read_text())
step=next(s for j in jobs['jobs'] for s in j['steps'] if s['name']=='Run benchmark')
assert datetime.fromisoformat(plan['recorded_at']) < datetime.fromisoformat(step['started_at'].replace('Z','+00:00'))
assert meta['arms']['base']['sha']==meta['arms']['cand']['sha']==SHA
assert meta['arms']['base']['opts']==meta['arms']['cand']['opts']=={}
assert meta['set']=='full' and meta['time_limit']==60 and meta['workers']==48 and meta['memory_mb']==16000
for k in ['results_recipe','host','platform','cpus']: assert meta[k]==frozen[k],k
assert meta['base_reused_from']['run'].endswith('/40077599340-scip-full')
rows=read(DIAG/'instances.csv'); base={r['instance']:r for r in read(SELF/'instances.csv')}
assert len(rows)==len(base)==1609
for r in rows:
    for k,v in r.items():
        if k=='instance' or k.startswith(('base_','ref_')): assert v==base[r['instance']][k],(r['instance'],k)
raw={}
for i,line in enumerate(RAW.read_text().splitlines(),1):
    r=json.loads(line); raw[(r['name'],r['arm'])]={'record':r,'line':i}
assert len(raw)==3218
oldraw={}
oldpath=WORK/'downloads/40526279754/bench-40526279754/results.jsonl'
FILES.append(oldpath)
for line in oldpath.read_text().splitlines():
    r=json.loads(line)
    if r['arm']=='base': oldraw[r['name']]=r
assert len(oldraw)==1609 and all(raw[(n,'base')]['record']==r for n,r in oldraw.items())
names=plan['targeted_inspection']
out={'diagnostic_run':'40555497107','identical_source_options_recipe_confirmed':True,
     'all_1609_reused_base_and_reference_csv_fields_equal':True,
     'all_1609_raw_baseline_records_equal_earlier_feature_reuse':True,
     'harness_commits':{'stored_self':frozen['bench_commit'],'diagnostic':meta['bench_commit']},
     'plan_recorded_utc':plan['recorded_at'],'benchmark_step_started_utc':step['started_at'],
     'plan_before_benchmark_execution':True,'diagnostic':metrics(rows),
     'inspection':{n:{a:raw[(n,a)] for a in ['base','cand']} for n in names},'feature_contexts':{}}
features=[('Boolean','scip-boolean-lowreach','40540761157',WORK/'scip-boolean/affected.txt'),
          ('Grid counts','scip-grid-counts','40551787665',WORK/'scip-grid-counts/affected.txt'),
          ('Reflection rescue','scip-reflection-rescue','40548556025',WORK/'reflection-rescue/scip/affected.txt')]
bydiag={r['instance']:r for r in rows}
for name,dirname,run,affected in features:
    folder=DATA/dirname/run; frows=read(folder/'instances.csv'); fm=json.loads((folder/'run.json').read_text())
    FILES += [folder/'instances.csv',folder/'run.json',affected]
    cohort=set(affected.read_text().split())
    same=all(all(r[k]==bydiag[r['instance']][k] for k in r if k=='instance' or k.startswith(('base_','ref_'))) for r in frows)
    assert same and fm['arms']['base']['sha']==SHA
    out['feature_contexts'][name]={'run':run,'candidate':fm['arms']['cand']['sha'],'actual_decision':metrics(frows),
       'affected':metrics([r for r in frows if r['instance'] in cohort]),
       'diagnostic_affected':metrics([r for r in rows if r['instance'] in cohort]),
       'diagnostic_cohort_class_matches_original_for_every_member':all(r['base_class']==r['cand_class'] for r in rows if r['instance'] in cohort),
       'outside_cohort_candidate_class_differences_from_diagnostic':[r['instance'] for r in frows if r['instance'] not in cohort and r['cand_class']!=bydiag[r['instance']]['cand_class']],
       'candidate_class_differences_from_diagnostic_candidate_only_for_context':[
           {'instance':r['instance'],'feature':r['cand_class'],'diagnostic':bydiag[r['instance']]['cand_class']}
           for r in frows if r['cand_class']!=bydiag[r['instance']]['cand_class']],
       'inspection':{n:next(r for r in frows if r['instance']==n) for n in names}}
out['input_sha256']={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in FILES}
path=WORK/'baseline-diagnostic-decision-independent.json';path.write_text(json.dumps(out,indent=2)+'\n')
print(path);print(json.dumps(out['diagnostic'],indent=2))
for n,v in out['feature_contexts'].items():
    print(n,v['run'],v['actual_decision']['full_ratio'],v['affected']['full_ratio'],v['candidate_class_differences_from_diagnostic_candidate_only_for_context'])
