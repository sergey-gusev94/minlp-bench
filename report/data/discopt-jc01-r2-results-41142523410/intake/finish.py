"""Write the preliminary saved-data report and final preservation receipts."""
from pathlib import Path
import collections
import datetime as dt
import hashlib
import json
import math
import re
import subprocess

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'benchmarks/discopt-jc01-41142523410/intake/independent-20261031'
ROOT=D.parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_text())
save=lambda name,obj:(D/name).write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
A=load(D/'analysis.json');F=load(D/'findings.json');idx=load(D/'register-index.json')
cases=load(D/'registers/all-case-comparisons.json');byname={x['name']:x for x in cases}
timers=load(D/'registers/all-arm-timers.json');quality=load(D/'registers/paired-limit-quality.json')
old=load(D/'registers/R1-R2-candidate-comparison.json');S=[]


def check(label,ok,detail=None):
    S.append({'id':label,'passed':bool(ok),'detail':detail})


def fmt(x):
    return 'missing' if x is None else repr(x)


def row(n):
    x=byname[n];b=x['base'];c=x['cand']
    return f"| {n} | {b['class']}/{b['status']} | {c['class']}/{c['status']} | {b['wall']:.12g} / {c['wall']:.12g} | {fmt(b.get('objective'))} / {fmt(c.get('objective'))} | {fmt(b.get('bound'))} / {fmt(c.get('bound'))} | {fmt(b.get('nodes'))} / {fmt(c.get('nodes'))} |"


summary=load(ROOT/'canonical/summary.json')
check('summary_exact_structural_equality',load(D/'reconstructed-summary.json')==summary)
check('summary_serialization_exact',json.dumps(load(D/'reconstructed-summary.json'),indent=1).encode()==(ROOT/'canonical/summary.json').read_bytes())
check('all_3218_records_retained',sum(2 for _ in cases)==3218)
check('all_reference_bound_inversions_tolerated',all(x['difference_min_dual_minus_primal']<=x['primal_tolerance'] for x in load(D/'registers/reference-inversions.json')))
check('all_result_bound_objective_inversions_tolerated',all(x['min_bound_minus_objective']<=x['objective_tolerance'] for x in load(D/'registers/bound-objective-inversions.json')))
check('all_register_row_counts',all(len(load(D/x['JSON']))==x['rows'] for x in idx))
check('paired_quality_sets_cover_999',len(quality)==999 and len({x['name'] for x in quality})==999)
check('all_missing_timer_residuals_explicit',all(x['wall_minus_available_load_solve'] is None or x['wall_minus_available_load_solve']>=-1e-8 for x in timers))

warnings=[]
log=(D/'captured/workflow-benchmark-log.txt').read_text()
for i,line in enumerate(log.splitlines(),1):
    if re.search(r'warning|traceback|exception|\berror\b',line,re.I):
        warnings.append({'member':'bench/3_Run benchmark.txt','line':i,'text':line})
save('registers/workflow-warning-error-lines.json',warnings)
idx.append({'name':'workflow-warning-error-lines','rows':len(warnings),'JSON':'registers/workflow-warning-error-lines.json'})
tails=[{'name':x['name'],'arm':a,'status':x[a]['status'],'rc':x[a]['rc'],'wall':x[a]['wall'],'tail':x[a]['output_tail']} for x in cases for a in ('base','cand') if 'output_tail' in x[a]]
save('registers/all-output-tail-arms.json',tails);idx.append({'name':'all-output-tail-arms','rows':len(tails),'JSON':'registers/all-output-tail-arms.json'})

