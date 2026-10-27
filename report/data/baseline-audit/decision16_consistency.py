#!/usr/bin/env python3
"""Check saved report event16 consistency only; no solver or raw replay."""
import argparse, collections, csv, hashlib, importlib.util, io, json, math, re, subprocess
from pathlib import Path
ANCESTOR='fb673d5f94a73b174ea5399317a74a4df0751d74'
ROOT_SHA='efcee25b314114988d0f28f53a8496c242fab8c8fcbeb515f08bc4072d375fb3'

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('repository',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();repo=a.repository.resolve();hashes={}
 def read(path):
  b=(repo/path).read_bytes();hashes[str(path)]=hashlib.sha256(b).hexdigest();return b
 def js(path): return json.loads(read(path))
 def old(path): return subprocess.check_output(['git','show',f'{ANCESTOR}:{path}'],cwd=repo)
 ledger=read('report/decisions.csv');prior=old('report/decisions.csv');assert ledger.startswith(prior)
 events=[r for r in csv.DictReader(io.StringIO(ledger.decode())) if r['kind']=='feature'];assert len(events)==16
 latest={(r['solver'],r['name']):r for r in events};records=js('report/data/campaign-decisions/measured-decisions.json');prior_records=json.loads(old('report/data/campaign-decisions/measured-decisions.json'))
 assert records[:-1]==prior_records and len(prior_records)==14
 assert len(records)==len(latest)==15 and len({x['feature'] for x in records})==15
 assert collections.Counter(x['accepted_recommendation'] for x in records)=={'on':14,'off':1}
 for x in records:
  e=latest[(x['solver'],x['feature'].removeprefix(x['solver']+'-'))]
  for k,v in [('commit',x['candidate']),('baseline',x['baseline']),('outcome',x['accepted_recommendation'])]:assert e[k]==v
  assert e['runs'].split()==x.get('runs',[x['run']]) and x['merged'] is False
  assert x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
 b=[x for x in events if x['solver']=='scip' and x['name']=='boolean-lowreach'];assert [x['outcome'] for x in b]==['off','on']
 x=records[-1];assert x['feature']=='scip-finite-fibers' and x['candidate']=='304aa95078c74478b04279c2d29e9e536c7f2ee8'
 assert x['run']=='40568108998' and x['runs']==['40555497107','40568108998'] and x['feature_runs']==['40568108998'] and x['diagnostic_runs']==['40555497107']
 assert x['accepted_recommendation']=='on' and x['numerical_default']=='off' and x['judgment_override'] is True
 root=js(x['root_receipt']);assert hashes[x['root_receipt']]==x['root_receipt_sha256']==ROOT_SHA
 assert root['accepted_recommendation']=='on' and root['numerical_default']=='off' and 'completed final root judgment' in root['numerical_default_reason']
 assert x['runs']==[str(z) for z in root['used_runs']] and x['used_run_roles']==root['used_run_roles']
 run=js(x['artifacts']+'/run.json');assert run['arms']['base']['sha']==x['baseline'] and run['arms']['base']['opts']=={}
 assert run['arms']['cand']['sha']==x['candidate'] and run['arms']['cand']['opts']==x['candidate_options']=={'presolving/finitefibers/enabled':'TRUE'}
 assert run['set']=='full' and run['time_limit']==60 and run['workers']==48
 an=js('report/features/generated/scip-finite-fibers/analysis.json')
 for target,source in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[target]==an[source]
 assert x['full']['net_finished']==-1 and set(x['full']['borderline_flips'])=={'crudeoil_lee2_09','crudeoil_lee3_05','squfl030-150persp'}
 assert set(x['full']['gained'])|set(x['full']['lost'])==set(x['full']['borderline_flips']) and x['full']['large_slowdowns']==[]
 assert x['affected']['instances']==192 and x['affected']['finished']=={'base':149,'cand':149}
 assert x['limits']['incumbent_change']=={'better':7,'worse':4,'same':623,'missing':166} and x['limits']['bound_change']=={'better':73,'worse':80,'same':587,'missing':60}
 assert x['paired_limit_quality']['weaker_bounds']==80 and x['paired_limit_quality']['weaker_bounds_in_cohort']==7 and x['paired_limit_quality']['weaker_bounds_outside_cohort']==73
 assert len(x['paired_limit_quality']['worse_incumbents'])==4 and x['paired_limit_quality']['disappearing_incumbents']==[]
 assert x['gear_family_rounded_time_savings']['total_seconds']==17.42
 review=js(x['data_review'].removesuffix('.md')+'.json');note=read(x['raw_review']).decode();chapter=read(x['chapter']).decode();overview=read('report/chapters/features.tex').decode();rd=read('report/data/campaign-decisions/README.md').decode();impact=read('report/features/generated/decision-impact.tex').decode()
 assert review['audit_status']=='PASS' or str(review['audit_status']).startswith('PASS')
 for name in ['gear','gear2','gear3']:assert name in note and name in chapter
 assert r'\path{gear2}&6.52&14806&6.43&14806&0.06&1' in chapter and '17.42' in chapter
 assert '0.966068' in chapter and '0.932825' in chapter and '0.998376' in chapter
 for phrase in ['not an\nactivation census','no producer telemetry','60.18\\,s, not a 60\\,s cap','not identify a unique','arbitrary freshly rebuilt','source exclusions do not prove zero overhead','no clear feature-gain','all 80 weaker bounds']:
  assert phrase in chapter, phrase
 assert 'positive public sub-SCIP depth' in chapter and 'depth-zero auxiliary instances' in chapter
 assert 'fifteen current' in overview and 'fourteen on, one off' in overview and 'sixteen chronological' in overview
 assert '# Fifteen current measured recommendations' in rd and 'fourteen ON and one OFF' in rd and 'sixteen feature-decision events' in rd
 assert 'No shared SCIP control is applied to this Discopt decision.' in rd and 'control evidence in six native decisions' in rd
 # Reproduce pure rendering only, without a numerical/solver/classification call.
 spec=importlib.util.spec_from_file_location('decision_impact',repo/'report/tools/decision_impact_table.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 assert module.render(records)==impact and impact.count('\\hyperref[')==15
 assert '\\hyperref[ch:scip-finite-fibers]{Finite fibers} & scip & 0/0 & 1/2 & 0.996828 & 0.966068 & on' in impact
 # Check every weaker-bound and adverse-incumbent row against the existing independent CSV receipt, not raw records.
 weak=chapter.split('\\subsection{Every weaker paired-limit bound}',1)[1].split('\\section{Decision and remaining uncertainty}',1)[0]
 expected=[z for z in review['limits']['bound_changed_rows'] if z['change']=='worse'];assert len(expected)==80
 pattern=r'\\path\{([^}]+)\}(\$\^\\ast\$)? \((min|max)\) & \$P=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*& \$D=(.*?)\$ & \$C=(.*?)\$\\\\'
 parsed={z[0]:z[1:] for z in re.findall(pattern,weak)};assert len(parsed)==80 and set(parsed)=={z['instance'] for z in expected}
 cohort=set(read('report/data/scip-finite-fibers/declaration/affected.txt').decode().splitlines());marked=[]
 def same(tex,val):
  if val=='':return tex==r'\text{missing}'
  if val in ('inf','-inf'):return tex==('+' if val=='inf' else '-')+r'\infty'
  return float(tex)==float(val)
 for z in expected:
  mark,sense,pv,bv,dv,cv=parsed[z['instance']];row=z['row'];assert sense==z['sense']
  for actual,key in [(pv,'ref_primal'),(dv,'ref_dual'),(bv,'base_bound'),(cv,'cand_bound')]:assert same(actual,row[key]),(z['instance'],key,actual,row[key])
  assert bool(mark)==(z['instance'] in cohort)
  if mark:marked.append(z['instance'])
 assert len(marked)==7
 worsened=[z for z in review['limits']['incumbent_changed_rows'] if z['change']=='worse'];assert len(worsened)==4
 table=chapter.split('\\subsection{All four worse incumbents}',1)[1].split('\\subsection{Every weaker paired-limit bound}',1)[0]
 for z in worsened:
  assert z['instance'] in table and z['instance'] not in cohort
  for key in ('base_objective','cand_objective','base_bound','cand_bound','ref_primal','ref_dual'):assert z['row'][key] in table,(z['instance'],key)
 result={'status':'PASS','scope':'Saved-file event/latest-view, metadata, rendering and assembled data-wording consistency only. No numerical/raw/source/solver replay. Source map, workflow, PDF/build and checkpoint snapshots excluded.','ancestor':ANCESTOR,'prior_ledger_sha256':hashlib.sha256(prior).hexdigest(),'previous_matrix_records_unchanged':14,'feature_events':16,'current_features':15,'current_advice':{'on':14,'off':1},'boolean_history':['off','on'],'native_fibers':{'candidate':x['candidate'],'primary_run':x['run'],'used_runs':x['runs'],'root_receipt_sha256':ROOT_SHA,'numerical_default':'off','accepted_recommendation':'on','full_ratio':x['full']['sgm_ratio'],'affected_ratio':x['affected']['sgm_ratio'],'noise_affected_ratio':x['self_comparison_affected']['sgm_ratio'],'clear_gains':0,'clear_losses':0,'borderline_gains':1,'borderline_losses':2,'worse_incumbents':4,'weaker_bounds':80,'weaker_bounds_in_cohort':7,'gear2_candidate_nodes':1,'gear_family_rounded_time_savings':17.42},'all_80_weaker_bounds_values_senses_references_and_cohort_markers_match_existing_csv_review':True,'all_four_adverse_incumbents_values_senses_references_match_existing_csv_review':True,'input_sha256':hashes}
 a.output.write_text(json.dumps(result,indent=2)+'\n');print('PASS: 16 events -> 15 current features, 14ON/1OFF; prior14 records unchanged; all80 adverse-bound and4 adverse-incumbent rows match saved CSV review.')
if __name__=='__main__':main()
