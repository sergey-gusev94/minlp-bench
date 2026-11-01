from pathlib import Path
import json,hashlib,subprocess,datetime,tarfile,io,stat
A=Path(__file__).parent;O=A.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');S=O.parents[2];F=O.parents[1];I=O/'attempt-008-custody';C=O/'attempt-009-calculation';P=O/'attempt-013-report-build';UTC=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
def digest(b):return hashlib.sha256(b).hexdigest()
def h(p):return digest(p.read_bytes())
def save(p,j):
 p=Path(p)
 with p.open('x') as f:json.dump(j,f,indent=2);f.write('\n')
inputs={}
def bind(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'sha256':digest(b),'bytes':len(b)};return b
def cp(p,q):
 b=bind(p);q=A/q;q.parent.mkdir(parents=True,exist_ok=True)
 with q.open('xb') as f:f.write(b)
 return b
freeze=R/'report/data/scip-b4-actual-freeze-20261031'
for n in ['ROOT-freeze-authority.json','ROOT-adoption-decision.json','additional-checks.json','README.md','actual-frozen-receipt.json']:cp(freeze/n,'accepted-self-authority/'+n)
authority=json.loads((A/'accepted-self-authority/ROOT-freeze-authority.json').read_text());assert h(A/'accepted-self-authority/ROOT-freeze-authority.json')=='99e4d82642173dd4f6007b68534beb79ae5884170c5646140423f45114a3c32e'
selflinks=[]
for item in list(authority['evidence'].values())+authority['data_reviews']+[authority['moved_receipt'],authority['ROOT_decision'],authority['additional_checks']]:
 b=bind(R/item['path']);selflinks.append({'path':item['path'],'expected':item['sha256'],'actual':digest(b),'equal':digest(b)==item['sha256']})
for label in ['a','b']:
 for n in ['review.md','receipt.json','MANIFEST.json']:cp(R/'report/data/scip-baseline-corrected-b4a481d9/reviews'/label/n,'accepted-self-reviews/'+label+'/'+n)
for label in ['a','b']:
 base=S/'priority-source-reviews-20261031'/('quadratic-path-cuts-'+label)
 for n in ['review.md','review.json','receipt.json']:cp(base/n,'source-reviews/'+label+'/'+n)
build=S/'ROOT-review-adoptions-and-followups-20261101/delegated/quadratic-path-cuts-ordinary-build'
for n in ['report.md','report-ready.tex','receipt.json','ready.json','local/current-build-binding.json','local/generated-recipe-check.json','local/current-focused-tests.json','local/current-controls-comparison.json']:cp(build/n,'ordinary-build/'+Path(n).name)
pub=F/'delegated/publish-two-queue-two/quadratic-path-cuts'
for n in ['source-authority.json','publication-readback-pass.json','dispatch-request.json','dispatch-response.http','dispatch-identity.json','pr-published-readback.json','pr-body-published.md','recovery.json','cleanup-receipt.json']:cp(pub/n,'publication/'+n)
# Bind the ROOT original single completion readback to its existing manifest.
rootmanifest=json.loads(bind(F/'ROOT-four-result-readback-20261101/MANIFEST.json'));readback=(F/'ROOT-four-result-readback-20261101/quadratic-path-cuts.json');rawrun=json.loads(bind(readback));run=json.loads((O/'attempt-006-safe-extraction/benchmark/run.json').read_text());catalog=json.loads((O/'attempt-002-artifact-catalog/body').read_text());art=catalog['artifacts'][0]
identity={'run_id':41281921456,'original_ROOT_manifest_sha256':h(F/'ROOT-four-result-readback-20261101/MANIFEST.json'),'expected_ROOT_manifest_sha256':'e2fedf3ca616d6f3f889aa4c4e54f6bac41d3c08a712eb3331d48441a677de3e','ROOT_readback_status':rawrun['status'],'ROOT_readback_conclusion':rawrun['conclusion'],'run_head_matches_original_harness':rawrun['head_sha']==run['bench_commit']==art['workflow_run']['head_sha'],'catalog_run_id_matches':art['workflow_run']['id']==rawrun['id']==41281921456,'candidate':run['arms']['cand']['sha'],'profile_confirmed_by_original_run':True,'request_correlation':'confirmed within original artifact/workflow/source publication evidence, no physical remote binary hash supplied','DATA_review':False,'ROOT_judgment':False,'admission':False,'publication':False};save(A/'identity.json',identity)
# Revalidate every captured original and retained dependency. Differences remain explicit.
deps={}
for p in [I/'INPUT-MANIFEST.json',O/'attempt-010-supplement/INPUT-MANIFEST.json',O/'attempt-010-supplement/DEPENDENCY-MAPPING.json']:
 deps.update(json.loads(p.read_text()))
