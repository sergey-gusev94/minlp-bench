#!/usr/bin/env python3
"""Saved native-diagonal draft transcription only; no numerical/source/solver replay."""
from pathlib import Path
import csv,hashlib,json,re
E=Path('/home/sgusev/work/minlp-campaign/diagonal/scip');W=Path('/home/sgusev/worktrees/minlp-campaign-report');draft=E/'report-decision-sections.tex';note=E/'decision-investigation.md';rootp=E/'decision-root-independent.json';qp=E/'decision-audit-40578050914/raw-audit.json';ap=Path('/tmp/diagonal-report-analysis/analysis.json');cp=W/'report/data/scip-diagonal-attainment/40578050914/instances.csv'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(draft)=='2dd49729bbb9a2b00244e9f86e2666afb968dd85b00aace896cdc2f7413d0307'
assert sha(rootp)=='2233d0fbdab2fd2232f6a2ffb6e82a8669829f18a5a81758170abfe90729bdab'
s=draft.read_text();r=json.loads(rootp.read_text());q=json.loads(qp.read_text());a=json.loads(ap.read_text());rows=q['paired_limit_instance_rows'];byname={z['name']:z for z in rows};assert len(rows)==len(byname)==801
# Only the original-sense values/reference strings needed for table transcription are read.
csvrows={z['instance']:{k:z[k] for k in ('base_objective','cand_objective','base_bound','cand_bound','ref_primal','ref_dual','base_time','cand_time','base_nodes','cand_nodes')} for z in csv.DictReader(cp.open())}
def same(t,v):
 if v=='':return t==r'\text{missing}'
 if v in ('inf','-inf'):return t==('+' if v=='inf' else '-')+r'\infty'
 return t==v
inc=s.split(r'\subsection{All five worse incumbent outcomes}',1)[1].split(r'\subsection{Every weaker bound}',1)[0]
pat=r'\\path\{([^}]+)\} \((min|max)\) & \$I=(.*?)\$ & \$I=(.*?)\$\\\\\*\s*\$P=(.*?)\$ & \$B=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*\$D=(.*?)\$ & & \\\\'
pi={z[0]:z[1:] for z in re.findall(pat,inc)};ei=[z for z in rows if z['incumbent_comparison']==-1];assert len(pi)==len(ei)==5 and set(pi)=={z['name'] for z in ei}
for z in ei:
 sense,ib,ic,pv,bb,bc,dv=pi[z['name']];c=csvrows[z['name']];assert sense==z['objsense']
 for t,k in [(ib,'base_objective'),(ic,'cand_objective'),(bb,'base_bound'),(bc,'cand_bound')]:assert same(t,c[k]),(z['name'],k,t,c[k])
 assert same(pv,z['reference_primal']) and same(dv,z['reference_dual']);assert z['reference_primal']==c['ref_primal'] and z['reference_dual']==c['ref_dual']
weak=s.split(r'\subsection{Every weaker bound}',1)[1].split(r'\section{Decision and remaining uncertainty}',1)[0]
pat=r'\\path\{([^}]+)\} \((min|max)\) & \$P=(.*?)\$ & \$B=(.*?)\$\\\\\*\s*& \$D=(.*?)\$ & \$C=(.*?)\$\\\\'
pb={z[0]:z[1:] for z in re.findall(pat,weak)};eb=[z for z in rows if z['bound_comparison']==-1];assert len(pb)==len(eb)==82 and set(pb)=={z['name'] for z in eb}
for z in eb:
 sense,pv,bv,dv,cv=pb[z['name']];c=csvrows[z['name']];assert sense==z['objsense']
 assert same(bv,c['base_bound']) and same(cv,c['cand_bound']);assert same(pv,z['reference_primal']) and same(dv,z['reference_dual']);assert z['reference_primal']==c['ref_primal'] and z['reference_dual']==c['ref_dual']
