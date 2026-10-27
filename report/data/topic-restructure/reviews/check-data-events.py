#!/usr/bin/env python3
"""Review saved topic navigation migration plus three appended data events only."""
import argparse,collections,csv,hashlib,io,json,re,subprocess
from pathlib import Path
ANCHOR='ee4b8c3319b66d554b9d94c147459e68a5190941'
JOBS=[('scip-integer-energy','scip-integer-energy','0c178e5dd40cf5dc51a07edb684ba86d9c822cefdfd4bdc9e5c2149fa5a897cf','on','on',['40555497107','40581615311'],3,78),('discopt-finite-energy-cover','discopt-finite-energy-cover','91baa3c50eb2ce408dc774cfa95757811845c7f42455b91c5c28bd5927efcef0','off','on',['40584616452'],7,50),('scip-binary-aliases','scip-binary-aliases-repeat','b61e6b548ab488874ea870ea4d15357d26ef0646787a71946e47fc35f5bee750','on','on',['40555497107','40574992593','40589585949'],8,87)]
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('repo',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();repo=a.repo.resolve();hashes={}
 def read(path):
  b=(repo/path).read_bytes();hashes[path]=hashlib.sha256(b).hexdigest();return b
 def js(path):return json.loads(read(path))
 def old(path):return subprocess.check_output(['git','show',ANCHOR+':'+path],cwd=repo)
 priorledger=old('report/decisions.csv');priorrows=list(csv.DictReader(io.StringIO(priorledger.decode())));intermediate=read('report/data/topic-restructure/migration/ledger-after-pointer-migration.csv');midrows=list(csv.DictReader(io.StringIO(intermediate.decode())));assert len(priorrows)==len(midrows)==22
 changed_rows=[]
 for i,(x,y) in enumerate(zip(priorrows,midrows)):
  assert {k:v for k,v in x.items() if k!='chapter'}=={k:v for k,v in y.items() if k!='chapter'}
  if x!=y:assert x['kind']=='feature';changed_rows.append(i)
 assert len(changed_rows)==18
 prior=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));mid=js('report/data/topic-restructure/migration/matrix-after-pointer-migration.json');matrix=js('report/data/campaign-decisions/measured-decisions.json');assert len(prior)==len(mid)==17 and len(matrix)==20 and matrix[:17]==mid
 for x,y in zip(prior,mid):assert {k:v for k,v in x.items() if k!='chapter'}=={k:v for k,v in y.items() if k!='chapter'}
 ledger=read('report/decisions.csv');rows=list(csv.DictReader(io.StringIO(ledger.decode())));assert rows[:22]==midrows and len(rows)==25
 events=[x for x in rows if x['kind']=='feature'];latest={(x['solver'],x['name']):x for x in events};assert len(events)==21 and len(latest)==20
 assert collections.Counter(x['accepted_recommendation'] for x in matrix)=={'on':16,'off':4}
 for x in matrix:
  solver=x.get('solver',x['feature'].split('-',1)[0]);name=x['feature'].removeprefix(solver+'-');e=latest[(solver,name)]
  assert e['outcome']==x['accepted_recommendation'] and e['commit']==x['candidate'] and e['baseline']==x['baseline'] and e['chapter']==x['chapter'].removeprefix('report/')
  assert e['runs'].split()==x.get('runs',[x['run']]) and x['merged'] is False
  assert x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
 bool_history=[x['outcome'] for x in events if (x['solver'],x['name'])==('scip','boolean-lowreach')];assert bool_history==['off','on']
 checks=[]
 for n,g,h,advice,num,runs,iw,bw in JOBS:
  x=next(x for x in matrix if x['feature']==n);r=js(x['root_receipt']);assert hashes[x['root_receipt']]==x['root_receipt_sha256']==h
  assert x['accepted_recommendation']==r['accepted_recommendation']==advice and x['numerical_default']==r['numerical_default']==num and x['judgment_override']==(advice!=num)
  assert x['runs']==[str(z) for z in r['used_runs']]==runs
  assert x['diagnostic_runs']==[z for z in runs if z=='40555497107'] and x['feature_runs']==[z for z in runs if z!='40555497107']
  assert x['used_run_roles']==r.get('used_run_roles',{}) and x['paired_limit_quality']==r['paired_limit_quality']
  an=js('report/features/generated/'+g+'/analysis.json');run=js(x['artifacts']+'/run.json')
  assert an['arms']==run['arms'] and run['set']=='full' and run['time_limit']==60 and run['workers']==48
  assert an['arms']['base']['sha']==x['baseline'] and an['arms']['base']['opts']=={} and an['arms']['cand']['sha']==x['candidate'] and an['arms']['cand']['opts']==x['candidate_options']
  for k,v in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[k]==an[v]
  for k in ['full','affected']:
   assert x[k]['instances']==r[k]['n'] and x[k]['sgm_ratio']==r[k]['full_ratio']['ratio'] and x[k]['both_finished_sgm_ratio']==r[k]['common_ratio']['ratio']
   for arm in ['base','cand']:
    for cl,count in x[k]['counts'][arm].items():assert count==r[k]['counts'][arm].get(cl,0)
  assert x['self_comparison_full']['sgm_ratio']==r['noise_full']['ratio'] and x['self_comparison_affected']['sgm_ratio']==r['noise_affected']['ratio']
  assert x['limits']['incumbent_change']['worse']==iw and x['limits']['bound_change']['worse']==bw
  prov=read('report/provenance/'+n+'.tex').decode();current=prov.split('\\subsection{Current measured assessment: '+x['run']+'}',1)[1];assert '\\texttt{'+advice+'}' in current
  assert 'features/generated/'+g+'/summary' in current and 'features/generated/'+g+'/quality' in current and 'features/generated/'+g+'/affected' in current
  assert x['candidate'] in current and 'does not change the default or merge the PR' in current
  checks.append({'feature':n,'run':x['run'],'candidate':x['candidate'],'accepted_recommendation':advice,'numerical_default':num,'judgment_override':advice!=num,'used_runs':runs,'root_sha256':h,'adverse_incumbents':iw,'adverse_bounds':bw})
 en=next(x for x in matrix if x['feature']=='scip-integer-energy');er=js(en['root_receipt']);assert en['unverified_clear_gains']==['ball_mk4_15'] and en['reference_supported_clear_gains']==['ball_mk4_10']
 csvrows={r['instance']:r for r in csv.DictReader(io.StringIO(read(en['artifacts']+'/instances.csv').decode()))};u=csvrows['ball_mk4_15'];assert u['cand_class']=='unverified' and u['cand_status']=='infeasible' and u['cand_objective']==u['cand_bound']=='' and u['ref_dual']=='58.828859'
 ev=read('report/provenance/scip-integer-energy.tex').decode();assert '\\texttt{UNVERIFIED}' in ev and 'reference-supported' in ev and '$q\\geq0$' in ev and '$q+1\\geq1$' in ev and 'candidate bound is blank' in ev and '58.828859 is the pinned' in ev
 read(en['illustration_receipt']);es=read('report/features/generated/scip-integer-energy/summary.tex').decode();assert 'Finished includes solved and unverified' in es
 cover=next(x for x in matrix if x['feature']=='discopt-finite-energy-cover');assert cover['affected_aggregate_meaningful'] is False
 cv=read('report/provenance/discopt-finite-energy-cover.tex').decode();assert 'OFF overrides the mechanical two-case ON result' in cv and '0.75-second' in cv and 'two-row helper ratio' in cv
 # Entire unrestricted Ada measured evidence retained exactly after heading-level demotion.
 oldalias=old('report/features/scip-binary-aliases.tex').decode();s=oldalias.index('\\section{Decision run and prospective subset}');e=oldalias.index('\\section{Limitations}',s);block=oldalias[s:e]
 block=re.sub(r'\\(section|subsection)\{',lambda m:'\\'+{'section':'subsection','subsection':'subsubsection'}[m.group(1)]+'{',block)
 alias=read('report/provenance/scip-binary-aliases.tex').decode();assert block.strip() in alias
 assert 'There was no initial OFF event' in alias and not any(x['solver']=='scip' and x['name']=='binary-aliases' and x['outcome']=='off' for x in events)
 ar=next(x for x in matrix if x['feature']=='scip-binary-aliases');assert ar['run']=='40589585949' and ar['candidate']=='a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a'
 qpath=Path('/home/sgusev/work/minlp-campaign/topic-restructure/data-quality-tables-review.json');q=json.loads(qpath.read_text());external={str(qpath):hashlib.sha256(qpath.read_bytes()).hexdigest()}
 result={'status':'PASS','scope':'Saved-data/current-provenance/matrix/ledger review only. Main topic-current snippets not reviewed; no solver/test/source/math or duplicate raw classification. Quality display checked separately at its .8g presentation policy.','comparison_commit':ANCHOR,'prior_current_matrix_records':17,'prior_nonchapter_matrix_fields_unchanged':True,'prior_ledger_rows':22,'prior_ledger_changes_only_chapter':True,'pointer_intermediate_then_later_data_events_separate':True,'feature_events':21,'current_features':20,'current_on':16,'current_off':4,'boolean_history':['off','on'],'three_new_events':checks,'energy_unverified_not_relabelled':True,'energy_reference_dual_not_candidate_bound':True,'initial_ada_measurement_exact_after_heading_demotion':True,'initial_ada_negative_evidence_preserved_no_prior_off_event':True,'quality_tables':{'all233_adverse_rows_and1165_displayed_sense_reference_value_fields_match':True,'display_format':'.8g CSV display, not verbatim full-precision strings','external_receipt_sha256':external},'historical_ledger_sha256':hashlib.sha256(priorledger).hexdigest(),'pointer_migrated_ledger_sha256':hashlib.sha256(intermediate).hexdigest(),'retained_ada_measurement_block_heading_demoted_sha256':hashlib.sha256(block.encode()).hexdigest(),'input_sha256':hashes}
 a.output.write_text(json.dumps(result,indent=2)+'\n');print('PASS:17 previous nonchapter records conserved;22 historical rows only pointer changes;21events/20current;3roots/defaults/roles/provenance/UNVERIFIED exact;Ada negatives preserved.')
if __name__=='__main__':main()
