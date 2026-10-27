#!/usr/bin/env python3
"""Check a pending aliases draft against saved audit values/reference strings only."""
from pathlib import Path
import csv,hashlib,json,re
E=Path('/home/sgusev/work/minlp-campaign/binary-aliases');W=Path('/home/sgusev/worktrees/minlp-campaign-report');draft=E/'report-decision-sections.tex';audit=E/'decision-raw-audit.json';anp=Path('/tmp/aliases-report-analysis/analysis.json');csvp=W/'report/data/scip-binary-aliases/40574992593/instances.csv';controlp=W/'report/data/scip-baseline-diagnostic/40555497107/instances.csv'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(draft)=='2f6741a231900c388c4fd1419cd2e3126f804b3f41f78f9cec12f72197d3a461'
s=draft.read_text();r=json.loads(audit.read_text());a=json.loads(anp.read_text());q=r['paired_limits']
# Removing only the new common-finished table and its caveat reconstructs the reviewed draft.
start=s.rfind(r'\begin{center}\small',0,s.index('Common-finished view'));end=s.index('All 57 cases remain',start)
assert hashlib.sha256((s[:start]+s[end:]).encode()).hexdigest()=='a796b242c9bc904bfb2c6c00f45ece8525d1518d46ef32b3e757c8d6c75a8d7d'
for name,key in [('Full','full'),('Cohort','affected')]:
 z=a[key];row=f'{name}&{z["both_finished"]}&{z["both_finished_sgm"]["base"]:.12f}&{z["both_finished_sgm"]["cand"]:.12f}&{z["both_finished_sgm_ratio"]:.12f}'
 assert row in s
assert 'omit newly gained and lost completions' in s and 'losses absent from their means' in s

# Only reference strings are taken from the feature CSV; no class/statistic replay.
refs={z['instance']:(z['ref_primal'],z['ref_dual']) for z in csv.DictReader(csvp.open())}
def same(t,v):
 if v in ('',None):return t==r'\text{missing}'
 if str(v) in ('inf','-inf'):return t==('+' if str(v)=='inf' else '-')+r'\infty'
 return float(t)==float(v)
def refsame(t,v):
 if v=='':return t==r'\text{missing}'
 if v in ('inf','-inf'):return t==('+' if v=='inf' else '-')+r'\infty'
 return t==v
inc=s.split(r'\subsection{All twenty adverse incumbent outcomes}',1)[1].split(r'\subsection{All ninety-one weaker bounds}',1)[0]
pat=r'\\path\{([^}]+)\}(\$\^\\ast\$)? \((min|max)\) & \$I=(.*?)\$ & \$I=(.*?)\$\\\\\*\s*\$P=(.*?)\$ & \$B=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*\$D=(.*?)\$ & & \\\\'
pi={z[0]:z[1:] for z in re.findall(pat,inc)};ei=[z for z in q['changed_incumbents'] if z['change']=='worse'];assert len(pi)==len(ei)==20 and set(pi)=={z['instance'] for z in ei}
for z in ei:
 mark,sense,ib,ic,pv,bb,bc,dv=pi[z['instance']];assert sense==z['sense'] and bool(mark)==z['in_declared_cohort'];assert same(ib,z['base']['objective']) and same(ic,z['cand']['objective']) and same(bb,z['base']['bound']) and same(bc,z['cand']['bound']);assert refsame(pv,refs[z['instance']][0]) and refsame(dv,refs[z['instance']][1])
weak=s.split(r'\subsection{All ninety-one weaker bounds}',1)[1].split(r'\section{Pending written judgment}',1)[0]
pat=r'\\path\{([^}]+)\}(\$\^\\ast\$)? \((min|max)\) & \$P=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*& \$D=(.*?)\$ & \$C=(.*?)\$\\\\'
pb={z[0]:z[1:] for z in re.findall(pat,weak)};eb=[z for z in q['changed_bounds'] if z['change']=='worse'];assert len(pb)==len(eb)==91 and set(pb)=={z['instance'] for z in eb}
for z in eb:
 mark,sense,pv,bv,dv,cv=pb[z['instance']];assert sense==z['sense'] and bool(mark)==z['in_declared_cohort'];assert same(bv,z['base']['bound']) and same(cv,z['cand']['bound']);assert refsame(pv,refs[z['instance']][0]) and refsame(dv,refs[z['instance']][1])
