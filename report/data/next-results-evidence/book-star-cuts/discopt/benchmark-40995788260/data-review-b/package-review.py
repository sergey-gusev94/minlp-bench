from pathlib import Path
import collections,csv,datetime,hashlib,json,platform,sys

OUT=Path(__file__).resolve().parent
def js(f):return json.loads((OUT/f).read_text())
def write(f,x):(OUT/f).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
metrics=js('independent-metrics.json');receipt=js('source-receipt.json');qs=js('paired-limit-all.json');adverse=js('paired-limit-adverse.json');rows=js('all-rows.json');cost=js('costs.json');census=js('census.json');leads=set(census['raw_leads']);byc={r['name']:r for r in census['rows']}
fmt=lambda x:'missing' if x is None else format(x,'.12g')
intro='Every paired-limit row with a worse incumbent or bound beyond the harness comparison tolerance, or any exact increase in a defined gap. Values below use the original objective sense. `gap only` includes small changes within value-comparison tolerance; these are not extra material losses. Causes are unresolved for these exact observations. The full precision and all 1000 paired limits are retained in paired-limit-all.json.\n\n'
lines=[intro,'| Instance | Incumbent change | Bound change | BASE incumbent | CAND incumbent | BASE bound | CAND bound | Increased gaps |','|---|---|---|---:|---:|---:|---:|---|']
for q in adverse:
 lines.append('| '+ ' | '.join([q['instance'],q['incumbent_change'],q['bound_change'],fmt(q['base']['raw_objective']),fmt(q['cand']['raw_objective']),fmt(q['base']['raw_bound']),fmt(q['cand']['raw_bound']),', '.join(q['gap_worsening']) or 'none'])+' |')
(OUT/'adverse-quality.md').write_text('\n'.join(lines)+'\n')
lines=['All 41 prospective raw-source leads. Times are rounded CSV seconds. This is a syntactic prospective subset, not a native activation list or a replacement primary cohort. Causes of differences are unresolved.\n','| Instance | BASE class | CAND class | BASE time | CAND time | BASE nodes | CAND nodes | BASE incumbent | CAND incumbent | BASE bound | CAND bound |','|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|']
for r in rows:
 if r['instance'] in leads:
  lines.append('| '+' | '.join([r['instance'],r['base_class'],r['cand_class']]+[fmt(r[a+'_'+k]) for k in ['time','nodes','objective','bound'] for a in ['base','cand']])+' |')
