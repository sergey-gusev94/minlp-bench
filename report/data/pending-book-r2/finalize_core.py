from pathlib import Path
import json,hashlib,datetime,subprocess
P=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');C='977bc55b0fdd7d724a2b17605525b12b52a94a2b'
sha=lambda b:hashlib.sha256(b).hexdigest()
def write(p,v):(P/p).write_text(json.dumps(v,indent=2)+'\n')
# No assertion that other actors' ongoing shared report edits are this task's output.
pre=json.load(open(P/'protected-preimages.json'));changes=[]
for s,v in pre['files'].items():
 p=R/s;h=sha(p.read_bytes()) if p.exists() else None
 if h!=v['actual_sha256']:changes.append({'path':s,'start_sha256':v['actual_sha256'],'current_sha256':h,'published_sha256':v['sha256']})
oldbook=['report/topics/theory/book-star-cuts.tex','report/features/discopt-book-star-cuts.tex','report/results/discopt-book-star-cuts.tex','report/topics/discussion/book-star-cuts.tex','report/topics/book-star-cuts.tex','report/provenance/discopt-book-star-cuts.tex']
assert all(sha((R/s).read_bytes())==pre['files'][s]['sha256'] for s in oldbook)
write('concurrent-context.json',{'scope':'Read-only observations; all task writes are in report-proposal. Other ROOT work is separate.','preexisting_published_worktree_differences':[s for s,v in pre['files'].items() if not v['current_matches_commit']],'changes_since_start':changes,'old_book_six_layers_unchanged':{s:pre['files'][s]['sha256'] for s in oldbook},'main_preimage_sha256':sha((P/'main-preimage.tex').read_bytes()),'main_current_matches_captured_preimage':(P/'main-preimage.tex').read_bytes()==(R/'report/main.tex').read_bytes(),'source_history_none_unchanged':sha((R/'report/tools/source_history.py').read_bytes())==pre['files']['report/tools/source_history.py']['sha256'],'revisions_json_absent':not (R/'report/data/source-history/revisions.json').exists()})
# Files generated before logging wrapper existed are documented explicitly.
write('failed-attempts.json',{'initial_unlogged_attempts':[{'command':'ls report-proposal','outcome':'ENOENT; directory did not exist before this task'}, {'command':'bootstrap.py initial run','outcome':'AssertionError on assumption all published files equal live working tree; 16 pre-existing unrelated differences discovered. Corrected to record actual preimages and disclose concurrent context. No scientific input changed.'}], 'logged_attempts':'commands.jsonl and logs/* retain assemble gzip-reference assertion and LaTeX failures (missing source after failed assembly, unescaped underscores). Fixed in own scripts/prose; final build clean.', 'logger_correction':'Two concurrently launched early wrappers could select log 002; complete outputs were visible and core outcomes retained in commands.jsonl. Logger now uses time_ns unique output names. Initial bootstrap summary is reproduced in input-authentication/environment/preimages; original analyzer log001 remains.'})
# Freeze exact command list rather than continuing to mutate it during reviewer checks.
# Include all authored scientific payload, excluding original-artifact replay and LaTeX scratch.
exclude={'candidate-manifest.json','seal.json','ready-for-root.json','root-apply-manifest.json','finalize_core.py','main-preimage.tex','main-proposed.tex'}
allow={'.py','.md','.json','.jsonl','.tex','.pdf','.txt','.png','.gz','.log'}
files=[]
for p in P.rglob('*'):
 if not p.is_file() or p.is_symlink():continue
 rel=p.relative_to(P)
 if rel.parts[0] in ['replay','data','reviews','__pycache__']:continue
 if str(rel) in exclude:continue
 if p.name.startswith('standalone.') and p.suffix not in ['.tex','.pdf','.txt','.log']:continue
 if p.suffix not in allow:continue
 files.append(str(rel))
ops=[]
for s in sorted(files):
 if s=='pending-r2-chapter.tex':dest='report/chapters/pending-book-r2.tex'
 else:dest='report/data/pending-book-r2/'+s
 assert not (R/dest).exists(),dest
 b=(P/s).read_bytes();ops.append({'operation':'add','source':s,'destination':dest,'sha256':sha(b),'bytes':len(b),'preimage':'ABSENT'})
ops.append({'operation':'replace','source':'main-proposed.tex','destination':'report/main.tex','sha256':sha((P/'main-proposed.tex').read_bytes()),'bytes':len((P/'main-proposed.tex').read_bytes()),'preimage_source':'main-preimage.tex','preimage_sha256':sha((P/'main-preimage.tex').read_bytes()),'only_change':'One literal include immediately before appendix; fail closed on concurrent changes.'})
write('root-apply-manifest.json',{'schema':1,'role':'PROPOSAL_ONLY_ROOT_MUST_APPLY_BUILD_READBACK_REVIEW_PUBLISH','base_report_commit':C,'operations':ops,'protected_published_preimages':'protected-preimages.json','preserved_by_proposal':['all six R1 book layers','all R1 acceptance/artifacts/reviews','registry, master map, matrix, ledger and all accepted metadata','all frozen checkers including HISTORY_SHA256=None','absence of source-history/revisions.json'],'admission_or_advice_mutation':False,'standalone_only_symlink':'data/pending-book-r2 -> ..; exclude from publication','excluded_scratch':['replay/','LaTeX aux/fdb/fls/out/toc','__pycache__/'],'later_supplement':'candidate-manifest/seal and actual proposal review receipts/readiness are separately bound by ready-for-root.json after review; no official DATA vote.'})
corefiles=sorted(set(files)|{'main-preimage.tex','main-proposed.tex','root-apply-manifest.json','finalize_core.py'})
write('candidate-manifest.json',{'schema':1,'role':'SEALED_PENDING_R2_WHOLE_REPORT_PROPOSAL_NOT_DATA_ACCEPTANCE','report_input_commit':C,'files':{s:{'sha256':sha((P/s).read_bytes()),'bytes':(P/s).stat().st_size} for s in corefiles},'external_input_dispositions':'copy-omission-inventory.json','official_DATA_reviews':[],'accepted_R2_judgment':None,'no_history_successor':True})
write('seal.json',{'schema':1,'candidate_manifest_sha256':sha((P/'candidate-manifest.json').read_bytes()),'standalone_pdf_sha256':sha((P/'standalone.pdf').read_bytes()),'scope':'Complete final report proposal only. ROOT actual application/build/publication and later two official DATA reviews remain separate.','sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
print(json.dumps(json.load(open(P/'seal.json')),indent=2))
