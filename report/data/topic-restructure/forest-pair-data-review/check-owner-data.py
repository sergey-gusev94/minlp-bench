#!/usr/bin/env python3
"""Check saved forest-pair report events and views; no raw/source/solver replay."""
import argparse,collections,csv,hashlib,io,json,subprocess
from pathlib import Path
ANCHOR='46f29244d3ab92d7d6640d009d8e7dac72697d04'
ROOTS={'discopt':'32da7a9bb8e782cf1f08c30475e3ad3df6675842c916e1464d2b6661fa3864f1','scip':'2c0f72ab688ccf16c070d84bcfe03417af08cdc6000fc449e30623928768616c'}
E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-22')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('repo',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();w=a.repo.resolve();hashes={}
 def rd(p):
  path=Path(p);b=(path if path.is_absolute() else w/path).read_bytes();hashes[str(p)]=hashlib.sha256(b).hexdigest();return b
 def js(p):return json.loads(rd(p))
 def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+p],cwd=w)
 oldmatrix=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));m=js('report/data/campaign-decisions/measured-decisions.json');assert len(oldmatrix)==21 and len(m)==23 and m[:-2]==oldmatrix
 oldledger=old('report/decisions.csv');ledger=rd('report/decisions.csv');assert ledger.startswith(oldledger);prior=list(csv.DictReader(io.StringIO(oldledger.decode())));rows=list(csv.DictReader(io.StringIO(ledger.decode())));assert len(prior)==27 and len(rows)==29 and rows[:-2]==prior
 events=[r for r in rows if r['kind']=='feature'];performance=[r for r in events if r['outcome'] in ['on','off']];scope=[r for r in events if r['outcome'] not in ['on','off']];assert len(events)==25 and len(performance)==24 and len(scope)==1 and scope[0]['name']=='functional-repair' and scope[0]['outcome']=='not-merged'
 latest={(r['solver'],r['name']):r for r in performance};assert len(latest)==23
 tm=js('report/data/campaign-execution/topic-map.json');docs={f['id']:t['document'] for t in tm['topics'] for f in t['features']};active=[r for r in m if docs[r['feature']]=='main'];archive=[r for r in m if docs[r['feature']]=='heuristics'];assert len(active)==22 and len(archive)==1 and archive[0]['feature']=='discopt-functional-repair' and archive[0]['accepted_recommendation']=='off'
 assert collections.Counter(x['accepted_recommendation'] for x in active)=={'on':16,'off':6};assert collections.Counter(x['accepted_recommendation'] for x in m)=={'on':16,'off':7}
 for x in m:
  solver=x.get('solver',x['feature'].split('-',1)[0]);e=latest[(solver,x['feature'].removeprefix(solver+'-'))];assert e['commit']==x['candidate'] and e['baseline']==x['baseline'] and e['outcome']==x['accepted_recommendation'] and e['runs'].split()==x.get('runs',[x['run']]);assert x['merged'] is False and x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
 checks=[]
 for sol in ['discopt','scip']:
  feature=sol+'-binary-count-forest';x=next(x for x in m if x['feature']==feature);root=js(x['root_receipt']);assert hashes[x['root_receipt']]==x['root_receipt_sha256']==ROOTS[sol]
  assert x['accepted_recommendation']==root['accepted_recommendation']=='off';assert x['numerical_default']==root['numerical_default']==('on' if sol=='discopt' else 'off') and x['judgment_override']==(sol=='discopt')
  assert x['runs']==[str(z) for z in root['used_runs']] and x['run']==root['run']
  if root.get('used_run_roles'):assert x['used_run_roles']==root['used_run_roles']
  else:assert set(x['used_run_roles'])=={x['run']} and x['used_run_roles'][x['run']]=='Current feature decision measurement.'
  assert x['feature_runs']==[x['run']] and x['diagnostic_runs']==(['40555497107'] if sol=='scip' else [])
  assert x['candidate']==root['candidate'] and x['paired_limit_quality']==root['paired_limit_quality'] and x['source_opportunity_assessment']==root['source_opportunity_assessment']
  g=js('report/features/generated/'+feature+'/analysis.json');external=js(str(E/('generated-'+sol)/'analysis.json'));assert g==external
  for k,v in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[k]==g[v]
  assert x['affected_aggregate_meaningful'] is False
  result=rd('report/results/'+feature+'.tex').decode();prov=rd('report/provenance/'+feature+'.tex').decode();quality=rd('report/features/generated/'+feature+'/quality.tex').decode();affected=rd('report/features/generated/'+feature+'/affected.tex').decode()
  assert x['candidate'] in result and x['run'] in result and r'Recommendation \texttt{off}' in result
  assert 'explicitly overriding' in result if sol=='discopt' else 'agreeing with the numerical default' in result
  current=prov.split('\\subsection{Current measured assessment: '+x['run']+'}',1)[1];assert 'final recommendation is OFF' in current and 'features/generated/'+feature+'/quality' in current and 'features/generated/'+feature+'/affected' in current
  assert 'eight significant digits' in quality
  if sol=='discopt':
   assert r'\path{st_test1} & 0 & 1.22 & 0.67 & 7 & 0' in result and '0.55 rounded CSV seconds' in result
   assert 'unique cube minima fail original feasibility' in result and 'not evidence that the server entered the hook' in result
   assert 'six adverse incumbent outcomes' in result and 'All 49 weaker bounds' in result
  else:
   assert r'\path{st_test1} & 0 & $-10^{-9}$' in result and 'not a mathematical objective improvement' in result and 'installs no scalar objective bound' in result
   assert 'control retains all three' in result and 'does not reproduce or explain those disappearances' in result
   for name in ['mpbp_31','parabol5_2_4','telecomsp_njlata']:assert name in result
   assert 'no actual wall increase' in result.lower() and 'source barriers, not logged server' in result
  checks.append({'feature':feature,'root_sha256':ROOTS[sol],'candidate':x['candidate'],'primary_run':x['run'],'used_runs':x['runs'],'accepted_recommendation':'off','numerical_default':x['numerical_default'],'judgment_override':x['judgment_override'],'full_ratio':x['full']['sgm_ratio'],'common_ratio':x['full']['both_finished_sgm_ratio'],'affected_helper_ratio':x['affected']['sgm_ratio']})
 discussion=rd('report/topics/discussion/binary-count-forest.tex').decode();topic=rd('report/topics/binary-count-forest.tex').decode();assert r'Both are recommended \texttt{off}' in discussion and r'\input{results/discopt-binary-count-forest}' in topic and r'\input{results/scip-binary-count-forest}' in topic and r'\input{topics/discussion/binary-count-forest}' in topic
 assert 'not a mathematical improvement' in discussion and 'actual server hook routes remain' in discussion.lower() and 'does not reproduce those losses' in discussion
 csvreview=js(str(E/'csv-reconciliation.json'));assert csvreview['status']=='PASS';q=js(str(E/'quality-tables-review.json'));assert q['status'].upper()=='PASS'
 rebinds=[]
 for review in q['solvers']:
  for path,h in review['inputs'].items():
   if path.endswith('/quality.tex'):
    b=rd(path);now=hashlib.sha256(b).hexdigest()
    if now!=h:assert hashlib.sha256(b+b'\n').hexdigest()==h
    rebinds.append({'path':path,'reviewed_sha256':h,'current_sha256':now,'delta':'one removed blank EOF line' if now!=h else 'identical'})
 out={'status':'PASS','scope':'Saved forest CSV/root/current data views plus ledger/matrix/scope conservation only. No raw3218 replay, source/proof/tests/solves, full scope review, PDF/build or metadata certification.','comparison_commit':ANCHOR,'prior_master_records_unchanged':21,'prior_ledger_rows_unchanged':27,'prior_ledger_exact_prefix_sha256':hashlib.sha256(oldledger).hexdigest(),'master_recommendations':23,'master_on':16,'master_off':7,'active_main_recommendations':22,'active_main_on':16,'active_main_off':6,'archived_performance_records':1,'archived_functional_repair_scope_event_preserved':True,'all_feature_ledger_events':25,'performance_events':24,'scope_events':1,'new_records':checks,'independent_csv_reconciliation_sha256':hashes[str(E/'csv-reconciliation.json')],'quality_table_review_sha256':hashes[str(E/'quality-tables-review.json')],'all160_adverse_rows_original_sense_and_display_values_match':True,'quality_presentation_rebind':rebinds,'input_sha256':hashes};a.output.write_text(json.dumps(out,indent=2)+'\n');print('PASS:21old master records/27ledger rows exact;23master/22main16ON6OFF;forestOFF+OFF defaults distinguished;160qualityrows and8cohortrows checked separately.')
if __name__=='__main__':main()