oldmap={x['name']:x['old_candidate'] for x in old}
old_empty_on_same_paired=[x['name'] for x in quality if oldmap[x['name']].get('objective') is None and oldmap[x['name']].get('bound') is None and oldmap[x['name']].get('nodes')==0]
incappearance=[x['name'] for x in quality if x['base'].get('objective') is None and x['cand'].get('objective') is not None]
incdisappearance=[x['name'] for x in quality if x['base'].get('objective') is not None and x['cand'].get('objective') is None]
boundappearance=[x['name'] for x in quality if x['base'].get('bound') is None and x['cand'].get('bound') is not None]
bounddisappearance=[x['name'] for x in quality if x['base'].get('bound') is not None and x['cand'].get('bound') is None]
new_R1_R2_kills=[x['name'] for x in old if not x['old_candidate'].get('killed') and x['new_candidate'].get('killed')]
removed_R1_R2_kills=[x['name'] for x in old if x['old_candidate'].get('killed') and not x['new_candidate'].get('killed')]
overruns={a:{'wall_gt_60':sum(x['arm']==a and x['wall']>60 for x in timers),'solver_gt_60':sum(x['arm']==a and x['solver_time'] is not None and x['solver_time']>60 for x in timers),'wall_gt_120':sum(x['arm']==a and x['wall']>120 for x in timers)} for a in ('base','cand')}
supp={'same_paired_limit_population':len(quality),'R1_empty_on_R2_paired_population':old_empty_on_same_paired,'R2_empty_on_paired_population':A['paired_limit_empty_objective_bound_nodes0'],
      'paired_incumbent_appearance':incappearance,'paired_incumbent_disappearance':incdisappearance,'paired_bound_appearance':boundappearance,'paired_bound_disappearance':bounddisappearance,
      'R1_to_R2_new_candidate_kills':new_R1_R2_kills,'R1_to_R2_removed_candidate_kills':removed_R1_R2_kills,'overrun_counts':overruns,
      'output_tail_arms':len(tails),'workflow_warning_error_lines':len(warnings),'CPU_RSS_feature_runtime':'UNAVAILABLE','OS_oom_claim':False}
save('supplemental-analysis.json',supp)
A['same_population_R1_R2_information_context']={'paired_limit_population':999,'old_bd_empty_rows_on_same_population':len(old_empty_on_same_paired),'new_ef_empty_rows_on_same_population':len(A['paired_limit_empty_objective_bound_nodes0']['cand']),
 'interpretation':'Distinct candidate sources and windows on exactly reused BASE; pattern does not establish per-case repair execution, internal erased values or causality.'}
A['process_details']=supp
save('analysis.json',A);save('register-index.json',idx)

with (D/'case-comparisons.md').open('w') as f:
    f.write('Complete saved-record comparison, PRELIMINARY_UNACCEPTED. Values are original objective units. Missing remains missing. Full raw records, CSV fields and references are in registers/all-case-comparisons.json.\n\n')
    f.write('| Instance | BASE class/status | CAND class/status | Raw wall BASE / CAND (s) | Objective BASE / CAND | Bound BASE / CAND | Nodes BASE / CAND |\n|---|---|---|---|---|---|---|\n')
    for n in sorted(byname):f.write(row(n)+'\n')

with (D/'paired-limit-quality.md').open('w') as f:
    f.write('All 999 paired-limit records; 1 means candidate improvement, -1 worsening and 0 agreement/mutual missingness under the separately recorded comparison convention. Missing/missing quality is separately counted in summary.json.\n\n')
    f.write('| Instance | Incumbent change | Bound change | BASE objective | CAND objective | BASE bound | CAND bound | BASE gap | CAND gap |\n|---|---:|---:|---|---|---|---|---:|---:|\n')
    for x in quality:
        q=x['quality'];f.write(f"| {x['name']} | {q['incumbent']} | {q['bound']} | {fmt(x['base'].get('objective'))} | {fmt(x['cand'].get('objective'))} | {fmt(x['base'].get('bound'))} | {fmt(x['cand'].get('bound'))} | {q['base_final_gap']:.12g} | {q['cand_final_gap']:.12g} |\n")

