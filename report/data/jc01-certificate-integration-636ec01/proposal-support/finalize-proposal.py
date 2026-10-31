"""Finalize private JC01 proposal; only document/custody checks, no science reruns."""
from pathlib import Path
import json,hashlib,re,subprocess,datetime,shutil
P=Path(__file__).resolve().parent;B=P.parent;S=B/'theory/common-scalar-cardinality-anchors';R=Path('/home/sgusev/worktrees/minlp-campaign-report');T=P/'proposed'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
assert sha(T/'report/chapters/evidence/jc01-cardinality-anchors.tex')=='98532a097d80a93ad1fb776f6af32d037e5ec43fde170d9656b1d54449550033';log=(P/'preview/build/standalone.log').read_text();assert not any(x in log for x in ['Overfull','undefined','multiply defined','LaTeX Warning:','! '])
text=(P/'preview/full-text.txt').read_text();pages=[p for p in text.split('\f') if p.strip()];assert len(pages)==8 and '??' not in text
for tag in range(1,10):assert '(JC'+str(tag)+')' in text
application=[]
for f in sorted(T.rglob('*')):
 if not f.is_file():continue
 rel=str(f.relative_to(T));assert not (R/rel).exists(),rel;application.append({'path':rel,'source':str(f.relative_to(P)),'bytes':f.stat().st_size,'sha256':sha(f),'action':'ADD','preimage':None})
assert len(application)==101
dump(P/'application-manifest.json',{'schema':1,'target_root':str(R),'all_files_new':True,'current_destinations_absent_at_capture':True,'files':application,'main_edit_not_in_application':'ROOT contextually includes chapters/jc01-cardinality-anchors once after chapters/im08-bt02-bt10-bt10 and before appendix. Do not overwrite main or current metadata.'})
origins=[]
for e in json.loads((S/'input-manifest.json').read_text()):
 if e.get('unavailable'):origins.append({'authority':e['authority'],'status':'EXPLICITLY_UNAVAILABLE','detail':e['unavailable']});continue
 authority=e['authority']
 if '@' in authority:
  repo,rest=authority.split('@',1);ref,name=rest.split(':',1);data=subprocess.check_output(['git','-C',repo,'show',ref+':'+name])
 else:data=Path(authority).read_bytes()
 assert hashlib.sha256(data).hexdigest()==e['sha256'];origins.append({'authority':authority,'copied_file':e['file'],'sha256':e['sha256'],'bytes':len(data),'status':'EXACT_AVAILABLE_AUTHORITY','read_scope':e['read_scope']})
