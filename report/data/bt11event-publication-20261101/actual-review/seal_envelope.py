from pathlib import Path
import json,hashlib,datetime,os,stat
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/delegated/publish-tooling-ninth-and-two-evidence-reports/output/review-bt11event-01')
assert O.is_absolute() and O.resolve()==O
def digest(b):return hashlib.sha256(b).hexdigest()
def put(n,v):
 p=O/n;assert not p.exists();p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def rec(p):
 b=p.read_bytes();return {'path':str(p.relative_to(O)),'bytes':len(b),'sha256':digest(b)}
assert not (O/'MANIFEST.json').exists() and not (O/'SEAL.json').exists()
r=json.loads((O/'receipt.json').read_text());assert r['verdict']=='PASS' and r['complete_assigned_actual_scope']
t=json.loads((O/'terminal-process-01.receipt.json').read_text());assert t['exit']==0
assert (O/'terminal-process-01.stderr').read_bytes()==b''
assert (O/'terminal-process-01.stdout').read_text()=='PASS: terminal frozen subject, active source,476 originals,R/H and complete affected report checks.\n'
g=json.loads((O/'terminal-guards.json').read_text());assert all(g['checks'].values()) and all(x['exact_initial_equal'] for x in g['states'].values())
ledger=[json.loads(l) for l in (O/'inputs.jsonl').read_text().splitlines()]
inputs={}
for x in ledger:
 p=Path(x['path']);assert p.is_absolute()
 key=(x['bytes'],x['sha256']);v=inputs.setdefault(str(p),{})
 v[key]=v.get(key,0)+1
put('exact-input-map.json',{'read_log':'inputs.jsonl','unique_paths':len(inputs),'read_observations':len(ledger),'scope':'Actual bytes hashed by fresh readers. Multiple observations and all distinct observed versions retained; this is not retrospective recovery of initial transcript-only shell streams.','paths':[{'path':p,'versions':[{'bytes':k[0],'sha256':k[1],'observations':v} for k,v in sorted(versions.items())]} for p,versions in sorted(inputs.items())]})
attempts=[]
for p in sorted(O.rglob('*.receipt.json')):
 attempts.append({'receipt':rec(p),'data':json.loads(p.read_text()),'stdout':rec(p.with_name(p.name.removesuffix('.receipt.json')+'.stdout')) if p.with_name(p.name.removesuffix('.receipt.json')+'.stdout').exists() else None,'stderr':rec(p.with_name(p.name.removesuffix('.receipt.json')+'.stderr')) if p.with_name(p.name.removesuffix('.receipt.json')+'.stderr').exists() else None})
put('exact-attempt-map.json',{'saved_tool_process_attempts':attempts,'inline_transcript_limits':'bootstrap-and-own-limits.json; late-inline-syntax-failure.json; initial-attempts.json; review-count-correction.json','original_failed_results_preserved':['all-prose-table-unit-fidelity-01.json','all4-full-JSON-ordered-render-fidelity.json','bounded-prior-body-text-reuse.json','all17-wordbox-geometry.json'],'programs':'All retained programs DATA ONLY; no recovery by rerun.'})
put('cost-and-recovery.json',{'scope':'Paid actual affected documentary review, including every duplicate read/hash, image display, retained mistake and correction; no scientific/native measurement.','CPU_wall_peak_memory':'Complete total unmeasured; tool durations and UTC are administrative only.','native_time_avoided_solves_payoff':'Unknown/unestablished','cleanup':'None performed by this review; no savings or zero-parent-deletion claim.','recovery':'Verify detached SEAL -> MANIFEST -> every payload size/hash; use exact-input-map and exact-prior-review-reuse-map to recover original data at actual bound absolute paths. Do not execute retained programs or recreate missing original streams.','sealing_wrapper_limit':'This fresh final metadata-only envelope writer is saved and inventoried; its actual original terminal stdout/exit remains in the tool transcript. No strict complete own administrative-stream-retention PASS is claimed.','next_owner':'Parent publisher only; stop sealed.'})
payloads=[];directories=[]
for p in sorted(O.rglob('*')):
 mode=p.lstat().st_mode
 assert not stat.S_ISLNK(mode),str(p)
 if stat.S_ISDIR(mode):directories.append(str(p.relative_to(O)))
 else:
  assert stat.S_ISREG(mode),str(p)
  assert p.name not in ['MANIFEST.json','SEAL.json'],str(p)
  payloads.append(rec(p))
put('MANIFEST.json',{'schema':1,'status':'COMPLETE_ASSIGNED_ACTUAL_BT11_EVENT_REVIEW_PASS','root':str(O),'inventory_excludes':['MANIFEST.json','SEAL.json'],'payload_file_count':len(payloads),'payload_bytes':sum(x['bytes'] for x in payloads),'directories':directories,'files':payloads,'cycle_free':'Manifest excludes itself and detached SEAL. Payloads do not contain their own hashes. SEAL binds manifest, review, receipt and terminal guard.'})
m=rec(O/'MANIFEST.json')
put('SEAL.json',{'schema':1,'status':'STOP_SEALED','verdict':'PASS','complete_assigned_actual_scope':True,'required_findings':[],'unresolved_new_affected_objections':[],'historical_objections_unwaived':True,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest':m,'review':rec(O/'review.md'),'receipt':rec(O/'receipt.json'),'terminal_guards':rec(O/'terminal-guards.json'),'terminal_process':rec(O/'terminal-process-01.receipt.json'),'payload_file_count':len(payloads),'payload_bytes':sum(x['bytes'] for x in payloads),'subject_sha256':'ea15f4400ccff98f9842ec2158383096f8c04f0c8fffb68bee1fcdfd9a00dde1','main_pdf_sha256':'eedee57db1aef874856ebf436476e979ff72ee36479dd81b36539593915a035b','all476_originals_exact_unstaged':True,'R_HEAD_status_empty_index_unchanged':True,'H_clean_at':'255831890a6a446257916e8f9e2df039976a9456','no_new_SOURCE_math_DATA_admin_native_vote':True,'all_retained_programs':'DATA ONLY','publication':'Parent only; reviewer stops sealed','self_hash_cycle':False})
# Read-only final envelope verification. Nothing is written after SEAL.
assert json.loads((O/'SEAL.json').read_text())['manifest']==rec(O/'MANIFEST.json')
assert len([p for p in O.rglob('*') if p.is_file()])==len(payloads)+2
assert all(rec(O/x['path'])==x for x in payloads)
print(json.dumps({'status':'STOP_SEALED','verdict':'PASS','output':str(O),'payload_file_count':len(payloads),'payload_bytes':sum(x['bytes'] for x in payloads),'MANIFEST':rec(O/'MANIFEST.json'),'SEAL':rec(O/'SEAL.json')},indent=2))
