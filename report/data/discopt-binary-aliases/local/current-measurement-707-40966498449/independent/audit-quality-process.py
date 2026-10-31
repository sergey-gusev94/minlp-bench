"""Read preserved aliases records and Git255 serialization only; no solver calls."""
from pathlib import Path
from collections import Counter
import ast
import csv
import hashlib
import json
import math

OUT=Path(__file__).resolve().parent
DOWNLOAD=Path('/home/sgusev/work/minlp-campaign/downloads/40966498449/bench-40966498449')
ORIGIN=Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-binary-aliases/40966498449')
REF=Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def save(name,value):
    p=OUT/name
    assert not p.exists(),str(p)
    p.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')

primary=read(OUT/'classification-reader.json')
walls={r['instance']:r for r in read(OUT/'all-1609-walls.json')}
rows=read(OUT/'paired-limit-all-999.json')
adverse=read(OUT/'paired-limit-directional-adverse.json')
with REF.open() as f:refs={r['name']:r for r in csv.DictReader(f,delimiter=';')}
with (REPORT/'instances.csv').open() as f:csvrows={r['instance']:r for r in csv.DictReader(f)}
raw=[json.loads(line) for line in (DOWNLOAD/'results.jsonl').read_text().splitlines()]
lineindex={(r['name'],r['arm']):i for i,r in enumerate(raw,1)}
worker=(OUT/'discopt-worker-25583189.py').read_text()
functions=[n for n in ast.parse(worker).body if isinstance(n,ast.FunctionDef) and n.name=='number']
assert len(functions)==1
namespace={}
exec(compile(ast.Module(body=functions,type_ignores=[]),'recorded255-worker-number','exec'),namespace)
number=namespace['number']
issues=[]
for r in raw:
    for k in ('objective','bound','nodes','wall','load_time','solver_time'):
        v=r.get(k)
        if v is not None and (number(v) is None or not math.isfinite(number(v))):issues.append([r['name'],r['arm'],'worker number',k])
text=(REPORT/'report.md').read_text()
for name,r in csvrows.items():
    expected=f"| {name} | {r['base_class']} | {r['cand_class']} | {r['base_time']} | {r['cand_time']} | {r['base_objective'] or 'None'} | {r['cand_objective'] or 'None'} |"
    if expected not in text:issues.append([name,'report scalar table'])
def direct_change(b,c,sense,bound=False):
    if b is None and c is None:return 'missing'
    if b is None:return 'better'
    if c is None:return 'worse'
    tol=1e-6+1e-4*max(1,abs(b))
    if abs(c-b)<=tol:return 'same'
    higher_is_better=(sense=='max') != bound
    return 'better' if (c>b)==higher_is_better else 'worse'
for r in rows:
    for k,field in (('incumbent_change','objective'),('bound_change','bound')):
        if direct_change(r['base'][field],r['cand'][field],r['reference']['objsense'],field=='bound')!=r[k]:issues.append([r['instance'],k])
assert not issues,issues[:20]
cohort=[]
for n in primary['prospective_cohort']['names']:
    r=walls[n]
    cohort.append({'instance':n,'reference':{k:refs[n].get(k) for k in ('objsense','primalbound','dualbound')},
        **{a:{**r[a],'class':r[a+'_class'],'raw_line':lineindex[n,a]} for a in ('base','cand')}})
assert len(cohort)==len({r['instance'] for r in cohort})==147
availability={k:{
    'appearances':[r['instance'] for r in rows if r['base'][k] is None and r['cand'][k] is not None],
    'disappearances':[r['instance'] for r in rows if r['base'][k] is not None and r['cand'][k] is None]}
    for k in ('objective','bound')}
