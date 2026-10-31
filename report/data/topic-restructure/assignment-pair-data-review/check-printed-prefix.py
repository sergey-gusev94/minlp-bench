#!/usr/bin/env python3
"""Review saved assignment-pair report records/printed data; no raw/stat replay."""
import argparse,collections,csv,hashlib,io,json,subprocess
from pathlib import Path
ANCHOR='700c3f0932715a679b70c7e40a8dae02729b47de'
ROOTS={'discopt':'3cb974fcfca3c739cba5b460dbb5d547e6fa266e44c9c2cebd09a734101127cb','scip':'a9bfab1d9477142bfe81b04ebbcd002e1c07965133ffdf5a140bc3969c7fa413'}
E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-assignment')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('repo',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();w=a.repo.resolve();hashes={}
 def rd(p):
  q=Path(p);b=(q if q.is_absolute() else w/q).read_bytes();hashes[str(p)]=hashlib.sha256(b).hexdigest();return b
 def js(p):return json.loads(rd(p))
 def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+p],cwd=w)
 prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));m=js('report/data/campaign-decisions/measured-decisions.json');assert len(prior)==25 and len(m)==27 and m[:-2]==prior
 oldledger=old('report/decisions.csv');ledger=rd('report/decisions.csv');assert ledger.startswith(oldledger);priorrows=list(csv.DictReader(io.StringIO(oldledger.decode())));rows=list(csv.DictReader(io.StringIO(ledger.decode())));assert len(priorrows)==31 and len(rows)==33 and rows[:-2]==priorrows
 perf=[r for r in rows if r['kind']=='feature' and r['outcome'] in ['on','off']];scope=[r for r in rows if r['kind']=='feature' and r['outcome'] not in ['on','off']];assert len(perf)==28 and len(scope)==1 and scope[0]['name']=='functional-repair' and scope[0]['outcome']=='not-merged'
 latest={(r['solver'],r['name']):r for r in perf};assert len(latest)==27
 t=js('report/data/campaign-execution/topic-map.json');docs={f['id']:r['document'] for r in t['topics'] for f in r['features']};active=[x for x in m if docs[x['feature']]=='main'];archived=[x for x in m if docs[x['feature']]=='heuristics'];assert len(active)==26 and len(archived)==1 and archived[0]['feature']=='discopt-functional-repair'
 assert collections.Counter(x['accepted_recommendation'] for x in active)=={'on':16,'off':10};assert collections.Counter(x['accepted_recommendation'] for x in m)=={'on':16,'off':11}
 for x in m:
  sol=x.get('solver',x['feature'].split('-',1)[0]);r=latest[(sol,x['feature'].removeprefix(sol+'-'))];assert r['commit']==x['candidate'] and r['baseline']==x['baseline'] and r['outcome']==x['accepted_recommendation'] and r['runs'].split()==x.get('runs',[x['run']]);assert x['merged'] is False and x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
 checks=[]
 for sol in ['discopt','scip']:
  f=sol+'-assignment-flow';x=next(x for x in m if x['feature']==f);r=js(x['root_receipt']);assert hashes[x['root_receipt']]==x['root_receipt_sha256']==ROOTS[sol]
  assert x['accepted_recommendation']==r['accepted_recommendation']=='off' and x['numerical_default']==r['numerical_default']=='off' and x['judgment_override'] is False
  assert x['candidate']==r['candidate'] and x['run']==r['run'] and x['runs']==[str(z) for z in r['used_runs']]==[x['run']] and x['feature_runs']==[x['run']] and x['diagnostic_runs']==[] and set(x['used_run_roles'])=={x['run']}
  an=js('report/features/generated/'+f+'/analysis.json');run=js(x['artifacts']+'/run.json');noise=js(an['self_comparison_directory']+'/run.json')
  assert run['set']=='full' and run['time_limit']==60 and run['workers']==noise['workers']==48 and run['cpus']==noise['cpus']==list(range(48))
  assert run['bench_commit']=='e8843128c3c362e74ff9658ec190a2cfb4e2a9da' and run['results_recipe']==noise['results_recipe'] and all(run[k]==noise[k] for k in ['host','memory_mb'])
  assert run['arms']==an['arms'] and run['arms']['base']['opts']=={} and noise['arms']['base']['opts']==noise['arms']['cand']['opts']=={} and run['arms']['base']['sha']==noise['arms']['base']['sha']==noise['arms']['cand']['sha']==x['baseline']
  assert run['arms']['cand']['sha']==x['candidate'] and run['arms']['cand']['opts']==x['candidate_options']==({'DISCOPT_ASSIGNMENT_FLOW':'1'} if sol=='discopt' else {'presolving/assignmentflow/enabled':'TRUE'})
  assert 'historical_noise_reference' not in an
  for k,v in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[k]==an[v]
  for v in ['affected','self_comparison_affected']:
   assert an[v]['instances']==an[v]['both_finished']==0 and an[v]['sgm']==an[v]['both_finished_sgm']=={'base':None,'cand':None} and an[v]['sgm_ratio'] is None and an[v]['both_finished_sgm_ratio'] is None
  assert x['affected_aggregate_meaningful'] is False and Path(an['affected_declaration']).read_text().strip()=='' and r['affected']['full_ratio']['ratio'] is None and r['noise_affected']['ratio'] is None
  assert x['full']['sgm_ratio']==r['full']['full_ratio']['ratio'] and x['full']['both_finished_sgm_ratio']==r['full']['common_ratio']['ratio']
  if sol=='discopt':assert x['paired_limit_quality']==r['paired_limit_quality']
  else:
   q=r['paired_limit_quality'];summary=q['summary'];assert all(x['paired_limit_quality'][k]==v for k,v in summary.items())
   for kind in ['incumbent','bound']:
    expected=[z for z in q['all_rows'].values() if z[kind+'_change']=='worse'];actual=x['paired_limit_quality']['adverse_'+kind+'_rows'];assert actual==expected
   union=set(z['instance'] for kind in ['incumbent','bound'] for z in x['paired_limit_quality']['adverse_'+kind+'_rows']);assert len(union)==x['paired_limit_quality']['all_adverse_union_count']==102
  result=rd('report/results/'+f+'.tex').decode();prov=rd('report/provenance/'+f+'.tex').decode();rd('report/features/generated/'+f+'/quality.tex');rd('report/features/generated/'+f+'/summary.tex')
  assert r'Recommendation \texttt{off}, agreeing with the numerical default' in result and x['candidate'] in result and x['run'] in result
  assert '\\emph{not applicable}' in result and ('no affected-instance table' in result.lower() or 'without an affected-instance table' in result.lower())
  current=prov.split('\\subsection{Current measured assessment: '+x['run']+'}',1)[1];assert 'final recommendation is OFF' in current and 'earlier pinned 48-worker' in current and 'features/generated/'+f+'/quality' in current
  for directory in ['report/provenance','report/results','report/topics']:
   assert all('features/generated/'+f+'/affected' not in p.read_text() for p in (w/directory).rglob('*.tex'))
  checks.append({'feature':f,'primary_run':x['run'],'candidate':x['candidate'],'root_sha256':ROOTS[sol],'accepted_recommendation':'off','numerical_default':'off','used_runs':x['runs'],'workers':48,'cpus':list(range(48)),'bench_commit':run['bench_commit'],'strict_comparison_profile_matches':True,'historical_noise_flag_needed':False,'affected_instances':0,'affected_and_noise_means':None})
 # Preserve all immutable history and additive correction by their exact hashes.
 base='report/data/discopt-assignment-flow/local/decision-evidence/';bindings={'decision-investigation/facts.md':'e8810400142cda9f53bf5630d005dc59680a2a7e5b83b76c4fdbb4893af93113','decision-investigation/evidence-index.json':'f98db6a0ab5d6a51ed9710ae80ba38cf46e875ae8b4bf0274db4e3c12c751389','decision-root-independent.json':ROOTS['discopt'],'decision-investigation/facts-prose-correction-v2.md':'43b068bf4148653ade360908622da360f68b55a072bdad84ff09c3d10484fc5d','decision-investigation/facts-prose-correction-v2.json':'8153decd35b49691bb15b158e5e1aedebf5034c7cc48b5fb01a5d755b57e2b5a','decision-root-prose-addendum.json':'419b540aa1386719c736305bc79e5e1ebf12972f03a54cf709e6205b4b9be163'}
 for f,h in bindings.items():assert hashlib.sha256(rd(base+f)).hexdigest()==h
 correction=js(base+'decision-investigation/facts-prose-correction-v2.json');assert correction['cases']['waterund32']['candidate_bound']==0.0 and correction['cases']['gams02']['candidate_bound'] is None
 csvrows={r['instance']:r for r in csv.DictReader(io.StringIO(rd('report/data/discopt-assignment-flow/40604050344/instances.csv').decode()))};assert float(csvrows['waterund32']['cand_bound'])==0.0 and csvrows['gams02']['cand_bound']==''
 prov=rd('report/provenance/discopt-assignment-flow.tex').decode();assert 'actual finite bound change from 233.7149918855948 to zero' in prov and '\\path{gams02} is the disappearing bound' in prov
 topic=rd('report/topics/assignment-flow.tex').decode();discussion=rd('report/topics/discussion/assignment-flow.tex').decode();assert all('\\input{results/'+s+'-assignment-flow}' in topic for s in ['discopt','scip']) and '\\input{topics/discussion/assignment-flow}' in topic
 assert 'Both final measured recommendations are OFF' in discussion and 'deliberately empty' in discussion and 'not prove whole-run' in discussion
 record=js(str(E/'final-pair-reconciliation.json'));assert record['status'].startswith('PASS')
 q=js(str(E/'quality-table-review.json'));assert q['status'].upper()=='PASS'
 assert q['blocking_findings']==[] and q['all_161_rows_and_966_cells_match'] is True and q['total_printed_rows']==161 and q['total_verified_cells']==966
 for review in q['solvers'].values():
  for path,h in review['inputs_sha256'].items():assert hashlib.sha256(rd(path)).hexdigest()==h
 out={'status':'PASS','scope':'Focused printed/source-identity/root/profile/default/empty-cohort/master-ledger conservation and additive erratum review only. Existing62savedCSV/root checks and assigned raw audits reused; no raw/class/stat replay, source/math review, tests/solver runs, PDF/build or final metadata certification.','comparison_commit':ANCHOR,'old_master_records_unchanged':25,'old_ledger_rows_unchanged':31,'old_ledger_byte_prefix_sha256':hashlib.sha256(oldledger).hexdigest(),'master_records':27,'master_on':16,'master_off':11,'active_main_records':26,'active_main_on':16,'active_main_off':10,'archived_performance_records':1,'total_ledger_rows':33,'performance_events':28,'separate_scope_events':1,'new_records':checks,'adverse_list_rows':161,'adverse_distinct_instances':[57,102],'printed_cells_including_names':966,'quality_receipt_sha256':hashes[str(E/'quality-table-review.json')],'saved_record_reconciliation_sha256':hashes[str(E/'final-pair-reconciliation.json')],'immutable_Discopt_history_and_additive_correction_verified':bindings,'finite_zero_not_missing_bound':'waterund32 finite0; gams02 missing. Old facts/root/index preserved and superseded only by additive prose correction; all numeric counts/metrics/verdict unchanged.','input_sha256':hashes};a.output.write_text(json.dumps(out,indent=2)+'\n');print('PASS:25old records/31row byteprefix;27master/26main16ON10OFF;161printedrows;emptycohortsN_A/noemptytable;strictold48profile;immutableerratum preserved.')
if __name__=='__main__':main()
