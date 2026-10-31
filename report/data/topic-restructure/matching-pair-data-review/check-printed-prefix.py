#!/usr/bin/env python3
"""Check saved matching-pair data views and prefix preservation, not raw/stats."""
import argparse,collections,csv,hashlib,io,json,subprocess
from pathlib import Path
ANCHOR='c351b48d6e80f32e4298c3f10f178f8923212455'
ROOTS={'discopt':'b80c6f7fe33e52e0f7dd8fc88329c1bf6afbec3d65c642844e23650028a3ba2b','scip':'87d390866f77f54260c8774a963121a3c631e8216dc1ad77177704e17ec70ae1'}
E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-matching')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('repo',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();w=a.repo.resolve();hashes={}
 def rd(p):
  q=Path(p);b=(q if q.is_absolute() else w/q).read_bytes();hashes[str(p)]=hashlib.sha256(b).hexdigest();return b
 def js(p):return json.loads(rd(p))
 def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+p],cwd=w)
 prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));m=js('report/data/campaign-decisions/measured-decisions.json');assert len(prior)==23 and len(m)==25 and m[:-2]==prior
 oldledger=old('report/decisions.csv');ledger=rd('report/decisions.csv');assert ledger.startswith(oldledger);oldrows=list(csv.DictReader(io.StringIO(oldledger.decode())));rows=list(csv.DictReader(io.StringIO(ledger.decode())));assert len(oldrows)==29 and len(rows)==31 and rows[:-2]==oldrows
 perf=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']];scope=[r for r in rows if r['kind']=='feature' and r['outcome'] not in ['on','off']];assert len(perf)==26 and len(scope)==1 and scope[0]['name']=='functional-repair' and scope[0]['outcome']=='not-merged'
 latest={(r['solver'],r['name']):r for r in perf};assert len(latest)==25
 t=js('report/data/campaign-execution/topic-map.json');docs={f['id']:r['document'] for r in t['topics'] for f in r['features']};active=[x for x in m if docs[x['feature']]=='main'];archived=[x for x in m if docs[x['feature']]=='heuristics'];assert len(active)==24 and len(archived)==1 and archived[0]['feature']=='discopt-functional-repair'
 assert collections.Counter(x['accepted_recommendation'] for x in active)=={'on':16,'off':8};assert collections.Counter(x['accepted_recommendation'] for x in m)=={'on':16,'off':9}
 for x in m:
  solver=x.get('solver',x['feature'].split('-',1)[0]);r=latest[(solver,x['feature'].removeprefix(solver+'-'))]
  assert r['commit']==x['candidate'] and r['baseline']==x['baseline'] and r['outcome']==x['accepted_recommendation'] and r['runs'].split()==x.get('runs',[x['run']])
  assert x['merged'] is False and x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
 checks=[]
 for solver in ['discopt','scip']:
  feature=solver+'-matching-certificate';x=next(z for z in m if z['feature']==feature);root=js(x['root_receipt']);assert hashes[x['root_receipt']]==x['root_receipt_sha256']==ROOTS[solver]
  assert x['accepted_recommendation']==root['accepted_recommendation']=='off' and x['numerical_default']==root['numerical_default']=='off' and x['judgment_override'] is False
  assert x['candidate']==root['candidate'] and x['run']==root['run'] and x['runs']==[str(z) for z in root['used_runs']]==[x['run']]
  assert x['feature_runs']==[x['run']] and x['diagnostic_runs']==[] and set(x['used_run_roles'])=={x['run']}
  analysis=js('report/features/generated/'+feature+'/analysis.json');run=js(x['artifacts']+'/run.json');assert analysis['arms']==run['arms']
  assert run['set']=='full' and run['time_limit']==60 and run['workers']==48 and run['arms']['base']['opts']=={}
  assert run['arms']['base']['sha']==x['baseline'] and run['arms']['cand']['sha']==x['candidate'] and run['arms']['cand']['opts']==x['candidate_options']==({'DISCOPT_MATCHING_CERTIFICATE':'1'} if solver=='discopt' else {'presolving/matchingcert/enabled':'TRUE'})
  for k,v in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[k]==analysis[v]
  for view in ['full','affected']:
   assert x[view]['instances']==root[view]['n'] and x[view]['sgm_ratio']==root[view]['full_ratio']['ratio'] and x[view]['both_finished_sgm_ratio']==root[view]['common_ratio']['ratio']
  assert x['paired_limit_quality']==root['paired_limit_quality'] and x['source_opportunity_assessment']==root['source_opportunity_assessment']
  quality=rd('report/features/generated/'+feature+'/quality.tex').decode();result=rd('report/results/'+feature+'.tex').decode();prov=rd('report/provenance/'+feature+'.tex').decode();rd('report/features/generated/'+feature+'/affected.tex')
  assert x['candidate'] in result and x['run'] in result and r'Recommendation \texttt{off}, agreeing with the numerical default' in result
  assert 'eight significant digits' in quality and 'causes' in quality
  current=prov.split('\\subsection{Current measured assessment: '+x['run']+'}',1)[1];assert 'final recommendation is OFF' in current and 'features/generated/'+feature+'/quality' in current and 'features/generated/'+feature+'/affected' in current
  if solver=='discopt':
   assert x['full']['lost']==['smallinvDAXr5b100-110'] and x['full']['borderline_flips']==[] and [z['instance'] for z in x['full']['large_slowdowns']]==['m7_ar5_1']
   assert 'not a borderline flip' in result and 'There is no separate-execution Discopt baseline control' in result
   assert x['limits']['incumbent_change']['worse']==10 and x['limits']['bound_change']['worse']==54 and root['paired_limit_quality']['all_adverse_union_count']==62
  else:
   assert x['full']['lost']==['crudeoil_lee2_09'] and x['full']['borderline_flips']==['crudeoil_lee2_09'] and x['full']['large_slowdowns']==[]
   assert '124' in result and "145-node record is distinct" in result and 'zero overhead' in result
   assert x['limits']['incumbent_change']['worse']==4 and x['limits']['bound_change']['worse']==90 and root['paired_limit_quality']['all_adverse_union_count']==94
   assert '40555497107' not in x['used_run_roles'];assert x['diagnostic_context']['run']=='40555497107' or x['diagnostic_context']['run']==40555497107
  checks.append({'feature':feature,'primary_run':x['run'],'candidate':x['candidate'],'root_sha256':ROOTS[solver],'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,'used_runs':x['runs'],'adverse_incumbents':x['limits']['incumbent_change']['worse'],'adverse_bounds':x['limits']['bound_change']['worse'],'adverse_union':root['paired_limit_quality']['all_adverse_union_count']})
 topic=rd('report/topics/matching-certificate.tex').decode();discussion=rd('report/topics/discussion/matching-certificate.tex').decode()
 assert r'\input{results/discopt-matching-certificate}' in topic and r'\input{results/scip-matching-certificate}' in topic and r'\input{topics/discussion/matching-certificate}' in topic
 assert 'Both implementations are recommended OFF.' in discussion and 'no pooled or combined-feature performance result' in discussion
 saved=js(str(E/'saved-record-reconciliation.json'));assert saved['status']=='PASS'
 q=js(str(E/'quality-table-review.json'))
 for sol,expected in [('discopt',(10,54,62)),('scip',(4,90,94))]:
  review=q['solvers'][sol];assert review['errors']==[] and review['narrative_counts_and_six_mean_gaps_match_final_root'] is True
  assert review['adverse_union_count']==review['root_union_count']==expected[2]
  for table,count in [('incumbent',expected[0]),('bound',expected[1])]:assert review['table_checks'][table]['rows']==count and review['table_checks'][table]['membership_order_names_sense_and_csv_8sig_fields_exact'] is True
  path='report/features/generated/'+sol+'-matching-certificate/quality.tex';assert hashes[path]==review['quality_tex_sha256']
 out={'status':'PASS','scope':'Focused saved quality-table/root/source-identity/run/default/master/ledger review. Existing decision17 saved CSV/tool/root reconciliation and assigned raw audits reused. No new all-record raw or statistic calculation, code/source proof review, tests/solves, PDF/build or final metadata certification.','comparison_commit':ANCHOR,'old_master_records_unchanged':23,'old_ledger_rows_unchanged':29,'old_ledger_byte_prefix_sha256':hashlib.sha256(oldledger).hexdigest(),'master_records':25,'master_on':16,'master_off':9,'main_active_records':24,'main_on':16,'main_off':8,'archived_performance_records':1,'total_ledger_rows':31,'performance_events':26,'separate_scope_events':1,'new_events':checks,'all158_adverse_rows_and948_name_sense_reference_value_cells_match':True,'quality_list_union_counts':[62,94],'display_policy':'Eight significant digits with exact CSV retained. No cohort-marker convention is claimed; the one adverse cohort bound per solver is explicitly discussed in current results.','native_control_role_clarity_fixed':'40555497107 is separate diagnostic_context, not in root-used runlist/used_run_roles or an official arm.','quality_table_receipt_sha256':hashes[str(E/'quality-table-review.json')],'saved_record_reconciliation_sha256':hashes[str(E/'saved-record-reconciliation.json')],'input_sha256':hashes};a.output.write_text(json.dumps(out,indent=2)+'\n');print('PASS:23old records/29-row byteprefix conserved;25master/24main16ON8OFF;roots/defaults/identities valid;158qualityrows delegatedPASS.')
if __name__=='__main__':main()