assert sum(z['in_declared_cohort'] for z in ei)==13 and sum(z['in_declared_cohort'] for z in eb)==11
assert [z['instance'] for z in ei if z['cand']['objective'] is None]==['nuclearvb','parabol5_2_4'];assert all(z['cand']['bound'] is not None and z['base']['bound'] is not None for z in eb)
assert a['affected']['finished']=={'base':16,'cand':16} and a['affected']['both_finished']==13 and a['affected']['both_limit']==38
assert len(a['affected']['gained'])==len(a['affected']['lost'])==3 and a['affected']['borderline_flips']==[]
for phrase in ['count} stays 16 to 16','13 common finished cases','only 38 are limited in both','three new clear losses','two are recurring','Full incumbents&28&20&584&166','Full bounds&88&91&559&60','Cohort incumbents&14&13&7&4','Cohort bounds&16&11&5&6','No cohort mean is inferred','not proof closure','does not explain the\nthree new clear cohort losses','does not reproduce these\nthree new clear losses','post-result descriptive rows','not additions to its four predeclared inspection','No ON or OFF recommendation is inferred','source and causal investigation remains pending']:
 assert phrase.lower() in s.lower(),phrase
for value in [a['full']['sgm_ratio'],a['full']['both_finished_sgm_ratio'],a['self_comparison']['sgm_ratio'],a['affected']['sgm_ratio'],a['affected']['both_finished_sgm_ratio'],a['self_comparison_affected']['sgm_ratio']]:assert f'{value:.12f}' in s
for pair in [q['final_gap'],q['primal_gap'],q['dual_gap']]:assert f'{pair[0]:.12f}&{pair[1]:.12f}' in s
# Only three descriptive control rows are read beyond their instance names.
names={'chimera_mis-01','chimera_mis-02','crudeoil_pooling_ct2'}
controls={z['instance']:z for z in csv.DictReader(controlp.open()) if z['instance'] in names};assert set(controls)==names
for name,z in controls.items():
 assert z['cand_class']=='solved';nodes=str(int(float(z['cand_nodes'])));assert f'\\path{{{name}}}&{z["cand_time"]}&{nodes}' in s
 source=next(z for z in r['losses'] if z['instance']==name);assert float(z['cand_objective'])==source['base']['objective']
inputs=[draft,audit,anp,csvp,controlp]
result={'status':'PASS','scope':'Independent saved-value/transcription/wording check of the external pending draft only. Feature CSV accessed for instance/reference strings only; control CSV accessed for three named descriptive candidate rows. No raw reclassification, source review, new statistics, solver/suite or PDF/build validation.','pending_draft_sha256':sha(draft),'adverse_incumbents':20,'adverse_incumbents_in_cohort':13,'incumbent_disappearances':['nuclearvb','parabol5_2_4'],'weaker_bounds':91,'weaker_bounds_in_cohort':11,'all_values_senses_reference_strings_and_cohort_marks_match':True,'finished_count_vs_set_distinction':{'finished_each_arm':16,'common_finished':13,'clear_gains':3,'clear_losses':3,'common_limits':38},'three_descriptive_control_rows_match':True,'pending_recommendation_and_source_causality_preserved':True,'common_finished_table_matches_saved_analysis':True,'reversing_common_finished_addition_exactly_reconstructs_prior_reviewed_draft':True,'input_sha256':{str(p):sha(p) for p in inputs}}
(E/'report-decision-sections-transcription-review.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS:20 incumbent and91 bound rows match saved values/senses/references/marks; pending/control limits accurate.')
