#!/usr/bin/env python3
"""Tiny additive saved publication binding. Preserve the sealed DATA review."""
from pathlib import Path
import json,hashlib,datetime
C=Path('/home/sgusev/work/minlp-campaign');W=Path('/home/sgusev/worktrees/minlp-campaign-report');O=C/'topic-restructure/next-data-current-ab5-aliases';D=C/'measured-decisions/scip-corrected-ab5d7f0d';H={}
def rd(p):
 b=p.read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def eq(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
core=js(O/'integration-review.json');eq(O/'integration-review.json','7dfa8945a94637844745147a6ab7ad42327b554f4c91bd1faef7aeff1b6388c5')
pub=js(D/'scip-binary-aliases-final-40809990538-publication.json');eq(D/'scip-binary-aliases-final-40809990538-publication.json','fd08c891613deab62bc3ba1857801a42e62fed752e2ff38969369d47505c77a9')
reg=js(D/'registry-final-off-aliases-40809990538/receipt.json');eq(D/'registry-final-off-aliases-40809990538/receipt.json','ac7b47db969d69c62d3e9075287a6ef6d17764f12d77200f3028b1eebd38af9b')
for key in ['accepted_packet','canonical_judgment','body','publication_manifest','factual_reader']:
 x=pub[key];eq(Path(x['path']),x['sha256'])
r=js(Path(pub['canonical_judgment']['path']));ac=js(Path(pub['accepted_packet']['path']));manifest=js(Path(pub['publication_manifest']['path']));fact=js(Path(pub['factual_reader']['path']))
assert pub['canonical_judgment']['sha256']=='d9746931bb2c44e140cd06104c264cc6260ca7e302c4cbb744566bbdadcd8ce2' and pub['accepted_packet']['sha256']=='9b41ece7f578efe76e11a6fb5ced1f2352f9060df327f8fe80308e561bfc5833'
assert pub['commit']==r['candidate']==ac['candidate']==manifest['candidate']=='2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9'
assert pub['baseline']==r['baseline']==ac['baseline']==manifest['baseline']==manifest['pr_base_sha']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and manifest['pr_base_ref']=='baseline/corrected-20261028'
assert pub['source_epoch']==r['source_epoch']==reg['source_epoch']=='scip-corrected-ab5d7f0d' and pub['run_id']==reg['run_id']==40809990538
assert pub['pr']==r['pr']==ac['pr']==manifest['pr']=='https://github.com/sergey-gusev94/scip-dev/pull/6'
assert pub['status']=='body_updated_verified' and pub['remote_state']=='open' and pub['merged_at'] is None and pub['branch_default'] is False and manifest['default']=='FALSE'
assert pub['recommendation']==pub['numerical_default']==r['accepted_recommendation']==r['numerical_default']=='off' and pub['explicit_default_override']==r['explicit_default_override']==False
assert pub['body']['sha256']==pub['remote_body_sha256']==manifest['body']['sha256']=='4ea81463f13ef3e73755a1fcbc9aa6ad729a707c0a498da6ad8f248757259184'
assert fact['result']=='PASS' and fact['findings']==[] and fact['input_hash_mismatches']==[] and fact['body']['sha256']==pub['body']['sha256'] and fact['manifest']['sha256']==pub['publication_manifest']['sha256']
assert pub['historical_a767_820_files_changed'] is False and pub['source_default_tag_merge_or_server_action'] is False
ch=reg['changes'];assert ch['recommendation']==ch['full_protocol_numerical_default']=='off' and ch['branch_default'] is False
assert ch['root_decision_sha256']==pub['canonical_judgment']['sha256'] and ch['accepted_decision_packet_sha256']==pub['accepted_packet']['sha256'] and ch['decision_body_sha256']==pub['body']['sha256'] and ch['decision_publication_sha256']==H[str(D/'scip-binary-aliases-final-40809990538-publication.json')]
assert ch['used_runs']==r['used_runs']==[40809990538,40779254550] and ch['historical_measurements_retained'] is True and reg['historical_canonical_files_overwritten'] is False and reg['source_default_tag_or_server_mutation'] is False
# No numerical/prefix replay: exact hashes from the sealed review still bind the
# entire current matrix and ledger after this metadata-only addition.
for rel in ['report/data/campaign-decisions/measured-decisions.json','report/decisions.csv']:eq(W/rel,core['input_sha256'][rel])
sm=js(W/'report/data/campaign-execution/current-source-chapters.json');row=next(x for x in sm['features'] if x['solver']=='scip' and x['feature']=='binary-aliases');assert row['candidate']==r['candidate'] and row['corrected_published_base']==r['baseline'] and row['current_performance_judgment_sha256']==pub['canonical_judgment']['sha256']
expected={'current_measured_PR_body_sha256':pub['body']['sha256'],'current_measured_PR_publication_sha256':H[str(D/'scip-binary-aliases-final-40809990538-publication.json')]}
observed={k:row[k] for k in expected if k in row}
for k,v in observed.items():assert v==expected[k],k
out={'status':'PASS','findings':[],'reviewed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Additive exact saved publication/registry receipt, current source-head/base/default/judgment/body identities and unchanged DATA matrix/ledger hash bindings only. No numerical, raw, source, mathematical, tests, remote query or operator-status review.','sealed_core_review_sha256':H[str(O/'integration-review.json')],'core_review_unchanged':True,'publication_sha256':H[str(D/'scip-binary-aliases-final-40809990538-publication.json')],'registry_sha256':H[str(D/'registry-final-off-aliases-40809990538/receipt.json')],'recorded_head':r['candidate'],'recorded_base':r['baseline'],'recorded_PR':pub['pr'],'recorded_state':'open/unmerged','branch_default':False,'full_protocol_default':'off','accepted_recommendation':'off','override':False,'body_sha256':pub['body']['sha256'],'saved_remote_body_hash_matches_local':True,'factual_reader_bound_PASS':True,'historical_master_and_ledger_hashes_unchanged_since_core':True,'historical_registry_role':'Saved registry receipt reports two historical run rows and three publication rows unchanged. This addendum binds that receipt; live daemon registry reconciliation is not repeated.','expected_source_map_publication_fields':expected,'observed_source_map_publication_fields':observed,'owner_source_map_publication_fields_pending':observed!=expected,'replaces_only_core_pending_publication_boundary':True,'does_not_change_core_metrics_or_judgment':True,'runtime_restart_PID_session_scope':'Excluded; separate operator/process observation. No new DATA or performance event.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'actual-publication-review.json').write_text(json.dumps(out,indent=2)+'\n');print('ACTUAL PUBLICATION ADDENDUM PASS',hashlib.sha256((O/'actual-publication-review.json').read_bytes()).hexdigest());print('owner_source_fields_pending',out['owner_source_map_publication_fields_pending']);print('checker',out['checker_sha256'])
