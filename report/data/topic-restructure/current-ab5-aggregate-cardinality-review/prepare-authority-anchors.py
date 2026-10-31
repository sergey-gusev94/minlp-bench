#!/usr/bin/env python3
"""External authority preparation; no report worktree reads or writes."""
import hashlib
import json
from pathlib import Path

C=Path('/home/sgusev/work/minlp-campaign')
O=C/'topic-restructure/next-data-current-ab5-aggregate-cardinality'
B=C/'scip-baseline-transition/report-preparation'
AB5='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
SPECS=[
 ('integer-aggregate-row',40822514230,2,'e304924ba00c79c40b74de83fdfbbc26e5b176de','ab3fcce4ccd6ecde2e178d7b44a19c966462f8223af54c651e4e189b35f29a9f','9dbec14ed0d19aceb765f9cdeda5f0ca4a171ea66e113dc86bdfe083e372893e',848,300,317),
 ('cardinality-core',40822522397,1,'ea20c7a84bc3b41899db7b0f42d5a5b1f1e9f9e8','a065efebd331c192bd1ae88e8e82ee898048ce9f660f8d7bed3da99430df6137','509f5d436c466cca24e65001fa65cf08fe77d19c85f2f314f0118568ab3a9492',1,301,317),
]

def pin(path,expected=None):
 data=path.read_bytes();digest=hashlib.sha256(data).hexdigest()
 if expected:assert digest==expected,(str(path),digest,expected)
 return json.loads(data),{'path':str(path),'sha256':digest}

features={}
for feature,run,version,candidate,root_hash,accepted_hash,cohort,cases,directions in SPECS:
 root,rpin=pin(C/feature/'scip-corrected-ab5d7f0d'/f'decision-delegated-final-{run}-v{version}.json',root_hash)
 accepted,apin=pin(C/'campaign-adjudication'/f'scip-{feature}-scip-corrected-ab5d7f0d-{run}'/'accepted-final-packet-v1.json',accepted_hash)
 for data in [root,accepted]:
  assert data['feature']==feature and data['solver']=='scip' and data['source_epoch']=='scip-corrected-ab5d7f0d'
  assert data.get('run',data.get('run_id'))==run and data['candidate']==candidate and data['baseline']==AB5
  assert data.get('accepted_recommendation',data.get('recommendation'))==data.get('numerical_default',data.get('protocol_default'))=='off'
  assert data.get('explicit_default_override',data.get('explicit_override')) is False
  if 'used_runs' in data:assert data['used_runs']==[run,40779254550,40817702688]
 assert accepted['packet']['judgment']['sha256']==root_hash
 features[feature]={'canonical':rpin,'accepted':apin,'run':run,'measured_candidate':candidate,'baseline':AB5,'recommendation':'off','numerical_default':'off','override':False,'used_runs':accepted['used_runs'],'used_run_roles':root['used_run_roles'],'original_cohort_or_exposure':cohort,'quality_direction_count':directions,'adverse_cases':cases,'data_semantics':'Original measured-head result only; no current-source recommendation transferred to a different revision.'}

aggcheck,aggpin=pin(B/'scip-aggregate-corrected-40822514230/checklist.json','fbf09cbfe7d45e17f714c771750dbf7e83fd40274b539ba6e27581313c9b25c2')
assert aggcheck['peer_review']['result']=='PASS' and not aggcheck['peer_review']['findings']
outputs={}
for path,digest in aggcheck['output_hash_manifest'].items():
 p=Path(path);actual=hashlib.sha256(p.read_bytes()).hexdigest();assert actual==digest
 outputs[p.name]={'path':str(p),'sha256':digest}
assert len(outputs)==16
features['integer-aggregate-row'].update({'frozen_checklist':aggpin,'preferred_outputs':outputs,'existing_848_row_peer_scope_carried_without_duplicate_preparation':True})
followup,fpin=pin(B/'scip-aggregate-corrected-40822514230-follow-up/manifest-follow-up-v3.json','802a5cde1f053177c854b2aa2cfe57afa4765d0bbf465f942c8c0c633bd278fa')
assert followup['candidate']=='a61bd3940ec17e2e020ccb494c2ffb4a0b8056f7'
features['integer-aggregate-row']['separate_followup']={'manifest':fpin,'published_candidate':followup['candidate'],'publication_receipt_sha256':followup['source_publication_receipt_sha256'],'submission_receipt_sha256':followup['new_submission_receipt_sha256'],'performance':'PENDING, separate new comparison; not the measured e304 result, not a new event in this batch.'}
status,spin=pin(B/'scip-aggregate-corrected-40822514230-follow-up/follow-up-status-v3.json')
assert status['new_candidate_measurement_result'] is None and status['new_candidate_performance_recommendation'] is None
features['integer-aggregate-row']['separate_followup']['status']=spin
result={'status':'PRIMARY EXTERNAL AUTHORITY PREPARATION PASS; cardinality final printed packet and LIVE integration pending','parent_public':'99122728','features':features,'expected_append':{'old_master':45,'old_ledger':53,'new_master':47,'new_ledger':55,'latest_main':39,'latest_main_on_off':[13,26],'current_AB5':[9,4,5],'historical_native_pending':[8,1,7]},'excluded':['No report worktree access','No raw reclassification or metric formula replay','No source, proof, mathematical or test review','No solver or remote action','No final integrated-output approval'],'findings':[]}
target=O/'authority-preparation.json';target.write_text(json.dumps(result,indent=2)+'\n')
print(str(target),hashlib.sha256(target.read_bytes()).hexdigest())
