#!/usr/bin/env python3
"""Seal this terminal whole DATA vote. Only writes beneath this script directory."""
from pathlib import Path
import json,hashlib,datetime
O=Path(__file__).resolve().parent;P=O/'published';B=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/benchmark-41048856763');I=B/'intake';D=P/'report/data/scip-shared-scalar-graphs/41048856763'
def load(p):return json.loads(p.read_text())
def bind(p):b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def dump(n,d):(O/n).write_text(json.dumps(d,indent=2,sort_keys=True,allow_nan=False)+'\n')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
checks={n:load(O/n) for n in ['independent-checks.json','replay-checks.json','binding-checks.json','supplement-checks.json']}
assert all(all(x['pass'] for x in v) if isinstance(v,list) else all(v.values()) for v in checks.values())
assert load(O/'closed-before.json')==load(O/'closed-after.json')
inputs={
 'task':bind(O/'task.txt'),'ROOT_release':bind(O/'ROOT-release.json'),
 'immutable_report_commit':'636ec0144a52910bc9a98f7e78457dd47e7ba715',
 'report_PR':'https://github.com/sergey-gusev94/minlp-bench/pull/1',
 'all_copied_Git_files':bind(O/'published-git-snapshot.json'),
 'closed_original_inventory_before':bind(O/'closed-before.json'),
 'closed_original_inventory_after':bind(O/'closed-after.json'),
 'closed_original_count':372,'closed_originals_stable':True,
 'PDF':{**bind(P/'report/main.pdf'),'physical_pages':1313},
 'owning_chapter':bind(P/'report/chapters/shared-scalar-graphs.tex'),
 'theory':bind(P/'report/chapters/evidence/shared-scalar-graphs.tex'),
 'implementation':bind(P/'report/chapters/evidence/scip-jc04-implementation.tex'),
 'results_leaf':bind(P/'report/results/scip-jc04-41048856763.tex'),
 'native_diagnostic_chapter':bind(P/'report/chapters/late-native-diagnostics.tex'),
 'ROOT_actual_report_gate':bind(P/'report/data/measurement-followup-3db-integration/root-integration.json'),
 'R2_publication_inputs':bind(P/'report/data/measurement-followup-3db-integration/r2/publication-inputs.json'),
 'published_verification':bind(O/'published-verification.json'),
 'canonical_five':{n:bind(D/n) for n in ['run.json','summary.json','instances.csv','report.md','results.jsonl']},
 'original_preparation_manifest':bind(B/'preparation/preparation-manifest.json'),
 'original_preparation_receipt':bind(B/'preparation/receipt.json'),
 'original_report_proposal_manifest':bind(B.parent/'report-proposal-41048856763/packet-manifest.json'),
 'source':{'candidate':'8cb2898625bb82136e9276f7037ace461912f7fb','baseline':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','PR':'https://github.com/sergey-gusev94/scip-dev/pull/32','content_manifest':bind(I/'source-packet/content-manifest.json'),'final_manifest':bind(I/'source-packet/final-manifest.json'),'build':bind(I/'source-packet/build.json'),'native_test_build':bind(I/'source-packet/test-build.json'),'preflight':bind(I/'source-packet/root-independent-preflight/receipt.json'),'archives':{c:bind(I/'solver-source'/c/'source.tar.gz') for c in ['ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','8cb2898625bb82136e9276f7037ace461912f7fb']}},
 'pinned_harness':bind(I/'harness/255831890a6a446257916e8f9e2df039976a9456/bench.py'),
 'reference':bind(I/'reference/instancedata.csv'),'protocol':bind(I/'protocol/PROTOCOL.md'),
 'prospective9':bind(I/'prospective9.txt'),'target':bind(I/'target-waterno2_06.txt'),
 'self40779254550':{n:bind(I/'origin40779254550'/n) for n in ['run.json','summary.json','instances.csv','report.md','results.jsonl']}
}
dump('review-input-bindings.json',inputs)
attempts=[
 {'attempt':'independent 1','exit':1,'script':'independent-attempt1.py','log':'independent.log','cause':'Reviewer reversed the filename/hash pin map; KeyError instancedata.csv. Corrected map direction.'},
 {'attempt':'independent 2','exit':1,'script':'independent-attempt2.py','log':'independent-attempt2.log','cause':'Reviewer omitted instance identifier from 16090 BASE/reference cell count and treated list-shaped source manifest as dict. Added identifier and list mapping.'},
 {'attempt':'independent 3','exit':0,'script':'independent.py','log':'independent-attempt3.log','checks':28},
 {'attempt':'bindings 1','exit':1,'script':'bindings-attempt1.py','log':'bindings-attempt1.log','cause':'Reviewer assumed every transitive entry has optional bytes key. Exact SHA256 still mandatory; size checked when supplied.'},
 {'attempt':'bindings 2','exit':1,'script':'bindings-attempt2.py','log':'bindings-attempt2.log','retained_checks':'binding-attempt2-checks.json','cause':'Reviewer compared last LP fields instead of Calls/Iterations and expected empty dict for non-limit quality instead of null. Both corrected to documented stored format.'},
 {'attempt':'bindings 3','exit':0,'script':'bindings.py','log':'bindings-attempt3.log','checks':32},
 {'attempt':'replay','exit':0,'script':'replay.py','log':'replay.log','checks':10},
 {'attempt':'supplement','exit':0,'script':'supplement.py','log':'supplement-attempt1.log','checks':21},
 {'attempt':'preparation read-only verifier','exit':0,'log':'preparation-verifier.log'},
 {'attempt':'path discovery','exit':1,'cause':'Nonexistent optional arrays directory; arrays are actually under independent-audit. Nonexistent guessed baselines/repairs/local-qualification.tex; read baselines/qualification-current.tex instead. See discovery-failures.log.'},
 {'attempt':'initial output seal','exit':0,'script':'seal-attempt1.py','log':'seal-attempt1.log','receipt':'seal-attempt1-receipt.json','manifest':'seal-attempt1-output-manifest.json','cause':'Private inventory used a basename exclusion that omitted nested receipt copies. Corrected to exclude only root output-manifest.json and receipt.json; substantive PASS/OFF vote and reviewed inputs unchanged.'}
]
dump('audit-attempts.json',attempts)
(O/'discovery-failures.log').write_text('Read-only discovery failures, transcribed from tool responses; no reviewed input was modified.\n\n1. A directory inventory query tried the nonexistent path published/report/data/scip-shared-scalar-graphs/41048856763/arrays and raised FileNotFoundError. The actual arrays are under independent-audit and were subsequently checked in full.\n\n2. cat of the guessed path published/report/baselines/repairs/local-qualification.tex returned: No such file or directory. rg --files located report/baselines/qualification-current.tex, which was then read.\n')
limits=[
 {'id':'L1','severity':'retained_limit','scope':'Current BASE/noise','finding':'Cached BASE is exactly self40779254550 BASE. It is not fresh and the historical self ratios do not estimate current between-run variation. No a767 transfer.'},
 {'id':'L2','severity':'retained_adverse','scope':'All losses/cost/status/node/process/quality','finding':'All 331 names, 804 any-limit and 800 paired-limit rows, four losses, six raw cost increases over5s, five status changes, three node increases and 13 process-risk instances retained. Causes of loss/quality/new watchdog changes remain unknown.','inventory':bind(O/'every-adverse-case.json')},
 {'id':'L3','severity':'retained_limit','scope':'Correctness','finding':'Four exact inherited wrong names and seven errors in each arm remain authentic. Exact label set differences are empty; no global correctness or absence of unobserved defects is certified. Baseline has three LP errors/one timeout and residual API/unsupported-reader limits.','inventory':bind(O/'every-wrong-error.json')},
 {'id':'L4','severity':'retained_limit','scope':'Native activation/cost','finding':'No server LP call/iteration/load-time/feature-row counters or complete native logs. Absence is not zero; local one-row activation establishes neither all9/full1609 server activation nor final-root persistence or causal timing.'},
 {'id':'L5','severity':'retained_limit','scope':'Runtime/build','finding':'Actual server conda lock/build log/executable/full dependency closure missing. Local recipe3f62bdc1da4b differs from recordedec76801e5129. Qualified local build reuses434AB5 objects. Missing historical intermediate source remains missing.'},
 {'id':'L6','severity':'retained_limit','scope':'Time/provenance','finding':'Host-naive metadata remains naive; workflowZ times UTC. No invented arm boundaries, cache date, currentBASE time, runtime/model attestation or causal/noise statement.'},
 {'id':'L7','severity':'retained_deferral','scope':'Broader implementation','finding':'Implemented fixed diagonal cubic rows only. Full localizer/reciprocal-star theory is not measured production. Discopt genuine native-primal ownership/cost gate remains deferred.'}
]
metrics=load(O/'independent-metrics.json');inventory=load(O/'independent-inventory.json')
review={
 'schema':1,'review_kind':'OFFICIAL_DATA','reviewer':'/root/jc04_official_data_a','role':'A','run':'41048856763','recorded_utc':now,
 'verdict':'PASS','terminal':True,'full_scope':True,'conditions':[],'outstanding_blocking_findings':[],
 'identity':{'session_supplied_model':'gpt-6.1-sol','settings':'Inherited unchanged; no override','reasoning_effort':'Inherited, not independently introspected','provider_signed_runtime_attestation':False,'claim_limit':'Assigning-session identity only'},
 'independence':{'worked_alone':True,'children':0,'current_review_consultation':False,'prior_vote_transferred':False,'solver_source_authoring':False},
 'input_bindings':bind(O/'review-input-bindings.json'),
 'scope':['complete mathematical theory and necessary-row proof','source/carrier/alias semantics and original global equality authority','physical stored coefficient bytes, efficacy/duplicates/export/refusal','full six-file change and both full immutable source archives','native qualification/source build config binary tests/OFF/nonmatch/prior failures','ownership lifetime transform/reset/copy/free and cost/deadline limits','all3218raw/1609pairs/rawCSV/reference objective-sense tolerance finite missing gaps','all1609BASEraw line bytes/full objects and16090CSVcells vs originalself','fixed full1609/prospective9/target and correctedself arithmetic','all favorable/adverse numerical/status/node/process costs and rawtails','full report proposal/owning chapter/includes/table/tail/proof/implementation/results/joint/disposition','immutable published636 full actual1313pagePDF and ROOTtwo-whole gate','source/export/report provenance and complete transitive evidence','independent numericaldefault and recommendation'],
 'independent_methods':{'scripts':{n:bind(O/n) for n in ['independent.py','replay.py','bindings.py','supplement.py']},'standard_library_only':True,'pinned_harness_report_replay':'Three generated originals byte-identical','calculator':'Three fresh private CLI views; correctedself40779254550; no historical override','checks':{n:bind(O/n) for n in checks},'counts':{'independent':28,'replay':10,'binding':32,'supplement':21},'raw_reference_CSV_fields':25744,'BASE_raw_lines_and_objects':1609,'BASE_reference_CSV_cells':16090,'source_archive_blobs':{'BASE':2928,'CAND':2931},'external_NL_count':1609,'external_NL_bytes':888949447,'PDF_visual_pages':[568,571,602,650],'all_PDF_pages_visually_claimed':False},
 'numerical_results':metrics,'quality_results':load(O/'independent-quality.json'),
 'decision':{'numerical_default':'OFF','independent_recommendation':'OFF','override':False,'ON_predicates_fail':True,'full_net_finished':-4,'nonborderline_losses':['ex8_4_5','waterno2_03'],'explanation':'Full ratio>1.01; net finishes negative; fixed9 ratio>0.98. Unknown loss causes block ON separately. Adverse target quality, broad weaker bounds, added uncapped costs and new hard kill support OFF; all favorable observations considered.','new_wrong_names':[],'new_error_names':[],'correctness_limit':'Exact observed labels/source qualification only, not global solver correctness or a waiver of inherited flags.','causal_timing_claim':False,'new_experiment_requested':False},
 'all_case_inventories':{n:bind(O/n) for n in ['every-adverse-case.json','every-any-limit-case.json','every-process-risk-and-tail.json','every-wrong-error.json','independent-inventory.json']},
 'inventory_counts':{k:v for k,v in inventory.items() if k!='raw_favorable_wall_names'},
 'findings':limits,'report_accuracy':'Complete released observation and stated limits agree with independent checks; no blocking defect found.',
 'retained_private_attempts':bind(O/'audit-attempts.json'),
 'actions':{'solver_or_native_or_scientific_execution':0,'builds':0,'solves':0,'experiments_dispatch_watches':0,'remote_operations':0,'PR_ref_default_baseline_tag_merge_actions':0,'shared_report_writes':0,'closed_benchmark_writes':0,'children':0},
 'authority':'This is one independent complete official DATA vote. ROOT alone accepts DATA/performance/admission and any later code/dispatch/default/merge action.',
 'output_hash_policy':'receipt.json binds review.md/review.json and the complete output manifest. The manifest excludes only itself and receipt.json, preventing circularity.',
 'work_complete':True,'ongoing_work':False
}
dump('review.json',review)
# Recompute originals at terminal seal, including the exact file set.
after={p.relative_to(B).as_posix():{k:bind(p)[k] for k in ['bytes','sha256']} for p in sorted(B.rglob('*')) if p.is_file()}
assert after==load(O/'closed-before.json')
payload={p.relative_to(O).as_posix():{k:bind(p)[k] for k in ['bytes','sha256']} for p in sorted(O.rglob('*')) if p.is_file() and p.relative_to(O).as_posix() not in ['output-manifest.json','receipt.json']}
dump('output-manifest.json',{'schema':1,'files':payload,'file_count':len(payload),'excluded_to_avoid_self_reference':['output-manifest.json','receipt.json']})
receipt={'schema':1,'recorded_utc':now,'reviewer':'/root/jc04_official_data_a','role':'A','kind':'OFFICIAL_DATA','run':'41048856763','verdict':'PASS','full_scope':True,'terminal':True,'conditions':[],'outstanding_blocking_findings':[], 'session_supplied_model':'gpt-6.1-sol','inherited_settings_unchanged':True,'provider_signed_runtime_attestation':False,'no_children_or_current_reviewer_consultation':True,'input_bindings':bind(O/'review-input-bindings.json'),'review_md':bind(O/'review.md'),'review_json':bind(O/'review.json'),'output_manifest':bind(O/'output-manifest.json'),'output_files_sealed':len(payload),'closed_originals':{'count':372,'stable_at_terminal_seal':True,'before':bind(O/'closed-before.json'),'after':bind(O/'closed-after.json')},'immutable_report_commit':inputs['immutable_report_commit'],'PDF':inputs['PDF'],'canonical_five':inputs['canonical_five'],'source':inputs['source'],'numerical_default':'OFF','independent_recommendation':'OFF','override':False,'actions':review['actions'],'writes_confined_to':str(O),'ROOT_acceptance_performance_admission_remain_separate':True,'work_complete':True,'ongoing_work':False,'self_hash_excluded':True}
dump('receipt.json',receipt)
print(json.dumps({'verdict':receipt['verdict'],'full_scope':True,'recommendation':'OFF','sealed_files':len(payload),'review_md':receipt['review_md'],'review_json':receipt['review_json'],'receipt':bind(O/'receipt.json')},indent=2))