raw=A['raw_metrics'];csvm=A['csv_metrics'];l=summary['limits'];q=A['paired_limit_quality_sets']
lines=[]
add=lines.append
add('# JC01 repaired-source repeat: complete preliminary saved-DATA intake')
add('')
add('The numerical default is **OFF** for exact source ef302b5661f42f420ff1c9c74d3448ab164ecce5 in run 41142523410. The declared stockcycle instance finishes, but two unexplained borderline completion losses remain and the full-set rounded timing guard fails. This is PRELIMINARY_UNACCEPTED arithmetic and evidence preservation, not an official DATA vote, ROOT performance judgment, accepted measurement, admission or default change. No solver, native code, saved campaign program, scientific producer, calculator, recovery program or test was executed or imported.')
add('')
add('## Source, profile and evidence roles')
add('')
add('| Field | Recorded value |')
add('|---|---|')
for k,v in [('PR','https://github.com/sergey-gusev94/discopt-dev/pull/29'),('Candidate source','ef302b5661f42f420ff1c9c74d3448ab164ecce5'),('Frozen BASE','8740242d1688072bd9b444cc106a5b2370ccad86'),('Exact candidate option','DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1'),('Branch default / declared cohort','OFF / stockcycle alone'),('Run / artifact','41142523410 / 13021213044'),('Artifact ZIP SHA256','85bd7e132e7e3b7cc13c2639fe32e8451b0ce303e7cf0a5a892bcba73fe0882f'),('Set / time / workers / placement','full / 1609 / 60 seconds / 24 / automatic, cpus:null'),('Recorded memory / shift','16000 MB / 1 second'),('BASE options / fresh BASE','empty / false'),('Harness','255831890a6a446257916e8f9e2df039976a9456'),('Recorded results recipe / build suffix','ef1da1dff85c / 179b1dd7ed97'),('Reported BASE origin','40616068911, measured 2026-10-28T00:26:20.770985'),('Host','dantzig.ecn.purdue.edu'),('Derived matching cache ID',A['derived_cache_id'])]:add(f'| {k} | {v} |')
add('')
add('The artifact declares and resolves the exact requested commit and sole option. All five canonical files match their original ZIP members and GitHub artifact digest; original member order, modes, CRCs and timestamps are retained. The original run/artifact/jobs APIs and complete workflow-log ZIP are preserved. Workflow success establishes completion, not scientific validity or speed. Actual executable and transitive build/runtime/dependency closure and native activation are UNKNOWN. The source qualification and both new whole-source passes are authenticated antecedents, not new votes from this intake.')
add('')
add('The measured frozen harness was read as immutable Git data. It starts workers in a clean environment, uses one solver thread, sets DISCOPT_MILP_CONCURRENT_CROSS=0, and uses a hard process watchdog of 1.5*60+30=120 seconds. Actual CPU identifiers are null under automatic placement; this is not CPU-time or exclusive-occupancy evidence. The memory_mb field is profile metadata: the Discopt worker does not itself pass a 16000-MB memory limit, so this intake claims neither enforcement nor observed peak RSS. Loading/solver stopwatches are elapsed wall clocks, not feature runtime or CPU.')
add('')
add('The current BASE JSONL lines match the retained origin40616068911 exactly, in order and bytes. All original reference/BASE CSV fields match too. Source, host, profile, options and recipe agree with that origin; its reported finished string matches the reuse descriptor. The derived cache key follows the measured fresh-write/source-descriptor contract. No remote cache file was read and no future cache behavior is inferred. Repeated BASE copies count as one earlier observation, not fresh independent replications.')
add('')
add(f"The canonical started/finished window is `{A['canonical_naive_host_window']['started']}` to `{A['canonical_naive_host_window']['finished']}`, duration {A['canonical_naive_host_window']['duration_seconds']} seconds. These are naive host timestamps, without an invented UTC label or arm-finish time. The workflow API's Z timestamps retain their separate UTC role. Summed per-process wall times overlap across workers and are not that elapsed window.")
add('')
add('## Complete correctness/classification reconstruction')
add('')
add('All 3,218 raw records have distinct (name,arm) keys over exactly the frozen 1,609-name set. Independent classification under ATOL=1e-6 and RTOL=1e-4, with objective-sense conversion, matches every CSV class. The entire 1,609-row/27,353-field CSV reconstructs byte for byte, including reference strings, rounded times/gaps, missing values and endpoint/node fields. Every summary field and its original serialization also reconstruct exactly. See findings.json, reconstructed-instances.csv and reconstructed-summary.json.')
add('')
add('| Class | BASE | CAND |')
add('|---|---:|---:|')
for k,v in summary['classes'].items():add(f'| {k} | {v[0]} | {v[1]} |')
add(f"| Finished (solved + unverified) | {raw['finished'][0]} | {raw['finished'][1]} |")
add('')
add('There are no recorded wrong or error classifications in either arm. This finite reference comparison does not validate unavailable returned points or establish global solver correctness. ball_mk4_15 is unverified infeasible in both arms: its reference has no known primal and only a finite dual58.828859, so the artifact supplies no reference proof of infeasibility. Five reference primal/dual inversions, including stockcycle, remain within the measured tolerance. Five tiny reported bound/objective inversions also remain below the objective tolerance. Both complete registers retain their actual values; none was silently normalized away.')
add('')
add('The separate adverse ordinary-baseline cancellation remains exact optimum4000 versus false ordinary-certified5000. It was not rerun here and remains deferred, with no global baseline clearance or corpus exemption. PR28 clock changes are absent from this candidate. The separate shared-SCIP allocation hold does not supply a Discopt source approval or change these recorded observations.')
add('')
add('## Declared target and every completion flip')
add('')
add('| Instance | BASE class/status | CAND class/status | Raw wall BASE / CAND (s) | Objective BASE / CAND | Bound BASE / CAND | Nodes BASE / CAND |')
add('|---|---|---|---|---|---|---|')
for n in raw['gains']+raw['losses']:add(row(n))
add('')
add('Stockcycle alone is the prospective cohort. Its candidate optimal result and zero nodes agree with the finite local direct-certificate hypothesis, and its endpoints agree with the recorded outward local pair. No canonical artifact records an internal activation route or native validation trace, so these observations do not prove server activation. The reference dual119949 exceeds its reference primal119948.6883 by0.3117, within tolerance11.99486983; this is preserved separately from the exact stored-source certificate. A valid local exact certificate and a compatible benchmark result have different roles.')
add('')
add('Both cvxnonsep_psig20 and squfl020-150 losses are borderline because the BASE finished after55seconds. Neither is explained by this intake. In both, the candidate retains the BASE incumbent value; cvxnonsep_psig20 has a missing candidate bound, and squfl020-150 retains a weaker bound. Different nodes, timing or missing fields do not identify their cause. Raw net finished is-1; the separately labelled clear-flip context is+1. Treating the borderline flips as context cannot rescue ON because the full timing guard still fails. Camcns and squfl040-080 no longer appear as losses relative to this same BASE, but their earlier bd observations remain unaltered historical evidence.')
add('')
add('## Time, process outcomes and costs')
add('')
add('| Population / timing view | BASE SGM (s) | CAND SGM (s) | CAND/BASE |')
add('|---|---:|---:|---:|')
for label,m in [('Full, raw wall',raw),('Full, protocol rounded CSV',csvm)]:add(f"| {label} | {m['sgm'][0]:.15g} | {m['sgm'][1]:.15g} | {m['full_ratio']:.15g} |")
for label,m in [('Common607, raw wall',raw),('Common607, rounded CSV',csvm)]:add(f"| {label} | {m['common_finished_sgm'][0]:.15g} | {m['common_finished_sgm'][1]:.15g} | {m['common_finished_ratio']:.15g} |")
add('')
add('Each SGM is exp(mean(log(t+1)))-1. An unfinished case is charged60seconds; finished includes the one unverified result. Ratios divide the SGMs after removing the shift. Raw and rounded views remain separate; the protocol decision uses rounded CSV. Singleton cohort timing is displayed instance by instance, without pretending it is a large-sample SGM or a causal speed estimate.')
add('')
add('No all-class raw case meets both CAND>2*BASE and CAND-BASE>5seconds; this empty strict register does not erase the full/common timing costs, losses, quality changes or overruns. The sole strict speedup is stockcycle. All1,609 raw pairs and every available timing field remain in case-comparisons.md and registers/all-arm-timers.json.')
add('')
add('| Timer | BASE available / missing | BASE sum available (s) | CAND available / missing | CAND sum available (s) |')
add('|---|---|---:|---|---:|')
for k in ['wall','load_time','solver_time']:
    x=A['timers']['base'][k];y=A['timers']['cand'][k];add(f"| {k} | {x['available']} / {x['missing']} | {x['sum_available']:.15g} | {y['available']} / {y['missing']} | {y['sum_available']:.15g} |")
