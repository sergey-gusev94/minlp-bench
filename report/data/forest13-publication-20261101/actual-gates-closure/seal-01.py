from pathlib import Path
import datetime,hashlib,json,os,subprocess
from pypdf import PdfReader
N=Path(__file__).resolve().parent;O=N.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench')
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write(name,obj):
    with (N/name).open('x') as f:json.dump(obj,f,indent=2);f.write('\n')
def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return {'sha256':h.hexdigest(),'bytes':p.stat().st_size}
def js(p):return json.loads(p.read_text())
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';env['PYTHONDONTWRITEBYTECODE']='1'
def git(root,*args):
    p=subprocess.run(['git','-C',str(root),*args],env=env,capture_output=True);assert p.returncode==0,p.stderr.decode();return p.stdout.decode()
entry=js(N/'audit-03/entry-checks.json')
inputs=js(N/'audit-03/INPUTS-read-01.json')
for d in [O/'forest13-gate-correction-01',O/'forest13-gates-report-preview-01']:
    for p in d.rglob('*'):
        if p.is_file():inputs[str(p)]=digest(p)
for p in [O/'forest13-owned-with-build.json',O/'review-forest13-01/SEAL.json',O/'review-forest13-01/review.md',O/'review-forest13-01/receipt.json']:
    inputs.setdefault(str(p),digest(p))
changed=[]
for p,expected in inputs.items():
    actual=digest(Path(p))
    if actual!=expected:changed.append({'path':p,'expected':expected,'actual':actual})
