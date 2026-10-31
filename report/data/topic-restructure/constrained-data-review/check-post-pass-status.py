#!/usr/bin/env python3
"""Operational-only additive rebind; no data/table/prefix/formula replay."""
from pathlib import Path
import hashlib,json,datetime,re
W=Path('/home/sgusev/worktrees/minlp-campaign-report');E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-constrained');S=W/'report/data/scip-baseline-transition/qualified-ab5-status'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
prior=json.loads((E/'printed-prefix-review.json').read_text());assert sha(E/'printed-prefix-review.json')=='cd953c79d9623a35a6fc4e64de5706d393d47824ba888122f687da716ff4c19b'
checks={}
for rel in ['report/data/campaign-decisions/measured-decisions.json','report/decisions.csv','report/heuristics.tex','report/heuristics.pdf','report/results/discopt-constrained-counts.tex','report/topics/discussion/constrained-counts.tex','report/provenance/discopt-constrained-counts.tex']:
 assert sha(W/rel)==prior['input_sha256'][rel],rel;checks[rel]=sha(W/rel)
sm=json.loads((W/'report/data/campaign-execution/current-source-chapters.json').read_text());bodies=sorted({v[k] for v in sm['features'] if v['document']=='main' for k in ['theory','implementation']});assert len(bodies)==65
for rel in bodies:assert sha(W/rel)==prior['input_sha256'][rel],rel
visible={}
for rel in ['report/README.md','report/chapters/introduction.tex','report/chapters/baselines.tex']:
 t=re.sub(r'\s+',' ',(W/rel).read_text());assert '40771432260' in t and 'completed its workflow' in t and 'independent validation audits remain pending' in t and 'Workflow completion is not data approval.' in t
 assert '82044840' in t and 'a767' in t;visible[rel]=sha(W/rel)
wf=json.loads((W/'report/data/campaign-execution/workflow-status.json').read_text());cv=json.loads((W/'report/data/campaign-execution/checkpoint-validation.json').read_text())
for d in [wf,cv,sm]:
 assert d['approved_corrected_scip_source']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and d['baseline_comparison_run']==40771432260
 assert 'SUCCESS' in d['baseline_comparison_state'] and 'audits pending' in d['baseline_comparison_state']
 assert d['baseline_transition_status']=='report/data/scip-baseline-transition/qualified-ab5-status/status-binding-current.json'
 assert d['corrected_baseline_tag_moved'] is False and d['corrected_baseline_frozen'] is False
 assert 'completed its workflow successfully' in d['source_approval_scope'] and 'audits remain pending' in d['source_approval_scope']
for d in [wf,cv]:
 assert d['remaining_benchmark_job_plan']['total']==27 and d['remaining_benchmark_job_plan']['replacement_comparison']==0 and d['remaining_benchmark_job_plan']['completed_replacement_comparison_awaiting_audits']==40771432260
assert cv['completed_baseline_comparison_workflows']==2
assert cv['measured_matrix_sha256']==checks['report/data/campaign-decisions/measured-decisions.json'] and cv['decision_ledger_sha256']==checks['report/decisions.csv']
assert sha(S/'status-binding.json')=='69cafa32323da57284d5eca940b5646ca420a746a51e308d566b97fca2f5ba7f'
oldstatus=json.loads((E/'qualified-ab5-status-review.json').read_text())
for path,h in oldstatus['input_sha256'].items():
 p=Path(path)
 if p.is_relative_to(S) and p.name!='evidence-index.json':assert sha(p)==h,path
record={'status':'PASS','reviewer':'/root/local_environment/decision16_check','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'prior_review_sha256':'cd953c79d9623a35a6fc4e64de5706d393d47824ba888122f687da716ff4c19b','checked_current_data_hashes':checks,'unchanged_method_files':65,'visible_prose_hashes':visible,'no_data_table_or_prefix_replay':True,'no_source_math_raw_or_tests':True,'parent_pdf_and_build_excluded':True,'findings':[]}
(E/'post-pass-conservation-check.json').write_text(json.dumps(record,indent=2)+'\n')
print('PASS:operationalprose,unchangedcd953data/archive/65methods byhash,pendinggates,27jobs and2workflowcounter.')
