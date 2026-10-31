#!/usr/bin/env python3
"""Primary constrained authority preparation; preferred report packet awaits sealing."""
import hashlib,json
from pathlib import Path
C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-constrained'
def pin(path,expected):
 data=path.read_bytes();sha=hashlib.sha256(data).hexdigest();assert sha==expected,(str(path),sha,expected)
 return json.loads(data),{'path':str(path),'sha256':sha}
root,rp=pin(C/'constrained-counts/scip-corrected-ab5d7f0d/decision-delegated-final-40822539609-v2.json','0c0bf5c6d66f5878e5c8e6c9d993830916cb39d1da087ab0b266c23bf21512f7')
accepted,ap=pin(C/'campaign-adjudication/scip-constrained-counts-scip-corrected-ab5d7f0d-40822539609/accepted-final-packet-v2.json','d3c6e047cf7346b689d3f1ffadf69f13191f581914416886a9e3a5c65053db4b')
for d in [root,accepted]:
 assert d['solver']=='scip' and d['feature']=='constrained-counts' and d['source_epoch']=='scip-corrected-ab5d7f0d'
 assert d.get('run',d.get('run_id'))==40822539609 and d['candidate']=='79281b5eeb511ea980046f4acd3418c8103dec24'
 assert d['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
 assert d.get('accepted_recommendation',d.get('recommendation'))==d['numerical_default']=='off' and d['explicit_default_override'] is False
assert accepted['used_runs']==[40822539609,40779254550,40817702688]
assert accepted['packet']['judgment']['sha256']==rp['sha256']
peer,pp=pin(Path(accepted['packet']['independent_judgment_review']['path']),accepted['packet']['independent_judgment_review']['sha256'])
assessment,sp=pin(Path(accepted['packet']['bounded_source_assessment']['path']),'89b09b896545e0a1818cfa02b2663eadfd5d210da7c5b5addd22f1d76338af74')
cohort=root['original_cohort'];assert cohort['selector']['count']==0 and cohort['selector']['names']==[] and cohort['selector']['sha256']=='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
for metrics in [cohort['metrics'],root['matching_current_self_noise']['original_cohort']]:
 assert metrics['instances']==0 and metrics['sgm']=={'base':None,'cand':None} and metrics['sgm_ratio'] is None
 assert metrics['both_finished']==0 and metrics['both_finished_sgm']=={'base':None,'cand':None} and metrics['both_finished_sgm_ratio'] is None
q=root['paired_limit_quality'];assert (q['worse_incumbents'],q['weaker_bounds'],q['adverse_union'],q['overlap'],q['adverse_inside'],q['adverse_outside'])==(32,284,301,15,0,301)
record={'status':'PRIMARY EXTERNAL PREPARATION PASS; preferred frozen packet and LIVE report binding pending','parent_public':'5458c066','run':40822539609,'candidate':root['candidate'],'baseline':root['baseline'],'canonical':rp,'accepted':ap,'independent_judgment_review':pp,'source_resource_assessment_v2':sp,'recommendation':'off','full_default':'off','override':False,'original_empty_selector':cohort['selector'],'affected_and_common_means_ratios':None,'quality':{'directions':316,'cases':301,'worse_incumbents':32,'weaker_bounds':284,'overlap':15,'inside':0,'outside':301},'used_runs':accepted['used_runs'],'used_run_roles':root['used_run_roles'],'source_policy_expectation':'Pure exact original and live AST validation visits every child and validates original attainer before fixing all mapped coordinates, including epigraph. No solution-check callbacks or Boolean-only point-checker policy imported.','resource_caveat_expectation':'Stored linear-row entries remain uncharged and uncapped, owner lookups may take up to513 each, and original duplicates remain.500000 is not a total-operation or wall-time bound; no corpus trigger, answer bug, unique cause or supported substantial revision established.','expected_append':{'old_master':48,'old_ledger':56,'new_master':49,'new_ledger':57,'latest_main_ON_OFF':[41,13,28],'current_AB5_ON_OFF':[11,4,7],'historical_pending_ON_OFF':[8,1,7],'original_pending':[9,8,1],'separate_a61_revision_pending':True},'scope':'Exact saved authority and canonical scope preparation only. No report worktree reads, original raw/source custody reads, formula execution, source/math audit, tests, solves, remote actions or final integrated report approval.','findings':[]}
target=O/'authority-preparation.json';target.write_text(json.dumps(record,indent=2)+'\n');print(str(target),hashlib.sha256(target.read_bytes()).hexdigest())
