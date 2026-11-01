from pathlib import Path
import os,json,hashlib,subprocess,sys,platform
from datetime import datetime,timezone
O=Path(__file__).parent;P=O.parent;F=P.parents[2];R=Path('/home/sgusev/worktrees/minlp-campaign-report');H=Path('/home/sgusev/repo/minlp-bench')
def desc(p):
 b=p.read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def load(p):return json.loads(p.read_text())
def write(n,text):
 with (O/n).open('x') as h:h.write(text)
def js(n,v):write(n,json.dumps(v,indent=2)+'\n')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
def git(root,args):return subprocess.check_output(['git',*args],cwd=root,env=env).decode()
inputs={}
for name in ['input-bindings.json','supplement-input-bindings.json','form-proof-input-bindings.json']:
 for p,d in load(O/name).items():
  if p in inputs:assert inputs[p]==d,(p,'conflicting reader bindings')
  inputs[p]=d
for p in [R/'report/main.pdf',P/'pdf_proof.py',P/'path-author-inspection.json',P/'path-original-input-audit.json',P/'topic-original-input-audit-02.json',P/'commands/ninth-real-loader/command.json',P/'commands/ninth-real-loader/result.json']:
 inputs[str(p)]=desc(p)
a=load(O/'audit-results.json');s=load(O/'supplement-results.json');form=load(O/'form-proof-results.json');font=load(O/'font-proof-v2-results.json');nav=load(O/'navigation-and-historical-main.json')
assert not a['objections'] and not font['objections']
assert all(x['decoded_content_exact'] and x['placement_matrices']==[[1.,0.,0.,1.,.001,.001]] for x in form['pages'])
assert set(s['objections'])=={'original raster mismatch '+str(i) for i in range(1,11)}
assert set(form['objections'])=={'content/resource mismatch page '+str(i) for i in range(1,11)}
assert all(x['original_glyph_outlines_and_advances_exact'] and x['original_codepoint_mapping_exact'] and x['original_pdf_widths_exact'] and x['font_matrix_exact'] for x in font['rows'])
# Final readback: no mutation of the reviewed sources, evidence, guards or dependencies.
bad=[]
for n,d in inputs.items():
 try:now=desc(Path(n))
 except Exception as e:bad.append({'path':n,'error':str(e)});continue
 if now!=d:bad.append({'path':n,'expected':d,'actual':now})
