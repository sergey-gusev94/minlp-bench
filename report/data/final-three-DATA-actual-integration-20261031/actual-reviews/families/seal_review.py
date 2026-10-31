from pathlib import Path
import json,hashlib,subprocess,re,os,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030'); R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'final-three-DATA-integration-20261031'; A=B/'final-three-DATA-actual-review-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):
    with p.open('x') as f:json.dump(z,f,indent=2);f.write('\n')
def write(p,s):
    with p.open('x') as f:f.write(s)
initial=json.loads((A/'initial-checks.json').read_text()); final=json.loads((A/'final-static-checks.json').read_text())
assert initial['status']==final['status']=='PASS'
binding=json.loads((A/'entry-binding.json').read_text()); renders=json.loads((A/'render-index.json').read_text())
nav=json.loads((A/'navigation-and-local-contracts.json').read_text()); selected=renders['selected_pages']
# Every plate was personally viewed, and every selected page text was personally read in this turn.
assert len(selected)==115 and sorted(p for x in renders['plates'] for p in x['physical_pages'])==sorted(selected)
coverage={'schema':1,'scope':'Complete assigned changed and affected report content only; not the whole report','actual_PDF_sha256':binding['PDF_sha256'],'selected_physical_pages':selected,'selected_count':115,'new_math_physical_pages':list(range(1434,1462)),'new_math_count':28,'all_selected_text_personally_read':True,'all_selected_pages_personally_viewed':True,'full_scope':True,'text_read_order':{'context_chunks':list(range(1,23)),'new_chapters':['new-jc10.txt','new-dc05.txt','new-dc09.txt'],'truncated_read_recovery':'Missing portions were separately read; no truncated display supplies coverage.'},'pages':[],'plates':[]}
for p in selected:
    txt=A/'selected-text'/f'page-{p:04d}.txt';img=A/'pages'/f'page-{p:04d}.png'
    coverage['pages'].append({'physical_page':p,'text':str(txt.relative_to(A)),'text_sha256':h(txt),'render':str(img.relative_to(A)),'render_sha256':h(img),'text_personally_read':True,'render_personally_viewed':True})
for x in renders['plates']:coverage['plates'].append({**x,'personally_viewed':True})
dump(A/'coverage.json',coverage)
objects={int(x.split()[0]):x for x in (A/'pdf-objects.txt').read_text().splitlines() if re.match(r'^\d+ 0 obj ',x)}
dest={}
for line in objects.values():
    if '/Names[' in line:
        for name,num in re.findall(r'\(([^()]*)\)(\d+) 0 R',line):dest[name]=int(num)
page_map={int(o):int(n) for n,o in re.findall(r'page (\d+) = (\d+) 0 R',(A/'pdf-pages.txt').read_text())}
def target(name):
    raw=objects[dest[name]]; page=int(re.search(r'/D\[(\d+) 0 R',raw)[1]); return {'physical_page':page_map[page],'raw':raw}