(OUT/'source-leads.md').write_text('\n'.join(lines)+'\n')
with (OUT/'adverse-quality.csv').open('w',newline='') as f:
 fields=['instance','sense','incumbent_change','bound_change','base_objective','cand_objective','base_bound','cand_bound','base_final_gap','cand_final_gap','base_primal_gap','cand_primal_gap','base_dual_gap','cand_dual_gap','gap_worsening'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for q in adverse:
  r={k:q[k] for k in ['instance','sense','incumbent_change','bound_change']};r['gap_worsening']=';'.join(q['gap_worsening'])
  for a in ['base','cand']:
   for k in ['objective','bound','final_gap','primal_gap','dual_gap']:r[a+'_'+k]=q[a]['raw_'+k] if k in ['objective','bound'] else q[a][k]
  w.writerow(r)

base_finished=metrics['full']['finished']['base'];cand_finished=metrics['full']['finished']['cand'];ratio=metrics['full']['sgm_ratio']
check=[all(r['pass'] for r in receipt['checks']),all(r['pass'] for r in receipt['support_checks']),all(all(v['independent_comparisons'].values()) and all(v['own_analyzer_comparisons'].values()) for v in js('analyzer-comparison.json'))]
assert all(check)
review={
 'verdict':'PASS','scope':'Complete finite DATA review of exact downloaded/current canonical run40995788260; no accepted campaign decision and no fresh whole-production-source review',
 'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'reviewer':receipt['reviewer'],
 'assignment':{'letter':'b','brief':'/home/sgusev/work/minlp-theory-speed-20261030/handoffs/book-discopt-data-r1.md','brief_sha256':receipt['inputs']['/home/sgusev/work/minlp-theory-speed-20261030/handoffs/book-discopt-data-r1.md']['sha256']},
 'independence':{'author':False,'parallel_DATA_reviewer_consulted':False,'cost_research_consulted':False,'subagents':False,'independent_values_saved_before_root_analyzer_read':True},
 'exact_source':receipt['source'],'actual_run_metadata':receipt['profile'],'cache':receipt['cache'],
 'tool_environment':{'python':sys.version,'platform':platform.platform(),'no_solver_import_or_execution':True,'no_tests_builds_or_benchmark_runs':True},
 'commands':[
  'cat /home/sgusev/work/minlp-theory-speed-20261030/handoffs/book-discopt-data-r1.md; read PROTOCOL.md, protocol-preflight.md, harness README and relevant methodology/qualification sections',
  'git -C /home/sgusev/worktrees/minlp-campaign-report show 255831890a6a446257916e8f9e2df039976a9456:bench.py (and pinned worker, workflow, references, sets, recipe files)',
  'git -C /home/sgusev/repo/discopt-dev show e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c:<sealed source file>; git diff 8740242d1688072bd9b444cc106a5b2370ccad86 e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c -- <owning routes>',
  'gh run view 40995788260 -R sergey-gusev94/minlp-bench --json databaseId,url,headSha,headBranch,event,status,conclusion,createdAt,startedAt,updatedAt,jobs > data-review-b/workflow.json',
  'python -B '+str(OUT/'audit.py')+' > '+str(OUT/'audit-output.json'),
  'python -B report/tools/analyze_run.py report/data/discopt-book-star-cuts/40995788260 --affected /home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/affected.txt --self-comparison report/data/discopt-baseline/40441271447 --historical-noise-reference --summarize-affected --label book-star-review-b --out '+str(OUT/'analyzer-full'),
  'python -B report/tools/analyze_run.py report/data/discopt-book-star-cuts/40995788260 --affected /home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/raw-source-leads.txt --self-comparison report/data/discopt-baseline/40441271447 --historical-noise-reference --summarize-affected --label book-star-leads-review-b --out '+str(OUT/'analyzer-leads'),
  'Independent comparison of root analysis-full/analysis.json and analysis-raw-leads/analysis.json after independent-metrics.json was saved; compare every metrics/profile field',
  'Read/hash local dependency lock to test recipe reproducibility; local results differ from server metadata and are explicitly not server attestation',
  'python -B '+str(OUT/'verify-support.py')+' > '+str(OUT/'support-output.json'),
  'python -B '+str(OUT/'package-review.py')
 ],
 'calculations':{'classification':'ATOL=1e-6, RTOL=1e-4, tol(v)=ATOL+RTOL*max(1,abs(v)); normalize objective sense; check objective, bound and status with pinned references; killed cannot finish', 'CSV':'Every status/class/reference/objective/bound/nodes field exact; wall=round(raw.wall,2); final gap rounded to 6 places only for limit class; exact serialized bytes match', 'SGM':'expm1(fsum(log1p(t))/n); shift1; finished uses CSV rounded wall, other classes60; finished times above60 are retained; ratio=SGM_CAND/SGM_BASE', 'large_slowdown':'CAND_time > 2*BASE_time AND CAND_time-BASE_time >5; exact decimal arithmetic for rounded CSV; raw also checked', 'borderline':'A flip with finished arm wall >55; raw and CSV agree here', 'quality':'Sense normalized; tol(BASE) comparison; both-missing separate; missing worse than present; mean final gap across paired limits, reference gaps across finite-reference paired limits'},
 'checks':{'primary_count':len(receipt['checks']),'support_count':len(receipt['support_checks']),'all_pass':True,'raw_records':3218,'official_names':1609,'unique_and_complete':True,'canonical_download_hashes':True,'independent_CSV_exact_bytes':True,'independent_summary_all_fields':True,'immutable_harness_regenerated_report_csv_summary_exact_bytes':True,'BASE_original_raw_and_CSV_identity':True,'historical_noise_approved_differences_disclosed':True,'preexisting_dirty_files':js('preservation-check.json')},
 'metrics':metrics,
 'protocol_numerical_default':{'verdict':'OFF','correctness_gate':'No wrong/error flags in either arm, no new recorded solver-attributed wrong result; finite reference checks only','net_finished_including_borderline':cand_finished-base_finished,'clear_net_finished':0,'full_CSV_SGM_ratio':ratio,'full_time_guard_le_1_01':ratio<=1.01,'positive_net_finish_route':False,'nonnegative_net_and_le_0_98_route':False,'all_losses_explained':False,'losses_unresolved':['cvxnonsep_psig20','squfl020-150'],'raw_precision_also_OFF':True},
 'recommended_judgment':{'verdict':'OFF','override':False,'accepted_decision_recorded_by_this_review':False,'reason':'No completion benefit; full and source-lead time regressions; unresolved borderline proof losses; adverse limited-result quality; no evidence supporting an ON override','root_owns_report_and_decision':True,'no_merge_or_default_change':True},
 'correctness':{'wrong_base':[],'wrong_cand':[],'errors_base':[],'errors_cand':[],'unverified':cost['unverified'],'finished_infeasible_without_incumbent':js('finished-without-incumbent.json'),'limitations':['Classification compares scalar values against tolerance-limited MINLPLib references, not original feasibility vectors','Missing or nonoptimal references can leave unverified or imperfect proof claims; no global solver-correctness conclusion','No server callback/row, native-spec or point evidence; local activation is not server activation']},
 'all_completion_losses':js('completion-losses.json'),
 'all_required_large_slowdowns':{'raw':cost['slowdowns_raw'],'CSV':cost['slowdowns_csv']},
 'all_adverse_paired_limit_rows':adverse,
 'adverse_quality_counts':{'beyond_tolerance_incumbent_or_bound_union':sum(q['incumbent_change']=='worse' or q['bound_change']=='worse' for q in qs),'including_any_exact_gap_increase_union':len(adverse),'any_final_gap_increase':sum('final_gap' in q['gap_worsening'] for q in qs),'any_primal_gap_increase':sum('primal_gap' in q['gap_worsening'] for q in qs),'any_dual_gap_increase':sum('dual_gap' in q['gap_worsening'] for q in qs)},
 'all_hard_kills':js('raw-kills.json'),
 'all_raw_runtime_increases_gt5':cost['uncapped_increases_gt5'],
 'all_raw_wall_overruns_gt60':cost['every_wall_overrun'],
 'all_common_finished_deltas':cost['all_finished_deltas'],
 'prospective_cohort':{'primary_count':1609,'primary_equals_full':True,'source_leads_count':41,'source_leads_names':census['raw_leads'],'refusals':census['scan_refusals'],'errors':census['scan_errors'],'actual_activation_not_observed':True,'census_and_input_hashes_preserved':True,'raw_lead_rows':[r for r in rows if r['instance'] in leads]},
 'unresolved_causes':['Both borderline completion losses','Candidate parabol_p hard kill and written-result process-exit delays','Individual incumbent/bound changes and uncapped runtime increases','Share of observed slowdown attributable to import, preparation, exact arithmetic, re-solve, inherited budget behavior or separate run conditions'],
 'discrepancies_and_corrected_interpretations':[
  {'type':'expected precision difference','finding':'Raw summary full ratio1.020391693895 differs from rounded-CSV protocol ratio1.020639793346; not data corruption'},
  {'type':'cohort role','finding':'All1609 is the declared primary cohort;41 source leads are prospective context, neither actual activation nor a replacement primary cohort'},
  {'type':'historical limits','finding':'Historical pinned48 self is contextual; it cannot estimate current24-auto variance, establish significance, explain losses or identify the actual reused BASE'},
  {'type':'process risk','finding':'3 of8 hard kills already contain time_limit worker results; all8 remain limited. 16000MB is metadata and cache input, not an enforced Discopt worker memory cap'},
  {'type':'finite attestation limit','finding':receipt['recipe_limit']},
  {'type':'status precision','finding':'No wrong/error flags; ball_mk4_15 stays unverified; candidate kan_peaks_h1_n2_g24 unknown stays limited'},
  {'type':'cause limit','finding':'Source-screen absences/refusals do not prove absence of native activation; no server book activation or unique feature-cost cause is authenticated'}
 ],
 'blocking_data_discrepancies':[],
 'source_receipt':'source-receipt.json','source_receipt_sha256':sha(OUT/'source-receipt.json'),
 'exact_inputs':receipt['inputs'],
 'tool_hashes':{f:sha(OUT/f) for f in ['audit.py','verify-support.py','package-review.py','bench-measured.py']},
 'artifact_references':{'all_1609_rows':'all-rows.json','all_1000_paired_limits':'paired-limit-all.json','all_274_quality_adverse_rows':'paired-limit-adverse.json','all_1609_census_rows_and_refusals':'census.json','costs_and_all_overruns':'costs.json','root_analyzer_comparison':'analyzer-comparison.json','readable_review':'review.md'}
}
write('review.json',review)
files={str(p.relative_to(OUT)):{'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='manifest.json'}
write('manifest.json',{'reviewer':'independent DATA reviewer B','bound_run':40995788260,'verdict':'PASS','numerical_default':'OFF','judgment_recommendation':'OFF','files':files})
print(json.dumps({'verdict':review['verdict'],'recommendation':'OFF','files':len(files),'review_json_sha256':sha(OUT/'review.json'),'review_md_sha256':sha(OUT/'review.md'),'source_receipt_sha256':sha(OUT/'source-receipt.json'),'adverse_quality_rows':len(adverse)},indent=2))