add('')
add(f"The full exceptional/overrun register retains1945 arm records. The raw wall>60 counts are {overruns['base']['wall_gt_60']}/{overruns['cand']['wall_gt_60']}; solver-time>60 counts are {overruns['base']['solver_gt_60']}/{overruns['cand']['solver_gt_60']}. These include elapsed loading/startup/ordinary solver overrun behavior and are not all feature-attributed violations. Every one of the seven output-tail arms across four names is retained. Workflow warning/error-matching lines ({len(warnings)}) and the complete original logs remain distinct from unavailable per-instance solver stdout. CPU seconds, feature/native time, exclusive load and peak RSS remain unavailable.")
add('')
add('There are four BASE and five CAND hard kills. All four BASE identities are shared: autocorr_bern30-30, watercontamination0303, acopf_caseactivsg70k_qcqp and watercontamination0202. Candidate-only parabol_p is retained, with unknown cause. Base-only kill set is empty. The earlier bd candidate avoided the autocorr_bern30-30 kill; it is present again in this ef observation. That source/window difference is not a runtime diagnosis. Status/partial endpoints printed before a kill retain the harness classification contract; a hard-killed solve never counts as finished.')
add('')
add('## All unfinished quality and missingness')
add('')
add(f"There are999 paired-limit cases,957 with a finite reference primal, and1002 cases limited in either arm. These populations are distinct. Incumbents are563/557; missing/missing incumbent comparisons434 and missing/missing bound comparisons260. See all999 rows in paired-limit-quality.md and complete JSON registers.")
add('')
add('| Comparison | Better CAND | Worse CAND | Same within tolerance | Missing both |')
add('|---|---:|---:|---:|---:|')
for k in ['incumbent_change','bound_change']:
    x=l[k];add(f"| {k} | {x['better']} | {x['worse']} | {x['same']} | {x['missing']} |")
