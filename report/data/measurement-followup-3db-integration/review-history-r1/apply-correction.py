"""ROOT fixes A1 without changing science, code, DATA, PDF or old freeze."""
from pathlib import Path
import json,hashlib,shutil,gzip,datetime,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=R/'report/data/measurement-followup-3db-integration';D=B/'final-actual-reviews-3db-r2';H=O/'review-history-r1';P=O/'work-remaining.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def h(data):return hashlib.sha256(data).hexdigest()
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
old_manifest=O/'publication-inputs.json';assert sha(old_manifest)=='6bbdb1d6d271681a6d0dac296470a3dd69a757bfa258d564c694e9ab3ad8ecee';old=json.loads(old_manifest.read_text());assert all(sha(R/p)==v for p,v in old['publication_files'].items());assert sha(R/'report/main.pdf')=='b87bf452afb596b499eae400a16537dad9f73decfc9d0cb3692ead0195dd7d11'
assert not H.exists();H.mkdir();before=sha(P);shutil.copyfile(P,H/'work-remaining.pre-A1.json')
paths=set(json.loads((B/'report-followup-3dbdf18/publication-paths.json').read_text()));copies=[];original_reviews={}
for role in ['a','b']:
 source=B/'final-actual-reviews-3db'/role;receipt=json.loads((source/'receipt.json').read_text());assert receipt.get('full_scope') is True;assert receipt.get('verdict')==('FAIL' if role=='a' else 'PASS');original_reviews[role]={'verdict':receipt['verdict'],'receipt_original_sha256':sha(source/'receipt.json'),'review_original_sha256':sha(source/'review.md'),'task_identity':'root-followup-3db-actual-'+role+'-r1','original_T3_thread':'thread:delegated-task:command%3Amcp%3A85109adb-23a6-45b4-bd27-d67c9c627df3%3Adelegate-task%3Aroot-followup-3db-actual-'+role+'-r1'}
 for f in source.rglob('*'):
  if not f.is_file():continue
  data=f.read_bytes();rel=f.relative_to(source);compress=len(data)>=131072 and f.suffix.lower() not in ['.png','.jpg','.pdf','.gz'];dst=H/role/rel
  if compress:dst=dst.with_name(dst.name+'.gz')
  dst.parent.mkdir(parents=True,exist_ok=True);assert not dst.exists();stored=gzip.compress(data,mtime=0) if compress else data
  with dst.open('xb') as out:out.write(stored)
  assert (gzip.decompress(dst.read_bytes()) if compress else dst.read_bytes())==data
  paths.add(str(dst.relative_to(R)));copies.append({'role':role,'original_path':str(rel),'original_sha256':h(data),'original_bytes':len(data),'published_path':str(dst.relative_to(R)),'stored_sha256':sha(dst),'stored_bytes':len(stored),'transport':'gzip' if compress else 'exact'})
for name in ['task.txt']:
 src=B/'final-actual-reviews-3db'/name;dst=H/('original-'+name);shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
src=B/'report-followup-3dbdf18/background-delegations.json';dst=H/'original-delegations.json';shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
# Derive membership from the actual adopted tranche, rather than adding a guessed name.
j=json.loads(P.read_text());tranche=json.loads((R/'report/data/measured-topic-extension/tranche.json').read_text());expected=[entry['feature'] for entry in tranche['admissions']];assert len(expected)==4 and expected[-1]=='discopt-onehot-transport-floor';assert j['accepted_first_admissions']==expected[:-1]
j['accepted_first_admissions']=expected
assert 'The87slots' in j['not_a_PR_commitment'];j['not_a_PR_commitment']=j['not_a_PR_commitment'].replace('The87slots','The 86 slots',1);dump(P,j)
assert j['counts']['conditional_first_port_slots']-len(expected)==86
assert [e['family'] for e in j['families'] if e['ports'].get('discopt')=='accepted_measured_OFF']==['JC02','JC03','IM02']
# R1 manifest stays byte-identical. Its old planning bytes resolve through this exact preimage.
assert sha(H/'work-remaining.pre-A1.json')==before==old['publication_files'][str(P.relative_to(R))]
record={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ROOT':'/root','finding':'A1','status':'CORRECTED_PENDING_TWO_FRESH_WHOLE_ACTUAL_REVIEWS','current_path':str(P.relative_to(R)),'preimage_path':str((H/'work-remaining.pre-A1.json').relative_to(R)),'before_sha256':before,'after_sha256':sha(P),'exact_changes':{'accepted_first_admissions':'Actual four adopted tranche feature IDs; appended discopt-onehot-transport-floor.','not_a_PR_commitment':'87 -> 86 unmeasured conditional slots; plain spacing corrected.'},'R1_manifest_path':str(old_manifest.relative_to(R)),'R1_manifest_sha256':sha(old_manifest),'R1_review_results':original_reviews,'all_original_review_outputs_preserved':len(copies),'R1_old_changed_input_resolution':{str(P.relative_to(R)):str((H/'work-remaining.pre-A1.json').relative_to(R))},'history_semantics':'R1 manifest and both complete original reviews are retained capture-time history. Their old inventory preimage is exact; neither vote approves R2.','attempted_B_stop':{'reason':'R1 inputs required correction; stop a superseded running review before edits.','task_cancel_returned':'completed','effect':'B had already completed normally; its original PASS is preserved unchanged. No active review was interrupted by input edits.'},'PDF_changed':False,'source_science_code_DATA_receipts_tranche_history_pins_changed':False,'current_admission_list':expected,'conditional_unmeasured_slots':86,'new_whole_actual_reviews_required':2,'no_merge_default_baseline_tag_or_dispatch_change':True}
dump(H/'transport.json',{'schema':1,'files':copies,'controls_self_excluded':['transport.json','ROOT-A1-correction.json'],'scope':'Complete original R1 reviewer outputs preserved with exact decoded bytes; no original vote rewritten.'});dump(H/'ROOT-A1-correction.json',record)
script=H/'apply-correction.py';shutil.copyfile(Path(__file__),script)
for p in H.rglob('*'):
 if p.is_file():paths.add(str(p.relative_to(R)))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert not paths&set(protected);assert all(sha(R/p)==v for p,v in protected.items());assert sha(old_manifest)=='6bbdb1d6d271681a6d0dac296470a3dd69a757bfa258d564c694e9ab3ad8ecee'
dump(B/'report-followup-3dbdf18/publication-paths.json',sorted(paths));nul=D/'stage-paths.nul';nul.write_bytes(b''.join(p.encode()+b'\0' for p in sorted(paths)));subprocess.run(['git','-C',str(R),'add','-f','--pathspec-from-file='+str(nul),'--pathspec-file-nul'],check=True);dump(D/'correction-result.json',record);print(json.dumps({'status':'A1_CORRECTED','review_outputs_preserved':len(copies),'current_inventory_sha256':sha(P),'old_freeze_unchanged':sha(old_manifest),'owned':len(paths),'PDF_unchanged':sha(R/'report/main.pdf')}))