directional={r['instance'] for r in adverse}
gapset={r['instance'] for r in rows if r['instance'] in directional or any(r[k] is not None and r[k][1]>r[k][0] for k in ('final_gap','primal_gap','dual_gap'))}
broader=gapset|{n for n,r in walls.items() if r['cand']['killed'] or r['severe'] or r['base_class'] in ('wrong','error') or r['cand_class'] in ('wrong','error') or (r['base_class'] in ('solved','unverified') and r['cand_class'] not in ('solved','unverified'))}
save('original147-outcomes.json',cohort)
quality={'run':40966498449,'result':'PASS','checks':{
    'all3218_recorded_worker_numeric_values_finite':True,'all1609_rendered_report_rows_match_CSV':True,
    'all999_original_sense_comparisons_agree':len(rows)==999,
    'all147_original_exposure_rows_retained':True,'all_summary_entries_exact_primary_match':primary['paired_limit_summary']==read(REPORT/'summary.json')['limits']},
    'summary':primary['paired_limit_summary'],
    'adverse_sets':{'directional':len(directional),'incumbent_bound_overlap':sum(r['incumbent_change']==r['bound_change']=='worse' for r in rows),
        'directional_or_any_gap_increase':len(gapset),'broader':len(broader),'broader_names':sorted(broader)},
    'availability_changes':availability,'adverse_inside147':sum(n in primary['prospective_cohort']['names'] for n in directional),
    'scope':'Original-sense scalar/availability/reference checks; worker JSON scalar serialization only, not a replay of unavailable original result.json/full solver logs or original-point feasibility.',
    'input_sha256':{str(p):sha(p) for p in (OUT/'classification-reader.json',OUT/'paired-limit-all-999.json',OUT/'all-1609-walls.json',OUT/'discopt-worker-25583189.py',REF,REPORT/'instances.csv',REPORT/'report.md',Path(__file__))}}
assert all(quality['checks'].values())
save('quality-reconciliation.json',quality)

# Current diagnostics and source-specific process semantics, without a prior-feature waiver.
origin_run=read(ORIGIN/'run.json')
origin={(r['name'],r['arm']):r for r in map(json.loads,(ORIGIN/'results.jsonl').read_text().splitlines())}
tails=[]
for n,r in sorted(walls.items()):
    for a in ('base','cand'):
        if 'output_tail' in r[a]:
            tails.append({'instance':n,'arm':a,'raw_line':lineindex[n,a],'class':r[a+'_class'],'raw':r[a],
                'interpretation':'Partial output from an incomplete killed worker; large-bound warning and/or declined oversized dense LP message, not a final point or global certificate.'})
assert len(tails)==7 and {r['instance'] for r in tails}=={'autocorr_bern30-30','watercontamination0202','watercontamination0303','parabol_p'}
assert all(r['raw']['killed'] and r['raw']['rc']==-9 and r['class']=='limit' and r['raw']['status'] is None for r in tails)
assert all('Traceback' not in r['raw']['output_tail'] and 'UserWarning: Variables with very large or infinite declared bounds' in r['raw']['output_tail'] for r in tails)
normalizations=[]
for n in sorted({r['instance'] for r in tails}-{'parabol_p'}):
    b=walls[n]['base']['output_tail'].replace(primary['actual_run_metadata']['arms']['base']['sha'],'HEAD')
    c=walls[n]['cand']['output_tail'].replace(primary['actual_run_metadata']['arms']['cand']['sha'],'HEAD')
    normalizations.append({'instance':n,'diagnostic_text_equal_after_build_head_only':b==c})