js('final-input-readback.json',{'checked':len(inputs),'mismatches':bad})
assert not bad,bad
protected=load(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files']
protected_bad=[n for n,h in protected.items() if desc(R/n)['sha256']!=h]
staged=set(git(R,['diff','--cached','--name-only']).splitlines());rhead=git(R,['rev-parse','HEAD']).strip();hhead=git(H,['rev-parse','HEAD']).strip();hstatus=git(H,['status','--porcelain=v1','--untracked-files=all'])
assert len(protected)==476 and not protected_bad and not staged.intersection(protected)
assert rhead=='a6ac3862c5f49be55f43fe6171245042370431d4'
assert hhead=='255831890a6a446257916e8f9e2df039976a9456' and not hstatus
js('final-guards.json',{'R_HEAD':rhead,'protected_originals':476,'protected_mismatches':protected_bad,'protected_staged':sorted(staged.intersection(protected)),'all_staged':sorted(staged),'H_HEAD':hhead,'H_status':hstatus,'GIT_environment':'All inherited GIT_* stripped; GIT_OPTIONAL_LOCKS=0','R_read_only':True,'writes_only':str(O)})
js('final-input-bindings.json',inputs)
js('failure-ledger.json',[
 {'check':'Inherited current whole report checker','result':'FAIL, exit 1','record':str(P/'current-whole-check-01'),'disposition':'Seven global duplicate-label groups are unchanged real failures. This review does not certify a clean whole check.'},
 {'check':'Strict 72dpi original/import pixel equality','result':'FAIL on all ten pages','record':'supplement-results.json and both raster directories','disposition':'Retained. Unit placement has +0.001pt translation on each axis. Exact page streams, geometry, text, original glyph outlines/advances/encoding slots/widths/font matrices establish unchanged original content and unit scale. No pixel-exact claim.'},
 {'check':'Strict complete font-resource graph equality','result':'FAIL on all ten pages','record':'form-proof-results.json and resource-differences.json','disposition':'Retained. pdfTeX merged Type1 subsets with live advice. Different subset names, inventories, descriptor extents and embedded stream bytes are expected; original glyph semantics all match in font-proof-v2-results.json. The premature identical-resource sentence in form-proof-results.json is superseded; its per-page false results remain authoritative for that strict failed check.'},
 {'check':'First Type1 font parser attempt','result':'FAIL: fontTools.t1Lib.T1Error cannot find end of eexec part','record':'font-proof.py, font-proof-01.stderr and font-proof-01/','disposition':'PDF FontFile streams are not complete standalone font files. New font-proof-v2.py passes retained embedded bytes directly to the Type1 parser; all54font occurrences /12distinct font programs checked. Initial traceback and bytes retained.'},
 {'check':'Fresh LaTeX preview','result':'PASS with rerunfilecheck warning for wrapper.out','record':'fresh-build-01/wrapper.log','disposition':'12 pages, all extracted text equal to the parent preview; warning retained. This is not the future final-main build.'}
])
js('visual-inspection.json',{'preview':str(P/'path-integration-preview-01/wrapper.pdf'),'preview_sha256':desc(P/'path-integration-preview-01/wrapper.pdf')['sha256'],'pages_personally_read_and_viewed':[1,2],'rendered_pngs':['page-01.png','page-02.png'],'observations':['Both current advice pages read in full and personally inspected from fresh110dpi renders.','Readable headings, fixed source/profile identifiers, numerical table, false predicate/OFF/no-override explanation,93adverse quality cases and radar incumbent loss.','Second page retains correctness/native qualification, reused-BASE/noise, physical-evidence/clock/retention limits and report-only/pending-canonical boundary.','No clipping, unwanted wrapper footer, illegible table or off-page link rectangle.','Original ten-page scientific and personal visual coverage reused; page streams/order/native boxes/unit scale freshly checked.'],'original_scale':1,'original_placement_translation_points':[0.001,0.001],'unresolved_objections':[]})
review='''PASS — complete assigned-scope actual quadratic path-cuts report/layout/link/advice review. No findings or unresolved objections.

This is an unconditional PASS for the assigned affected integration scope at R HEAD a6ac3862c5f49be55f43fe6171245042370431d4. It grants no canonical admission, normalization, pin, ledger, solver/default/baseline change, new scientific approval, or clean whole-report check. The final batch full-main build and separate final reviewer remain the publisher’s assigned work after Potts.

Authority and installed files

The parent TASK SHA256 dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2, COMMON SHA256 6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0, and exact report-only adoption b49969a00ab27bad5089c723c18503fadb9b17ff6a3447754397c30938ed1a29 match. The retained local PR24 readback says MERGED with the current R HEAD as its merge commit; no network observation was made. Ninth therefore precedes this candidate.

I read the complete private HANDOFF and attempt-011 APPLICATION-PLAN, CREATE-ONLY-PAYLOAD, SEMANTIC-GUARDS and RECOVERY maps as data. The bound private MANIFEST SHA256 74f25b009e8a7dde945b1d345c2ccea5b22582fff46d5d3126d6b1734b6ff279 verifies all181files. All664path-application-01 prepared/postimage/applied destinations match exact source bytes, hashes and lengths; all673path-owned.json paths match the reviewed candidate membership. Every payload preimage is absent at HEAD and every recorded before value is null. No protected collision, path escape or destination/ancestor symlink exists. The publisher’s retained create-only/preimage code was inspected only as data.

All2,280external bound inputs match, including four existing read-only libscip symlink dependencies with exact referent bytes. They are dependencies, never copied destination symlinks. The complete original intake, raw/table/failed/source/build/review/recovery material and private proposal attempts are preserved. All seven frozen body/context files remain exact. Original private advice/source/PDF remain history; only the separate current-integration-advice.tex describes the current report integration.

Actual semantic integration and labels

Fresh recursive expansion matches both saved before/after graphs. The saved main preimage equals HEAD. The live main differs only by the authorized clearpage/wrapper/clearpage insertion after the unique topics/quadratic-path-cuts include and before topics/onehot-transport-floor. Only the wrapper and live current advice are new TeX expansions. Existing expansions and labels are unchanged; the seven named affected labels each occur once. Stored original source is never input twice. There is no new package, theorem, label, registry or overview replacement.

The actual preamble SHA256 6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0 and calibration SHA256 5f71edcf9cb4ccf5f60784032f196c4b3070ef17d9dfa268051485c60fc8cd96 match the guards and preview. Existing A4/11pt/pdfpages context is used. A fresh exact-source LaTeX compile within this review directory succeeds, records live advice and original PDF dependencies, produces12pages, and matches every parent-preview page’s extracted text. Its rerunfilecheck warning is retained.

Seven inherited duplicate-label groups remain actual whole-check failures: improvement-dispositions; separate-solver-source-and-cost-dispositions; discopt; scip; decision-and-evidence-boundary; decision-and-scope; separate-solver-authenticity-consumer-and-cost-gates. Their definitions and multiplicities are unchanged. The retained current whole-check exits1 on them. No undefined textual references appear in either expanded graph. This scoped PASS does not relabel that failure.

Layout and navigation

I fully read and personally viewed preview pages1–2 from fresh renders. Both advice pages are readable; the table, long identifiers, adverse-quality/radar text, retained limitations and publication boundary fit without clipping or extra footers. The installed wrapper inputs this live advice first, then imports all ten unchanged original pages under locally scoped empty pagestyle and noautoscale=true.

The actual parent preview has12native A4 pages (595.276×841.890pt), rotation0, UserUnit1. Imported pages3–12 match original pages1–10 in order, decoded page content, text, boxes and unit form scale. The exact original standalone PDF remains SHA256 0f737a494f25ffff2a38e77936ca1722e4c12473834e76ce035a9ee9fe570298. All original scientific/SOURCE/DATA/math and ten-page personal visual coverage is reused from complete A and current B attempt-008 review, without a new full scientific vote.

Two stricter diagnostic checks failed and remain retained. Raster pixels are not identical: pdfpages places every original form at +0.001pt on both axes. Whole font-resource graphs also differ because pdfTeX merges Type1 subsets with the live advice. A focused font proof verifies all54original font occurrences across12distinct font programs: each original glyph outline and advance, codepoint mapping, PDF width and FontMatrix matches. Every original page content stream is exact, and no extra painted text/footer is present. These resolved diagnostic differences do not change original content, native geometry or unit scale. The first embedded-font parsing failure and its fresh successful correction also remain. No pixel-exact or whole-resource-byte-exact claim is made.

The current advice retains all four intended evidence URI annotations, each with an in-page rectangle and an installed local candidate target. The INDEX’s five relative links resolve to the exact standalone PDF, complete intake, complete DATA reviews, original proposal/all attempts and full input bindings. The original standalone PDF preserves all nine URI annotations to seven distinct original evidence destinations, all present with their original relative structure. Imported pages intentionally lose those annotations and expose no original source labels; the advice and INDEX say so. The preview and standalone PDF have no invalid named annotation targets. Hosted availability awaits the publisher’s separate PR receipts; no network claim is made.

Advice and publication boundaries

The current advice agrees with the exact accepted ROOT decision: numerical ON predicate false, recommendation OFF, no override, no finish gain/loss, losses unexplained. All93adverse quality records remain in the exact installed table (25cohort/68complement), including radar-2000-10-a-6_lat_7 losing incumbent20645to missing and bound1334.79232539396to finite0 while remaining limit. No timing gain cancels or explains them. This is a readback of accepted evidence, not a recalculation. All native ownership/qualification, inherited wrong/error/kill, physical-runtime, single-self/noise, clock and retention limits remain.

Accepted-evidence report integration is distinguished from pending canonical admission. No normalization/pin/ledger authority is inferred. The prior actual loader’s78matrix/91ledger/51sources/2baseline-events result is reused; live tracked metadata, pins and validator files are unchanged from the ninth HEAD. The tracked main.pdf remains the explicitly historical2122page artifact, SHA256 3b8263fbc61704d2b645876a54bdb9eabf4289f80a5436f516b4514370033335, identical to HEAD. It is not presented as this candidate’s final full-main build.

Final custody

All476protected originals rehash exactly and remain unstaged. H is clean at255831890a6a446257916e8f9e2df039976a9456 after stripping all inherited GIT_* variables. All recorded review input identities rehash at closure. This reviewer changed no R or H bytes, ran no children/network/PR/watch/native/solver/benchmark/scientific recalculation, and executed no saved parent/private program. Fresh readers and LaTeX/PDF/font tools wrote only this new review directory. No cleanup or deletion occurred; freed bytes0. All failed diagnostics, logs, renders, inputs, current results and terminal artifacts are retained. Stop sealed.
'''
# Apply plain spacing in dense identifiers/count prose while preserving all exact identifiers.
for old,new in [('all181files','all 181 files'),('All664path','All 664 path'),('all673path','all 673 path'),('All2,280external','All 2,280 external'),('all54original','all 54 original'),('across12distinct','across 12 distinct'),('All93adverse','All 93 adverse'),('25cohort/68complement','25 cohort/68 complement'),('incumbent20645to','incumbent 20645 to'),('bound1334.79232539396to finite0','bound 1334.79232539396 to finite 0'),('All476protected','All 476 protected'),('at25583189','at 25583189'),('freed bytes0','freed bytes 0'),('exits1','exits 1'),('produces12pages','produces 12 pages'),('pages1–2','pages 1–2'),('pages3–12','pages 3–12'),('pages1–10','pages 1–10'),('has12native','has 12 native'),('rotation0','rotation 0'),('UserUnit1','UserUnit 1'),('historical2122page','historical 2122-page'),('loader’s78matrix/91ledger/51sources/2baseline-events','loader’s 78 matrix/91 ledger/51 sources/2 baseline events')]:review=review.replace(old,new)
write('review.md',review)
receipt={'schema':1,'verdict':'PASS','complete_assigned_scope':True,'unconditional':True,'findings':[],'objections':[],'feature':'scip-quadratic-path-cuts','run':'41281921456','R_HEAD':rhead,'scope':'fresh actual report/layout/link/advice integration; accepted-evidence publication only','authority_sha256':inputs[str(F/'ROOT-two-accepted-evidence-report-application-adoption.json')]['sha256'],'canonical_admission':'pending','normalization_pin_ledger_authorized':False,'counts':[78,91,51,2],'scientific_vote':'reused; no new vote/recalculation','preview_pages':12,'personally_read_and_viewed':[1,2],'original_pages_verified':10,'original_scale':1,'original_placement_translation_points':[0.001,0.001],'diagnostic_failures':'failure-ledger.json; all resolved within assigned scope except disclosed inherited whole-check debt','inherited_duplicate_label_groups':7,'whole_check':'FAIL; unchanged inherited debt','tracked_main_pdf':'historical2122pages; final batch build/reviewer remains separately assigned','protected_originals_exact_unstaged':476,'H_HEAD':hhead,'H_clean':True,'input_bindings':len(inputs),'final_input_mismatches':0,'read_only_R_H':True,'children':0,'network':False,'PR':False,'watch':False,'solver_native_benchmark_science_recalculation':False,'cleanup':False,'freed_bytes':0,'output_directory':str(O),'created_UTC':datetime.now(timezone.utc).isoformat(),'python':sys.version,'platform':platform.platform()}
js('receipt.json',receipt)
# No self-hash cycle: manifest binds every preceding artifact; seal binds manifest/review/receipt.
files={str(p.relative_to(O)):desc(p) for p in sorted(O.rglob('*')) if p.is_file()}
js('MANIFEST.json',{'schema':1,'files':files,'excludes':['MANIFEST.json','SEAL.json'],'scope':'all review artifacts, including every retained diagnostic failure and attempted version'})
js('SEAL.json',{'schema':1,'verdict':'PASS','complete_assigned_scope':True,'unconditional':True,'findings':[],'objections':[],'manifest':{'path':'MANIFEST.json',**desc(O/'MANIFEST.json')},'review':{'path':'review.md',**desc(O/'review.md')},'receipt':{'path':'receipt.json',**desc(O/'receipt.json')},'sealed_files':len(files),'input_bindings':len(inputs),'terminal':'STOP SEALED','created_UTC':datetime.now(timezone.utc).isoformat()})
print(json.dumps({'verdict':'PASS','findings':[],'objections':[],'sealed_files':len(files),'inputs':len(inputs),'review_sha256':desc(O/'review.md')['sha256'],'MANIFEST_sha256':desc(O/'MANIFEST.json')['sha256'],'SEAL_sha256':desc(O/'SEAL.json')['sha256'],'output':str(O)},indent=2))
