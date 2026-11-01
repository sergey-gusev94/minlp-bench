from readers import *

# Materialize all limitations before creating the exhaustive manifest.
put('ATTEMPTS.json',{
 'scope':'One R1/R2 affected closure, no children or replacement reviewer',
 'strict_complete_all_session_command_output_retention':False,
 'preliminary_truncated_displays':True,
 'original_stderr_retention_exception_unwaived':'Original ATTEMPTS D4: nonexistent-path launch exited2, stderr redirected to /dev/null and not retained; exact original review/receipt/attempts preserved. No reconstruction.',
 'closure_attempts':[
  {'id':'C1','kind':'Overbroad fresh inventory guard','exit':1,'source':'integrity_reader.py','stdout':'integrity.stdout','stderr':'integrity.stderr','fact':'Stopped on pre-existing unrelated preparation-directory symlink. No subject finding or mutation. Fresh integrity_remaining_02.py matches original regular-file inventory scope; independently checks active ancestors. Both sources retained.'},
  {'id':'C2','kind':'Shell redirection failed before Python execution','exit':1,'fact':'integrity-02.stdout was created empty. Mistyped stderr destination used baseline-resume-20261101 instead of baseline-resume-20261031. Target directory did not exist; no stderr file or program execution. Corrected launch used integrity-03.stdout/stderr without overwriting the empty file.',
   'exact_observed_tool_output':'/bin/bash: line 1: /home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261101/ROOT-final-build-and-publication-20261101/delegated/publish-tooling-ninth-and-two-evidence-reports/output/review-energy14-R1-R2-closure-01/integrity-02.stderr: No such file or directory\n'},
  {'id':'C3','kind':'Unauthorized output-boundary write','file':'reviewer-write-boundary-incident.json','fact':'apply_patch created the seven-byte file outside the assigned output. It remains intact; no cleanup. This is an unwaived reviewer violation, not an R1/R2 subject finding. Initial commentary incorrectly counted six bytes; exact count including newline is seven.'},
  {'id':'C4','kind':'Incomplete expected bridge delta','exit':1,'source':'navigation_reader.py','stdout':'navigation.stdout','stderr':'navigation.stderr','fact':'First assertion omitted the added opening prefix13 qualifier. Fresh navigation_reader_02.py verifies the complete three-part text delta and all links; no subject modification. All first outputs retained.'},
  {'id':'C5','kind':'Rejected nonexistent working directory','fact':'One attempted read-only bridge-diff command specified the nonexistent baseline-resume-20261101 working directory. No process or file write occurred. Corrected command uses the assigned existing directory.',
   'exact_observed_tool_error':'exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: No such file or directory (os error 2)\")" }'},
  {'id':'C6','kind':'Unexecuted invalid draft','source':'affected_pdf_reader.py','fact':'Draft contains +import line and was never executed. Fresh complete affected_pdf_reader_02.py ran successfully. Both sources retained.'}
 ],
 'execution_receipts':[
  {'source':'integrity_reader.py','observed_exit':1},
  {'source':'integrity_remaining_02.py','launch':'mistyped stderr destination','observed_exit':1,'python_executed':False},
  {'source':'integrity_remaining_02.py','launch':'integrity-03.stdout/stderr','observed_exit':0},
  {'source':'navigation_reader.py','observed_exit':1},
  {'source':'navigation_reader_02.py','observed_exit':0},
  {'source':'scoped_preview_reader.py','observed_exit':0},
  {'source':'affected_pdf_reader_02.py','observed_exit':0},
  {'source':'final_evidence_reader.py','observed_exit':0},
  {'source':'retained_history_reader.py','observed_exit':0},
  {'source':'terminal_reader.py','observed_exit':0}
 ],
 'notes':'Fresh-reader and LaTeX/PDF command streams since bootstrap are retained except the explicitly recorded tool-only failures/discovery displays. No strict all-session output-retention certification; no output or unique failed version deleted.'
})

oldreceipt=json.loads((O/'original-receipt.json').read_bytes())
oldseal=json.loads((O/'original-SEAL.json').read_bytes())
terminal=json.loads((O/'terminal-guards.json').read_bytes())
assert terminal['R_report_inventory_unchanged'] and terminal['H_clean']
put('REUSE.json',{
 'original_complete_verdict':'REQUEST_CHANGES',
 'complete_scope_reused':'Every original complete energy14 review area, other subject scope, inherited adverse evidence, limitation, identity and timestamp remains intact. This closure changes only the disposition of R1 and R2.',
 'review':dict(path=str(OLD/'review.md'),**info(OLD/'review.md')),
 'receipt':dict(path=str(OLD/'receipt.json'),**info(OLD/'receipt.json')),
 'manifest':dict(path=str(OLD/'MANIFEST.json'),**info(OLD/'MANIFEST.json')),
 'seal':dict(path=str(OLD/'SEAL.json'),**info(OLD/'SEAL.json')),
 'original_completed_UTC':oldreceipt['completed_UTC'],
 'original_sealed_UTC':oldseal['sealed_UTC'],
 'original_complete_scope_and_548_payloads_verified':True,
 'source_DATA_scientific_math_native_build_admin_votes':'No new votes. Original exact scopes and precise compositions reused.',
 'original15page_geometry_hash_source_science_coverage':'Reused unchanged; no fresh original-page inspection or scientific/native execution.',
 'original_actual83_graph':'Separate existing integration evidence, no new loader call, not recovery of missing admin12/13 graphs.',
 'original_stderr_gap':'Unwaived /dev/null stderr exception; exact original ATTEMPTS and receipt retained.',
 'parent_composition':'Parent retains exact full REQUEST_CHANGES and composes this precise PASS_AFFECTED_ONLY R1/R2 closure; never substitutes a whole PASS.'
})
inputs={}
for line in (O/'input-reads.jsonl').read_text().splitlines():
    v=json.loads(line);p=Path(v.pop('path'))
    if not p.is_relative_to(O):
        assert info(p)==v,p
        if str(p) in inputs:assert inputs[str(p)]==v
        inputs[str(p)]=v
