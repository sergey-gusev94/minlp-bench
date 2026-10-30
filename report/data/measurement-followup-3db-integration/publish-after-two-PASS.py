"""ROOT-only closeout. Run only after both R2 terminal review notices have been read."""
from pathlib import Path
import json,hashlib,datetime,subprocess,gzip,shutil,sys
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'final-actual-reviews-3db-r2';O=R/'report/data/measurement-followup-3db-integration';M=O/'r2/publication-inputs.json';EXPECTED='4e7994a72e90937e77e68a39fcee60a77e29162039f882524de7cc45e3d67ad2'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
assert sha(M)==EXPECTED;m=json.loads(M.read_text());assert all(sha(R/p)==v for p,v in m['publication_files'].items());assert sha(R/'report/main.pdf')==m['PDF']['sha256'];assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()=='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
# Receipts vary in field spelling; both must explicitly bind the exact final subject.
reviews=[]
for role in ['a','b']:
 source=D/role;j=json.loads((source/'receipt.json').read_text());assert j.get('verdict')=='PASS' and j.get('full_scope') is True
 assert not j.get('unresolved_findings',[]) and not j.get('unresolved_required_findings',[]) and not j.get('required_findings',[]) and not j.get('required_corrections',[])
 enc=json.dumps(j);assert EXPECTED in enc and m['PDF']['sha256'] in enc
 review=source/'review.md';assert review.is_file()
 # Verify any own output manifest member list before preservation.
 reviewmeta=j.get('review',j.get('review_md',{}));assert not reviewmeta.get('sha256') or sha(review)==reviewmeta['sha256']
 reviews.append({'role':role,'reviewer_identity':'root-followup-3db-actual-'+role+'-r2','T3_thread':'thread:delegated-task:command%3Amcp%3A85109adb-23a6-45b4-bd27-d67c9c627df3%3Adelegate-task%3Aroot-followup-3db-actual-'+role+'-r2','provider_model':'Inherited Codex gpt-6.1-sol, no model override or signed attestation claimed','verdict':'PASS','full_scope':True,'receipt_original_sha256':sha(source/'receipt.json'),'review_original_sha256':sha(review)})
assert len({r['T3_thread'] for r in reviews})==2
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert len(protected)==476 and all(sha(R/p)==v for p,v in protected.items())
paths=set(json.loads((B/'report-followup-3dbdf18/publication-paths.json').read_text()));copies=[];destroot=O/'actual-reviews-r2';assert not destroot.exists()
for role in ['a','b']:
 source=D/role
 for f in source.rglob('*'):
  if not f.is_file():continue
  data=f.read_bytes();rel=f.relative_to(source);compress=len(data)>=131072 and f.suffix.lower() not in ['.png','.jpg','.pdf','.gz'];dst=destroot/role/rel
  if compress:dst=dst.with_name(dst.name+'.gz')
  dst.parent.mkdir(parents=True,exist_ok=True)
  with dst.open('xb') as out:out.write(gzip.compress(data,mtime=0) if compress else data)
  assert (gzip.decompress(dst.read_bytes()) if compress else dst.read_bytes())==data
  paths.add(str(dst.relative_to(R)));copies.append({'role':role,'original_path':str(rel),'original_sha256':hashlib.sha256(data).hexdigest(),'original_bytes':len(data),'published_path':str(dst.relative_to(R)),'stored_sha256':sha(dst),'transport':'gzip' if compress else 'exact'})
for f in ['task.txt','delegation-results.json']:
 dst=destroot/('ROOT-'+f);shutil.copyfile(D/f,dst);paths.add(str(dst.relative_to(R)))
p=destroot/'transport.json';dump(p,{'schema':1,'files':copies,'scope':'Complete two fresh whole-R2 reviewer outputs; controls and raw output exact/lossless, no vote rewritten.'});paths.add(str(p.relative_to(R)))
for review in reviews:
 role=review['role'];review['receipt']={'path':str((destroot/role/'receipt.json').relative_to(R)),'sha256':sha(destroot/role/'receipt.json')};review['review']={'path':str((destroot/role/'review.md').relative_to(R)),'sha256':sha(destroot/role/'review.md')}