supplement={'root_adoption':target('section.2.25'),'SCIP_chapter':target('chapter.79'),'previous_unchanged_presentation_authority':{}}
assert supplement['root_adoption']['physical_page']==84 and supplement['SCIP_chapter']['physical_page']==1340
oldroot=R/'report/data/four-family-correction-actual-integration-20261031'; old=json.loads((oldroot/'root-integration.json').read_text()); rec=oldroot/'actual-reviews/scip/receipt.json'; z=json.loads(rec.read_text())
assert h(rec)==old['affected_reviews']['scip']['receipt_sha256'] and z['full_scope'] and z['verdict']=='PASS' and z['selected_pages']==164 and z['new_SCIP_pages']==94
supplement['previous_unchanged_presentation_authority']={'ROOT_record':str((oldroot/'root-integration.json').relative_to(R)),'ROOT_record_sha256':h(oldroot/'root-integration.json'),'receipt':str(rec.relative_to(R)),'receipt_sha256':h(rec),'selected_pages':164,'SCIP_pages':94,'reused_only_for_unchanged_content':True}
dump(A/'supplementary-navigation-and-reuse.json',supplement)
incidents='''All generated input copies, scripts, complete extraction, selected texts, page renders, plates, static outputs and recovered review metadata remain in this directory. No generated original here was overwritten or deleted.

Some tool displays were truncated. The initial combined diff/JC10 display was completed by separate reads of pages 1435–1437. The DC05 text display was completed by separate reads of pages 1446–1447. The first plate-07 view did not arrive within the model context; plate 07 was subsequently viewed in full. These partial displays supply no coverage by themselves. The retained complete extraction and per-page files were the readback sources. A bounded checkpoint-preflight metadata excerpt was intentionally limited; the task does not require a repeat review of that old complete publication record.

The initial entry-check JSON records 3,386 checks. Its preparation console records 3,387 because the extraction's 1,960-page check was appended after that JSON was written. The final 3,800-check static record independently includes the extracted page count. Stage totals overlap and are not distinct mathematical fixtures or experiments.

A read-only rg command included a guessed report/chapters/protocol.aux path, which did not exist. A subsequent bounded rg located the actual root-adoption label in chapters/baselines.aux. The observed error was “No such file or directory”; no file was created or changed, and the supplementary PDF destination check passes. Tool read/display messages remain in the conversation; no missing transcript is presented as a captured original.

The report's historical losses are separate from this review: missing early family discovery/render streams, the stated limits on prior visual review samples, and the private proposal's lost first-pass PDF/auxiliary versions remain disclosed. Their historical originals are not reconstructed, authenticated or waived by this review.
'''
write(A/'incidents.md',incidents)
review='''PASS — complete review of the assigned changes and affected parts. No required findings or conditions remain. This is one integration review of the frozen actual report, not a repeated whole-report, mathematical-proof, SOURCE or official DATA vote.

The reviewed PDF has 1,960 pages and SHA256 7bc3130488990276ba25eb14a2e3ddc6fd99d35a3c64aecdc027ee5780978629. All 115 assigned physical pages were read as text and personally viewed in 29 retained plates. This includes all 28 new pages, 1434–1461: complete JC10, DC05 and DC09 mathematics, source/cost dispositions and model maps. The full three outside wrappers, all changed-source diffs, current inventory, ROOT adoption, SCIP acceptance paragraphs, affected navigation and Appendix A boundary were reviewed. The unchanged remainder retains its earlier authority. Coverage and exact hashes are in coverage.json.

The three scientific bodies are byte-exact, and their standalone prefix/body/suffix recompositions reproduce the original articles. Six existing final scoped mathematical/contract reviews and three bounded intakes retain their original scopes. Their subject bindings and limits were authenticated as data; no retained program or mathematical checker was executed. JC10 correctly distinguishes the same-projection compressed perspective lift from stronger cuts, and the zero-inclusive scalar staircase from a general LP-free vector method. Its constructed gap 3/23 is strength evidence rather than a speed result, and its other four targets are conditional alternatives. DC05 retains full equality charts, physical metrics, strict centers, independent block error budgets, separate affine/SOC/LMI query contracts and all-mode/query/response/replay costs. Its full model appendix is present; no random native realization is claimed. DC09 retains original binary openings and real flows, exact conservation and recovery, common-minimum and signed-balance hypotheses, paid residue alphabets, parameter-dependent exponents, hardness limits and stronger exact-flow/lot-sizing baselines. Minimum-lot inventory remains a specialization. All six native ports remain independently DEFERRED with code readiness false and useful consumer/total payoff unqualified.

The wrappers clearly preserve capture-time pending flags and counts. They disclose JC10's missing initial console/truncated streams and the second reviewer's three-page visual sample without enlarging its scope; DC05's initial enumeration/render-console losses; DC09's early streams, wrong-prefix negative and retained failed first PDF; and the separate report preparation's lost first-pass PDF/auxiliary versions. Strict historical retention is not asserted or waived, and no missing original is manufactured. These qualifications agree with the preserved final-evidence intakes.

The current inventory correctly records 45 complete theory/source families and zero remaining in that inventory. Its 90 conditional first slots partition into seven accepted OFF, zero qualified without an accepted first measurement, 83 other reviewed and zero unreviewed: Discopt 4/0/41/0, SCIP 3/0/42/0. Only JC10, DC05 and DC09 family records change; all 42 other records, their order and seven first admissions stay exact. The 83 opportunities are not represented as ready PRs, work-duration commitments or additive speed gains. Measured totals remain 26 topics, 47 assessments, 13 ON, 34 OFF, 69 matrix records and 80 ledger rows.

Both complete official NEW-run SCIP DATA accuracy votes authenticate against their exact manifests, receipts, final review prose and ROOT judgment. A's receipt is 5f440ebed1d24d1e049b60da55c44c8038e683872be6342108d5e10c2bd927e9; B's is 94e855597e233f5f26680bc17f511adb861dc6a0db9ffc238b2bfaceef79b1be. Current ROOT prose accepts recorded comparison accuracy and completeness within its limits. It claims no demonstrated speed gain, timing cause, global correctness, optional-feature decision or baseline transition. Four wrong flags, seven error identities, the extra kill and missing returned-point/runtime/variability evidence remain unwaived. The conditional impact/action review, exact user transition permission, corrected-source fresh self/freeze and feature requalification remain separate pending gates. Both feature holds remain. The earlier SCIP chapter from its first numbered section onward and all four included leaves are unchanged; the earlier complete 164-page affected presentation review, including its 94-page SCIP chapter, is reused for that content. This review recalculates no NEW-run results.

All ordinary chapter references, 27 new local label references, TOC entries, PDF outline targets, current-inventory link, ROOT adoption and SCIP chapter targets resolve to the correct actual pages. JC10's manual tags 1–8 remain intact. The three wrappers scope helpers and typography, restore all 14 retained content counters plus secnumdepth, and keep label/equation namespaces local. DC05's 11 verbatim blocks wrap within the report, including the complete model appendix. Every affected page was checked for clipping, overlapping lines, equations, radicals, identifiers and boundaries; none requires correction. The log has no overfull box, undefined or multiply defined reference, duplicate destination or missing-character diagnostic. Its existing underfull messages and foreign-command warnings for over/atop are nonblocking.

Four unused custom aliases land before their corresponding headings at page breaks: final-jc10-exact-projection-and-finite-attainment, final-jc10-solver-source-consumer-and-total-payoff-gates, final-dc05-scope-evidence-and-contribution, and final-dc05-exact-bounded-evidence. Their ordinary label and TOC destinations are correct, and neither body references those custom aliases. As specified by the task, this is a recorded nonblocking limitation, with no layout machinery change requested. Exact destinations are retained in navigation-and-local-contracts.json.

Entry verification passed 3,386 recorded checks; final static verification passed 3,800 checks with zero failures. These overlapping metadata/format checks are not mathematical fixture counts. All 872 bound source inputs, 2,029 application postimages and the frozen PDF remain exact; 865 prior inputs are retained, with the specified eight changes and seven new inputs. All 476 protected originals remain exact and UNSTAGED. Reader-facing work/README/judgment locators resolve under the report root. Output, coverage, incidents and authority bindings are sealed in an acyclic exhaustive manifest. No children, shared/Git write, native/build/solver operation, remote action, experiment query, code release or merge occurred. ROOT retains adoption, publication and later baseline/code gates; later inert custody additions outside these frozen sources/PDF do not alter this review subject.
'''
write(A/'review.md',review)
# Closing custody check happens after all assessment work. Legitimate inert ROOT metadata outside this binding is not frozen.
closing=[]
def ck(n,v):closing.append({'check':n,'pass':bool(v)});assert v,n
ck('Frozen actual PDF',h(D/'actual-report.pdf')==h(R/'report/main.pdf')==binding['PDF_sha256'])
for path,x in binding['source_inputs'].items():ck('Frozen source '+path,h(R/path)==x['sha256'] and (R/path).stat().st_size==x['bytes'])
for x in binding['postimages']:
    p=R/x['target']; b=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes();ck('Application '+x['target'],hashlib.sha256(b).hexdigest()==x['sha256'] and len(b)==x['bytes'])
staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x}
for path,sha in json.loads((B/'preserved-worktree.json').read_text())['files'].items():ck('Protected exact UNSTAGED '+path,h(R/path)==sha and path not in staged)
dump(A/'closing-custody.json',{'status':'PASS','checks':closing,'total':len(closing),'recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()})
excluded=['output-manifest.json','receipt.json','SEAL.json']
files={str(p.relative_to(A)):{'bytes':p.stat().st_size,'sha256':h(p)} for p in sorted(A.rglob('*')) if p.is_file() and str(p.relative_to(A)) not in excluded}
manifest={'schema':1,'scope':'Exhaustive surviving review payload, including original generated files and scripts; no excluded payload subtree','acyclic':True,'exact_excluded_controls':excluded,'files':files}
dump(A/'output-manifest.json',manifest)
receipt={'schema':1,'status':'PASS','verdict':'PASS','full_scope':True,'unconditional':True,'scope':'Complete assigned new/changed and affected actual integration only','reviewer':'/root/final_three_data_actual_delta_review','task_sha256':'d7f49dc1eac9da5a2b7bde52e71682606087e49b76440cba33ff790118de1194','actual_PDF_sha256':binding['PDF_sha256'],'actual_PDF_pages':1960,'actual_input_binding_sha256':binding['input_binding_sha256'],'composed_application_sha256':binding['application_sha256'],'selected_pages':115,'new_math_pages':28,'all_selected_pages_read_and_personally_viewed':True,'required_findings':[],'conditions':[],'unused_custom_alias_displacements_nonblocking':4,'six_existing_scoped_math_reviews_reused':True,'two_existing_official_NEW_run_DATA_votes_reused':True,'unchanged_prior_presentation_authority_reused':True,'new_whole_report_proof_SOURCE_official_DATA_native_speed_baseline_or_code_release_vote':False,'ready_for_code':False,'all_six_new_native_ports':'DEFERRED','both_feature_holds_remain':True,'historical_retention_missing_originals_authenticated_or_waived':False,'protected_exact_UNSTAGED':476,'initial_recorded_checks':initial['total'],'final_static_checks':final['total'],'closing_custody_checks':len(closing),'stage_totals_are_not_distinct_fixtures':True,'children':0,'shared_or_Git_write':False,'archived_program_execution_or_import':False,'native_build_solver_remote_or_experiment_query':False,'manifest_sha256':h(A/'output-manifest.json'),'payload_files':len(files),'review_sha256':h(A/'review.md'),'coverage_sha256':h(A/'coverage.json'),'closing_custody_sha256':h(A/'closing-custody.json')}
dump(A/'receipt.json',receipt)
dump(A/'SEAL.json',{'schema':1,'status':'SEALED_UNCONDITIONAL_PASS_COMPLETE_CHANGED_AND_AFFECTED_INTEGRATION','manifest':'output-manifest.json','manifest_sha256':h(A/'output-manifest.json'),'receipt':'receipt.json','receipt_sha256':h(A/'receipt.json'),'review_sha256':h(A/'review.md'),'payload_files':len(files),'exact_excluded_controls':excluded,'acyclic_order':['all payload','output-manifest.json','receipt.json','SEAL.json'],'no_later_action':'ROOT retains publication and all later release gates; this reviewer stops.'})
# Verify closure without writing after the seal.
assert set(files)=={str(p.relative_to(A)) for p in A.rglob('*') if p.is_file() and str(p.relative_to(A)) not in excluded}
assert all(h(A/path)==x['sha256'] and (A/path).stat().st_size==x['bytes'] for path,x in files.items())
assert h(A/'output-manifest.json')==receipt['manifest_sha256']