for p in [P/'ROOT-energy14-extra-closure-authority.json',P/'energy14-closure-subject-01.json',*list(OLD.rglob('*'))]:
    if p.is_file(): inputs[str(p)]=info(p)
subject=json.loads((P/'energy14-closure-subject-01.json').read_bytes())
for rel,v in subject['files'].items():assert info(R/rel)==v;inputs[str(R/rel)]=v
for p in (P/'energy14-corrected-report-preview-01').rglob('*'):
    if p.is_file():inputs[str(p)]=info(p)
for path,v in json.loads((O/'retained-energy14-history-exact.json').read_bytes()).items():
    assert info(path)==v;inputs[path]=v
put('INPUT_MANIFEST.json',dict(schema=1,files=inputs,scope='Fresh closure read dependencies and exact reused original review payloads. Full original source/dependency inventory remains separately bound by original INPUT_MANIFEST and both report inventories; unchanged scope is reused, not rerun.'))
receipt={
 'schema':1,'verdict':'PASS_AFFECTED_ONLY','findings_closed':['R1','R2'],'new_required_subject_findings':[],
 'full_scope':False,'complete_affected_scope':True,
 'scope':'Exactly one new narrow R1/R2 document closure. No rewritten whole PASS or new scientific/SOURCE/DATA/admin/native/math/build vote.',
 'completed_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'reviewer':{'agent':'Codex','model':'gpt-6.1-sol','reasoning_effort':'ultra','children':0},
 'original_complete_review':{'verdict':'REQUEST_CHANGES','review_sha256':oldreceipt['review']['sha256'],'completed_UTC':oldreceipt['completed_UTC'],'sealed_UTC':oldseal['sealed_UTC'],'payload_files':548,'unchanged_scope_reused':True,'stderr_retention_exception_unwaived':True},
 'authority':dict(path=str(P/'ROOT-energy14-extra-closure-authority.json'),**info(P/'ROOT-energy14-extra-closure-authority.json')),
 'frozen_subject':dict(path=str(P/'energy14-closure-subject-01.json'),**info(P/'energy14-closure-subject-01.json')),
 'correction_journal':dict(path=str(P/'energy14-R1-R2-correction-01'),hash_map='correction-journal-hashes.json'),
 'R1':{'closed':True,'active_bridge':'report/data/energy14-corrected-publication-20261101/current-conclusion-status.tex','sha256':'234b532e3e61143f4181005c2a873c9ee739bf48bc1f428e93adb89f8ad3248f','energy_identity':14,'prefix13_counts_explicitly_earlier':True,'current_counts':[83,96,51,2],'separately_adopted15_16_unapplied':True,'SCIPb4_frozen_Discopt_practical_hold_separate':True},
 'R2':{'closed':True,'active_advice_sha256':'3550e0c004b310c8592c439bb0c23dfd51b7df600d6cf05fd1819beb79548395','active_index':'report/data/energy14-publication-20261101/current-INDEX.md','index_sha256':'ff8ac5f71cd5e17d8ee5cd52ebef4d9ee363b3da95f516bf0145d9fdd17003e2','working_relative_local_links':7,'actual_pdf_URI_actions':3,'hosted_availability_queried':False,'prior_INDEX_failed_source_logs_preserved':True},
 'source_and_data':{'canonical68_exact':True,'other_original_report_files_exact':64544,'critical_files_exact':731,'new_successor_files':3,'changed_route_files':2,'active_paths':924,'inherited_duplicate_label_groups':7,'all_other_scope_reused':True,'new_loader_calls':0},
 'affected_pdf':{'path':subject['actual_preview']['path'],'sha256':subject['actual_preview']['sha256'],'total_pages':17,'personally_inspected_pages':[16,17],'newly_inspected_original_science_pages':0,'original15coverage_reused':True,'same_actual_preamble':True,'no_observed_layout_or_new_link_counter_TOC_defect':True,'qpdf_pass':True,'LaTeX_warnings':[]},
 'fresh_bridge_preview':{'path':str(O/'bridge-preview/pass-02/bridge.pdf'),**info(O/'bridge-preview/pass-02/bridge.pdf'),'passes':2,'personally_inspected_pages':[1,2],'same_actual_preamble':True,'no_observed_layout_defect':True,'qpdf_pass':True,'LaTeX_warnings':[],'whole_main_certification':False},
 'historical_main_pdf':oldreceipt['historical_main_pdf'],
 'limitations':{'all_original_limits_unwaived':True,'inherited_objections':oldreceipt['inherited_objections_unwaived'],'original_reviewer_limitations':oldreceipt['reviewer_limitations'],'strict_complete_all_session_output_retention':False,'reviewer_output_boundary_compliant':False,'reviewer_write_boundary_incident':json.loads((O/'reviewer-write-boundary-incident.json').read_bytes()),'reviewer_failures_preserved':'ATTEMPTS.json'},
 'terminal_guards':terminal,
 'reviewer_R_mutations':0,'reviewer_deletions':0,'freed_bytes':0,
 'no_children_network_PR_watch_solver_native_science_tests_loader_benchmarks_defaults_baselines_runtime_experiments_cleanup_saved_workflows':True,
 'review':dict(path=str(O/'review.md'),**info(O/'review.md')),
 'private_until_parent_capture':True,'stop_sealed':True,
 'parent_action':'Compose exact original full REQUEST_CHANGES with this R1/R2-only closure. No new reviewer automatically.'
}
put('receipt.json',receipt)
put('RECOVERY.json',dict(payloads='Every local unique source, draft, failure, command stream, rendered image, scoped pass, transported initial state, receipt and input/reuse map is retained. No deletion or reclaimed bytes.',reuse='REUSE.json and exact copied original review/receipt/MANIFEST/SEAL/ATTEMPTS bind inherited complete scope. INPUT_MANIFEST.json and report inventories bind current reads and unchanged bytes.',boundary='The unauthorized external seven-byte reviewer file remains exactly where created, with path/hash/content in reviewer-write-boundary-incident.json. It is not an owned output and no cleanup is attempted.',seal='MANIFEST.json covers every payload except itself and SEAL.json. SEAL.json binds the manifest and key payloads; no self-hash or receipt-to-current-seal hash edge.'))