assert sum(e['status']=='EXACT_AVAILABLE_AUTHORITY' for e in origins)==39
dump(P/'authority-verification.json',{'schema':1,'scope':'File/Git-byte identities only; no source/scientific program executed or runtime map qualified. Hash/read scopes retain author limitations.','entries':origins})
readback={'schema':1,'status':'PASS_LOCAL_COMPONENT_ONLY','component':'preview/build/standalone.pdf','sha256':sha(P/'preview/build/standalone.pdf'),'bytes':(P/'preview/build/standalone.pdf').stat().st_size,'pages':8,'all_pages_text_read':True,'all_pages_visually_inspected':list(range(1,9)),'source_leaf_sha256':sha(T/'report/chapters/evidence/jc01-cardinality-anchors.tex'),'byte_identical_to_author':True,'JC1_through_JC9_present':True,'local_font':'Standard footnotesize9pt for exact scientific leaf under original11ptA4/2.5cm report class; surrounding wrapper retains main size.','math_rewriting_or_new_packages':False,'existing_label_unique_against_captured_main_graph':True,'final_log':{'Overfull':0,'undefined':0,'multiply_defined':0,'LaTeX_warnings':0,'Underfull':log.count('Underfull')},'rendered_pages':[{'page':i,'file':'preview/page-'+str(i)+'.png','sha256':sha(P/'preview'/('page-'+str(i)+'.png'))} for i in range(1,9)],'preserved_attempts':['attempt1:20.87622ptJC9overflow','attempt2:displayinterceptionfailedandremoved','attempt3:9.5ptcustomfontleft0.98152pt','attempt4:9.4ptcustomfontleft5.71043pt','attempt5:standard9ptfontpasses'],'limits':'Preview only. ROOT actual full-report build/readback and two fresh whole-actual reviews remain required.'}
dump(P/'readback.json',readback)
readme='''# Private JC01 report integration proposal

This proposal contains a separate chapter and the complete exact scientific body, with all original packet, source, review and failed-round bytes preserved. All 101 application files are new; no shared source or current report was changed. The current R2 report freeze remains untouched.

Start with `ROOT-APPLY.md`, `ready.json` and `application-manifest.json`. `verify.py` is a read-only document/custody verifier. It does not import or execute any saved scientific or native program. The local eight-page preview is under `preview/build/standalone.pdf`.

The three proposal controls excluded from the payload manifest are `manifest.json`, `ready.json` and `verification.json`; their relationships are explicit in `ready.json`. Original source-packet controls are preserved byte-for-byte through its transport map, not rewritten. Do not rebuild into this sealed proposal tree.
'''
(P/'README.md').write_text(readme)
apply=r'''# ROOT application instructions

Ready for inspection and a later ROOT-controlled integration batch. Do not disturb the report currently frozen under its two R2 whole-actual reviews. This proposal grants no actual report approval, native-code release, experiment, advice/default change or merge.

1. Run `python -B /home/sgusev/work/minlp-theory-speed-20261030/report-jc01-proposal-after-r2/verify.py` without redirecting output into this sealed directory. Inspect the complete chapter, exact author leaf, preservation map and component readback.
2. Once ROOT closes the current freeze and releases the next report integration, verify every application destination is absent and every source/hash matches `application-manifest.json`. Add those 101 new files only. Every preimage is null. If a target already exists, inspect the collision; do not overwrite it.
3. Insert `\include{chapters/jc01-cardinality-anchors}` exactly once in the actual current `report/main.tex`, after `\include{chapters/im08-bt02-bt10-bt10}` and before `\appendix`. Main was captured as context, not a proposed overwrite. No existing owning chapter changes.
4. ROOT separately updates the current theory inventory, pending native-port metadata and current summaries. The complete JC01 family can make the report total26/45 and19remaining only after its new actual-report gate; both new native slots stay independently deferred. No measured implementation, recommendation, matrix/ledger event or source successor is added. Preserve all older counts/gates/reviews as dated history; do not edit sealed prior planning snapshots in place.
5. Build the full actual report, read it back, validate source and metadata closure, obtain TWO fresh independent whole-actual-report reviews, and complete ROOT's separate publication gate. Neither this local component nor the two private theory reviews supplies those votes. Any native diagnostic/code/experiment release remains separate.

The exact37,480-byte scientific fragment SHA256 is `98532a097d80a93ad1fb776f6af32d037e5ec43fde170d9656b1d54449550033`. It retains every proof, algorithm, source/export/complexity/lifetime/cost qualification and both solver dispositions. Local standard9pt type and breakable text identifiers resolve the single long display/path layout; every original math token, array row, manualJC1–JC9tag and label is unchanged. There are no new package or shared-preamble requirements. The first overflow, rejected display-interception wrapper and unsuccessful custom font attempts remain under `preview/`; the final wrapper contains none of that display logic.

All97 original source-packet files (2,199,612bytes) are preserved. `report/data/jc01-cardinality-anchors/transport.json` maps original paths to exact or deterministic lossless-gzip copies, including all52scientificbindings, complete95-member outer seal inventory, originalSEAL/SHA256SUMScontrols, both fresh passes and failed reviews/checks. Nine large source files are gzip transports. Source manifests and review paths remain original bytes; resolve them through the transport map. The authority verification matched39available original/Git inputs and retains one unavailable guessed reader path. Hash-only read scopes and native-query gaps remain explicit.

The final component has8pages, actual11ptA4class/fonts/2.5cmmargins, with local standard9pt scientific type. All8pages were fully text-read and visually inspected; zero overfull, unresolved, duplicate-label or LaTeX warnings remain. Component page numbering and chapter59are preview context only; actual numbering depends on ROOT's integration. No current report or any of the476protected files was changed. This is not a new whole-science review or native qualification.

The next justified scientific question is the single-source Discopt loaded-map/full-query diagnostic. A finite-choice hull, tiny export reserve, resource sweep and small-budget exact DP are established mathematical controls, not evidence of absent native rows or a speed result. SCIP remains independently deferred. No further theoretical improvement is claimed impossible.
'''
(P/'ROOT-APPLY.md').write_text(apply)
# Source and current ROOT input protection check is repeated at closeout.
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert len(protected)==476 and all(sha(R/p)==v for p,v in protected.items());context=json.loads((P/'proposal-context.json').read_text());assert all(sha(R/e['path'])==e['sha256'] for e in context['captured_report'])
dump(P/'closeout.json',{'schema':1,'status':'PASS_PRIVATE_PROPOSAL_ONLY','all476protected_unchanged':True,'captured_report_sources_and_R2freeze_unchanged':True,'shared_writes':False,'native_scientific_execution':False,'source_SEAL_sha256':sha(S/'SEAL.json'),'source_content_sha256':sha(S/'FINAL-CONTENT.json'),'application_files':101,'ready_for_code':False,'actual_report_integration_reviewed':False})
print(json.dumps({'status':'DOCUMENT_AND_CUSTODY_FINALIZED','application_files':101,'pages':8,'protected':476,'available_source_authorities':39}))
