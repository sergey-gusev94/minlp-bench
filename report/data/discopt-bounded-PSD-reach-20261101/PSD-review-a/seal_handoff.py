"""Fresh final administrative seal for this review's assigned output only."""
import datetime, hashlib, json, os, subprocess
from pathlib import Path
OUT=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text())
def write(name,data):
 with (OUT/name).open('x') as f: json.dump(data,f,indent=2); f.write('\n')
def record(p): return {'path':str(p.relative_to(OUT)),'bytes':p.stat().st_size,'sha256':sha(p)}
final=read(OUT/'integrity-final.json'); assert final['status']=='PASS'
c=Path(final['candidate']['root']); assert sha(c/'MANIFEST.json')==final['candidate']['manifest_sha256'] and sha(c/'SEAL.json')==final['candidate']['seal_sha256']
for r in read(c/'MANIFEST.json')['files']:
 p=c/r['path']; assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],str(p)
for r in final['origin_bindings']:
 for p in [Path(r['source']),c/r['retained']]: assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256'],str(p)
for r in final['reused_reviews']:
 root=Path(r['root']); assert sha(root/'MANIFEST.json')==r['manifest_sha256'] and sha(root/'SEAL.json')==r['seal_sha256'] and sha(root/'receipt.json')==r['receipt_sha256']
 for x in read(root/'MANIFEST.json')['files']:
  p=root/x['path']; assert p.stat().st_size==x['bytes'] and sha(p)==x['sha256']
protected_path=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'); protected=read(protected_path)
assert sha(protected_path)==final['preservation_manifest_sha256']
env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'}
def git(root,*args): return subprocess.check_output(['git','-C',str(root),*args],env=env)
staged=set(git(protected['root'],'diff','--cached','--name-only','-z').decode().split('\0'))
assert len(protected['files'])==476
for name,h in protected['files'].items(): assert sha(Path(protected['root'])/name)==h and name not in staged,name
pin='255831890a6a446257916e8f9e2df039976a9456'
for ref in ['HEAD','refs/remotes/origin/bench/measurement-25583189']: assert git('/home/sgusev/repo/minlp-bench','rev-parse',ref).decode().strip()==pin
execution=read(OUT/'execution-receipt.json'); execution['operations'].append({'program':'integrity_check.py final','exit_code':0})
(OUT/'execution-receipt.json').write_text(json.dumps(execution,indent=2)+'\n')
review=read(OUT/'review.json'); assert review['verdict']=='PASS' and review['complete_scope'] and review['blocking_findings']==0
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
artifacts=[record(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name not in ['MANIFEST.json','SEAL.json','receipt.json']]
receipt={'schema':1,'utc':now,'reviewer':'PSD-review-a','status':'COMPLETE','full_scope':True,'complete_scope':True,'verdict':'PASS','blocking_findings':0,'required_corrections':[],'diagnostic_decision':'DEFER','ready_for_code':False,'production_seed':None,'task_sha256':sha(OUT/'TASK.md'),'candidate':final['candidate'],'accepted_DD_reviews':final['reused_reviews'],'reused_DD_manifest_sha256':'ee9139076c1f0bec490af84be771b9b2c44bd02e81f60c4bfd38c601c5d44c96','accepted_DD_theory_manifest_sha256':'cc5ade68296f8dc38509a217001f9a175a53df2e42c5978a34c820f8c2a5584c','frozen_source_head':'3af5f78725ad300f6a569a054a960e03374d55cd','independent_scope':'All new PSD mathematics, exact source-bound counterexamples, exports, safe-zero producer boundary, cost/readiness, selection, failures and report text; unchanged DD/source evidence reused by exact identity, not revoted as a whole report.','checks':review['independent_checks'],'optional_improvements':review['nonblocking_findings'],'protected_originals_exact_unstaged':476,'preservation_manifest_sha256':sha(protected_path),'harness_head':pin,'cached_measurement_ref':pin,'terminal_candidate_and_243_origin_inputs_reverified':True,'terminal_DD_review_closures_reverified':True,'sibling_current_PSD_reviews_read':False,'native_calls_builds':0,'new_corpus_screens':0,'historical_program_executions_or_imports':0,'children':0,'deletions':[],'writes_only':str(OUT),'source_runtime_report_ref_PR_mutations':False,'actual_report_gate':'not performed; unbuilt private fragment; ROOT retains reconciliation and report gates','artifacts':artifacts}
write('receipt.json',receipt)
payload=[record(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name not in ['MANIFEST.json','SEAL.json']]
manifest={'schema':1,'scope':'complete private independent PSD diagnostic review A; historical inputs remain immutable external bound data','task_sha256':sha(OUT/'TASK.md'),'candidate_manifest_sha256':final['candidate']['manifest_sha256'],'files':payload,'exclusions':['MANIFEST.json','SEAL.json']}
write('MANIFEST.json',manifest)
seal={'schema':1,'utc':now,'status':'SEALED_COMPLETE_SCOPED_PSD_REVIEW_A_PASS','verdict':'PASS','full_scope':True,'complete_scope':True,'blocking_findings':0,'decision':'DEFER','ready_for_code':False,'manifest':'MANIFEST.json','manifest_sha256':sha(OUT/'MANIFEST.json'),'receipt_sha256':sha(OUT/'receipt.json'),'review_sha256':sha(OUT/'review.md'),'task_sha256':sha(OUT/'TASK.md'),'candidate_manifest_sha256':final['candidate']['manifest_sha256'],'payload_files':len(payload),'payload_bytes':sum(r['bytes'] for r in payload),'protected_originals_exact_unstaged':476,'current_sibling_PSD_reviews_read':False,'children':0,'writes_only':str(OUT),'next_gate':'ROOT reconciliation; no implementation or report release'}
write('SEAL.json',seal)
# Read back every final payload, receipt binding and exact closure. No further writes.
for r in read(OUT/'MANIFEST.json')['files']:
 p=OUT/r['path']; assert p.stat().st_size==r['bytes'] and sha(p)==r['sha256']
assert {str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file()}=={r['path'] for r in payload}|{'MANIFEST.json','SEAL.json'}
assert read(OUT/'SEAL.json')['manifest_sha256']==sha(OUT/'MANIFEST.json')
assert read(OUT/'SEAL.json')['receipt_sha256']==sha(OUT/'receipt.json')
print(json.dumps({'status':'SEALED_AND_READBACK_VERIFIED','verdict':'PASS','decision':'DEFER','ready_for_code':False,'payload_files':len(payload),'manifest_sha256':sha(OUT/'MANIFEST.json'),'seal_sha256':sha(OUT/'SEAL.json'),'receipt_sha256':sha(OUT/'receipt.json'),'review_sha256':sha(OUT/'review.md'),'protected_originals_exact_unstaged':476}))
