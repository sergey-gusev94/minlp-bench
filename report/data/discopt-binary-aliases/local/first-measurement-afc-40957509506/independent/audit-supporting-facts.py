"""Additive saved-facts review; no raw/parser/source reconstruction."""
from pathlib import Path
import hashlib
import json
import math

OUT=Path(__file__).resolve().parent
AUTHOR=OUT.parent/'author-audit'
BASE=OUT.parents[2]
ROOT=BASE/'independent-root-metrics-40957509506'
RAW=Path('/home/sgusev/work/minlp-campaign/downloads/40957509506/bench-40957509506/results.jsonl')

def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def val(v):return 'missing' if v is None or v=='' else str(v)
def pair(r,k):return val(r['base'][k])+' → '+val(r['cand'][k])
def cells(p):return [[s.strip() for s in line.strip().strip('|').split('|')] for line in p.read_text().splitlines() if line.startswith('| ') and not line.startswith('| ---')]
def anchor(r):return f"[B{r['base']['raw_line']}/C{r['cand']['raw_line']}]({RAW}:{r['cand']['raw_line']})"
def close(a,b):return a is b if a is None or b is None else math.isclose(a,b,rel_tol=0,abs_tol=1e-12)

sealed=read(OUT/'data-receipt-v1.json')
primary=read(OUT/'classification-reader.json')
quality=read(OUT/'quality-reconciliation.json')
process=read(OUT/'process-disposition-v1.json')
rows={r['instance']:r for r in read(OUT/'paired-limit-all-999.json')}
adverse={r['instance']:r for r in read(OUT/'paired-limit-directional-adverse.json')}
cohort={r['instance']:r for r in read(OUT/'original147-outcomes.json')}
walls={r['instance']:r for r in read(OUT/'all-1609-walls.json')}
author=read(AUTHOR/'audit-data.json')
adata=read(AUTHOR/'data-audit-receipt-v1.json')
adisposition=read(AUTHOR/'current-process-diagnostic-disposition-v2.json')
originroles=read(AUTHOR/'origin-source-role-correction-v1.json')
status=read(AUTHOR/'post-run-source-qualification-status-v1.json')
preferred=read(AUTHOR/'preferred-facts-role-addendum-v1.json')
rootcross=read(AUTHOR/'root-data-crosscheck.json')
binding=read(AUTHOR/'predecision-binding.json')
root=read(ROOT/'root-metrics-prejudgment-v1.json')
rq=read(ROOT/'root-paired-limit-quality-v1.json')
defect_path=BASE/'postrun-diagnosis/confirmed-api-defect-afc-v1.json'
defect=read(defect_path)
expected={
    AUTHOR/'facts-v2.md':'bd56dd46a66423fa9a271a64d7838607c2b09bd361aef757a71b623b4d56945a',
    AUTHOR/'facts.md':'de3c7fe3d7bdaafdaef40d93a49998dd2b0953bd6a9611a854ee43ddef56ad71',
    AUTHOR/'all-adverse.md':'bfd7ab433b88ab966768716fbdeafa34e020c6c37f298da82931460eb1fa2791',
    AUTHOR/'all-cohort-rows.md':'5d736e6f33a0d2fcaf923f302d4fb0c233bafd425b251cc06f5a95615dc5a3ab',
    AUTHOR/'audit-data.json':'52034e0b91d3ca872cfdf7d6fabe93af424b7542ec5707f9691673f883bd859e',
    AUTHOR/'data-audit-receipt-v1.json':'0c91e7e3778605035463a94066b22d9a2c72dd5aeb8d6361e7b202f546ba908d',
    AUTHOR/'current-process-diagnostic-disposition-v2.json':'011cbc69c3b6e17958dee07f176d2cd0fd52833a17ede791e952e17c1d43faa5',
    AUTHOR/'origin-source-role-correction-v1.json':'7f962a02c8d9cfa8a405adb9a28be98f6a8ddbedc30f17a53ad58a92f81ea102',
    AUTHOR/'post-run-source-qualification-status-v1.json':'bbb34825824ce4022a6a06ae699f9aff0fb3968b1bb2e0948ac6f73d95f66308',
    AUTHOR/'preferred-facts-role-addendum-v1.json':'11f239ab1bf84ec92074c17e3f87fee2d36f4ba1771dbd7cbe474b5b30b934ef',
    AUTHOR/'root-data-crosscheck.json':'fd7fe000fb99451524e339efa099d06398ff6dc46b9521ecb05f8c7d5c3eaff2',
    AUTHOR/'predecision-binding.json':'3e530a5d23827a34b6691c299797cf2ad8fc1d1bb83a82936989165cb6086264',
    ROOT/'root-metrics-prejudgment-v1.json':'57fb14112d1058b517dbbc6aa9d76f77439a33a1f63703ea31fb1eec5890d016',
    ROOT/'root-paired-limit-quality-v1.json':'28d7fe3053463e4cc96645c7c4553a377f1e710f0becda86728ef20edb1a914b',
    }
