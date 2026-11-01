from reader import *
import re
try:
 decision=js(F/'ROOT-aggregate-DATA-acceptance/ROOT-integer-aggregate-row-decision.json');refs(decision)
 assert sha(read(F/'ROOT-aggregate-DATA-acceptance/ROOT-integer-aggregate-row-decision.json'))=='67536d2e617af64bc36d2baae31dcf832a30dcf1a012bb7e6511f9d2ac2e998f'
 reused={}
 for i,r in enumerate(decision['data_reviews']):
  assert r['original_accuracy_verdict']=='REQUEST_CHANGES' and r['affected_verdict']=='PASS_AFFECTED_ONLY'
  for k in ['complete_original_manifest','affected_closure_manifest']:reused[f'DATA-{i+1}-{k}']=manifest(r[k]['path'])
 custody=js(R/'report/data/private-integer-aggregate-row-accepted-41281883653-20261101/CUSTODY.json')
 # Historical observed_main is intentionally a historical observation, never a current-source claim.
 for key in ['task_and_common','verified_manifests','reviews','external_dependency_map','captured_input_map','key_recovery_bindings','original_pdf']:refs(custody[key])
 for ref in custody['verified_manifests']:
  pass
 depmap=js(custody['external_dependency_map']['path']);assert len(depmap)==5424
 for ref in depmap:bind(ref)
 copies=js(custody['captured_input_map']['path']);assert len(copies)==396;d=Path(custody['captured_input_map']['path']).parent
 for ref in copies:bind({'path':str(d/ref['copy']),'sha256':ref['sha256'],'bytes':ref['bytes']})
 graph=js(P/'twelfth-report-edit-01/graph-after.json')
 for lab in custody['affected_labels']:assert graph['labels'][lab['label']]==[Path(lab['file']).relative_to(R).as_posix()]
 for n in ['INDEX.md','status.json','current-conclusion-status.tex','ROOT-schema-tooling-adoption.json','ROOT-twelfth-normalization-and-application-adoption.json','two-current-tooling-SOURCE-compositions.json']:read(R/'report/data/twelfth-publication-20261101'/n)
 for n in ['ROOT-schema-tooling-adoption.json','ROOT-twelfth-normalization-and-application-adoption.json','two-current-tooling-SOURCE-compositions.json']:assert read(R/'report/data/twelfth-publication-20261101'/n)==read(F/'ROOT-schema-and-twelfth-adoption-20261101'/n)
 index=read(R/'report/data/twelfth-publication-20261101/INDEX.md').decode()
 for target in re.findall(r'\]\(([^)]+)\)',index):p=(R/'report/data/twelfth-publication-20261101'/target).resolve();guard(p);read(p)
 # Pin installed result values to accepted DATA, never recalculate science.
 c=js(P/'commands/twelfth-real-loader/stdout')['current_decisions']['scip-integer-aggregate-row']
 assert c['accepted_recommendation']=='off' and c['losses_explained'] is False and not c['full']['gained'] and not c['full']['lost']
 assert c['full']['sgm_ratio']==decision['results']['views']['full']['CSV']['ratio'] and c['affected']['sgm_ratio']==decision['results']['views']['cohort']['CSV']['ratio']
 cache=js(decision['accepted_current_cache_key']['path'])
 # Keep complete exact authority records and receipt timestamps as evidence; no rewrite of votes/flags/time/model fields.
 comp=js(F/'ROOT-schema-and-twelfth-adoption-20261101/two-current-tooling-SOURCE-compositions.json');mapping=js(comp['ROOT_mapping']['path']);refs(mapping)
 time_records={}
 def times(obj,prefix=''):
  vals={}
  if isinstance(obj,dict):
   for k,v in obj.items():
    if any(w in k.lower() for w in ['time','utc','model','verdict','created','sealed','accepted']):vals[prefix+k]=v
    if isinstance(v,(dict,list)):vals.update(times(v,prefix+k+'.'))
  elif isinstance(obj,list):
   for i,v in enumerate(obj):vals.update(times(v,prefix+str(i)+'.'))
  return vals
 for ci,x in enumerate(comp['compositions']):
  for phase in ['original_complete_review','affected_closure']:
   for typ in ['receipt','structured_review']:
    p=x[phase][typ]['path'];time_records[f'SOURCE-{ci+1}-{phase}-{typ}']=times(js(p))
 for i,x in enumerate(decision['data_reviews']):
  for phase in ['complete_original_receipt','affected_closure_receipt']:time_records[f'DATA-{i+1}-{phase}']=times(js(x[phase]['path']))
 for n in ['administrative-incidents-02.json','administrative-incidents-03.json','administrative-incidents-04.json','administrative-incidents-05.json','accidental-placeholder-dependency-readback.json','accidental-placeholder-remediation.json','accidental-placeholder-pre-removal-inventory.json','accidental-placeholder-recovery.bin','twelfth_install.py','schema_install.py','ROOT-schema-twelfth-extension-receipt.json']:
  read(P/n)
 put('provenance-results.json',{'DATA_decision_sha256':sha(read(F/'ROOT-aggregate-DATA-acceptance/ROOT-integer-aggregate-row-decision.json')),'accuracy_accepted_UTC':decision['accepted_UTC'],'reused_manifests':reused,'external_dependency_map_verified_entries':5424,'captured_copies_verified_entries':396,'affected_old_labels_verified':len(custody['affected_labels']),'SOURCE_compositions_exact':comp,'ROOT_identical_finding_mapping_exact':mapping,'DATA_composition_exact':decision,'original_review_time_fields_exact':time_records,'historical_observed_main_not_current_claim':True,'source_programs_read_as_data_only':True,'parent_strict_permission_compliance_claim':False})
except Exception as e:put('provenance-01-failure.json',{'error':str(e),'traceback':traceback.format_exc()});raise
finally:finish('provenance-01')
