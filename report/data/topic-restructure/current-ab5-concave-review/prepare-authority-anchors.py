#!/usr/bin/env python3
"""External concave packet preparation; no report worktree or original custody replay."""
import hashlib,json
from pathlib import Path
C=Path('/home/sgusev/work/minlp-campaign');O=C/'topic-restructure/next-data-current-ab5-concave'
B=C/'scip-baseline-transition/report-preparation/scip-concave-cardinality-corrected-40822530083'
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def load(path,expected):
 actual=digest(path);assert actual==expected,(str(path),actual,expected)
 return json.loads(path.read_text()),{'path':str(path),'sha256':actual}
check,cp=load(B/'checklist.json','709d3c2cd88d0d03ba73c71bb6a5fdf8b4c995142f6881244658c6bb7805db56')
root,rp=load(Path(check['accepted_judgment']['path']),check['accepted_judgment']['sha256'])
accepted,ap=load(Path(check['accepted_packet']['path']),check['accepted_packet']['sha256'])
for d in [root,accepted]:
 assert d['feature']=='concave-cardinality' and d['solver']=='scip' and d['source_epoch']=='scip-corrected-ab5d7f0d'
 assert d['candidate'].startswith('7b1a') and d['baseline']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
 assert d.get('run',d.get('run_id'))==40822530083
 assert d.get('accepted_recommendation',d.get('recommendation'))==d['numerical_default']=='off'
 assert d['explicit_default_override'] is False
 if 'used_runs' in d:assert d['used_runs']==[40822530083,40779254550,40817702688]
assert accepted['packet']['judgment']['sha256']==rp['sha256']
assert check['coverage_checks']['coverage_equals_full'] is True and check['coverage_checks']['outside_cases']==0
assert check['coverage_checks']['outside_means_and_ratios'] is None
outputs={}
for filename,sha in check['output_hash_manifest'].items():
 p=B/filename;assert digest(p)==sha;outputs[filename]={'path':str(p),'sha256':sha}
assert len(outputs)==21
assert len(check['portable_saved_record_hashes'])==33
portable={}
for filename,sha in check['portable_saved_record_hashes'].items():
 p=B/'saved-records'/filename;assert digest(p)==sha;portable[filename]={'path':str(p),'sha256':sha}
assert check['peer_review']['status']=='PASS' and check['peer_review']['findings']==[]
_,peer=load(Path(check['peer_review']['path']),check['peer_review']['sha256'])
result={'status':'EXTERNAL PREPARATION PASS; integrated report binding awaits LIVE','parent_public':'0b7c09b0','run':40822530083,'candidate':root['candidate'],'baseline':root['baseline'],'recommendation':'off','numerical_default':'off','override':False,'canonical':rp,'accepted':ap,'checklist':cp,'external_peer':peer,'outputs':outputs,'portable_saved_records':portable,'coverage':check['coverage_checks'],'used_runs':accepted['used_runs'],'used_run_roles':root['used_run_roles'],'expected_append':{'old_master':47,'old_ledger':55,'new_master':48,'new_ledger':56,'latest_main_ON_OFF':[40,13,27],'current_AB5_ON_OFF':[10,4,6],'historical_native_pending_ON_OFF':[8,1,7],'original_pending':[10,8,2],'separate_aggregate_revision_pending':True},'scope':'Exact external canonical/accepted/output/portable custody hashes and profile/cohort roles only. Original76 raw/source custody inputs remain referenced, not reopened. No W read, raw reclassification, formula, source/math audit, tests, solver or remote actions.','findings':[]}
target=O/'authority-preparation.json';target.write_text(json.dumps(result,indent=2)+'\n');print(str(target),digest(target))