write('input-terminal-recheck.json',{'UTC':now(),'entries':len(inputs),'changed':changed});assert not changed
protected=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files'];assert len(protected)==476
for rel,h in protected.items():assert digest(R/rel)['sha256']==h
owned=js(O/'forest13-owned-with-build.json');assert len(owned)==70
for rel,h in entry['owned_live'].items():assert digest(R/rel)['sha256']==h
state={'UTC':now(),'R_head':git(R,'rev-parse','HEAD').strip(),'R_status':git(R,'status','--porcelain=v1','--untracked-files=all'),'R_staged':git(R,'diff','--cached','--name-only'),'H_head':git(H,'rev-parse','HEAD').strip(),'H_status':git(H,'status','--porcelain=v1','--untracked-files=all'),'protected476_exact_unstaged':True,'owned70_exact_to_entry':True,'inherited_GIT_overrides_removed':True,'GIT_OPTIONAL_LOCKS':'0','reviewer_R_writes':False,'reviewer_deletions':0,'reviewer_freed_bytes':0}
for k in ('R_head','R_status','R_staged','H_head','H_status'):assert state[k]==entry[k],k
assert not state['R_staged'] and not state['H_status']
assert state['H_head']=='255831890a6a446257916e8f9e2df039976a9456'
assert digest(R/'report/main.pdf')['sha256']=='3ce3c2a861b2b8a51d9981cccf2b0a570059aad367cca8c5ed1e520d86bcf909'
for p in [N/'read-03.stderr',N/'presentation-01.stderr',N/'navigation-02.stderr']:assert p.read_bytes()==b''
scoped=PdfReader(str(N/'pass-02/boundary.pdf'));prior=PdfReader(str(O/'review-forest13-01/boundary-build/pass-02/boundary.pdf'))
assert len(scoped.pages)==len(prior.pages)==30
for i in (0,1):assert scoped.pages[i].extract_text()==prior.pages[i].extract_text()
write('terminal-checks.json',state)
write('INPUT_MANIFEST.json',{'schema':1,'scope':'Exact external inputs consumed/reused by the single narrow R1 closure. Original complete review and accepted scopes remain their own authorities. No saved program was executed/imported.','files':inputs})
visual=js(N/'visual-inspection.json');presentation=js(N/'presentation.json');nav=js(N/'navigation.json')
start=js(N/'START.json')
receipt={'schema':1,'verdict':'PASS_AFFECTED_ONLY','full_scope':False,'scope':'Exactly one new narrow affected closure of concrete R1 in complete sealed review-forest13-01; gate-prose successors, their routes, unchanged-byte guards and affected actual layout/navigation only','new_SOURCE_DATA_science_admin_vote':False,'new_full_review':False,'parent_must_compose_original_full_review':True,'original_full_verdict':'REQUEST_CHANGES','original_full_review':{'path':str(O/'review-forest13-01/review.md'),**digest(O/'review-forest13-01/review.md')},'original_full_seal':{'path':str(O/'review-forest13-01/SEAL.json'),**digest(O/'review-forest13-01/SEAL.json')},'started_UTC':start['start_UTC'],'preliminary_read_discovery_before_recorded_start':True,'exact_earlier_first_read_timestamp_retained':False,'completed_UTC':now(),'reviewer':{'agent':'Codex','model':'gpt-6.1-sol','reasoning_effort':'ultra','runtime':'T3 Code through Codex harness','children':0},'findings':[{'id':'R1','original_priority':'medium','state':'CLOSED_AFFECTED_ONLY','separate_ROOT_adoption14_16_explicit':True,'none_applied_at82_95_51_2_explicit':True,'SCIP_b4_frozen_and_Discopt_hold_explicit':True,'remaining_objections':[]}],'other_new_affected_objections':[],'exactness':{'original_review_manifest_payloads':107,'original_external_entries':18749,'original_external_entries_exact':18747,'only_original_input_changes':['report/main.tex','report/chapters/evidence/scip-binary-count-forest-b4-accepted-report-41283635455.tex'],'route_pre_postimages_exact':True,'old_owned_paths':68,'current_owned_paths':70,'new_successors':2,'unchanged_application_postimages':56,'five_replacements_and51creates':True,'unchanged_frozen_transitive_paths':24,'unchanged_source_sha256':'6ab560faf3502b820e2268f015a1dbfde38bb90d133b07531d6b1bd8bab63e43','old_advice_bridge_retained_exact_inactive':True,'preamble_sha256':presentation['preamble_sha256'],'fresh_graph_paths':924,'unchanged_inherited_duplicate_label_groups':7,'whole_check_verdict':'FAIL'},'loader':{'fresh_executions':0,'reuse_complete_actual_installed_review_counts':[82,95,51,2],'complete_typed_and_pickle_returns_rehashed':True,'missing_earlier12_13graphs_reconstructed':False},'presentation':{'actual_preview':presentation['actual_preview']['path'],'actual_preview_sha256':presentation['actual_preview']['sha256'],'actual_pages':11,'actual_advice_pages_visually_inspected':[1,2],'original_pages':9,'original_pdf_sha256':presentation['original_pdf']['sha256'],'nine_imported_forms_and_placement_match_complete_review':True,'scoped_preview':presentation['scoped_preview']['path'],'scoped_preview_sha256':presentation['scoped_preview']['sha256'],'scoped_pages':30,'bridge_pages_visually_inspected':[29,30],'new_layout_clipping_overlap_link_TOC_defects':False,'expected_TOC_new_paragraph_destination_page':30,'scoped_warnings_exact_to_prior':True,'actual_preview_warnings':[],'qpdf_actual_and_scoped':'PASS','main_built':False,'main_historical_pages':2204,'main_historical_sha256':presentation['main_pdf_sha256'],'final16_full_review_deferred':True},'preservation':{'R_read_only_exclusively_parent_owned':True,'R_head':state['R_head'],'R_index_empty':True,'protected_originals_exact_unstaged':476,'H_clean_head':state['H_head'],'GIT_overrides_removed_optional_locks_disabled':True,'all_terminal_inputs_exact':len(inputs)},'inherited_limits_unwaived':['Bounded administrative six entries: one opening transport failure and five completed12–16loads','Missing exact fresh12/13graphs after serializer failures; no strict historical/fresh-output retention PASS','Seven original duplicate-label groups remain whole-check FAIL','Old paragraph-anchor discrepancy, lost grid receipt, failed fixture, missing original forest auxiliary linker stream and protocol gaps','Parent failed first actual13 loader and exact own82-byte placement repair;595-byte frozen topic restored','Generator missing-borderline failure and private presentation adapter; no future-energy recomputation','Resumed parent FileExistsError and raw-session non-export limit','Both recovered/unlinked accidental12-byte placeholders; no strict parent-permission/zero-deletion/net-saving certification','All old scientific/adverse/physical/native/CPU/clock/custody limits and no significance/causal-speed/loss-explanation/global-correctness waiver','No final-main/publication certification'],'retention':{'failed_attempts_preserved':True,'preliminary_oversized_tool_display_fully_exported':False,'strict_complete_command_output_retention_certified':False,'strict_parent_permissions_zero_deletion_certified':False},'actions':{'children_network_PR_watch_solver_native_test_science_benchmark_default_baseline_experiment':False,'saved_author_ROOT_program_execution_or_import':False,'shared_mutations':False,'cleanup_deletions':0,'freed_bytes':0},'private_until_parent_capture':True,'stop_sealed':True}
write('receipt.json',receipt)
files={}
for p in sorted(N.rglob('*')):
    assert not p.is_symlink(),p
    if p.is_file() and p.name not in ('MANIFEST.json','SEAL.json'):files[str(p.relative_to(N))]=digest(p)
write('MANIFEST.json',{'schema':1,'root':str(N),'files':files,'exclusions':['MANIFEST.json','SEAL.json'],'cycle_free':True})
for rel,expected in files.items():assert digest(N/rel)==expected,rel
def ref(name):return {'path':str(N/name),**digest(N/name)}
seal={'schema':1,'status':'SEALED_NARROW_R1_CLOSURE_PASS_AFFECTED_ONLY','verdict':'PASS_AFFECTED_ONLY','full_scope':False,'original_full_verdict_preserved':'REQUEST_CHANGES','closed_finding':'R1','sealed_UTC':now(),'manifest':ref('MANIFEST.json'),'review':ref('review.md'),'receipt':ref('receipt.json'),'input_manifest':ref('INPUT_MANIFEST.json'),'payload_file_count':len(files),'payload_bytes':sum(d['bytes'] for d in files.values()),'no_self_hash_cycle':True,'private_until_parent_capture':True,'stop_sealed':True}
write('SEAL.json',seal)
print(json.dumps({'verdict':'PASS_AFFECTED_ONLY','finding':'R1 closed','original_full_verdict':'REQUEST_CHANGES','sealed_UTC':seal['sealed_UTC'],'manifest_sha256':seal['manifest']['sha256'],'seal_sha256':digest(N/'SEAL.json')['sha256'],'files':len(files)}))