# No writes to payloads follow this inventory.
files={}
for p in sorted(O.rglob('*')):
    assert not p.is_symlink(),str(p)
    if p.is_file():
        rel=str(p.relative_to(O));assert rel not in ['MANIFEST.json','SEAL.json']
        files[rel]=info(p)
put('MANIFEST.json',dict(schema=1,root=str(O),verdict='PASS_AFFECTED_ONLY',scope='R1/R2 only; every original limitation and reviewer write-boundary incident unwaived',files=files,payload_files=len(files),payload_bytes=sum(v['bytes'] for v in files.values()),excludes=['MANIFEST.json','SEAL.json'],cycle_free=True))
for rel,v in files.items():assert info(O/rel)==v
assert {str(p.relative_to(O)) for p in O.rglob('*') if p.is_file()}==set(files)|{'MANIFEST.json'}
seal={'schema':1,'status':'SEALED_R1_R2_AFFECTED_ONLY_WITH_UNWAIVED_LIMITATIONS','verdict':'PASS_AFFECTED_ONLY','scope':['R1','R2'],'full_scope':False,'original_full_verdict':'REQUEST_CHANGES','sealed_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest':dict(path=str(O/'MANIFEST.json'),**info(O/'MANIFEST.json')),'review':dict(path=str(O/'review.md'),**info(O/'review.md')),'receipt':dict(path=str(O/'receipt.json'),**info(O/'receipt.json')),'input_manifest':dict(path=str(O/'INPUT_MANIFEST.json'),**info(O/'INPUT_MANIFEST.json')),'payload_files':len(files),'payload_bytes':sum(v['bytes'] for v in files.values()),'cycle_free':True,'R_read_only':True,'reviewer_output_boundary_compliant':False,'reviewer_write_boundary_incident_unwaived':True,'strict_complete_all_session_output_retention':False,'private_until_parent_capture':True,'stop_sealed':True}
put('SEAL.json',seal)
# Read-only final detached-edge and exhaustive checks.
for rel,v in files.items():assert info(O/rel)==v
for k in ['manifest','review','receipt','input_manifest']:
    v=seal[k];assert info(v['path'])=={n:v[n] for n in ['sha256','bytes']}
assert {str(p.relative_to(O)) for p in O.rglob('*') if p.is_file()}==set(files)|{'MANIFEST.json','SEAL.json'}
print(json.dumps(dict(verdict=seal['verdict'],scope=seal['scope'],payload_files=len(files),manifest_sha256=seal['manifest']['sha256'],review_sha256=seal['review']['sha256'],seal_sha256=info(O/'SEAL.json')['sha256'],unwaived_reviewer_output_boundary_violation=True,stop_sealed=True)))