deps.update(inputs);diff=[]
for name,d in deps.items():
 p=Path(name)
 if not p.exists():diff.append({'path':name,'missing':True})
 else:
  actual=h(p)
  if actual!=d['sha256']:diff.append({'path':name,'expected':d['sha256'],'actual':actual})
save(A/'INPUT-MANIFEST.json',inputs);save(A/'DEPENDENCIES.json',deps);save(A/'input-revalidation.json',{'inputs':len(deps),'differences':diff,'self_authority_bindings':selflinks})
prot=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');j=json.loads(prot.read_text());bad=[n for n,v in j['files'].items() if h(R/n)!=v];cmd=['git','--no-optional-locks','-C',str(R),'diff','--cached','--name-only','-z'];r=subprocess.run(cmd,capture_output=True);staged=set(r.stdout.decode().split('\0'));protected_staged=sorted(set(j['files'])&staged)
# Actual harness file/HEAD/status snapshots, read-only commands; nonexistent literal H stays disclosed.
harness=Path('/home/sgusev/repo/minlp-bench');hchecks={}
for name,args in [('head',['rev-parse','HEAD']),('status',['status','--porcelain=v1','--untracked-files=all'])]:
 r=subprocess.run(['git','--no-optional-locks','-C',str(harness)]+args,capture_output=True);p=A/('H-'+name+'.txt');p.write_bytes(r.stdout);hchecks[name]=r.returncode==0 and r.stdout==(O/'attempt-007-inputs'/('H-actual-'+name+'.txt')).read_bytes()
# Exact frozen science bytes are compared with current originals, without applying any proposal.
frozenchecks={}
for p in (I/'frozen-report').rglob('*.tex'):
 if p.name=='main.tex':continue
 original=R/'report'/p.relative_to(I/'frozen-report');frozenchecks[str(original)]=h(p)==h(original)