assert sha(defect_path).startswith('f5899cd6')
checks={};issues=[];rounding=[]
checks['preferred_exact_frozen_hashes_match']=all(sha(p)==h for p,h in expected.items())
checks['DATAa266_and_all_its_bound_outputs_unchanged']=sha(OUT/'data-receipt-v1.json')=='a266e6ea0ef7145d109b533b7f3814c2d13a778ccf1322bae385bfbf2a2b4fd6' and all(sha(OUT/n)==h for n,h in sealed['output_sha256'].items())
checks['preferred_facts_append_only_status_with_old_facts_preserved']=(AUTHOR/'facts-v2.md').read_bytes().startswith((AUTHOR/'facts.md').read_bytes()) and all(sha(preferred[k]['path'])==preferred[k]['sha256'] for k in ('old_facts','preferred_facts','post_run_source_status'))
checks['author_ROOT_additive_bindings_match']=all(sha(p)==h for p,h in rootcross['inputs'].items()) and all(sha(p)==h for p,h in binding['inputs'].items())
checks['current_metadata_and_all_class_counts_match']=primary['actual_run_metadata']==author['metadata']==root['actual_run_metadata'] and all(primary['counts'][a].get(k,0)==author['counts'][a].get(k,0)==root['full']['counts'][a].get(k,0) for a in ('base','cand') for k in ('solved','unverified','limit','wrong','error'))
awalls={r['instance']:r for r in author['all_1609_actual_wall_pairs']}
for n,r in walls.items():
    other=awalls[n]
    for a in ('base','cand'):
        for k,v in r[a].items():
            if other[a].get(k)!=v:issues.append([n,'wall',a,k])
        if other[a]['class']!=r[a+'_class']:issues.append([n,a,'class'])
    if (r['delta'],r['ratio'],r['severe'])!=(other['delta'],other['ratio'],other['severe']):issues.append([n,'wall arithmetic'])
checks['all1609_saved_raw_scalar_process_wall_values_match']=len(walls)==len(awalls)==1609 and not issues
arows={r['instance']:r for r in author['all_paired_limit_rows']}
checks['all999_Git255_quality_summary_entries_match']=quality['summary']==author['paired_limit_summary']==rq['summary']
for n,r in rows.items():
    ar,rr=arows[n],rq['all_rows'][n]
    if r['reference']!=ar['reference'] or r['reference']!={'objsense':rr['sense'],'primalbound':rr['reference_primal'],'dualbound':rr['reference_dual']}:issues.append([n,'reference'])
    for k in ('incumbent_change','bound_change'):
        if r[k]!=ar[k] or r[k]!=rr[k]:issues.append([n,k])
    for i,a in enumerate(('base','cand')):
        for k,v in r[a].items():
            if ar[a].get(k)!=v:issues.append([n,'author',a,k])
            if k not in ('class','output_tail') and rr['raw'][a].get(k)!=v:issues.append([n,'ROOT',a,k])
        for k in ('final_gap','primal_gap','dual_gap'):
            v=None if r[k] is None else r[k][i]
            for label,other in [('author',None if ar[k] is None else ar[k][i]),('ROOT',rr[k][a])]:
                if v is None or other is None:
                    if v!=other:issues.append([n,label,a,k,'presence'])
                elif abs(v-other)>1e-14:issues.append([n,label,a,k])
                elif v!=other:rounding.append(abs(v-other))
checks['all999_saved_quality_scalars_refs_directions_availability_gaps_match']=len(rows)==len(arows)==len(rq['all_rows'])==999 and not issues
checks['all191_adverse_names_match']=len(adverse)==191 and set(adverse)=={r['instance'] for r in author['all_adverse_rows']}=={r['instance'] for r in rq['all_adverse_rows']}
expected_adverse=[]
for n,r in sorted(adverse.items()):
    ref=r['reference']
    expected_adverse.append([n,str(n in cohort),ref['objsense'],r['incumbent_change'],r['bound_change'],pair(r,'objective'),pair(r,'bound'),val(ref['primalbound'])+' / '+val(ref['dualbound']),anchor(r)])
checks['all191_Markdown_cells_senses_references_rawanchors_match']=cells(AUTHOR/'all-adverse.md')[1:]==expected_adverse
expected_cohort=[]
for n,r in cohort.items():
    ref=r['reference']
    expected_cohort.append([n,pair(r,'class'),pair(r,'status'),pair(r,'wall'),pair(r,'objective'),pair(r,'bound'),pair(r,'nodes'),val(ref['primalbound'])+' / '+val(ref['dualbound']),anchor(r)])
