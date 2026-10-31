"""New stdlib packaging manifest/guidance writer. Does not apply the proposal."""
from pathlib import Path
import json,hashlib,copy,shutil,re
O=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');C=O/'candidate';D=C/'report/data/dc10-passive-mixed-port-gas'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rec(p):return {'bytes':p.stat().st_size,'sha256':h(p)}
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
def canonical(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
# Separate, unapplied full DC10 replacement; preserve all 45 current entries as captured evidence.
P=O/'planning';P.mkdir();raw=(R/'report/data/theory-roadmap/candidates.json').read_bytes();(P/'current-45-family-snapshot.json').write_bytes(raw)
snap=json.loads(raw);assert len(snap['candidates'])==45
matches=[i for i,x in enumerate(snap['candidates']) if x['id']=='DC10'];assert len(matches)==1;i=matches[0];old=snap['candidates'][i];new=copy.deepcopy(old)
new['assessment']='Fixed positive-resistance passive components with actual absolute Dirichlet ports and fixed remaining injections admit conditional global residual/forest pruning and separate unconditional comparison-envelope certification. Every original potential/flow box, transformation and external output use remains explicit. A surviving conditional interval never proves existence. An unconditional enclosure describes the exact real passive subsystem state, not a rational incumbent or whole-model completion. Existing propagation, signed-power reverse propagation, applicable quadratic/SOC methods, exact single-root tree completion and special reductions may dominate. For Discopt and SCIP independently, a real original component, current safe consumer/export and total payoff remain unproved; both ports are DEFERRED with ready_for_code=false. The 21 fixtures and 90 constructed-state checks are finite exact saved reference evidence, not native solver measurements. OT06 remains a separate uncertain-resistance problem.'
new['sources']=old['sources']+['report/chapters/dc10-passive-mixed-port-gas.tex','report/data/dc10-passive-mixed-port-gas/packet/development.md','report/data/dc10-passive-mixed-port-gas/packet/source-map.md','report/data/dc10-passive-mixed-port-gas/packet/improvement-dispositions.md','report/data/dc10-passive-mixed-port-gas/packet/solver-dispositions.md']
new.update(ready_for_code=False,report_integration_pending=True,native_speed_established=False,solver_dispositions={s:{'disposition':'DEFERRED','selected_captured_source_authenticity':'PASS','real_component':'UNPROVED','current_safe_consumer_export':'UNPROVED','total_payoff':'UNPROVED','ready_for_code':False} for s in ['discopt','scip']})
save(P/'DC10-preimage.json',old);save(P/'DC10-replacement.json',new)
trial=copy.deepcopy(snap);trial['candidates'][i]=new
assert all(trial['candidates'][k]==snap['candidates'][k] for k in range(45) if k!=i)
assert {k:v for k,v in trial.items() if k!='candidates'}=={k:v for k,v in snap.items() if k!='candidates'}
road=(R/'report/chapters/theory-roadmap.tex').read_text();start=road.index('\\paragraph{DC10:');end=road.index('\\subsection{Additional imported methods}',start);(P/'DC10-roadmap-preimage.tex').write_text(road[start:end])
(P/'DC10-roadmap-replacement.tex').write_text(r'''\paragraph{DC10: Passive mixed-port gas completion (conditional; L).}
Verify a conditional global residual/forest pruning certificate and, separately,
an unconditional comparison envelope for a fixed-resistance passive component
with actual absolute Dirichlet ports and fixed other injections. Preserve every
original flow/potential box, transformation and external output use. Surviving
conditional intervals never establish existence. A comparison enclosure represents
an exact real passive subsystem state, not a rational incumbent or whole-model
completion. Native propagation, signed-power reverse propagation, applicable
quadratic/SOC handling, single-root tree completion and special reductions may
dominate. Discopt and SCIP independently remain source/cost DEFERRED: a real
original component, current safe consumer/export and total payoff are unproved;
\texttt{ready\_for\_code=false}. The 21 fixtures and 90 constructed-state checks
are finite exact reference evidence, not solver measurements. OT06 remains separate.
Sources: \path{directions/native-mixed-port-gas-completion.md}; complete DC10 chapter
and \path{data/dc10-passive-mixed-port-gas/packet/}.

''')
save(P/'UNAPPLIED-PLANNING.json',{'status':'UNAPPLIED_GUIDANCE_ONLY','snapshot_source':'report/data/theory-roadmap/candidates.json','snapshot':rec(P/'current-45-family-snapshot.json'),'json_pointer':f'/candidates/{i}','expected_id':'DC10','preimage_canonical_sha256':canonical(old),'replacement_file':'DC10-replacement.json','replacement':rec(P/'DC10-replacement.json'),'only_DC10_replacement_simulated':True,'all_other_44_candidates_and_checkpoint_unchanged':True,'original_opportunity_scores_preserved':old['initial_pr_opportunity'],'ready_for_code':False,'actual_report_integration_reviewed':False,'if_ROOT_later_adopts_DC10_alone':{'completed_theory_families':30,'remaining':15,'first_port_slots':{'total':90,'accepted_OFF':7,'qualified':0,'other_reviewed':53,'unreviewed':30},'discopt':[4,0,26,15],'scip':[3,0,27,15]},'unchanged':{'main_topics':26,'main_assessments':47,'ON':13,'OFF':34,'master_topics':30,'master_features':51,'matrix':69,'ledger':80,'first_port_measurements':7,'book_successor_measurements':1},'included_in_application_manifest':False})
(P/'UNAPPLIED-PLANNING.md').write_text('''# Unapplied DC10 planning guidance

`current-45-family-snapshot.json` preserves the entire original checkpoint byte for byte, including its old capture and parent-revision fields. `DC10-replacement.json` is the full replacement for DC10 alone. `UNAPPLIED-PLANNING.json` binds the snapshot, the exact array position, the original DC10 object and the replacement. An in-memory substitution confirmed that the other 44 families and all checkpoint fields remain unchanged. The initial opportunity scores stay historical metadata. No global registry is changed or proposed in the application manifest.

`DC10-roadmap-preimage.tex` and `DC10-roadmap-replacement.tex` supply the complete bounded prose entry if ROOT later decides to update that planning paragraph. They do not authorize editing its neighbors. Retain the original snapshot and all earlier candidates/history. Keep capture-time fields historical; add a separate adoption record if adoption occurs.

Only after ROOT actually adopts DC10 alone would theory completion become 30 of 45, with 15 remaining. First-port slots would be 90 = 7 accepted OFF + 0 qualified + 53 other reviewed + 30 unreviewed; Discopt 4/0/26/15 and SCIP 3/0/27/15. Main 26 topics, 47 assessments, 13 ON and 34 OFF; master 30 topics, 51 features; matrix 69; ledger 80; seven first-port measurements and one book successor remain unchanged. These theory counts add no performance event or source clearance. Other active topics are not counted as integrated.
''')
# Personally reviewed component receipt is authored after every rendered page and full text were read.
(O/'component/readback.md').write_text('''# Private DC10 component readback — PASS

I read the complete fresh ten-page PDF text and personally viewed all ten 1,400-pixel page renders. This component uses the byte-exact actual report preamble and its existing OT05 dependency; its chapter wrapper and scientific body are identical to the proposed report files. Chapter 1 and pages 1–10 are private component numbering, not final report positions.

Page 1: complete external capture/status wrapper and start of scope. Page 2: fixed ports, complete physical query, canonical IDs and signed energy. Page 3: predecessor limits, radicals, residual definition and first part of conditional proof. Page 4: conditional proof continuation, energy sign, rooted-path Cauchy–Schwarz, flow intervals, critical nonexistence limitation and independent comparison proof. Page 5: comparison margin limitation, algorithm/cost/export and ownership. Page 6: saved validation counts and full source/fixture mapping. Page 7: source-map conclusion and improvement table rows 1–9. Page 8: table rows 10–16 with repeated headings, complete proposed family entry and start of Discopt. Page 9: remaining Discopt and complete SCIP evidence/gates. Page 10: unchanged shared decision and external joined decision, missing next evidence, holds and hypothetical counts.

Equations (1)–(8), minus signs, subscripts, radicals, brackets and proof squares are visible and unclipped. The two table columns and continuation are legible; all 16 improvement rows remain. Long SHA values, paths, code names and status strings wrap without loss. Some code identifiers break across lines without a hyphen, as intended by the local display wrapper. No missing glyph, overfull/underfull box, undefined reference, duplicate destination or other warning appears in the final log. All 16 generic labels are namespaced in the auxiliary file, and body hypertargets receive the same local prefix. The report preamble and BT06/BT09 originals are unchanged.

Both ports remain DEFERRED and ready_for_code=false. The original body's private status and f3be revision remain capture-time claims. The outside wrapper identifies 31ac5a4d and actual integration still pending. The correction-run context is explicitly frozen, not refreshed. No saved scientific program was executed. No shared report build, SOURCE/DATA vote, new theory vote, native result or actual report integration review is claimed. ROOT retains actual application, affected report build/review and publication.
''')
log=(O/'component/work/dc10-component.log').read_text()
bad=[x for x in log.splitlines() if any(w in x for w in ['Warning','Overfull','Underfull','Missing character','Error'])];assert not bad
aux=(O/'component/work/dc10-component.aux').read_text();labels=re.findall(r'\\newlabel\{([^}]+)\}',aux)
assert len(labels)==17 and len([x for x in labels if x.startswith('dc10:')])==16 and len(set(labels))==17
assert len(list((O/'component').glob('page-*.png')))==10
save(O/'component/validation.json',{'status':'PASS','pdflatex_passes':2,'shell_escape':False,'actual_preamble_exact':True,'scientific_body_exact':True,'page_count':10,'complete_fresh_pdf_text_read':True,'personally_viewed_pages':list(range(1,11)),'warnings_or_overflow_or_reference_or_glyph_diagnostics':bad,'labels':labels,'body_labels_namespaced':16,'hypertargets_namespaced_by_local_wrapper':16,'body_references':0,'improvement_rows_retained':16,'actual_report_integration_reviewed':False,'packaging_validation_only':True})
# Publishable proposal data includes full component and fixed preparation support; no recursive self-binding.
shutil.copytree(O/'component',D/'component')
S=D/'proposal-support';S.mkdir()
for name in ['prepare.py','make-component.py','make-handoff.py','BODY-NORMALIZATION.json','custody-roundtrip.json','authentication-checks.json']:
 shutil.copyfile(O/name,S/name)
shutil.copytree(O/'normalization',S/'normalization');shutil.copytree(O/'preimages',S/'preimages');shutil.copytree(O/'planning',S/'UNAPPLIED-planning')
# Keep authority guards without copying the whole report.
shutil.copytree(O/'guards',S/'guards')
(D/'README.md').write_text('''# DC10 private report proposal custody

The `packet/` directory contains all 195 physical packet originals (193 manifest members plus manifest and seal), unchanged, including rejected material, prior candidate, reproducer, source receipts, reviews and complete scientific article/PDF. `intake/` preserves the complete independent bounded intake and ROOT authorization; `task/` preserves the exact task. `custody-inventory.json` records actual directories, portable mode/uid/gid/nanosecond-mtime metadata and all hardlink aliases observed across these input roots. No multiply linked regular files were found. `custody-originals.tar` is the metadata authority for empty directories and portable metadata that Git cannot retain. Its 18,227,200 bytes are below 32 MiB. Fresh data-only roundtrip passed without running archived recovery code.

`component/` preserves the actual-preamble private component source, successful two-pass logs, PDF, fresh complete text and every page render with personal readback. `proposal-support/` retains new packaging code, guards, original report preimages, exact invertible article normalization and separate unapplied DC10-only planning guidance. All are packaging evidence, not additional scientific authority. The outer private proposal manifest/seal indexes the complete original preparation, including these copies and roundtrip outputs, for later ROOT custody/publication. That outer seal is retained outside this data tree to keep bindings acyclic.

Both independent final scoped ACCEPT reviews bind target 02b4a03e1d2932a0bd6b9bafec9d18d641432e21122971fcadcba487c3c6ad50. Their acceptance and ROOT's intake permit private report preparation only. Discopt and SCIP remain independently DEFERRED with ready_for_code=false. Actual report integration remains pending and unreviewed. No native execution, speed evidence, source clearance, performance event, baseline transition, default change, dispatch or merge is supplied.
''')
# Exact application set: one replacement plus wholly new chapter/body/data.
newroots=['report/chapters/dc10-passive-mixed-port-gas.tex','report/chapters/evidence/dc10-passive-mixed-port-gas-body.tex','report/data/dc10-passive-mixed-port-gas']
for n in newroots:assert not (R/n).exists(), 'shared destination exists: '+n
operations=[]
for p in sorted(C.rglob('*')):
 if not p.is_file():continue
 n=str(p.relative_to(C));assert n=='report/main.tex' or any(n==root or n.startswith(root+'/') for root in newroots)
 operations.append({'path':n,'operation':'replace' if n=='report/main.tex' else 'create','preimage':rec(R/n) if n=='report/main.tex' else None,'require_absent':n!='report/main.tex','postimage':rec(p),'source':str(p.relative_to(O))})
main=(C/'report/main.tex').read_bytes();pre=(O/'preimages/report/main.tex').read_bytes()
assert main==pre.replace(b'\\include{chapters/bt09-series-parallel-flow-endpoints}\n',b'\\include{chapters/bt09-series-parallel-flow-endpoints}\n\\include{chapters/dc10-passive-mixed-port-gas}\n')
save(O/'APPLICATION-MANIFEST.json',{'schema':'dc10-guarded-unapplied-application-v1','status':'UNAPPLIED','target_report_root':str(R),'expected_published_HEAD':'31ac5a4d6a1e1a15b22e210476ae07dd898a74ca','writes_authorized_in_this_task':False,'ROOT_adoption_required':True,'new_roots_require_absent':newroots,'single_main_include_anchor':'\\include{chapters/bt09-series-parallel-flow-endpoints}\n','single_main_include_insertion':'\\include{chapters/dc10-passive-mixed-port-gas}\n','operations':operations,'untouched_authority_guards':{'inventory':'guards/untouched-report-files.json','inventory_binding':rec(O/'guards/untouched-report-files.json'),'protected_originals':'candidate/report/data/dc10-passive-mixed-port-gas/preserved-worktree.json','protected_count':476,'all_protected_remain_UNSTAGED':True,'initial_state':'guards/initial-state.json','initial_state_binding':rec(O/'guards/initial-state.json')},'forbidden_changes':['global planning/README/count/registry/judgment/pin edits','existing BT06/BT09 bytes','scientific body tokens','Git/stage/ref/remote mutations','native solver/build/test/server/experiment queries','code implementation or release','merges'],'planning_guidance_unapplied_and_excluded':True,'actual_report_integration_reviewed':False,'report_integration_pending':True,'ready_for_code':False})
print(json.dumps({'status':'PREPARED_UNAPPLIED','application_files':len(operations),'DC10_replacement_only':True,'body_namespace_labels':16,'component_pages_reviewed':10}))