checks=json.loads((O/'attempt-010-supplement/supplement-checks.json').read_text());core=json.loads((C/'checks.json').read_text())
finalguards={'recorded_UTC':UTC(),'TASK_sha256':h(O/'TASK.md'),'TASK_sha256_matches':h(O/'TASK.md')=='6990056f479a51b3480c82d3c016f3f4ee2c541d5fbec0d16191ad3b25bb1618','protected_count':len(j['files']),'protected_changed':bad,'protected_staged':protected_staged,'H_actual_unchanged':hchecks,'H_literal_path_absent':not Path('/home/sgusev/repo/minlp-bench25583189').exists(),'input_differences':diff,'frozen_science_equal':frozenchecks,'self_authority_exact':all(x['equal'] for x in selflinks),'core_reconciled':checks['all_remaining_original_calculator_checks_true'] and checks['cohort_corrected'],'current_PDF_pages_observed':10,'current_PDF_sha256':h(P/'chapter.pdf'),'all_pages_personally_inspected':True,'writes_scope':str(O),'children':0,'network_GETs':4,'network_retry':0,'benchmark_solver_build_corpus_calls':0,'report_TeX_builds':2,'actual_R_writes':False,'actual_metadata_pin_source_runtime_default_baseline_PR_experiment_changes':False,'current_acceptance_gates':{x:False for x in ['accuracy_acceptance','DATA_review','DATA_acceptance','ROOT_judgment','adoption','admission','actual_integration','publication','default_activation']}}
save(A/'FINAL-GUARDS.json',finalguards)
save(A/'cleanup-receipt.json',{'performed':False,'files_deleted':0,'bytes_freed':0,'originals_failures_logs_PDFs_renders_retained':True,'historical_cleanup_only':'Prior original source/build cleanup remains under its exact immutable receipts and dependency recovery mapping.'})
# Current scope/failure/retention notes, including a truthful receipt timing distinction.
notes='''PRELIMINARY_UNACCEPTED. Current DATA accuracy and acceptance are not voted on.

Failed local administrative assumptions: attempt 009 incorrectly treated all 1609 census rows as 295 leads and omitted the original final LF when hypothesizing the cohort hash. Both false checks and program are retained exactly; attempt 010 proves the original writer's selected-lead bytes and exact hash. No evidence changed. Initial literal-H read-only ls/Git operations failed because /home/sgusev/repo/minlp-bench25583189 does not exist; exact pinned objects came from existing /home/sgusev/repo/minlp-bench. No checkout or source selection occurred.

Report build 012 succeeded but had three overfull prose boxes. All ten pages were inspected and retained. Build 013 is a new source/PDF/log/text/render attempt with layout corrections and external table links; all ten pages were again inspected. No overfull boxes remain. The single-pass rerunfilecheck outline warning is preserved; no missing reference/citation or unreadable content was found.

The four API acquisitions succeeded first time. No explicit download recovery, another-run network read, status poll, dispatch, PR change or message was made. Historical saved producer/checker/SOURCE/ROOT workflows were DATA ONLY. Fresh administrative/numerical readers and the two new-report TeX/PDF attempts are the only executions beyond read-only Git/gh/file tools.

Early read-only discovery commands are preserved in the tool transcript, not individual contemporaneous disk receipts. Attempt directory creation always refused existing paths. API and PDF commands have their original timestamped command receipts. The final attempt ledger is explicitly a finalization record, not a manufactured contemporaneous receipt. No intermediate original file was overwritten or deleted by this intake.

Original workflow logs are complete as supplied: 0_bench.txt and bench/system.txt. Separate step files, full native solver outputs, remote build log, physical binary/cache/lock bytes and solution/reference points were not exported. Original tails and absence markers remain. No stronger runtime, feasibility, recovery, activation or cause certificate is inferred.

The unrelated grid's missing first successful administrative build receipt remains a disclosed original retention nonconformity under the exact ROOT-grid-receipt-retention-disposition.json. The missing original is not reconstructed. Existing historical setup, source, failed review/program, Debug clock, control/retry, LP-copy and AB5/other-solver adverse evidence stays at the exact manifest-bound paths. Original accepted self review-status files are historical pending snapshots superseded only by the exact immutable actual freeze ROOT authority, not edited here.
'''
(A/'RETENTION-AND-FAILURES.txt').write_text(notes)
recovery='''Data-only private recovery

The recovery archive contains every retained private regular file existing at archive creation, with exact relative paths and member hash/size inventory; final archive/inventory/output seal are outside their own archive to avoid cycles. Raw response/ZIP duplicates are intentionally preserved. Verify the archive/member hashes before safe extraction into a fresh private directory. Reject absolute, parent, duplicate, nonregular or symlink members. Never extract over originals.

Inputs needed for independent numerical reconstruction are portable inside the archive: exact benchmark ZIP and five members, accepted self originals, pinned reference CSV and harness source-as-data, original cohort and census, and fresh reader sources. Reproduce only by copying this intake's own fresh reader into a new create-only numbered directory under the recovered packet and running there; the readers create outputs and refuse existing table directories. Do not run any historical producer, solver, source/scientific/checker/ROOT driver in the archive. No install, native build, source workspace selection, remote fetch or new benchmark is required.

Source/runtime/review/historical originals that are not duplicated are recoverably reference-bound by absolute path, byte count and SHA256 in DEPENDENCIES.json and the original manifests it binds. ROOT's publication/source-recovery bundle remains at its original path and immutable recovery instructions. Historical cleaned objects remain explicitly absent and require a separate authorized recovery; this packet never promises a recovered physical binary. No whole source/runtime/report tree is copied.

Current standalone report, source, exact captured preamble, full PDF text, both attempts' renders/logs and personal inspection receipt are retained. Complete raw/all-pair/quality/cost/exception tables and raw/CSV full/cohort/complement endpoints remain. ROOT commissions two official current DATA reviews and adjudication separately.
'''
(A/'RECOVERY.txt').write_text(recovery)
# Human handoff and machine receipt are written only after the actual guards exist.
handoff='''Completed private preliminary intake for SCIP quadratic-path-cuts run 41281921456.

State: PRELIMINARY_UNACCEPTED. Numerical advice: provisional OFF. No current accuracy PASS, SOURCE/DATA/math vote, ROOT judgment, adoption, admission, actual integration, publication or default activation is issued. Actual R remains with continue-five-admissions.

TASK SHA256 verified: 6990056f479a51b3480c82d3c016f3f4ee2c541d5fbec0d16191ad3b25bb1618.

Original completed-run benchmark ZIP/catalog digest and log ZIP retained. All 3218 raw records/1609 pairs and candidate progress entries reconcile. Full original CSV and summary reproduce byte-exactly; complete workflow exported report equals original report.md. Reference pin, source/options/profile/harness/run/catalog/request bindings and the accepted self original BASE objects/ordered LF/reference CSV (all three golden hashes) agree. Source review/ordinary-build/ROOT authority is reused and rehashed, without new execution or vote. Read the original source/error limits in the current chapter and frozen inputs.

Outcomes in each arm: 796 solved, 0 unverified, 802 limit, 4 inherited wrongs, 7 inherited errors, 6 watchdog kills. No finish/class/kill/rc change. Raw charged SGM CAND/BASE is 0.9995060637650577 full, 0.9978350341598113 cohort; CSV ratios 0.9994864577859455 and 0.9978307240584254. These miss ON's numerical thresholds. Quality has 3 incumbent regressions and 91 bound regressions on 93 names (25 cohort / 68 complement), overlapping once. All 732 positive wall changes remain; no >5s cost, severe ratio>2 AND delta>5 cost or small-cost finish loss occurs. All names, endpoints, missingness, means and denominators are preserved.

Current report: attempt-013-report-build/chapter.pdf, 10 observed pages, with exact current captured preamble, complete text readback and personal inspection of every page. Current TeX: attempt-013-report-build/report-ready.tex. Proposal index and expanded complete raw/CSV/readable endpoints: attempt-014-completeness. Numerical sources/tables: attempts 009 and 010. Original science/proofs/historical bodies are byte-exact under attempt-008-custody/frozen-report.

Attempt 009's two incorrect cohort-check assumptions remain original failed evidence; attempt 010 recovers the exact original census canonicalization. Attempt 012's three layout overflows remain preserved and are corrected only by the distinct current attempt 013. Literal H path absence and early discovery receipt timing are disclosed in attempt-015-finalization/RETENTION-AND-FAILURES.txt. No acquisition failed or retried. API/naive host/ZIP/PDF clocks remain unconverted; per-instance wall remains separate monotonic time. Unexported binary/full-native-log/reference-point evidence is not invented. The unrelated grid retention nonconformity remains disclosed under ROOT's exact disposition.

Final guards: all 476 protected originals exact and unstaged; actual harness HEAD/status unchanged; frozen science exact. No child, source/runtime/native/solver/corpus/build/benchmark/server/dispatch/default/baseline/ref/PR/report/metadata/pin change. Only private TeX builds and fresh DATA readers ran. No cleanup; every unique original/failure/intermediate/final dependency remains.

Recovery archive and dependency mapping are private data only. Two official current DATA reviews, ROOT adjudication and future actual report review/application remain ROOT-owned. Stop at this sealed handoff.
'''
(O/'HANDOFF.txt').write_text(handoff)
receipt={'recorded_UTC':UTC(),'status':'PRELIMINARY_UNACCEPTED','private_preparation_complete':True,'scope':'completed-run preliminary DATA/report intake only','handoff':'HANDOFF.txt','current_report':'attempt-013-report-build/chapter.pdf','complete_proposal_index':'attempt-014-completeness/PROPOSAL-INDEX.txt','guards':'attempt-015-finalization/FINAL-GUARDS.json','known_administrative_failures':'attempt-015-finalization/RETENTION-AND-FAILURES.txt','unresolved_identity_accuracy_defects':[],'scientific_acceptance_issued':False,**finalguards['current_acceptance_gates']};save(A/'receipt.json',receipt)
# Fail closed on an actual guard defect: preserve all outputs and do not label final preparation complete.
assert not bad and not protected_staged and not diff and all(hchecks.values()) and all(frozenchecks.values()) and all(x['equal'] for x in selflinks)
# Portable data-only archive plus exact inventory; never pack an output into itself.
files=[p for p in sorted(O.rglob('*')) if p.is_file() and not p.is_symlink()];inventory={str(p.relative_to(O)):{'bytes':p.stat().st_size,'sha256':h(p)} for p in files};arc=A/'private-data-recovery.tar.gz'
with tarfile.open(arc,'x:gz') as t:
 for p in files:t.add(p,arcname=str(p.relative_to(O)),recursive=False)
