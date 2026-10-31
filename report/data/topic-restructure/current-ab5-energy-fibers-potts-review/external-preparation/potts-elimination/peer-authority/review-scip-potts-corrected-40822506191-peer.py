"""Independent saved-record/printed-table transcription review only."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import math

C = Path('/home/sgusev/work/minlp-campaign')
BASE = C / 'scip-baseline-transition/report-preparation'
P = BASE / 'scip-potts-corrected-40822506191'
JPATH = C / 'potts-elimination/scip-corrected-ab5d7f0d/decision-delegated-final-40822506191-v1.json'
APATH = C / 'campaign-adjudication/scip-potts-elimination-scip-corrected-ab5d7f0d-40822506191/accepted-final-packet-v1.json'
RPATH = APATH.parent / 'review-independent-v1.json'

def read(p):
    return json.loads(Path(p).read_text())

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

J, ACCEPT, REV = read(JPATH), read(APATH), read(RPATH)
K = read(P / 'checklist.json')
A = read(P / 'analysis.json')
Q = read(P / 'saved-records/root-paired-limit-quality-v1.json')
AUD = read(P / 'saved-records/initial-author-audit-data.json')
checks = []
findings = []

def check(label, actual, expected):
    good = actual == expected
    checks.append({'name': label, 'result': 'PASS' if good else 'FAIL'})
    if not good:
        findings.append({'check': label, 'actual': actual, 'expected': expected})

def fmt(x, n=10):
    if x is None or x == '':
        return '---'
    number = float(x)
    if math.isinf(number):
        return r'$-\infty$' if number < 0 else r'$\infty$'
    return format(number, f'.{n}g')

def path(x):
    return r'\path{' + str(x) + '}'

def table_rows(name):
    t = (P / name).read_text()
    body = t.split(r'\endfoot', 1)[1].split(r'\end{longtable}', 1)[0]
    return [[s.strip() for s in line.strip()[:-2].split('&')]
            for line in body.splitlines() if line.strip().endswith(r'\\')]

def table_check(name, expected):
    actual = table_rows(name)
    check(name + ' row count', len(actual), len(expected))
    for i, (a, e) in enumerate(zip(actual, expected), 1):
        check(f'{name} printed row {i}', a, e)

check('Canonical final judgment hash', digest(JPATH), 'a999a54bb8d552a1fd0a405a2e2edb422d305ece96b7bc15c20f9c6b5dd12c2a')
check('Canonical accepted packet hash', digest(APATH), 'a89d018d84e2372dd4a47d034874fbc78417dce3e0aca2bce45312d6dd5c8a3c')
check('Independent final judgment hash', digest(RPATH), 'c7b5a5b5a066397082686c808706f40134977868d98b697c9a95ab5c5cbfedc4')
for category, manifest in [('input', K['input_hash_manifest']), ('output', K['output_hash_manifest'])]:
    for name, h in manifest.items():
        p = Path(name) if category == 'input' else P / name
        check(f'{category} hash: {name}', digest(p), h)
for name, h in K['portable_saved_record_hashes'].items():
    check(f'portable record hash: {name}', digest(P / 'saved-records' / name), h)

joins = {
    'accepted_recommendation': 'accepted_recommendation',
    'numerical_default': 'numerical_default',
    'explicit_default_override': 'explicit_default_override',
    'full': 'full',
    'original31_cohort': 'prospective_cohort',
    'all31_original_cohort_rows': 'all_original_cohort_rows',
    'no_gained_finishes': None,
    'both2_actual_borderline_losses': 'finished_flips',
    'six_small_already_solved_observations': 'positive_observations',
    'current_AB5_self_noise': 'current_AB5_self_noise',
    'descriptive_completed_control1': 'completed_control1_context',
    'used_runs': 'used_runs',
    'used_run_roles': 'used_run_roles',
    'paired_quality_summary': 'paired_limit_quality',
    'inside31_quality': 'cohort_paired_limit_quality',
    'outside31_quality': 'outside_cohort_paired_limit_quality',
    'all307_adverse_names': None,
    'all_uncapped_wall_costs': 'uncapped_wall_costs',
    'separate_process_disposition': 'new_process_and_warning_disposition',
    'final_data_acceptance_roles': 'data_acceptance',
    'source_qualification': 'source_qualification',
    'precision_roles': 'precision_roles',
    'scope_limits': 'limits',
}
for out, src in joins.items():
    if out == 'no_gained_finishes':
        expected = J['full']['gained']
    elif out == 'all307_adverse_names':
        expected = J['adverse_retention']['all_adverse_names']
    else:
        expected = J[src]
    check('analysis canonical join: ' + out, A[out], expected)
check('analysis full accepted judgment', A['accepted_judgment']['record'], J)
check('analysis bounded source assessment', A['bounded_source_assessment'], read(J['source_opportunity_assessment']['assessment']['path']))
for out, src in [('all307_adverse_rows', 'all_adverse_rows'), ('all800_canonical_quality_rows', 'all_rows'),
                 ('incumbent_appearances', 'incumbent_appearances'), ('incumbent_disappearances', 'incumbent_disappearances'),
                 ('finite_bound_disappearances', 'finite_bound_disappearances')]:
    check('analysis saved quality join: ' + out, A[out], Q[src])
check('analysis failure frames', A['all11_failure_canaries'], AUD['known_AB5_wrong_error_frames_both_current_arms'])
check('analysis process frames', A['all_process_case_frames'], AUD['all_kill_case_frames_including_recovered_BASE'])
check('analysis process counts', A['all_process_counts'], AUD['process_counts'])
check('analysis warning frames', A['all7_startup_warning_frames'], J['new_process_and_warning_disposition']['retained_startup_frames'])
check('original31 exact text names', (P/'original31.txt').read_text().splitlines(), J['prospective_cohort']['selector']['names'])
check('adverse exact text names', (P/'adverse-names.txt').read_text().splitlines(), J['adverse_retention']['all_adverse_names'])
check('accepted used-run roles', ACCEPT['used_run_roles'], J['used_run_roles'])
check('final default/decision/override', [J['numerical_default'], J['accepted_recommendation'], J['explicit_default_override']], ['off', 'off', False])

expected = []
for name, m in [('Feature full', J['full']), ('Feature original 31', J['prospective_cohort']['metrics']),
                ('AB5 self full', J['current_AB5_self_noise']['full']), ('AB5 self same 31', J['current_AB5_self_noise']['original_cohort']),
                ('Control1 full', J['completed_control1_context']['full']), ('Control1 same 31', J['completed_control1_context']['current_original_cohort_metrics'])]:
    expected.append([name, str(m['instances']), str(m['finished']['base']) + r'$\to$' + str(m['finished']['cand']),
                     fmt(m['sgm']['base'],12), fmt(m['sgm']['cand'],12), fmt(m['sgm_ratio'],13),fmt(m['both_finished_sgm_ratio'],13)])
table_check('summary.tex', expected)
rows = J['all_original_cohort_rows']
table_check('cohort.tex', [[path(r['instance']),r['base_class'],r['cand_class'],r['base_time'],r['cand_time'],
                          fmt(r['base_gap'],6),fmt(r['cand_gap'],6),fmt(r['base_nodes']),fmt(r['cand_nodes'])] for r in rows])
check('cohort names each printed once', len({r[0] for r in table_rows('cohort.tex')}), 31)

expected=[]
for r in J['finished_flips']:
    for arm,label in [('base','BASE'),('cand','CAND')]:
        x=r['raw'][arm]; ref=r['reference']
        expected.append([path(r['instance'])+' ('+ref['objsense']+')' if arm=='base' else '', label+'/'+path(x['status']),
                         fmt(x['wall'],12),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(ref['primalbound']) if arm=='base' else ''])
table_check('losses.tex',expected)
costs=J['uncapped_wall_costs']['all_increases_over5s']
table_check('actual-cost.tex',[[path(r['instance']),r['base_class'],r['cand_class'],fmt(r['base_wall'],12),fmt(r['cand_wall'],12),
                             fmt(r['increase_seconds'],12),fmt(r['ratio'],12)] for r in costs])
expected=[]
for r in costs:
    for arm,label in [('base','BASE'),('cand','CAND')]:
        x=r['raw'][arm]
        expected.append([path(r['instance']) if arm=='base' else '',label+'/'+path(x['status']),fmt(x['nodes']),fmt(x['objective']),fmt(x['bound']),fmt(x['solver_time'])])
table_check('actual-cost-values.tex',expected)

entries=[]
for kind,key,value,gap in [('Inc.','all_worse_incumbents','objective','primal_gap'),('Bound','all_weaker_bounds','bound','dual_gap')]:
    for r in Q[key]:
        entries.append({'instance':r['instance'],'in_original31':r['in_original_cohort'],'sense':Q['all_rows'][r['instance']]['sense'],
                        'kind':kind,'reference_primal':r['reference_primal'],'reference_dual':r['reference_dual'],'has_reference':r['has_reference'],
                        'base_value':r['raw']['base'][value],'cand_value':r['raw']['cand'][value],
                        'base_reference_gap':r[gap]['base'],'cand_reference_gap':r[gap]['cand'],'saved_source_row':r})
entries.sort(key=lambda r:(r['instance'],r['kind']!='Inc.'))
check('all321 directional analysis entries',A['all321_adverse_directional_entries'],entries)
table_check('quality.tex',[[path(r['instance']),'yes' if r['in_original31'] else 'no',r['sense'],r['kind'],fmt(r['reference_primal']),
                         fmt(r['base_value']),fmt(r['cand_value']),fmt(r['base_reference_gap'],6),fmt(r['cand_reference_gap'],6)] for r in entries])
check('307 unique adverse names',len({r['instance'] for r in entries}),307)
check('adverse31inc290bound directions',[sum(r['kind']=='Inc.' for r in entries),sum(r['kind']=='Bound' for r in entries)],[31,290])
check('adverse overlap count',len(set(r['instance'] for r in Q['all_worse_incumbents']) & set(r['instance'] for r in Q['all_weaker_bounds'])),14)
check('adverse inside/outside union',[sum(r['in_original_cohort'] for r in Q['all_adverse_rows']),sum(not r['in_original_cohort'] for r in Q['all_adverse_rows'])],[4,303])
qrows=[]
for name,q in [('Full',Q['summary']),('Inside 31',Q['declared_cohort']),('Outside 31',Q['outside_cohort'])]:
    for field,b,c in [('Paired limits',q['instances'],q['instances']),('Known references',q['with_reference'],q['with_reference']),
                      ('Incumbents',*q['incumbents']),('Mean final gap',*q['final_gap']),('Mean primal gap',*q['primal_gap']),('Mean dual gap',*q['dual_gap'])]:
        qrows.append([name,field,fmt(b,12),fmt(c,12)])
table_check('quality-summary.tex',qrows)

wrong=[]; errors=[]
for r in AUD['known_AB5_wrong_error_frames_both_current_arms']:
    ref=r['reference']
    for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','CAND')]:
        x=r[arm]
        dest=wrong if r['base']['class']=='wrong' else errors
        dest.append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,fmt(x['objective']),fmt(x['bound']),fmt(x['nodes']),fmt(x['rc']),
                     fmt(ref['primalbound']) if arm=='frozen_AB5_self_BASE' else '',fmt(ref['dualbound']) if arm=='frozen_AB5_self_BASE' else ''])
table_check('wrong-canaries.tex',wrong)
table_check('error-canaries.tex',errors)
warnings=J['new_process_and_warning_disposition']['retained_startup_frames']
table_check('warnings.tex',[[path(r['instance']),r['arm'].upper(),str(r['raw_line']),r['literal_lines'][0],'/'.join(r['matching_accepted_self_arms']) or 'none retained'] for r in warnings])

fields=[('Wall (s)','wall'),('Native status','status'),('Return code','rc'),('Killed','killed'),('Nodes','nodes'),('Incumbent','objective'),('Bound','bound'),('Solver time (s)','solver_time')]
def val(x,key,n=13):
    if key=='status': return path(x[key]) if x[key] else '---'
    if key=='killed': return str(x[key]).lower()
    return fmt(x[key],n)
pd=J['new_process_and_warning_disposition']
arms=[pd['accepted_self_both_arms']['base'],pd['accepted_self_both_arms']['cand'],pd['current']['base'],pd['current']['cand']]
table_check('new-process.tex',[[label,*[val(x,key) for x in arms]] for label,key in fields])
pc=[]
for arm,label in [('base','BASE'),('cand','CAND')]:
    for item in AUD['process_counts'][arm]:
        pc.append([label,str(item['rc']),str(item['killed']).lower(),str(item['count'])])
table_check('process-counts.tex',pc)
pc=[]
for r in AUD['all_kill_case_frames_including_recovered_BASE']:
    for arm,label in [('frozen_AB5_self_BASE','Self BASE'),('base','BASE'),('cand','CAND')]:
        x=r[arm]
        pc.append([path(r['instance']) if arm=='frozen_AB5_self_BASE' else '',label,path(x['status']) if x['status'] else '---',fmt(x['wall'],11),fmt(x['rc']),str(x['killed']).lower(),fmt(x['nodes'])])
table_check('process-cases.tex',pc)
table_check('source-authority.tex',[
 ['Whole source/math review 1',path('ad437314'),'Exact 09d2/AB5 PASS'],
 ['Whole source/math review 2',path('bbcc6720'),'Exact 09d2/AB5 PASS'],
 ['Author qualification',path('f556be4d'),'Exact source and local qualification'],
 ['Factual publication reader',path('105572fe'),'Completed exact-head role'],
 ['Bounded source assessment',path('9584dba0'),'No concrete defect or supported substantial revision'],
 ['Independent narrow judgment/static-fact review',path('c7b5a5b5'),'44 saved-evidence checks; no new source proof']])
check('cohort repeated grouped continuation header',(P/'cohort.tex').read_text().count(r'\multicolumn{2}{c}{Time (s)}'),2)

result={
 'kind':'Independent saved-record and printed-report transcription peer review',
 'reviewer':'/root/local_environment/energy_certificate_check/potts_packet_peer',
 'reviewed_utc':datetime.now(timezone.utc).isoformat(),
 'status':'PASS' if not findings else 'REQUEST CHANGES',
 'run_id':40822506191,'source_epoch':'scip-corrected-ab5d7f0d','packet_directory':str(P),
 'checklist':{'path':str(P/'checklist.json'),'sha256':digest(P/'checklist.json')},
 'analysis':{'path':str(P/'analysis.json'),'sha256':digest(P/'analysis.json')},
 'input_hash_manifest':K['input_hash_manifest'],'output_hash_manifest':K['output_hash_manifest'],
 'portable_saved_record_hashes':K['portable_saved_record_hashes'],
 'canonical_authority':{'judgment_sha256':digest(JPATH),'accepted_packet_sha256':digest(APATH),'independent_final44check_sha256':digest(RPATH)},
 'reproducible_review_script':{'path':str(Path(__file__)),'sha256':digest(Path(__file__))},
 'checks_passed':sum(c['result']=='PASS' for c in checks),'checks_total':len(checks),'checks':checks,'findings':findings,
 'printed_coverage':{'cohort_rows':31,'adverse_directions':321,'adverse_unique_names':307,'worse_incumbents':31,'weaker_bounds':290,'overlap':14,
                     'inside31':4,'outside31':303,'failure_identities':11,'failure_observations':33,'warning_frames':7,'process_identities':7,'process_observations':21,'elapsed_costs_over5s':5},
 'manual_prose_review':{'status':'PASS','scope':'Complete results prose, captions and authority role read against accepted judgment/narrative/assessment; no new source proof.',
  'conclusion':'OFF agrees with the protocol default, with no override. No gained finish and both actual outside-cohort borderline losses remain; the cohort reduction does not defeat the full-set 1.01 guard. The six already-solved node reductions retain the 1.76-to-0.18-second observation and 1.93-second control total without new-cohort or completion credit. All 307 quality deficits, five real elapsed costs and the new 25k process/final-field risk stay explicit. Initial UNRESOLVED, separate consistency dispositions, final independent v2, the packaging addendum and frozen ROOT v1 retain distinct roles. Control1 is descriptive only. Ordinary copy eligibility, the cooperative 200 ms allowance, counted-work limits and heuristic min-fill qualification are accurate. No unique-cause, zero-overhead, revision, new experiment, old-decision rescore or state-change claim is made.'},
 'scope':'Saved canonical/evidence hash verification, exact analysis joins and all printed table rows. Existing audit records supply correctness and metrics; no 3,218-record raw replay or calculation.',
 'excluded_actions':['No raw JSONL parsing, 3,218-record reclassification or harness/parser import','No calculator replay, new SGM, source/math/static-work review or probes','No tests, solver runs, census, build or compile','No shared report, source, metadata, remote, state, default, merge or scheduling edit']}
out=BASE/'scip-potts-corrected-40822506191-peer.json'
out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'checks_passed':result['checks_passed'],'checks_total':result['checks_total'],'findings':findings,'receipt':str(out),'sha256':digest(out)},indent=2))