checks['all147_Markdown_cells_references_rawanchors_match']=len(cohort)==147 and cells(AUTHOR/'all-cohort-rows.md')[1:]==expected_cohort
flips={r['instance']:r for r in primary['finished_flips']}
expected_flips=[]
for n in ('ising2_5-300_5555','cvxnonsep_psig20','squfl020-150'):
    r=flips[n];ref=r['reference']
    expected_flips.append([n,'gain' if n.startswith('ising') else 'loss',str(n in cohort),str(r['borderline']),pair(r,'wall'),pair(r,'status'),pair(r,'objective'),pair(r,'bound'),pair(r,'nodes'),val(ref['primalbound'])+' / '+val(ref['dualbound']),anchor(r)])
facts=cells(AUTHOR/'facts-v2.md');factstext=(AUTHOR/'facts-v2.md').read_text()
checks['all3_gain_loss_table_cells_refs_senses_anchors_match']=[r for r in facts if r[0] in flips]==expected_flips
checks['Ising_incumbent_and_bound_distinct_not_exact_optimizer_certificate']=flips['ising2_5-300_5555']['reference']['objsense']=='max' and flips['ising2_5-300_5555']['cand']['objective']==8579363 and flips['ising2_5-300_5555']['cand']['bound']==8579791 and 'does not call the literal bound equal to the incumbent or independently certify the optimizer' in factstext
checks['clear_gain147_two_borderline_outside_losses_kept']=len(flips)==3 and not flips['ising2_5-300_5555']['borderline'] and all(flips[n]['borderline'] and n not in cohort for n in ('cvxnonsep_psig20','squfl020-150'))
costs=sorted([r for r in walls.values() if r['delta']>5],key=lambda r:r['delta'],reverse=True)
checks['all20_cost_Markdown_cells_match']=[r for r in facts if r[0] in {r['instance'] for r in costs}]==[[r['instance'],str(r['instance'] in cohort),pair(r,'wall'),f"{r['delta']:.9f}",f"{r['ratio']:.9f}",pair(r,'nodes')] for r in costs]
checks['strict_severe_none_and_large_costs_retained']=len(costs)==20 and primary['severe_uncapped_wall_regression_names']==author['severe_actual_wall_all_classes']==[]
checks['all_availability_counts_and_names_retained']=len(quality['availability_changes']['objective']['disappearances'])==10 and quality['availability_changes']['objective']['appearances']==[] and len(quality['availability_changes']['bound']['disappearances'])==11 and len(quality['availability_changes']['bound']['appearances'])==3 and all(n in factstext for v in quality['availability_changes'].values() for names in v.values() for n in names)
checks['directional_counts_and20inside171outside_match']=quality['adverse_sets']['directional']==191 and quality['adverse_sets']['incumbent_bound_overlap']==9 and sum(n in cohort for n in adverse)==20
scoreissues=[]
for scope,rr,aa in [('full',root['full'],author['full_CSV_crosscheck']),('original147',root['original_cohort']['metrics'],author['original_cohort_CSV_crosscheck'])]:
    saved=primary['score_bases']['official_CSV_rounded_performance'][scope]
    if saved['instances']!=rr['instances'] or saved['instances']!=aa['instances']:scoreissues.append([scope,'count'])
    for i,a in enumerate(('base','cand')):
        for x,y in [(saved['sgm'][i],rr['sgm'][a]),(saved['sgm'][i],aa['sgm_csv'][i]),(saved['common_sgm'][i],rr['both_finished_sgm'][a]),(saved['common_sgm'][i],aa['common_sgm_csv'][i])]:
            if not close(x,y):scoreissues.append([scope,'SGM'])
    for x,y in [(saved['ratio'],rr['sgm_ratio']),(saved['ratio'],aa['ratio_csv']),(saved['common_ratio'],rr['both_finished_sgm_ratio']),(saved['common_ratio'],aa['common_ratio_csv'])]:
        if not close(x,y):scoreissues.append([scope,'ratio'])
