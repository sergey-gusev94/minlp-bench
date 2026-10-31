"""Fresh private packet hash/receipt writer; no solver or archived-code execution."""
import pathlib,json,hashlib,datetime
O=pathlib.Path(__file__).resolve().parent
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,value):(O/name).write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
subject=O/'REVIEW-SUBJECT-r2.json';sh=digest(subject)
assert sh=='7ac88cd9f6fd967ab14a97b90914c0fbec10b656f5d61294c635c99b1a486cb3'
for s,h in json.loads(subject.read_text())['files'].items():assert digest(O/s)==h,s
reviews={}
for role in ['a','b']:
 p=O/f'reviews/{role}/receipt-r2.json';j=json.loads(p.read_text());assert j['verdict']=='PASS' and not j['required_findings']
 assert j.get('subject_sha256',j.get('review_subject_sha256'))==sh
 reviews[role]={'reviewer':j['reviewer'],'receipt':str(p.relative_to(O)),'sha256':digest(p),'verdict':'PASS','required_findings':[]}
assert json.loads((O/'math-checks.json').read_text())['all_pass']
assert json.loads((O/'protected-after.json').read_text())['status_identical_to_before']
assert json.loads((O/'page-inspection.json').read_text())['pages']==15
terminal={'MANIFEST.json','RECEIPT.json','SEAL.json'}
files={str(p.relative_to(O)):{'bytes':p.stat().st_size,'sha256':digest(p)} for p in sorted(O.rglob('*')) if p.is_file() and str(p.relative_to(O)) not in terminal}
write('MANIFEST.json',{'schema':1,'scope':'Complete private theory refinement, retained inputs/preimages/reviews/builds/checks/handoff; no runtime archive','excluded_terminal_controls':sorted(terminal),'files':files})
write('RECEIPT.json',{'schema':1,'status':'SEALED_PRIVATE_REFINEMENT_TWO_SCOPED_PASSES','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest_sha256':digest(O/'MANIFEST.json'),'review_subject_sha256':sh,'reviews':reviews,'two_native_children_completed':True,'independent_roles':2,'author_exact_assertions':59,'reviewer_a_exact_assertions':48,'reviewer_b_exact_assertions':88,'component_pages_personally_inspected':15,'complete_v1_derivation_retained':True,'unchanged_v1_reviews_reused':True,'required_findings':[],'task_sha256':digest(O/'inputs/THEORY-TASK.md'),'authority_sha256':digest(O/'inputs/AUTHORITY.json'),'authority_inputs_verified_before_and_after':True,'protected476_exact_unstaged_before_and_after':True,'report_status_identical_before_after':True,'report_head':'fd84b47211a65092a4ac08d8927ad8e04929453d','immutable_candidate':'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c','immutable_baseline':'8740242d1688072bd9b444cc106a5b2370ccad86','ready_for_code':False,'actual_report_integration_reviewed':False,'both_feature_holds_remain':True,'SCIP_exact_transition_authorization':False,'all45_families_and_26_topics_47_assessments_13_ON_34_OFF_unchanged':True,'solver_import_build_test_solve_native_executions':0,'archived_program_executions':0,'remote_git_PR_experiment_actions':0,'production_or_shared_report_changes':False,'historical_native_archive_rehashed':False,'runtime_attested':False,'speed_or_correctness_gain_or_new_finish_claim':False,'limitations':'scope-and-limitations.md and page-inspection.json; native/source/consumer gates and optional LP cap remain pending'})
write('SEAL.json',{'schema':1,'manifest_sha256':digest(O/'MANIFEST.json'),'receipt_sha256':digest(O/'RECEIPT.json'),'acyclic':True,'graph':'SEAL -> RECEIPT, MANIFEST; RECEIPT -> MANIFEST and review payloads; MANIFEST -> payloads, excluding all three terminal controls','ready_for_code':False,'actual_report_integration_reviewed':False})
print('Payloads:',len(files));print('SEAL SHA256:',digest(O/'SEAL.json'))
