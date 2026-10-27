#!/usr/bin/env python3
"""Saved-record native-diagonal event18 consistency; no raw/source/solver replay."""
import argparse,collections,csv,hashlib,importlib.util,io,json,re,subprocess
from decimal import Decimal
from pathlib import Path
ANCESTOR='9e978568d6a437278d020977990e36239ce3e1db'
ROOT_SHA='2233d0fbdab2fd2232f6a2ffb6e82a8669829f18a5a81758170abfe90729bdab'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('repository',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();repo=a.repository.resolve();hashes={}
 def read(path):
  b=(repo/path).read_bytes();hashes[str(path)]=hashlib.sha256(b).hexdigest();return b
 def js(path):return json.loads(read(path))
 def old(path):return subprocess.check_output(['git','show',f'{ANCESTOR}:{path}'],cwd=repo)
 ledger=read('report/decisions.csv');prior=old('report/decisions.csv');assert ledger.startswith(prior)
 assert len(list(csv.DictReader(io.StringIO(ledger.decode()))))==len(list(csv.DictReader(io.StringIO(prior.decode()))))+1
 events=[r for r in csv.DictReader(io.StringIO(ledger.decode())) if r['kind']=='feature'];assert len(events)==18
 latest={(r['solver'],r['name']):r for r in events};records=js('report/data/campaign-decisions/measured-decisions.json');before=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));assert records[:-1]==before and len(before)==16
 assert len(records)==len(latest)==17 and len({r['feature'] for r in records})==17
 assert collections.Counter(r['accepted_recommendation'] for r in records)=={'on':14,'off':3}
 assert not any(r['feature']=='scip-binary-aliases' for r in records)
 for r in records:
  e=latest[(r['solver'],r['feature'].removeprefix(r['solver']+'-'))]
  for k,v in [('commit',r['candidate']),('baseline',r['baseline']),('outcome',r['accepted_recommendation'])]:assert e[k]==v
  assert e['runs'].split()==r.get('runs',[r['run']]) and r['merged'] is False
  assert r['branch_switch_default']==('simplex' if r['feature']=='discopt-highs-node-lp-v2' else 'off')
 assert [r['outcome'] for r in events if (r['solver'],r['name'])==('scip','boolean-lowreach')]==['off','on']
 r=records[-1];assert r['feature']=='scip-diagonal-attainment' and r['candidate']=='8386e51a6c3f745a66ec283ad7ab838642eb0eb7'
 assert r['run']=='40578050914' and r['runs']==['40555497107','40578050914'] and r['feature_runs']==['40578050914'] and r['diagnostic_runs']==['40555497107']
 assert r['accepted_recommendation']==r['numerical_default']=='off' and r['judgment_override'] is False and r['affected_aggregate_meaningful'] is False
 root=js(r['root_receipt']);assert hashes[r['root_receipt']]==r['root_receipt_sha256']==ROOT_SHA
 assert root['accepted_recommendation']==root['numerical_default']=='off' and root['used_runs']==[40555497107,40578050914] and root['used_run_roles']==r['used_run_roles']
 meta=js(r['artifacts']+'/run.json');assert (meta['set'],meta['time_limit'],meta['workers'])==('full',60,48)
 assert meta['arms']['base']['sha']==r['baseline']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b' and meta['arms']['base']['opts']=={}
 assert meta['arms']['cand']['sha']==r['candidate'] and meta['arms']['cand']['opts']==r['candidate_options']=={'presolving/diagonal/enabled':'TRUE'}
 an=js('report/features/generated/scip-diagonal-attainment/analysis.json')
 for target,source in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert r[target]==an[source]
 assert r['full']['finished']=={'base':796,'cand':794} and r['full']['gained']==[] and r['full']['large_slowdowns']==[] and r['full']['lost']==r['full']['borderline_flips']==['crudeoil_lee2_09','crudeoil_lee3_05']
 assert r['affected']['instances']==1 and r['affected']['finished']=={'base':1,'cand':1}
 cohort=read('report/data/scip-diagonal-attainment/declaration/affected.txt').decode().split();assert cohort==['nvs09']
 audit=js('report/data/scip-diagonal-attainment/local/decision-evidence/decision-audit-40578050914/raw-audit.json');assert r['limits']==audit['paired_limit_quality']
 cases=audit['paired_limit_instance_rows'];assert len(cases)==801
 rows={z['instance']:z for z in csv.DictReader(io.StringIO(read(r['artifacts']+'/instances.csv').decode()))};assert r['individual_target']==rows['nvs09']==audit['cohort'][0]['csv']
 chapter=read(r['chapter']).decode();overview=read('report/chapters/features.tex').decode();rd=read('report/data/campaign-decisions/README.md').decode();impact=read('report/features/generated/decision-impact.tex').decode();read(r['raw_review'])
 previous=old(r['chapter']).decode();core=lambda s:s.split('\\section{Motivation and mathematics}',1)[1].split('\\section{Decision run}',1)[0].split('% External native-diagonal',1)[0]
 assert core(chapter)==core(previous) and chapter.split('\\section{Limitations}',1)[1]==previous.split('\\section{Limitations}',1)[1]
 assert 'Recommend off;' in chapter and 'Root recommends \\texttt{off}' in chapter
 assert 'seventeen current' in overview and 'fourteen on, three off' in overview and 'eighteen chronological' in overview
 assert 'Certified diagonal fixing (Chapter~\\ref{ch:scip-diagonal-attainment}) & SCIP & Recommend off;' in overview
 assert '# Seventeen current measured recommendations' in rd and 'fourteen ON and three OFF' in rd and 'eighteen feature-decision events' in rd
 assert 'Native binary aliases has a retained first measurement, but no current recommendation or ledger decision yet.' in rd
 assert '\\input{features/generated/scip-diagonal-attainment/summary}' not in chapter
 assert not re.search(r'ratio\s*0\.5(?:[^0-9]|$)',chapter)
 for phrase in ['CSV seconds&0.12&0.06','Nodes&37&0','0.12 and 0.11','7.94\\times10^{-7}','not meaningful singleton aggregate','There is no private copied marker or public sub-SCIP depth gate','does not imply one dispatch','too\nsmall and narrow']:
  assert phrase in chapter,phrase
 spec=importlib.util.spec_from_file_location('decision_impact',repo/'report/tools/decision_impact_table.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);assert mod.render(records)==impact and impact.count('\\hyperref[')==17
 assert '\\hyperref[ch:scip-diagonal-attainment]{Diagonal attainment} & scip & 0/0 & 0/2 & 0.999727 & -- & off' in impact
 def same(t,v):
  if v=='':return t==r'\text{missing}'
  if v in ('inf','-inf'):return t==('+' if v=='inf' else '-')+r'\infty'
  return Decimal(t)==Decimal(v)
 weak=chapter.split('\\subsection{Every weaker bound}',1)[1].split('\\section{Decision and remaining uncertainty}',1)[0]
 pat=r'\\path\{([^}]+)\} \((min|max)\) & \$P=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*& \$D=(.*?)\$ & \$C=(.*?)\$\\\\'
 parsed={z[0]:z[1:] for z in re.findall(pat,weak)};expected=[z for z in cases if z['bound_comparison']==-1];assert len(parsed)==len(expected)==82 and set(parsed)=={z['name'] for z in expected}
 for z in expected:
  sense,pv,bv,dv,cv=parsed[z['name']];row=rows[z['name']];assert sense==z['objsense']
  for t,k in [(pv,'ref_primal'),(dv,'ref_dual'),(bv,'base_bound'),(cv,'cand_bound')]:assert same(t,row[k]),(z['name'],k,t,row[k])
  assert pv==z['reference_primal'] or same(pv,z['reference_primal']);assert dv==z['reference_dual'] or same(dv,z['reference_dual'])
 inc=chapter.split('\\subsection{All five worse incumbent outcomes}',1)[1].split('\\subsection{Every weaker bound}',1)[0]
 pat=r'\\path\{([^}]+)\} \((min|max)\) & \$I=(.*?)\$ & \$I=(.*?)\$\\\\\*\s*\$P=(.*?)\$ & \$B=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*\$D=(.*?)\$ & & \\\\'
 parsed_inc={z[0]:z[1:] for z in re.findall(pat,inc)};expected_inc=[z for z in cases if z['incumbent_comparison']==-1];assert len(parsed_inc)==len(expected_inc)==5 and set(parsed_inc)=={z['name'] for z in expected_inc}
 for z in expected_inc:
  sense,ib,ic,pv,bb,bc,dv=parsed_inc[z['name']];row=rows[z['name']];assert sense==z['objsense']
  for t,k in [(ib,'base_objective'),(ic,'cand_objective'),(pv,'ref_primal'),(bb,'base_bound'),(bc,'cand_bound'),(dv,'ref_dual')]:assert same(t,row[k]),(z['name'],k,t,row[k])
 assert sum(rows[z['name']]['cand_objective']=='' for z in expected_inc)==3
 means=chapter.split('Mean gap&Base&Candidate',1)[1].split('\\end{tabular}',1)[0];pairs=re.findall(r'&(-?\d+\.\d+)&(-?\d+\.\d+)\\',means);assert len(pairs)==3
 for pair,field in zip(pairs,('final_gap','primal_gap','dual_gap')):assert all(abs(float(t)-v)<=1.01e-12 for t,v in zip(pair,r['limits'][field]))
 rec=js(r['data_review']);assert rec['pass'] is True and rec['base_csv_fields_equal']==11263 and rec['reference_fields_equal']==3218
 result={'status':'PASS','scope':'Saved-record/current-view/assembled-data transcription only; no raw classification, independent CSV statistics, source/solver or suite replay. PDF, source map, workflow and checkpoint snapshots excluded.','ancestor':ANCESTOR,'prior_ledger_sha256':hashlib.sha256(prior).hexdigest(),'prior_matrix_records_unchanged':16,'feature_decision_events':18,'current_features':17,'current_advice':{'on':14,'off':3},'boolean_history':['off','on'],'aliases_recommendation':'pending; no ledger/matrix entry','native_diagonal':{'candidate':r['candidate'],'primary_run':'40578050914','chronological_used_runs':['40555497107','40578050914'],'accepted_recommendation':'off','numerical_default':'off','root_receipt_sha256':ROOT_SHA,'singleton_aggregate_meaningful':False,'individual_target':r['individual_target'],'full_ratio':r['full']['sgm_ratio'],'common_ratio':r['full']['both_finished_sgm_ratio'],'adverse_incumbents':5,'incumbent_disappearances':3,'weaker_bounds':82},'all_adverse_values_senses_references_match_saved_quality':True,'source_proof_and_limitations_unchanged':True,'input_sha256':hashes}
 a.output.write_text(json.dumps(result,indent=2)+'\n');print('PASS:18events→17current14ON3OFF; prior16 unchanged; singleton displayed individually; all82 adverse-bound/5 adverse-incumbent rows match saved evidence.')
if __name__=='__main__':main()
