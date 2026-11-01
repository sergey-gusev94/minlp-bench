#!/usr/bin/env python3
"""Fresh final review-only custody checks and exhaustive seal; no scientific engine."""
import hashlib, json, os, subprocess, sys, traceback
from pathlib import Path
from datetime import datetime, timezone
OUT=Path(__file__).resolve().parent
AUTHOR=OUT.parent.parent/'ROOT-two-independent-source-theory-tasks-20261101/bt11-current-bound-filter-authority'
ENV={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; ENV['GIT_OPTIONAL_LOCKS']='0'
def sha(b): return hashlib.sha256(b).hexdigest()
def bind(p,relative=False):
 p=Path(p); assert p.is_file() and not p.is_symlink(); b=p.read_bytes()
 return {'path':str(p.relative_to(OUT) if relative else p),'bytes':len(b),'sha256':sha(b)}
def write(name,d):
 p=OUT/name; assert not p.exists(), name; p.write_text(json.dumps(d,indent=2)+'\n')
commands=[]
def git(root,*args):
 argv=['git','-C',str(root),*args]; p=subprocess.run(argv,env=ENV,capture_output=True)
 commands.append({'argv':argv,'status':p.returncode,'stdout_bytes':len(p.stdout),'stdout_sha256':sha(p.stdout),'stderr':p.stderr.decode()})
 assert p.returncode==0,commands[-1]
 return p.stdout
try:
 auth=json.loads((OUT/'authentication.receipt.json').read_text())['result']; assert auth['passed']
 # Recheck complete frozen packet, including exhaustiveness and no duplicate list entries.
 frozen=[]
 for name,rows in auth['payloads'].items():
  paths=[]
  for old in rows:
   x=bind(old['path']); assert x['sha256']==old['sha256'] and x['bytes']==old['bytes']; paths.append(Path(x['path']).name)
  assert len(paths)==len(set(paths))
  expected=set(paths)|({name} if name=='seal.json' else {'MANIFEST.json','seal.json'})
  assert expected=={p.name for p in AUTHOR.iterdir() if p.is_file()}
  frozen.append({'list':name,'entries':len(paths),'exact_and_exhaustive':True})
 rechecks=[]
 for old in auth['top']+auth['external']:
  x=bind(old['path']); assert (x['bytes'],x['sha256'])==(old['bytes'],old['sha256']); rechecks.append(x)
 sources=[]
 for old in auth['sources']:
  raw=git('/home/sgusev/repo/scip-dev','cat-file','blob',old['revision']+':'+old['source_path'])
  blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
  assert (len(raw),sha(raw),blob)==(old['bytes'],old['sha256'],old['blob']); sources.append(old)
 # Independent final protected-file hashes and staged intersection, no full R-status claim.
 pm=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'); data=json.loads(pm.read_text()); root=Path(data['root'])
 staged=git(root,'diff','--cached','--name-only','-z').decode().split('\0'); protected=[]
 for name,h in data['files'].items():
  x=bind(root/name); x.update(expected_sha256=h,exact=x['sha256']==h,staged=name in staged); protected.append(x)
 head=git('/home/sgusev/repo/minlp-bench','rev-parse','HEAD').decode().strip()
 status=git('/home/sgusev/repo/minlp-bench','status','--porcelain=v1','--untracked-files=all').decode()
 passed=len(protected)==476 and all(x['exact'] and not x['staged'] for x in protected) and head=='255831890a6a446257916e8f9e2df039976a9456' and status==''
 assert passed
 write('protection-after.receipt.json',{'program':bind(__file__),'python':sys.version,'protected_manifest':bind(pm),'count':476,'protected':protected,'H_head':head,'H_status':status,'staged_protected':[],'passed':passed,'git_environment':'all inherited GIT_* stripped; GIT_OPTIONAL_LOCKS=0','commands':commands})
 read_receipts=[]; selected=[]
 for p in sorted(OUT.glob('*.receipt.json')):
  d=json.loads(p.read_text())
  if 'status' in d: assert d['status']==0
  read_receipts.append(bind(p,True))
  r=d.get('result',{})
  if 'selections' in r: selected.append({'receipt':bind(p,True),**r})
 hand=json.loads((OUT/'hand-checks-v1.result.json').read_text()); assert hand['status']==0 and len(hand['checks'])==4
 write('source-coverage.json',{'revision':'b4a481d944097755c652877421d4d40ba043f3fa','complete_sources':sources,'selected_reads':selected,'complete_diff':bind(AUTHOR/'b4-lp-var-diff-v1.txt'),'whole_source_tree_reviewed':False,'transitive_held_implementations_acquired':False})
 write('final-recovery.receipt.json',{'program':bind(__file__),'python':sys.version,'frozen_author_lists':frozen,'external_and_instruction_rechecks':rechecks,'complete_sources':sources,'source_recovery':'git cat-file blob <revision>:<source_path>, in /home/sgusev/repo/scip-dev; stripped GIT_* and GIT_OPTIONAL_LOCKS=0; compare full byte count, SHA256 and blob identity','local_recovery':'All unique outputs retained at this exclusive OUTPUT; final manifest and terminal seal bind them. Source views also recoverable by exact selections and immutable object.','cleanup':{'deleted_paths':[],'actual_bytes_freed':0,'unique_evidence_discarded':False},'passed':True})
 write('execution-ledger.json',{'program':bind(__file__),'python':sys.version,'argv':sys.argv,'reader_receipts':read_receipts,'fixed_calculation':bind(OUT/'hand-checks-v1.result.json',True),'inline_administrative_reader_versions':'administrative-reader-snippets.txt (reconstructed source; original tool transcript)','administrative_displays':'administrative-history.md; original tool transcript plus complete exact input recovery','failed_executions':[],'display_limits':['initial preserved manifest display truncated','combined old-review/source displays truncated; material reread in focused ranges','first focused BT06 range preceded requested capture paragraph; correct lines subsequently read'],'retained_input_programs_executed':False,'native_calls':0,'children':0,'outside_OUTPUT_writes':0,'sealer_stdout':'terminal counts and seal SHA256 printed in tool transcript; recoverable from MANIFEST.json and seal.json','sealer_stderr':'','sealer_status_on_success':0})
 findings=[{'id':'N01','blocking_for_this_review':False,'limit':'Missing complete current capture and source-to-native adapter'},{'id':'N02','blocking_for_this_review':False,'limit':'Missing explicit acceptance/preservation policy for all optional native outputs'},{'id':'N03','blocking_for_this_review':False,'limit':'Named probing/all-column/cutoff-conversion/transitive API implementations remain held'},{'id':'N04','blocking_for_this_review':False,'limit':'Missing exact producer/export, repeated authentic workload and total payoff'}]
 write('verdict.json',{'reviewer':'Independent bounded BT11 contract review A','completed_utc':datetime.now(timezone.utc).isoformat(),'verdict':'PASS','full_scope':True,'full_scope_applies_to':'THIS NEW BOUNDED CONTRACT ONLY; frozen author MANIFEST and seal identified below','reviewed_manifest':bind(AUTHOR/'MANIFEST.json'),'reviewed_seal':bind(AUTHOR/'seal.json'),'task':bind(OUT/'TASK.md'),'review_common':bind(OUT.parent/'REVIEW-COMMON.md'),'review':bind(OUT/'review.md',True),'coverage':bind(OUT/'coverage.md',True),'input_authentication':bind(OUT/'authentication.receipt.json',True),'source_coverage':bind(OUT/'source-coverage.json',True),'required_findings':[],'required_corrections':[],'nonblocking_findings':findings,'manual_traces_reviewed':[f'H{i:02d}' for i in range(1,22)],'fresh_fixed_rational_calculation_groups':4,'accepted_old_BT11_core_sha256':'b454c8136be9385a957b7f48ebdc06321afd68e7d0cbb88b8b9a703fb6705983','historical_reviews_reused_only_at_original_scope':True,'author_payloads_rehashed':34,'author_seal_entries_rehashed':35,'indexed_references_authenticated':40,'unique_nonprotection_external_files':47,'external_files_including_protected_manifest':48,'immutable_b4_sources_authenticated':4,'complete_source_hashing_is_not_whole_file_semantic_approval':True,'production_disposition':'DEFER','ready_for_code':False,'actual_report_integration_reviewed':False,'performance_qualified':False,'native_correctness_authority':False,'observer_or_implementation_authorized':False,'optional_output_loss_accepted':False,'scientific_report_ROOT_adoption':False,'new_official_SOURCE_math_DATA_vote':False,'protected_files_before_after_exact_unstaged':476,'H_head':head,'H_clean':True,'cleanup_bytes_freed':0,'status':'SEALED_INDEPENDENT_REVIEW_STOP_FOR_ROOT'})
 payloads=[bind(p,True) for p in sorted(OUT.iterdir()) if p.is_file()]
 write('MANIFEST.json',{'scope':'Independent complete bounded review A of new BT11 source/theory contract only','convention':'Every pre-manifest regular OUTPUT file including assigned TASK; no self-hash. Terminal seal additionally binds manifest.','files':payloads,'payload_bytes':sum(x['bytes'] for x in payloads),'external_references':'authentication.receipt.json, final-recovery.receipt.json, protection-before.receipt.json, protection-after.receipt.json and source-coverage.json'})
 entries=payloads+[bind(OUT/'MANIFEST.json',True)]
 write('seal.json',{'status':'SEALED_INDEPENDENT_REVIEW_STOP_FOR_ROOT','verdict':'PASS','full_scope':True,'scope':'THIS NEW BOUNDED CONTRACT ONLY','ready_for_code':False,'actual_report_integration_reviewed':False,'performance_qualified':False,'production_disposition':'DEFER','optional_output_loss_accepted':False,'observer_or_code_release':False,'scientific_report_ROOT_adoption':False,'convention':'Every regular OUTPUT file except seal.json itself; no circular self-hash','files':entries,'protected_files':476,'protected_exact_unstaged_before_after':True,'H_clean_at':head,'cleanup_bytes_freed':0})
 assert {p.name for p in OUT.iterdir()}=={e['path'] for e in entries}|{'seal.json'}
 for e in entries:
  x=bind(OUT/e['path'],True); assert x==e
 print(json.dumps({'status':0,'verdict':'PASS','manifest_payloads':len(payloads),'seal_entries':len(entries),'seal_sha256':bind(OUT/'seal.json')['sha256'],'manifest_sha256':bind(OUT/'MANIFEST.json')['sha256'],'protected':476,'cleanup_bytes_freed':0}))
except Exception:
 failure={'program':bind(__file__),'python':sys.version,'argv':sys.argv,'status':1,'stderr':traceback.format_exc(),'commands':commands}
 (OUT/'seal-review-v1.failure.json').write_text(json.dumps(failure,indent=2)+'\n')
 print(failure['stderr']); sys.exit(1)