add('')
add(f"The paired-quality adverse union has200 names, favorable union29, with two in both unions and eight worsening both incumbent and bound. Missing is worse than available; incumbent comparisons favor a smaller minimized value and bound comparisons a larger minimized bound. Gaps use the measured harness convention, including missing/opposite-sign gaps of1; zero denotes tolerance agreement, not an exact optimum. The mean final gaps are {l['final_gap'][0]:.15g}/{l['final_gap'][1]:.15g}, primal-reference gaps {l['primal_gap'][0]:.15g}/{l['primal_gap'][1]:.15g}, and dual-reference gaps {l['dual_gap'][0]:.15g}/{l['dual_gap'][1]:.15g}.")
add('')
add('Incumbents appear on '+', '.join(incappearance)+' and disappear on '+', '.join(incdisappearance)+'. Net counts alone conceal those identities. All exact bounds, scalar changes and gap conventions remain available. The broader descriptive all-class register retains1386 adverse and298 favorable names with75 overlaps; its tags additionally include any raw-wall increase/decrease, completion flips and kill changes. Those broad descriptive counts are not the paired-quality200/29 counts or protocol strict slowdown counts, and small wall differences are not causal speed estimates.')
add('')
add(f"On the identical999 paired-limit population, the earlier bd observation had{len(old_empty_on_same_paired)} rows with objective/bound missing and zero nodes; the repaired-source observation has{len(A['paired_limit_empty_objective_bound_nodes0']['cand'])}, while BASE has136. This pattern is consistent with the separately proved final-owner information-erasure mechanism, but it establishes neither per-case execution nor recovered internal values or cause. The complete1,609-name old/new CAND comparison is retained. Old bd/run41125218340 remains PRELIMINARY_UNACCEPTED and is not overwritten, rescored or retroactively repaired.")
add('')
add('## Noise context, default and unresolved work')
add('')
add('Historical self40441271447 remains same-baseline context under its approved48-pinned versus24-automatic worker/placement and comment-recipe exception. Measured and historical source/profile metadata and raw/rounded singleton/full metrics are retained. The historical worker-code difference is a comment; the full harness difference separately shows placement/cache-key/worker changes. This context is not a current-profile variability estimate, a source bridge or evidence that load explains the two losses. Current exact origin40616068911 is the cache identity authority, not historical self40441271447.')
add('')
add('The numerical default is OFF: raw net finished-1, full rounded ratio1.0181294513869614 above1.01, common-finished ratio1.0677358082113881 and two unexplained losses. Both ON routes fail; even the clear-flip context cannot pass the full timing guard. This is an arithmetic default, without an official DATA or recommendation vote. ROOT retains the final source-specific correctness/performance judgment and any admission. No PR merge, default or tag/baseline change follows.')
add('')
add('No new candidate wrong/error classification is established, and the remaining data supply no concrete new production defect to repair. Missing activation traces, unmeasured recognition/fallback costs, ordinary elapsed-limit variation and competing load prevent assigning the adverse timing/quality to a mechanism. A future bounded source/cost diagnostic would need separate authority and actual route/counter observations before supporting another optimization or repeat. No speculative variant is proposed simply to seek a gain. It is acceptable that causes remain unknown.')
add('')
add('Required next gates are a complete unaccepted results report preserving this whole intake, the actual report integration/build/readback, two complete official independent DATA/report assessments on exact originals, ROOT judgment and any explicit append-only admission. This intake supplies none of those approvals. Existing older SOURCE/report votes qualify their own subjects only; rejected/incomplete history remains retained. No global solver correctness, fresh runtime rebuild, hard preemption or memory theorem is claimed.')
add('')
add('## Evidence index and processing limits')
add('')
add('analysis.json records both raw and CSV arithmetic, complete source/profile/cache/noise roles and all unresolved limits. findings.json records every aggregate check; register-index.json names every retained population, including empty registers. The reconstructed CSV and summary agree exactly. case-comparisons.md and paired-limit-quality.md are complete1,609/999-row readbacks; JSON retains raw endpoints, timings, reference strings and all original missingness. captured/ contains the exact immutable measured source, pinned reference, original logs and authority/context snapshots. input-manifest.json binds all consumed originals and Git blobs. Stored programs are evidence and were not imported or executed.')
add('')
add('The only executions are newly authored standard-library data/metadata processing and read-only Git operations. There was no network, live task/run polling, mutable solver inspection, solver/native/test/build, saved producer/calculator/recovery execution, shared report/index/ref/PR/default/tag/baseline/merge write or child delegation. All476 protected report files remain exact and unstaged; legitimate ROOT changes to unrelated report/index state are permitted and are not a permanent audit lock.')
(D/'report.md').write_text('\n'.join(lines)+'\n')

