"""Reconcile immutable author and independent numerical records additively."""
from pathlib import Path
import json,hashlib
H=Path(__file__).resolve().parent;R=Path('/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/independent-root-metrics-40957509506')
A=json.loads((H/'audit-data.json').read_text());M=json.loads((R/'root-metrics-prejudgment-v1.json').read_text());Q=json.loads((R/'root-paired-limit-quality-v1.json').read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(R/'root-metrics-prejudgment-v1.json')=='57fb14112d1058b517dbbc6aa9d76f77439a33a1f63703ea31fb1eec5890d016'
assert sha(R/'root-paired-limit-quality-v1.json')=='28d7fe3053463e4cc96645c7c4553a377f1e710f0becda86728ef20edb1a914b'
summary_max=0.
def same(x,y):
 global summary_max
 if isinstance(x,dict):
  assert isinstance(y,dict) and set(x)==set(y)
  for k in x:same(x[k],y[k])
 elif isinstance(x,list):
  assert isinstance(y,list) and len(x)==len(y)
  for u,v in zip(x,y):same(u,v)
 elif isinstance(x,(int,float)) and not isinstance(x,bool):
  assert isinstance(y,(int,float));d=abs(x-y);assert d<1e-14;summary_max=max(summary_max,d)
 else:assert x==y
same(A['paired_limit_summary'],Q['summary'])
for ac,rc in [(A['full_CSV_crosscheck'],M['full']),(A['original_cohort_CSV_crosscheck'],M['original_cohort']['metrics'])]:
 assert ac['instances']==rc['instances'] and ac['common_finished']==rc['both_finished']
 assert abs(ac['ratio_csv']-rc['sgm_ratio'])<1e-14 and abs(ac['common_ratio_csv']-rc['both_finished_sgm_ratio'])<1e-14
 assert ac['finished']==[rc['finished'][arm] for arm in ['base','cand']]
 for cl,counts in ac['counts'].items():assert counts==[rc['counts'][arm][cl] for arm in ['base','cand']]
assert set(x['instance'] for x in A['all_adverse_rows'])==set(x['instance'] for x in Q['all_adverse_rows'])
assert {x['instance'] for x in A['actual_wall_increases_over5']}=={x['instance'] for x in M['uncapped_all_class_raw_walls']['all_increases_over5s']}
assert A['severe_actual_wall_all_classes']==M['uncapped_all_class_raw_walls']['strict_severe']==[]
maximum=0.
for x in A['all_paired_limit_rows']:
 y=Q['all_rows'][x['instance']]
 assert x['incumbent_change']==y['incumbent_change'] and x['bound_change']==y['bound_change']
 assert x['reference']==dict(zip(['objsense','primalbound','dualbound'],[y['sense'],y['reference_primal'],y['reference_dual']]))
 for arm in ['base','cand']:
  for k in ['raw_line','status','objective','bound','nodes','wall','solver_time','load_time','rc','killed','cpu','milp_concurrent_cross','discopt_version']:assert x[arm].get(k)==y['raw'][arm].get(k)
 for k in ['final_gap','primal_gap','dual_gap']:
  if x[k] is None:assert y[k] is None or all(v is None for v in y[k].values())
  else:
   for i,arm in enumerate(['base','cand']):
    d=abs(x[k][i]-y[k][arm]);assert d<1e-14;maximum=max(maximum,d)
for qkey,field,was,isnow in [('incumbent_disappearances','objective',True,False),('incumbent_appearances','objective',False,True),('finite_bound_disappearances','bound',True,False),('finite_bound_appearances','bound',False,True)]:
 ns=sorted(x['instance'] for x in A['all_paired_limit_rows'] if (x['base'].get(field) is not None)==was and (x['cand'].get(field) is not None)==isnow)
 assert ns==sorted(Q[qkey])
paths=[H/n for n in ['audit-data.json','data-audit-receipt-v1.json','current-process-diagnostic-disposition-v1.json','current-process-diagnostic-disposition-v2.json','origin-source-role-correction-v1.json','post-run-source-qualification-status-v1.json','facts.md','facts-v2.md','preferred-facts-role-addendum-v1.json','all-adverse.md','all-cohort-rows.md','job-contract.json']]+[R/'root-metrics-prejudgment-v1.json',R/'root-paired-limit-quality-v1.json']
out={'kind':'Additive first-afc author versus ROOT numeric reconciliation','run_id':40957509506,'candidate':A['candidate'],'result':'PASS_RECORDED_NUMERIC_CONSISTENCY_ONLY','all_paired_rows':len(A['all_paired_limit_rows']),'all_directional_adverse_names_exact':len(A['all_adverse_rows']),'all_scalar_reference_process_directions_exact':True,'max_summary_float_difference':summary_max,'max_per_gap_difference':maximum,'arithmetic_tolerance':1e-14,'full1609_and_original147_CSV_metrics_agree':True,'all_cost_and_severe_names_agree':True,'all_incumbent_and_finite_bound_availability_changes_agree':True,'initial_mechanical_UNRESOLVED_and_unknown_process_risk_preserved':True,'source_qualification_withdrawn_and_no_current_afc_recommendation':True,'inputs':{str(p):sha(p) for p in paths}}
p=H/'root-data-crosscheck.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n')
p2=H/'predecision-binding.json';assert not p2.exists();p2.write_text(json.dumps({'kind':'Immutable first-afc DATA and separate source-status binding','run_id':40957509506,'recorded_DATA_consistency':'PASS','source_qualification':'WITHDRAWN_NOT_APPROVED','no_current_afc_recommendation':True,'no_source_fix_repeat_or_release_action_by_this_audit':True,'inputs':{str(p):sha(p) for p in paths+[H/'root-data-crosscheck.json']}},indent=2)+'\n')
print('cross',sha(p),'maxgap',maximum,'binding',sha(p2))
