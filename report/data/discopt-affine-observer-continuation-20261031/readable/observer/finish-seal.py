"""Final custody and file seal. No numerical/native imports or calls."""
import datetime,hashlib,json,pathlib,subprocess
B=pathlib.Path(__file__).resolve().parent
D='/home/sgusev/repo/discopt-dev'
def ref(p):
 b=pathlib.Path(p).read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
target=json.loads((B/'review-target.json').read_text())
for p,r in target['files'].items():assert ref(B/p)==r,p
assert subprocess.check_output(['git','-C',D,'rev-parse','HEAD'],text=True).strip()=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
assert not subprocess.check_output(['git','-C',D,'status','--porcelain'],text=True)
before=json.loads((B/'custody-before.json').read_text());root=pathlib.Path(before['protected_root'])
status={l[3:]:l[:2] for l in subprocess.check_output(['git','-C',str(root),'status','--porcelain=v1','--untracked-files=all'],text=True).splitlines()}
for p,r in before['protected'].items():
 assert ref(root/p)=={k:v for k,v in r.items() if k!='status'} and status[p]==r['status'],p
reviews={}
for who in ('a','b'):
 p=B/'reviews'/who/'review.md';text=p.read_text();assert 'PASS' in text and ref(B/'review-target.json')['sha256'] in text
 reviews[who]={'path':str(p.relative_to(B)),**ref(p)}
files={str(p.relative_to(B)):ref(p) for p in sorted(B.rglob('*')) if p.is_file() and str(p.relative_to(B)) not in ('receipt.json','completion.json')}
receipt={'schema':1,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'New local diagnostic only; original failed-compile source and full before-reservation procedural compliance are not certified. No production/source clearance.','target':ref(B/'review-target.json'),'reviews':reviews,'files':files}
(B/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
completion={'schema':1,'status':'REVIEWED_LOCAL_DIAGNOSTIC_HANDOFF_WITH_DISCLOSED_LIMITS','ready_for_code':False,'source_commit':(B/'diagnostic-commit.txt').read_text().strip(),'branch':'diag/root-transaction-observer','restored_clean_head':'90d0dd45e64262ca1977cc7a8eaf3004b34b5200','all476_original_report_files_exact_UNSTAGED':True,'installed_extension_symlink_prior_refs_artifacts_preserved':True,'actual_post_OA_state_and_16_certified_warm_owner_rows_observed':True,'no_material_local_LP_objective_strengthening':True,'no_speed_claim':True,'quota':json.loads((B/'budget.json').read_text()),'actual_ordinary_solves':7,'failed_setup_solve_reservations':1,'two_independent_scoped_reviews':reviews,'target':ref(B/'review-target.json'),'receipt':ref(B/'receipt.json'),'report':ref(B/'report.md'),'report_ready_tex':ref(B/'report-ready.tex'),'both_solver_feature_comparison_holds':'RETAINED','procedural_and_observation_limits':['Failed compile source not separately sealed before build; logs retained; successful final build source-bound.','Original probe slots grouped automatic deliveries; post-execution correction from27 to29 disclosed within32.','Individual candidate nonexport reasons and internal numerical warm/cold fallback counters not observed.'],'next':'Add per-candidate dispositions and actual warm/fallback work snapshots and requalify affected diagnostic contracts under a new bounded release; rebuild/requalify after accepted shared ordered-coefficient cancellation correction before any production pilot. ROOT retains acceptance/report/baseline/experiment release.','remote_PR_push_dispatch_count_default_tag_merge':False,'reviewers_new_native_work':0,'max_live_agents':3}
(B/'completion.json').write_text(json.dumps(completion,indent=2)+'\n')
print(json.dumps({'receipt':ref(B/'receipt.json'),'completion':ref(B/'completion.json'),'files':len(files),'ready_for_code':False},indent=2))