assert all(r['diagnostic_text_equal_after_build_head_only'] for r in normalizations)
new=walls['parabol_p'];benchtext=(OUT/'checker-bench-25583189.py').read_text()
assert [k for k,v in primary['checks'].items() if not v]==['no_unqualified_new_candidate_kill_names']
assert primary['process']['new_killed_names']==['parabol_p']
assert new['cand']['killed'] and new['cand']['rc']==-9 and new['cand']['status'] is None and new['cand_class']=='limit'
assert all(new['cand'][k] is None for k in ('status','objective','bound','nodes'))
assert all(k not in new['cand'] for k in ('load_time','solver_time','discopt_version','milp_concurrent_cross'))
assert new['cand']['wall']==120.05821501812898
assert 'x0 (lb=-inf, ub=inf)' in new['cand']['output_tail'] and 'x4 (lb=-inf, ub=inf)' in new['cand']['output_tail']
assert 'output_tail' in new['cand'] and all(not origin['parabol_p',a]['killed'] for a in ('base','cand'))
assert 'hard = 1.5 * tl + 30' in benchtext and 'os.killpg(p.pid, signal.SIGKILL)' in benchtext
assert benchtext.index('rec.update(json.loads(res.read_text()))')>benchtext.index('except subprocess.TimeoutExpired:')
assert 'if rec["status"] is None or rec["status"] == "error":' in benchtext
assert origin_run['arms']['base']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86'
assert origin_run['arms']['cand']['sha']=='10e73b336cc44b802d879c5f1f8251b974dcb3fc'
disposition={'run':40966498449,'result':'PASS_RECORDED_CLASS_PROCESS_CONTRACT_WITH_UNKNOWN_RISK_RETAINED',
    'mechanical_screen':{'path':str(OUT/'classification-reader.json'),'sha256':sha(OUT/'classification-reader.json'),'status_preserved':'UNRESOLVED','sole_failed_expectation':'no_unqualified_new_candidate_kill_names'},
    'current_new_kill':{'instance':'parabol_p','raw_pair':new,
        'fixed_BASE874_origin_context':origin['parabol_p','base'],
        'separate_old_count_frontier_CAND10e73_context':origin['parabol_p','cand'],
        'origin_CAND_role':'Separate feature context, not a second baseline874 or noise observation; supplies no waiver.'},
    'helper_contract':{'Git255_bench':sha(OUT/'checker-bench-25583189.py'),'Git255_worker':sha(OUT/'discopt-worker-25583189.py'),
        'hard_seconds':120,'watchdog':'TimeoutExpired → process-group SIGKILL → wait/return code/killed:true.',
        'JSON_merge':'The harness reads result.json if present and merges worker fields after the watchdog block, even on a killed process.',
        'tail_retention':'output_tail is retained for absent/error status. The current killed record has null status/scalars, no worker metadata and a retained warning tail; it is consistent with the initialized defaults when no nonnull worker fields are merged.',
        'classification':'The current rc-9/killed:true record with absent status and no reported wrong/error scalar classifies as limit; it is never a finished solve.'},
    'retained_seven_partial_tails':tails,'tail_text_comparison':normalizations,
    'checks':{'current_parabol_fields_consistent_with_recorded_helper':True,'actual_version_cross_numeric_time_markers_inspected':True,
        'all_current_killed_cases_and7_partial_tails_inspected':True,'origin_BASE_and_feature_CAND_roles_distinct':True,
        'no_new_WRONG_or_error_class_or_process_scalar_contradiction':primary['new_candidate_wrong_names']==primary['new_candidate_error_names']==[]},
    'limits':['Parabol_p remains a genuine new current process/performance risk with unknown cause. No prior or unchanged-source/control/SCIP waiver, harmlessness or causal explanation.',
        'The current record contains no worker JSON metadata. The original result.json and complete worker output are not retained here; their absence and the exact stopped stage or cause cannot be independently established. The partial warning tail proves no final original-point property.',
        'All seven partial tails remain warnings/incomplete killed-worker diagnostics, not complete normal solver output or returned point vectors. Paired six diagnostics match after build-head normalization only; this supplies no waiver for the separate current parabol_p warning and kill.'],
    'inputs_sha256':{str(p):sha(p) for p in (OUT/'classification-reader.json',OUT/'all-1609-walls.json',OUT/'checker-bench-25583189.py',OUT/'discopt-worker-25583189.py',ORIGIN/'run.json',ORIGIN/'results.jsonl',Path(__file__))},
    'actions':'Saved current records and recorded Git255 helper only. No source/proof/census/test/solver/probe/poll/remote action, extra peer layer or recommendation.'}
assert all(disposition['checks'].values())
save('process-disposition-v1.json',disposition)
print(json.dumps({'quality':'PASS','adverse_sets':{k:v for k,v in quality['adverse_sets'].items() if k!='broader_names'},'availability':availability,
    'process_result':disposition['result'],'process_sha256':sha(OUT/'process-disposition-v1.json'),'quality_sha256':sha(OUT/'quality-reconciliation.json')},indent=2))
