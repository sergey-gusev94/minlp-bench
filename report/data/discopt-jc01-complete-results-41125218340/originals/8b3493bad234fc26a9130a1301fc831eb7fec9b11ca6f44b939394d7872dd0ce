"""Seal this independently authored saved-data intake. Stdlib, read-only Git."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess

OUT=Path(__file__).resolve().parent
RUN=OUT.parents[1]
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')

def sha(b): return hashlib.sha256(b).hexdigest()
def info(p):
    b=p.read_bytes()
    return {'path':str(p.relative_to(OUT)) if p.is_relative_to(OUT) else str(p),'bytes':len(b),'sha256':sha(b)}
def dump(p,x): (OUT/p).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')

findings=json.loads((OUT/'findings.json').read_text())
assert len(findings)==82 and all(x['pass'] for x in findings)
assert (OUT/'audit.stderr').read_bytes()==b''
registers=[]
for p in sorted((OUT/'registers').glob('*.jsonl')):
    records=[json.loads(l) for l in p.read_text().splitlines()]
    registers.append({**info(p),'records':len(records)})
dump('register-index.json',{'status':'PRELIMINARY_UNACCEPTED','format':'JSONL; each line is one complete record. Empty registers contain zero bytes and explicitly mean zero matching cases.','registers':registers})

preserved=json.loads((B/'preserved-worktree.json').read_text())
root=Path(preserved['root'])
staged=set(subprocess.run(['git','-C',str(root),'diff','--cached','--name-only','-z'],check=True,capture_output=True).stdout.decode().split('\0'))
bad=[]
staged_protected=[]
for p,h in preserved['files'].items():
    if sha((root/p).read_bytes())!=h: bad.append(p)
    if p in staged: staged_protected.append(p)
canonical=json.loads((RUN/'download-receipt.json').read_text())
canonchecks=[]
for item in canonical['files']:
    p=RUN/item['path']; b=p.read_bytes()
    canonchecks.append({'path':str(p),'bytes':len(b),'sha256':sha(b),'exact':sha(b)==item['sha256'] and len(b)==item['bytes']})
zipinfo=info(RUN/'artifact-13013710485.zip')
assert len(preserved['files'])==476 and not bad and not staged_protected
assert all(x['exact'] for x in canonchecks) and zipinfo['sha256']==canonical['zip_sha256']
dump('final-preservation.json',{'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'protected_manifest':info(B/'preserved-worktree.json'),'protected_count':476,'changed_protected':bad,'staged_protected':staged_protected,'canonical_files':canonchecks,'canonical_zip':zipinfo,'all_pass':True,'global_report_HEAD_PDF_index_immutability_claim':False,'mutable_SCIP_checkout_inspected':False})

analysis=json.loads((OUT/'analysis.json').read_text())
bound=['report.md','data-review-brief.md','analysis.json','findings.json','input-manifest.json','register-index.json','protected-files.json','final-preservation.json','audit.py','audit.stdout','audit.stderr','audit.initial.stdout','exploration-history.md','reconstructed-instances.csv','reconstructed-summary.json','cache-contract.json','seal.py']
receipt={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PRELIMINARY_UNACCEPTED','role':'Independent saved-results intake analyst','run_id':41125218340,'candidate':'bd5948afd2051bf44833dd07fbbbf405dbbea83c','baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','measured_harness':'255831890a6a446257916e8f9e2df039976a9456','option':'DISCOPT_RECIPROCAL_RESOURCE_CERTIFICATE=1','declared_cohort':['stockcycle'],'independent_checks':{'total':82,'passed':82,'failed':0},'reconstruction':{'classifications':3218,'csv_pairs':1609,'csv_exact_bytes':True,'summary_every_field_and_serialization_exact':True,'report_full_table_rows_exact':1609,'report_complete_narrative_byte_reconstruction':False,'base_raw_and_csv_identity_origin':40616068911,'historical_noise_reference':40441271447,'historical_noise_cohort_from_raw':True},'numerical_default':'OFF','official_DATA_vote':False,'ROOT_source_performance_judgment_or_admission':False,'server_activation':'UNKNOWN','canonical_artifact_zip':zipinfo,'canonical_files':canonchecks,'source_mechanism':{'git_commit':'bd5948afd2051bf44833dd07fbbbf405dbbea83c','path':'python/discopt/modeling/core.py','whole_blob_sha256':'c63eae9f8d6fe6a1f01032b5989b145559d17ca39d0a0c9a6fb9c20d762f917e','interpretation':'Static deadline replacement mechanism is consistent with observed field erasure; server route and per-case causality remain unobserved.'},'remaining_gaps':analysis['unresolved'],'execution_scope':{'newly_authored_stdlib_data_math_hash_only':True,'read_only_git':True,'saved_programs_imported_or_executed':False,'scientific_checkers_producers_executed':False,'calculator_executed':False,'measured_harness_executed':False,'solvers_native_tests_builds_recovery_helpers_executed':False,'new_solves':False,'workflow_PR_calls_remote_polling':False,'shared_R_solver_harness_notes_ref_index_writes':False,'mutable_SCIP_inspection':False,'children':False},'protected_count_exact_unstaged_at_closeout':476,'bound_outputs':[info(OUT/p) for p in bound],'acyclic_manifest_rule':'Receipt binds report/evidence. output-manifest.json binds all authored files including receipt and excludes only itself.'}
dump('receipt.json',receipt)
files=[info(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='output-manifest.json']
dump('output-manifest.json',{'schema':1,'status':'PRELIMINARY_UNACCEPTED','root':str(OUT),'excluded_self':['output-manifest.json'],'files':files})
print(json.dumps({'status':'PRELIMINARY_UNACCEPTED','files':len(files),'checks_passed':82,'failed':0,'receipt':info(OUT/'receipt.json'),'report':info(OUT/'report.md'),'analysis':info(OUT/'analysis.json'),'output_manifest':info(OUT/'output-manifest.json'),'canonical_zip_sha256':zipinfo['sha256']},indent=2))
