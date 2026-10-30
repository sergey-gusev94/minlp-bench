"""Seal independently checked, closed local DATA artifacts. No solver or remote calls."""
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text())
def save(name,v):
 p=OUT/name
 assert not p.exists(),p
 p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
a=read(OUT/'classification-reader.json');q=read(OUT/'quality-reconciliation.json');d=read(OUT/'process-disposition-v1.json')
w=read(OUT/'all-1609-walls.json')
assert a['run']==q['run']==d['run']==40966498449
assert a['prospective_cohort']['count']==147
assert a['actual_run_metadata']['arms']['cand']['sha']=='707e35972e940c53ed439eb907aa02fabc95d846'
assert [k for k,v in a['checks'].items() if not v]==['no_unqualified_new_candidate_kill_names']
assert sum(a['checks'].values())==60 and len(a['checks'])==61
assert q['result']=='PASS' and all(q['checks'].values()) and all(d['checks'].values())
for obj,key in ((a,'input_sha256'),(q,'input_sha256'),(d,'inputs_sha256')):
 for p,h in obj[key].items():assert sha(Path(p))==h,p
for p,h in read(OUT/'initial-input-bindings.json')['sha256'].items():assert sha(Path(p))==h,p
costs=[r for r in w if r['delta']>5]
assert len(w)==1609 and len(costs)==21 and not any(r['severe'] for r in w)
assert q['adverse_sets']['directional']==188 and q['adverse_inside147']==19
assert len(d['retained_seven_partial_tails'])==7
save('wall-costs-over5-seconds.json',costs)
md='''The independent recorded-DATA audit for corrected Discopt binary aliases run 40966498449 passes after the separate current process disposition. The original mechanical screen remains UNRESOLVED: 60 of 61 checks pass, and its sole failed expectation is the new candidate parabol_p watchdog kill. This recorded consistency result supplies no source, point-feasibility, speed, default or release judgment.

The actual candidate is 707e35972e940c53ed439eb907aa02fabc95d846 against BASE874, with the sole DISCOPT_BINARY_ALIASES=1 option, recorded Git255, full1609, 60 seconds, 24 workers, null CPUs and 16000 MB. All 3218 records, class/reference/scalar/process contracts, all 22526 raw-to-CSV fields, and all rendered report rows agree. Every BASE object, original byte line including its terminator, and all 16090 BASE CSV/reference fields equal origin40616068911. Only that origin BASE is the baseline874 observation; its count-frontier CAND is separate feature history, not a second baseline or noise observation. Historical 48-worker calibration remains distinct from the actual 24-worker BASE.

Full finishes are 609 to 607: one clear Ising gain inside the original147 exposure, two borderline outside losses (cvxnonsep_psig20 and squfl020-150), and one clear outside loss (tspn08). The latter keeps the same incumbent 290.5668539675561, weakens the finite minimization bound from 290.5657895939128 to 289.8591964023055, and changes 115 to 113 nodes. Ising reports status optimal, incumbent8579363, finite maximization upper bound8579791 and three nodes; the bound is not literally equal to the incumbent. No WRONG or error class appears. ball_mk4_15 remains externally UNVERIFIED[infeasible] in both arms, without a reference primal. Original147 finishes are 76 to 77; exposure includes refusals and remains distinct from the diagnostic13. Neither set supplies runtime activation telemetry.

Current parabol_p is killed at 120.05821501812898 seconds with rc-9, null status/objective/bound/nodes, no worker metadata, and a retained x0..x4 infinite-bound warning. The recorded120-second watchdog and default-null/conditional-JSON-merge/tail contract explain the recorded limit classification without a scalar contradiction. They do not establish the cause, exact stopped stage, harmlessness or original result.json absence. Its genuine new process risk is retained. The four common kills remain charged. All seven current partial warning tails were read individually; six paired texts match after build-head normalization only. No afc or other feature's populated-workerJSON/process schema is imported as a waiver.

All 1609 uncapped wall pairs are retained. There are 21 increases over five seconds and no strict severe regression requiring both ratio>2 and increase>5 seconds. All999 paired limits remain charged: 36 worse incumbents, 162 weaker bounds, overlap10, directional union188 (19 inside147). The direction-or-any-gap-increase union is246; the broader quality/process/loss union is254, a distinct definition. Ten incumbents disappear and none appear; eight finite bounds disappear and one appears. Missing values are never treated as finite zero. Comparisons use each original objective sense and the recorded tolerance.

Official CSV-rounded full/common SGM ratios are 1.0251017076290614 and 1.0871499570346181; precise-raw summary check ratios are 1.0248531488273944 and 1.08630902966331. Original147 official full/common ratios are 1.0086049905233478 and 1.0547967358660384. Scores charge unfinished instances60 and subtract the shift before ratios; raw uncapped walls determine costs. These are different numeric bases, not interchangeable estimates.

Current707 qualification and 99-test/renewed-OFF20/native-activation receipts are metadata bindings only; this audit does not replay proof, source, tests, source census or solves. The withdrawn afc source qualification and first-head DATA stay historical and unchanged. No measured cure or causal explanation is inferred. Raw structured JSON and retained partial tails do not contain complete solver logs or point vectors. No source edit, solver/test/probe/poll/remote call, extra peer layer or operational action was performed.
'''
assert not (OUT/'audit.md').exists();(OUT/'audit.md').write_text(md)
artifacts=[p for p in OUT.iterdir() if p.is_file()]
receipt={
 'run':40966498449,'result':'PASS_RECORDED_DATA_WITH_CURRENT_UNKNOWN_PROCESS_RISK_RETAINED',
 'scope':'Complete local recorded DATA consistency only. No source qualification, global mathematical/point correctness, activation, performance acceptance, default, release or operational judgment.',
 'candidate':'707e35972e940c53ed439eb907aa02fabc95d846','base':'8740242d1688072bd9b444cc106a5b2370ccad86',
 'sole_option':{'DISCOPT_BINARY_ALIASES':'1'},'actual_BASE_origin':40616068911,
 'mechanical_screen':{'path':str(OUT/'classification-reader.json'),'sha256':sha(OUT/'classification-reader.json'),'result_preserved':'UNRESOLVED','checks_pass':60,'checks_total':61,'sole_failed_expectation':'no_unqualified_new_candidate_kill_names'},
 'current_process_disposition':{'path':str(OUT/'process-disposition-v1.json'),'sha256':sha(OUT/'process-disposition-v1.json'),'result':d['result'],'new_candidate_kill':'parabol_p','unknown_cause_risk_retained':True,'retained_partial_tails':7},
 'coverage':{'instances':1609,'records':3218,'BASE_objects_original_byte_lines_with_terminators':1609,'BASE_CSV_reference_fields':16090,'all_raw_CSV_fields':22526,'paired_limits':999,'original_structural_exposure':147,'source_diagnostic_not_selector':13},
 'findings':{'counts':a['counts'],'finished_full':[609,607],'finished_original147':[76,77],'clear_gains':['ising2_5-300_5555'],'borderline_losses':['cvxnonsep_psig20','squfl020-150'],'clear_losses':['tspn08'],'wall_costs_over5_seconds':21,'strict_severe_regressions':0,'WRONG':0,'errors':0,'externally_unverified_infeasible':['ball_mk4_15'],'kills':[4,5],'quality_summary':a['paired_limit_summary'],'quality_sets':{k:v for k,v in q['adverse_sets'].items() if k!='broader_names'},'adverse_inside147':19,'availability':q['availability_changes']},
 'score_bases':a['score_bases'],'qualification_metadata_scope':a['preparation_roles_limit'],
 'all_bound_input_hashes_rechecked_before_seal':True,
 'closed_artifacts_sha256':{str(p):sha(p) for p in sorted(artifacts)},
 'input_sha256':a['input_sha256'],
 'exclusions':['Mutable diagnostic logs and __pycache__ are excluded from closed artifacts.','No missing ordinary complete worker log or original result.json replay is claimed.','No old afc process record, source withdrawal, outcome or causal explanation is imported as current707 evidence.'],
 'limits':a['limits']}
save('data-audit-receipt-v1.json',receipt)
print(json.dumps({'receipt':str(OUT/'data-audit-receipt-v1.json'),'sha256':sha(OUT/'data-audit-receipt-v1.json'),'process_sha256':sha(OUT/'process-disposition-v1.json'),'quality_sha256':sha(OUT/'quality-reconciliation.json'),'result':receipt['result']},indent=2))