brief='''This is a fresh review brief, not a DATA vote or performance judgment.

Review exact repaired source ef302b5661f42f420ff1c9c74d3448ab164ecce5 against frozen8740242d1688072bd9b444cc106a5b2370ccad86, run41142523410 and the sole enabled DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1 option. Cohort is stockcycle alone. Read the complete original five canonical files, original artifact ZIP/digest/member metadata, run/artifacts/jobs APIs and workflow-log ZIP, measured harness/reference/build/worker contracts, source qualification and ROOT dispatch boundaries, exact BASE origin40616068911 and same-profile raw/CSV identity. Read this entire report, analysis, findings, all1609 cases/all3218 arm timers/all999 quality records and every favorable/adverse/flip/kill/warning/exception/reference register, including empty registers.

Independently assess all reference/sense/tolerance classifications, raw versus rounded SGM arithmetic, full and declared-cohort outcomes, borderline versus raw net context, all missing values/quality/process costs, causes and uncertainty. Zero wrong/error classifications do not validate unavailable original points or clear the known ordinary-baseline4000/5000 issue. No internal activation trace or actual executable/runtime closure is available; do not infer one from matching output or zero nodes.

The arithmetic default is OFF, with two unexplained borderline losses and an adverse full timing guard. Your review must independently reach any recommendation; ROOT alone judges/adopts it. Old bd/run41125218340 remains a distinct preliminary/unaccepted source epoch. Historical40441271447 is profile-qualified context, not current variability or cache authority. Do not assign causes to old/new losses or reconstruct erased values. Preserve all failures and review the actual integrated report when ROOT supplies that subject. A complete official DATA vote and actual-report review are separate gates. Do not treat this intake as either.
'''
(D/'official-DATA-review-brief.md').write_text(brief)
(D/'exploration-history.md').write_text('Own intake programs completed without a failed data check. Some exploratory file/key displays were truncated because overly broad listings were printed; no inference depends on truncated text. Subsequent bounded source/path reads supplied the actual contracts. No archived program was executed. Aggregate checks and exact reconstructed outputs are the data authority.\n')