checks['current_CSV_full147_common_scores_match_with_raw_basis_separate']=not scoreissues and sealed['explicit_score_bases']==primary['score_bases']
checks['unverified_ball415_class_and_reference_limits_retained']=len(primary['unverified_pairs'])==1 and primary['unverified_pairs'][0]['instance']=='ball_mk4_15' and 'externally UNVERIFIED in both arms' in factstext
new=walls['parabol_p']
checks['current_parabol_worker_fields_exact_preferred_disposition_match']=all(adisposition['current_new_kill']['current'][a].get(k)==v for a in ('base','cand') for k,v in new[a].items()) and adisposition['current_new_kill']['unknown_cause_real_process_risk']
checks['origin_BASE874_not_second_baseline_CAND10e_roles_corrected']=all(sha(originroles[k]['path'])==originroles[k]['sha256'] for k in ('old_disposition','preferred_disposition')) and 'BASE874/empty options and feature CANDcount-frontier10e73' in originroles['correct_role'] and 'not a second baseline or noise observation' in factstext
checks['initial_UNRESOLVED_current_disposition_and_final_DATA_roles_distinct']=primary['result']=='UNRESOLVED' and sealed['result']=='PASS' and adisposition['initial_mechanical_screen']['result']=='UNRESOLVED' and adata['result'].startswith('PASS') and process['result']=='PASS_RECORDED_CLASS_PROCESS_CONTRACT_WITH_UNKNOWN_RISK_RETAINED'
checks['afc_source_withdrawal_is_explicit_separate_not_approval_or_cause']=status['source_qualification_status'].startswith('WITHDRAWN') and adata['source_qualification'].startswith('WITHDRAWN') and binding['source_qualification']=='WITHDRAWN_NOT_APPROVED' and binding['no_current_afc_recommendation'] and defect['measured_candidate']=='afc3234cb8615c9b0d3f06a936f331dda359a23e' and defect['no_causal_exemption_for_adverse_results'] and 'current benchmark defaults are False/None; no causal link to these measured losses is established' in factstext and 'Recorded consistency PASS does not approve the source or recommend afc' in factstext
checks['qualified_method_description_is_historical_own_contract_not_imported_policy']='earlier approvals and local qualification described above remain historical bytes, not current source approval' in factstext and 'No native SCIP main-only, carrier or solution-callback policy is imported' in factstext and 'no revised-source outcome is credited here' in factstext
checks['no_ROOT_recommendation_or_new_operator_gate']=root['recommendation'] is None and root['new_queue_or_operator_gate'] is False
assert all(checks.values()),([k for k,v in checks.items() if not v],issues[:10],scoreissues[:10])
result={'run':40957509506,'result':'PASS','role':'Bounded additive factual review of preferred facts-v2, tables and immutable bindings against already-frozen first-head DATA. Not source approval, recommendation, new DATA gate or replacement authorization.',
    'preferred_facts':{'path':str(AUTHOR/'facts-v2.md'),'sha256':sha(AUTHOR/'facts-v2.md')},
    'checks':checks,'issues':issues+scoreissues,'remaining_factual_correction_needed':False,
    'gap_comparison':{'scalar_reference_direction_and_presence':'exact','derived_gap_tolerance':1e-14,'nonidentical_float_vs_Decimal_values':len(rounding),'max_absolute_difference':max(rounding,default=0)},
    'source_role':'Current afc source qualification WITHDRAWN per preserved coordinator/lead confirmation metadata; old approvals are historical. The API defect is not established as a cause of the measured losses/kill; no fixed-source result or approval is inferred.',
    'retained':{'original147_not_diagnostic13':True,'all999_paired_rows_and191_adverse_rows':True,'all147_cohort_rows':True,'clear_Ising_gain_not_literal_bound_equals_incumbent':True,'two_borderline_outside_losses':True,'all20_uncapped_costs':True,'ten_incumbent_disappearances':True,'eleven_bound_disappearances_three_appearances':True,'current_parabol_unknown_risk_and_correct_origin_source_roles':True,'broader_direction_or_gap':253,'broader_union':260},
    'original_receipts_unchanged':{'independent_DATA':sha(OUT/'data-receipt-v1.json'),'author_DATA':sha(AUTHOR/'data-audit-receipt-v1.json'),'independent_process':sha(OUT/'process-disposition-v1.json'),'preferred_author_process_v2':sha(AUTHOR/'current-process-diagnostic-disposition-v2.json')},
    'inputs_sha256':{str(p):sha(p) for p in [*expected,defect_path,OUT/'data-receipt-v1.json',OUT/'classification-reader.json',OUT/'quality-reconciliation.json',OUT/'process-disposition-v1.json',OUT/'all-1609-walls.json',OUT/'paired-limit-all-999.json',OUT/'paired-limit-directional-adverse.json',OUT/'original147-outcomes.json',Path(__file__)]},
    'limits':['No raw record or native-parser reconstruction, source/code/proof re-audit, census, tests, solver/probe/poll/remote action, extra peer layer, recommendation or shutdown.',
        'Recorded consistency remains separate from withdrawn source qualification, original-point validation, runtime activation/inactivity, global correctness, timing cause, zero overhead and speed benefit.',
        'All old facts, process v1/correction/v2, primary raw, numeric records and prior campaign packets are unchanged; supporting packaging is additive only.']}
out=OUT/'supporting-facts-review-v1.json';assert not out.exists();out.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'result':'PASS','checks':len(checks),'sha256':sha(out),'gap_comparison':result['gap_comparison']},indent=2))
