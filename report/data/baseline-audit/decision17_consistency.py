#!/usr/bin/env python3
"""Saved-record functional decision17 consistency; no raw/source/solver replay."""
import argparse,collections,csv,hashlib,importlib.util,io,json,re,subprocess
from pathlib import Path
ANCESTOR='a3571823d4e69b3146601ceb52476c3f62b2e47f'
ROOT_SHA='4d6b72330d4774fa9b03e4f9fa3b26af883092863c4da089620d97d1124dfccb'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('repository',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();repo=a.repository.resolve();hashes={}
 def read(path):
  b=(repo/path).read_bytes();hashes[str(path)]=hashlib.sha256(b).hexdigest();return b
 def js(path):return json.loads(read(path))
 def old(path):return subprocess.check_output(['git','show',f'{ANCESTOR}:{path}'],cwd=repo)
 ledger=read('report/decisions.csv');prior=old('report/decisions.csv');assert ledger.startswith(prior)
 events=[r for r in csv.DictReader(io.StringIO(ledger.decode())) if r['kind']=='feature'];assert len(events)==17
 latest={(r['solver'],r['name']):r for r in events};records=js('report/data/campaign-decisions/measured-decisions.json');before=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));assert records[:-1]==before and len(before)==15
 assert len(records)==len(latest)==16 and len({r['feature'] for r in records})==16
 assert collections.Counter(r['accepted_recommendation'] for r in records)=={'on':14,'off':2}
 for r in records:
  e=latest[(r['solver'],r['feature'].removeprefix(r['solver']+'-'))]
  for k,v in [('commit',r['candidate']),('baseline',r['baseline']),('outcome',r['accepted_recommendation'])]:assert e[k]==v
  assert e['runs'].split()==r.get('runs',[r['run']]) and r['merged'] is False
  assert r['branch_switch_default']==('simplex' if r['feature']=='discopt-highs-node-lp-v2' else 'off')
 assert [r['outcome'] for r in events if (r['solver'],r['name'])==('scip','boolean-lowreach')]==['off','on']
 r=records[-1];assert r['feature']=='discopt-functional-repair' and r['candidate']=='6bdece656942eb755e4657dfc6ae60424de5ac58'
 assert r['run']=='40571357218' and r['runs']==r['feature_runs']==['40571357218'] and not r.get('diagnostic_runs') and 'diagnostic_context' not in r
 assert r['accepted_recommendation']==r['numerical_default']=='off' and r['judgment_override'] is False
 root=js(r['root_receipt']);assert hashes[r['root_receipt']]==r['root_receipt_sha256']==ROOT_SHA
 assert root['accepted_recommendation']==root['numerical_default']=='off' and root['used_runs']==[40571357218]
 meta=js(r['artifacts']+'/run.json');assert meta['set']=='full' and meta['time_limit']==60 and meta['workers']==48
 assert meta['arms']['base']['sha']==r['baseline']=='8740242d1688072bd9b444cc106a5b2370ccad86' and meta['arms']['base']['opts']=={}
 assert meta['arms']['cand']['sha']==r['candidate'] and meta['arms']['cand']['opts']==r['candidate_options']=={'DISCOPT_FUNCTIONAL_REPAIR':'1'}
 an=js('report/features/generated/discopt-functional-repair/analysis.json');fa=js('report/features/generated/discopt-functional-repair-focus/analysis.json')
 for target,source in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert r[target]==an[source]
 assert r['prespecified_focus']['metrics']==fa['affected'] and r['prespecified_focus']['self_comparison']==fa['self_comparison_affected']
 assert r['full']['gained']==r['full']['lost']==r['full']['borderline_flips']==[] and r['full']['finished']=={'base':605,'cand':605}
 assert r['affected']['instances']==647 and r['affected']['finished']=={'base':320,'cand':320};assert fa['affected']['instances']==112 and fa['affected']['finished']=={'base':74,'cand':74}
 assert [z['instance'] for z in r['full']['large_slowdowns']]==['waterno2_02']
 cohort=set(read('report/data/discopt-functional-repair/declaration/affected.txt').decode().split());focus=set(read('report/data/discopt-functional-repair/declaration/pure-integer-focus.txt').decode().split());assert len(cohort)==647 and len(focus)==112 and focus<=cohort
 quality=js('report/data/discopt-functional-repair/local/decision-evidence/decision-quality.json');q=quality['paired_limits'];assert r['limits']=={k:v for k,v in q['full'].items() if k!='changed_rows'}
 assert len(q['full']['changed_rows'])==99 and len(q['affected']['changed_rows'])==49 and len(q['focus']['changed_rows'])==6
 chapter=read(r['chapter']).decode();note=read(r['raw_review']).decode();overview=read('report/chapters/features.tex').decode();rd=read('report/data/campaign-decisions/README.md').decode();impact=read('report/features/generated/decision-impact.tex').decode()
 mean_table=chapter.split(r'\begin{tabular}{@{}llrr@{}}',1)[1].split(r'\end{tabular}',1)[0]
 mean_rows=re.findall(r'&(-?\d+\.\d+)&(-?\d+\.\d+)\\',mean_table);assert len(mean_rows)==9
 for displayed,(view,field) in zip(mean_rows,[(v,f) for v in ('full','affected','focus') for f in ('final_gap','primal_gap','dual_gap')]):
  pair=q[view][field];assert all(abs(float(t)-v)<=1.01e-12 for t,v in zip(displayed,pair)),(view,field)
 before_ch=old(r['chapter']).decode();proof=lambda s:s.split('\\section{Motivation and mathematics}',1)[1].split('\\section{Decision run}',1)[0].split('% External data/decision draft only',1)[0].rstrip()
 assert proof(chapter)==proof(before_ch) and chapter.split('\\section{Limitations}',1)[1]==before_ch.split('\\section{Limitations}',1)[1]
 assert 'Recommend off;' in chapter and 'Root accepts \\texttt{off}' in chapter
 for phrase in ['No completion class changes anywhere','9.93 to 3.62','193&353','25.956439199857&53.249508412089','Source refusal plausibility','not proof of nonactivation or zero overhead','None of these possibilities is established','no established mechanism','all 99 changed full pairs','327&326&4/4&21/20','38&38&0/2&0/4']:
  assert phrase in chapter,phrase
 assert 'sixteen current' in overview and 'fourteen on, two off' in overview and 'seventeen chronological' in overview
 assert 'Unique primal repair completion (Chapter~\\ref{ch:discopt-functional-repair}) & discopt & Recommend off' in overview
 assert '# Sixteen current measured recommendations' in rd and 'fourteen ON and two OFF' in rd and 'seventeen feature-decision events' in rd
 assert 'no activation, nonactivation, noise or bug claim follows' in rd
 spec=importlib.util.spec_from_file_location('decision_impact',repo/'report/tools/decision_impact_table.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);assert mod.render(records)==impact and impact.count('\\hyperref[')==16
 assert '\\hyperref[ch:discopt-functional-repair]{Verified functional repair} & discopt & 0/0 & 0/0 & 1.000160 & 1.000239 & off' in impact
 # Parse each printed adverse row against the existing audit's CSV context.
 def same(tex,val):
  if val=='':return tex==r'\text{missing}'
  if val in ('inf','-inf'):return tex==('+' if val=='inf' else '-')+r'\infty'
  return float(tex)==float(val)
 def expected_mark(row):return r'\dagger' if row['instance'] in focus else r'\ast' if row['instance'] in cohort else ''
 weak=chapter.split('\\subsection{Every weaker bound}',1)[1].split('\\section{Decision and remaining uncertainty}',1)[0]
 pat=r'\\path\{([^}]+)\}(?:\$\^(\\(?:ast|dagger))\$)? \((min|max)\) & \$P=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*& \$D=(.*?)\$ & \$C=(.*?)\$\\\\'
 parsed={z[0]:z[1:] for z in re.findall(pat,weak)};expected=[z for z in q['full']['changed_rows'] if z['bound_change']==-1]
 assert len(parsed)==len(expected)==39 and set(parsed)=={z['instance'] for z in expected}
 for z in expected:
  mark,sense,pv,bv,dv,cv=parsed[z['instance']];row=z['csv'];assert sense==z['sense'] and mark==expected_mark(z)
  assert z['affected']==(z['instance'] in cohort) and z['focus']==(z['instance'] in focus)
  for t,k in [(pv,'ref_primal'),(dv,'ref_dual'),(bv,'base_bound'),(cv,'cand_bound')]:assert same(t,row[k]),(z['instance'],k,t,row[k])
 assert sum(z['affected'] for z in expected)==20 and sum(z['focus'] for z in expected)==4
 inc=chapter.split('\\subsection{All eight worse incumbent outcomes}',1)[1].split('\\subsection{Every weaker bound}',1)[0]
 pat=r'\\path\{([^}]+)\}(?:\$\^(\\(?:ast|dagger))\$)? \((min|max)\) & \$I=(.*?)\$ & \$I=(.*?)\$\\\\\*\s*\$P=(.*?)\$ & \$B=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*\$D=(.*?)\$ & & \\\\'
 parsed_inc={z[0]:z[1:] for z in re.findall(pat,inc)};expected_inc=[z for z in q['full']['changed_rows'] if z['incumbent_change']==-1]
 assert len(parsed_inc)==len(expected_inc)==8 and set(parsed_inc)=={z['instance'] for z in expected_inc}
 for z in expected_inc:
  mark,sense,ib,ic,pv,bb,bc,dv=parsed_inc[z['instance']];row=z['csv'];assert sense==z['sense'] and mark==expected_mark(z)
  for t,k in [(ib,'base_objective'),(ic,'cand_objective'),(pv,'ref_primal'),(bb,'base_bound'),(bc,'cand_bound'),(dv,'ref_dual')]:assert same(t,row[k]),(z['instance'],k,t,row[k])
 assert sum(z['csv']['cand_objective']=='' for z in expected_inc)==3
 # Existing saved reconciliation retains separate scope from the raw audit.
 rec=js(r['data_review']);assert rec['pass'] is True and rec['base_csv_fields_equal']==11263 and rec['reference_fields_equal']==3218
 result={'status':'PASS','scope':'Saved-record/current-view/assembled-data transcription only; no independent statistics or raw classification, source/solver or suite replay. PDF, source map, workflow and checkpoint snapshots excluded.','ancestor':ANCESTOR,'prior_ledger_sha256':hashlib.sha256(prior).hexdigest(),'prior_matrix_records_unchanged':15,'feature_decision_events':17,'current_features':16,'current_advice':{'on':14,'off':2},'boolean_history':['off','on'],'functional_repair':{'candidate':r['candidate'],'primary_and_sole_run':'40571357218','accepted_recommendation':'off','numerical_default':'off','root_receipt_sha256':ROOT_SHA,'full_ratio':r['full']['sgm_ratio'],'affected_ratio':r['affected']['sgm_ratio'],'focus_ratio':fa['affected']['sgm_ratio'],'cohort':647,'focus':112,'class_flips':[],'severe':'waterno2_02','quality_changed_rows':99,'adverse_incumbents':8,'incumbent_disappearances':3,'weaker_bounds':39,'weaker_broad_bounds':20,'weaker_focus_bounds':4},'all_adverse_values_senses_references_and_markers_match_saved_quality':True,'source_proof_and_limitations_unchanged':True,'input_sha256':hashes}
 a.output.write_text(json.dumps(result,indent=2)+'\n');print('PASS:17events→16current14ON2OFF; prior15 preserved; all39 adverse-bound/8 adverse-incumbent rows match saved quality.')
if __name__=='__main__':main()