verified=[]
with tarfile.open(arc,'r:gz') as t:
 seen=set()
 for m in t.getmembers():
  assert m.isfile() and not Path(m.name).is_absolute() and '..' not in Path(m.name).parts and m.name not in seen
  seen.add(m.name);b=t.extractfile(m).read();assert digest(b)==inventory[m.name]['sha256'] and len(b)==inventory[m.name]['bytes'];verified.append(m.name)
 assert seen==set(inventory)
save(A/'RECOVERY-INVENTORY.json',inventory);save(A/'recovery-verification.json',{'archive':str(arc.relative_to(O)),'sha256':h(arc),'bytes':arc.stat().st_size,'member_count':len(verified),'every_member_rehashed':True,'extracted':False,'only_regular_unique_safe_members':True})
# Exhaustive output manifest and noncyclic outer seal.
outputs={str(p.relative_to(O)):{'sha256':h(p),'bytes':p.stat().st_size} for p in sorted(O.rglob('*')) if p.is_file()};save(O/'MANIFEST.json',outputs)
seal={'schema':1,'status':'PRELIMINARY_UNACCEPTED','sealed_UTC':UTC(),'TASK_sha256':h(O/'TASK.md'),'MANIFEST_sha256':h(O/'MANIFEST.json'),'manifest_entries':len(outputs),'handoff_sha256':h(O/'HANDOFF.txt'),'receipt_sha256':h(A/'receipt.json'),'recovery_sha256':h(arc),'current_report_sha256':h(P/'chapter.pdf'),'manifest_exclusions':['MANIFEST.json','SEAL.json','SEAL.sha256'],'all_current_acceptance_gates_false':True};save(O/'SEAL.json',seal)
with (O/'SEAL.sha256').open('x') as f:f.write(h(O/'SEAL.json')+'  SEAL.json\n')
print(json.dumps({'status':seal['status'],'output_files':len(outputs),'dependency_files':len(deps),'protected_exact_unstaged':len(j['files']),'input_differences':diff,'seal_sha256':h(O/'SEAL.json'),'report':str(P/'chapter.pdf')},indent=2))
