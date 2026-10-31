"""Fresh private packet hash/protection controls; no execution of any archived program."""
from pathlib import Path
import hashlib,json,subprocess,datetime
P=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,obj): (P/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
expected='ee93a0067a83f4dd0c8e533d5e7fef990caac2ce83749907af1f8ef02659e8a5'
assert sha(P/'REVIEW-SUBJECT.json')==expected
for rel,e in json.loads((P/'REVIEW-SUBJECT.json').read_text())['files'].items():
 assert (P/rel).stat().st_size==e['bytes'] and sha(P/rel)==e['sha256'],rel
# Reviewer final receipt must bind this exact subject and explicitly pass scope.
rp=P/'reviews/receipt.json';review=json.loads(rp.read_text());assert review['subject']['sha256']==expected
assert review['status']=='ACCEPT_PRIVATE_SCOPED_SOURCE_PARSER_COST_COMPONENT'
assert not review['findings']['required_unresolved']
assert review['ready_for_code'] is False and review['actual_report_integration_reviewed'] is False and review['report_integration_pending'] is True
for rel,e in review['artifacts'].items():
 assert (P/'reviews'/rel).stat().st_size==e['bytes'] and sha(P/'reviews'/rel)==e['sha256'],rel
protected=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text());root=Path(protected['root']);rows=[]
for rel,h in protected['files'].items():rows.append({'path':rel,'sha256':sha(root/rel),'matches':sha(root/rel)==h})
staged=subprocess.check_output(['git','-C',str(root),'diff','--cached','--name-only','-z']).decode().split('\0');hits=sorted(set(staged)&set(protected['files']));assert len(rows)==476 and all(x['matches'] for x in rows) and not hits
write('protected-after.json',{'files':rows,'count':len(rows),'staged_protected':hits,'all_hashes_match':True})
excluded=['MANIFEST.json','RECEIPT.json','SEAL.json'];files={}
for p in sorted(P.rglob('*')):
 if p.is_file() and str(p.relative_to(P)) not in excluded:
  files[str(p.relative_to(P))]={'bytes':p.stat().st_size,'sha256':sha(p)}
write('MANIFEST.json',{'schema':1,'scope':'Private complete source/parser/cost audit, actual originals, decoded maps, author/reviewer evidence and report component; external archive/data bindings are references, no native runtime attestation','excluded_terminal_controls':excluded,'files':files})
write('RECEIPT.json',{'schema':1,'status':'SEALED_PRIVATE_SOURCE_REACH_HANDOFF','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest_sha256':sha(P/'MANIFEST.json'),'review_subject_sha256':expected,'independent_reviewer':'/root/source_map_review','review_receipt':'reviews/receipt.json','review_receipt_sha256':sha(rp),'review_report':'reviews/review.md','review_report_sha256':sha(P/'reviews/review.md'),'review_scope':'complete12 official sources/maps, affected parser/domain/cost/component; unchanged coverage reused; no whole-report/SOURCE/DATA/native/performance vote','author_math_schema_data_checks':60,'official_set_identities':1609,'available_authenticated_official_identities':1609,'header_only_examination_count':1597,'header_screen_count_including_fully_decoded':1609,'complete_official_source_decodes':12,'whole_affine_originals_in_complete_subset':0,'unexamined_bodies':1597,'next_seed':'binary-square objectives on authenticated original integer lattice {0,1}, with affine original rows; st_miqp1 only qualified example in12; source research only','ready_for_code':False,'actual_report_integration_reviewed':False,'report_integration_pending':True,'solver_imports':0,'solver_executions':0,'native_build_test_executions':0,'archived_program_executions':0,'remote_actions':0,'production_or_shared_report_changes':0,'protected_files_before_after_matching_unstaged':476,'both_feature_holds_remain':True,'scip_exact_transition_authorized':False,'baseline_default_tag_epoch_registry_ledger_algorithm_pin_advice_counts_changed':False,'pdf_produced':False,'material_prior_versions_preserved':True,'required_findings_remaining':[],'all_children_finished':True})
write('SEAL.json',{'schema':1,'manifest_sha256':sha(P/'MANIFEST.json'),'receipt_sha256':sha(P/'RECEIPT.json'),'review_subject_sha256':expected,'ready_for_code':False,'actual_report_integration_reviewed':False,'report_integration_pending':True,'acyclic':True,'graph':'SEAL -> MANIFEST,RECEIPT,REVIEW-SUBJECT; RECEIPT -> MANIFEST,review receipt/report; MANIFEST -> all payloads except three terminal controls; REVIEW-SUBJECT -> reviewed payloads.'})
for rel,e in files.items():assert sha(P/rel)==e['sha256'] and (P/rel).stat().st_size==e['bytes']
print(json.dumps({'payload_files':len(files),'manifest_sha256':sha(P/'MANIFEST.json'),'receipt_sha256':sha(P/'RECEIPT.json'),'seal_sha256':sha(P/'SEAL.json'),'protected_matching_unstaged':476},indent=2))