assert 'nvs09' not in pi and 'nvs09' not in pb
assert {z['name'] for z in ei if z['minimization_objective']['cand'] is None}=={'mpbp_31','parabol5_2_4','telecomsp_njlata'}
assert r['accepted_recommendation']==r['numerical_default']=='off' and r['used_runs']==[40555497107,40578050914]
assert 'diagnostic context' in r['used_run_roles']['40555497107'] and 'Exact native diagonal-attainment' in r['used_run_roles']['40578050914']
assert r['candidate']=='8386e51a6c3f745a66ec283ad7ab838642eb0eb7'
assert '\\input{features/generated/scip-diagonal-attainment/summary}' not in s and '\\input{features/generated/scip-diagonal-attainment/affected}' not in s
nvs=csvrows['nvs09'];assert nvs['base_time']=='0.12' and nvs['cand_time']=='0.06' and nvs['base_nodes']=='37.0' and nvs['cand_nodes']=='0.0'
assert 'CSV seconds&0.12&0.06' in s and 'Nodes&37&0' in s and '0.115465961979&0.064346440136' in s
assert f'Reported objective/bound&${nvs["base_objective"]}$&${nvs["cand_objective"]}$' in s and nvs['base_objective']==nvs['base_bound'] and nvs['cand_objective']==nvs['cand_bound']
assert 'higher by about $7.94\\times10^{-7}$' in s and '0.12 and 0.11' in s
for phrase in ['not as a meaningful affected-set SGM aggregate','not meaningful singleton aggregate','no different exact optimizer is claimed','No server fixing count or event trace is inferred','roughly\n0.06-second saving on one case','too\nsmall and narrow to justify an ON override','Root recommends \\texttt{off}, agreeing with the numerical default','No source variant,\nextra run','control first, then the sole diagonal feature measurement']:
 assert ' '.join(phrase.split()) in ' '.join(s.split()),phrase
for label,key in [('Full','full'),('Common finished','full')]:
 z=r[key]['full_ratio' if label=='Full' else 'common_ratio'];assert f'{label}&{z["n"]}&{z["base"]:.12f}&{z["cand"]:.12f}&{z["ratio"]:.12f}' in s
z=r['noise_full'];assert f'Original self-comparison&{z["n"]}&{z["base"]:.12f}&{z["cand"]:.12f}&{z["ratio"]:.12f}' in s
for text in ['Incumbents&9&5&621&166','Bounds&61&82&598&60','759 with a finite','635 base and 632 candidate','all five adverse\nincumbents and 82 weaker bounds are outside the sole target']:
 assert ' '.join(text.split()).lower() in ' '.join(s.split()).lower(),text
for pair in [a['full_limit_comparison_from_summary'][x] for x in ('final_gap','primal_gap','dual_gap')]:assert f'{pair[0]:.12f}&{pair[1]:.12f}' in s
for phrase in ['requires MIN and therefore refuses before ownership traversal','already retrieved the current\ninventory and cleared its plan','current\nvariable/row limits are not permanent original-dimension exclusions','no private copied marker or public sub-SCIP depth gate','does not consume the counted\ncall limit','one-counted-call registration does not imply one dispatch','no whole-solve inactivity, zero-overhead, unique-cause','not a unique cause, random-noise proof or zero\nmarginal feature cost']:
 assert ' '.join(phrase.split()).lower() in ' '.join(s.split()).lower(),phrase
n=note.read_text();assert 'no private copied marker or public sub-SCIP depth guard' in n and 'current-model recognition' in n and 'does not consume the call counter' in n
result={'status':'PASS','scope':'Independent saved-record/data-wording transcription only. Original CSV objective/bound/reference/time/node strings checked without recalculating statistics; no raw reclassification, C++ source review, solver/suite, shared edit or PDF/build validation. Existing audit and root numerical judgment retain distinct scopes.','draft_sha256':sha(draft),'root_receipt_sha256':sha(rootp),'accepted_recommendation':'off','numerical_default':'off','used_runs_chronological':[40555497107,40578050914],'primary_and_sole_feature_run':40578050914,'generic_singleton_sgm_summary_omitted':True,'individual_nvs09_reported_values_and_self_context_match':True,'all_five_adverse_incumbents_values_senses_references_match':True,'all_82_weaker_bounds_values_senses_references_match':True,'no_normalized_max_value_transcription':True,'source_copy_and_DIDNOTRUN_caveats_preserved':True,'input_sha256':{str(p):sha(p) for p in (draft,note,rootp,qp,ap,cp)}}
(E/'report-decision-sections-transcription-review.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS:individual singleton framing/OFF/control scope and all5inc/82bound values/senses/refs match saved records.')