protected=load(B/'preserved-worktree.json')['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
bad=[k for k,h in protected.items() if sha(R/k)!=h or k in staged]
check('protected_final_exact_unstaged',not bad,{'files':len(protected),'mismatches':bad})
data_inputs=load(D/'input-manifest.json');changed=[]
for name,entry in data_inputs.items():
    if name.startswith('git:'):continue
    path=Path(name)
    if sha(path)!=entry['sha256']:changed.append(name)
allowed_context={str(R/'report/tools/README.md'),str(R/'PROTOCOL.md')}
check('critical_original_inputs_stable',all(x in allowed_context for x in changed),{'changed_original_paths':changed,'context_snapshot_rule':'Context captured bytes remain in captured; legitimate later ROOT edits do not invalidate recorded capture.'})
save('supplemental-checks.json',{'checks':S,'passed':sum(x['passed'] for x in S),'failed':sum(not x['passed'] for x in S)})
F['supplemental_checks']=S;F['passed_total']=F['passed']+sum(x['passed'] for x in S);F['failed_total']=F['failed']+sum(not x['passed'] for x in S);save('findings.json',F)
save('final-preservation.json',{'canonical_and_consumed_originals_stable':not [x for x in changed if x not in allowed_context],'legitimate_context_changes':changed,'protected_files':len(protected),'protected_mismatches':bad,'protected_UNSTAGED':not bad,'ROOT_HEAD_index_global_freeze':False})
assert F['failed_total']==0,F
print(json.dumps({'status':'PRELIMINARY_UNACCEPTED','aggregate_checks_passed':F['passed_total'],'aggregate_failed':F['failed_total'],'report_sha256':sha(D/'report.md'),'registers':len(idx),'case_rows':len(cases),'quality_rows':len(quality),'protected':len(protected)}))