gate={'schema':1,'ROOT':'/root','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','actual_report_integration_reviewed':True,'publication_inputs':{'path':str(M.relative_to(R)),'sha256':sha(M)},'PDF':m['PDF'],'two_fresh_whole_actual_reviews':reviews,'all_required_findings_resolved':True,'R1_A1_resolution':{'path':str((O/'review-history-r1/ROOT-A1-correction.json').relative_to(R)),'sha256':sha(O/'review-history-r1/ROOT-A1-correction.json'),'R1_A_FAIL_and_B_PASS_preserved':True,'no_R1_vote_transferred':True},'main_counts':m['current']['documents']['main'],'theory':{'completed_families':25,'remaining_families':20,'conditional_first_slots':90,'first_admitted_OFF':4,'unmeasured_conditional_slots':86,'qualified_unaccepted':1,'other_reviewed_unmeasured':45,'unreviewed_slots':40},'IM02_first_admission':{'actual_admission_accepted':True,'source':'90d0dd45e64262ca1977cc7a8eaf3004b34b5200','baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','run':'41036228871','ROOT_judgment':'OFF','override':False,'receipt':m['IM02_first_admission'],'normalization_and_source_qualification_adopted':True,'authority':'ROOT accepts original two independent official DATA votes and OFF judgment, exact normalization and reviewed schema3 placement; this final gate closes actual report/admission approval after two NEW complete PASS reviews. Frozen pending/required flags describe pre-gate capture and are not rewritten.'},'source_history':{'schema':3,'descriptor_sha256':m['source_history_sha256'],'tranche_sha256':m['tranche_sha256'],'first_ports':4,'measurements':5,'successors':1,'matrix_records':66,'ledger_rows':77,'published_prefixes_and_all_old_receipts_preserved':True},'SCIP_JC04':{'complete_unaccepted_report_integrated':True,'official_DATA_accepted':False,'ROOT_performance_judgment':'PENDING','new_measured_admission':False},'native_science_limits':'IM08/BT02/BT10/OT05 and compactIM02 native source/cost gates stay deferred. Stronger13117floor is mathematical only. JC01 sealed theory and next mathematical diagnostic are not part of this25-family report.','OT02_separate_authority':m['OT02_source_continuation'],'clock_separate_engineering':m['deadline_repair'],'source_code_release_from_this_gate':False,'experiment_dispatch_from_this_gate':False,'source_physics_DATA_or_new_native_execution_changed_by_A1':False,'verification':{'focused_tool_cases':53,'two_fresh_reviewers_independently_replayed_53':True,'actual_compiler_sources':791,'graph_sources':766,'canonical_artifacts':30,'active_index_checker_reads':1206,'protected_unchanged_unstaged':476,'archives_unchanged':True},'merge_authorized':False,'default_baseline_tag_changes_authorized':False,'publication':'ROOT approves this exact reviewed batch for commit/push; successful remote publication and Git object verification are recorded separately.'}
p=O/'root-integration.json';assert not p.exists();dump(p,gate);paths.add(str(p.relative_to(R)));script=O/'publish-after-two-PASS.py';shutil.copyfile(Path(__file__),script);paths.add(str(script.relative_to(R)))
assert not paths&set(protected);dump(B/'report-followup-3dbdf18/publication-paths.json',sorted(paths));nul=D/'publication-stage-paths.nul';nul.write_bytes(b''.join(p.encode()+b'\0' for p in sorted(paths)));subprocess.run(['git','-C',str(R),'add','-f','--pathspec-from-file='+str(nul),'--pathspec-file-nul'],check=True)
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().strip('\0').split('\0'));assert staged<=paths and not staged&set(protected);assert all(sha(R/p)==v for p,v in m['publication_files'].items());assert sha(M)==EXPECTED;assert all(sha(R/p)==v for p,v in protected.items())
summary={'status':'ROOT_GATE_WRITTEN_AND_OWNED_PATHS_STAGED','gate_path':str(p),'gate_sha256':sha(p),'review_count':2,'owned':len(paths),'staged':len(staged),'PDF_sha256':sha(R/'report/main.pdf'),'protected':476,'not_committed_or_pushed_by_this_script':True};dump(D/'precommit-closeout.json',summary);print(json.dumps(summary))
