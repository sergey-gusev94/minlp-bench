from pathlib import Path
import json,hashlib,datetime,subprocess,shutil
ROOT=Path('/home/sgusev/work/minlp-theory-speed-20261030')
BENCH=ROOT/'book-star-cuts/discopt/benchmark-41010901828'
OUT=BENCH/'review-preparation'
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report')
ORIGINAL=ROOT/'book-star-cuts/discopt/release-87540072'
R1=ROOT/'book-star-cuts/discopt/benchmark-40995788260'
REPAIR=ROOT/'export-refusal-assessment'
HEAD='c16c3f4377dcb0c88a1e0a2d314ade7066c65437'
BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
HARNESS='255831890a6a446257916e8f9e2df039976a9456'
h=lambda b:hashlib.sha256(b).hexdigest()
entries={};missing=[]
def add(path,group,role):
 p=Path(path)
 if not p.is_file():missing.append({'path':str(p),'group':group,'role':role});return
 with p.open('rb') as stream: digest=hashlib.file_digest(stream,'sha256').hexdigest()
 entries[str(p)]={'group':group,'role':role,'sha256':digest,'bytes':p.stat().st_size}
for name in ['run.json','summary.json','instances.csv','report.md','results.jsonl']:
 add(BENCH/'download/bench-41010901828'/name,'r2_download','Original downloaded R2 observation; not modified')
 add(REPORT/'report/data/discopt-book-star-cuts/41010901828'/name,'r2_canonical','Report copy requiring exact equality with original download')
 add(R1/'download/bench-40995788260'/name,'r1_download','Original R1 history at e6 source; not current repaired-source DATA')
for name in ['analysis.json','summary.tex','affected.tex']:
 add(BENCH/'analysis-full'/name,'r2_full_analysis','Existing coordinator calculator output; compare only after independent derivation')
 add(OUT/'analysis-raw-leads'/name,'r2_contextual_leads_analysis','Only new calculation here: predeclared41-lead supporting view, not replacement primary cohort')
 for folder in ['analysis-full','analysis-raw-leads']:
  add(R1/folder/name,'r1_calculator_history','Accepted original-source history; never reuse as R2 DATA vote')
for rel in ['artifact-intake.json']:
 add(BENCH/rel,'r2_intake','Root intake, not a DATA acceptance')
for rel in ['root-r1-data-judgment.json','root-interpretation-corrections.json','artifact-intake.json','data-review-a/review.json','data-review-a/review.md','data-review-a/input-hashes.json','data-review-a/source-receipt.json','data-review-b/review.json','data-review-b/review.md','data-review-b/source-receipt.json']:
 add(R1/rel,'r1_accepted_history','Original reviews, accepted OFF judgment and explicit interpretation correction; immutable historical authority only')
for rel in ['ready.json','affected.txt','raw-source-leads.txt','structural-census.json','declare_cohort.py']:
 add(ORIGINAL/rel,'original_prospective_declaration','Pre-outcome source declaration inherited by repaired source; full1609 primary,41 source leads supporting')
for rel in ['candidate-manifest.json','seal.json','disposition.md','source-authentication.json','publication/ready-for-root.json','publication/remote-pr.json','root-independent-preflight/review.json','root-independent-preflight/review.md','root-pre-dispatch-r2.json','reviews/a/final-whole-review.json','reviews/a/final-whole-review.md','reviews/b/final-whole-review.json','reviews/b/final-whole-review.md','repair/qualification.json','repair/build-receipt.json','repair/source-hashes.json','repair/tests.log','repair/regression-before.log','repair/off-summary.json','repair/pr-body.md']:
 add(REPAIR/rel,'repaired_source_qualification','c16 source/review/build/native reach/refusal/OFF/pre-dispatch qualification; not R2 DATA acceptance')
manifest=json.loads((REPAIR/'candidate-manifest.json').read_text())
for rel,digest in manifest['files'].items():
 p=REPAIR/rel;add(p,'repair_manifest_member','Current candidate manifest bound source/qualification/reach evidence; all imported runtime dependencies may still be external')
 if p.is_file():assert entries[str(p)]['sha256']==digest,rel
for path,digest in manifest['external_inputs'].items():
 add(path,'repair_external_manifest_member','External original authority/protocol/research identity bound by current candidate manifest')
 assert entries[path]['sha256']==digest,path
for path in [Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),Path('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip')]:
 add(path,'pinned_local_input_data','Local metadata/archive identity; fresh reviewers independently check against pinned measured-harness checksum and declaration source bytes')
for rel in ['final-e6e0e0e8/build-receipt.json','final-e6e0e0e8/qualification.json']:
 add(ORIGINAL/rel,'original_qualification_context','Original build/source qualification reused only where current repair explicitly authenticates unchanged source')
add(ROOT/'jc03-implementation-release.json','original_theory_release','Prior passed theory/report release; new repair introduces no mathematics')
for prefix,group in [('discopt-count-frontier/40616068911','actual_cached_base_origin'),('discopt-baseline/40441271447','historical_noise_reference')]:
 for name in ['run.json','summary.json','instances.csv','report.md']:
  add(REPORT/'report/data'/prefix/name,group,'Only406 BASE supplies current cached-BASE identity;404 historical same-source self is contextual48-pinned noise')
for name in ['run.json','results.jsonl','instances.csv','summary.json','report.md']:
 add(Path('/home/sgusev/work/minlp-campaign/downloads/40616068911/bench-40616068911')/name,'actual_cached_base_origin_download','Original origin observation including raw BASE rows; fresh reviewers must compare R2 BASE exactly')
for rel in ['PROTOCOL.md','README.md','report/tools/analyze_run.py','report/tools/README.md','report/topics/theory/book-star-cuts.tex','report/data/theory-development/jc03-integration.json','report/baselines/execution-and-controls.tex']:
 add(REPORT/rel,'current_read_only_context','Preparation-time bytes; root must bind final actual report after publication')
(OUT/'snapshots').mkdir(exist_ok=True)
shutil.copyfile(REPORT/'PROTOCOL.md',OUT/'snapshots/protocol-at-preparation.md')
shutil.copyfile(REPORT/'report/tools/analyze_run.py',OUT/'snapshots/analyze-run-at-preparation.py')
git_objects=[]
for commit,paths in [(HARNESS,['bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt','.github/workflows/bench.yml','sets/full.txt','data/minlplib.sha256']),('172fd5139b7ad508a3a459cbb5027ff51644623a',['bench.py','solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt'])]:
 for rel in paths:
  raw=subprocess.check_output(['git','show',f'{commit}:{rel}'],cwd=REPORT)
  git_objects.append({'repository':str(REPORT),'commit':commit,'path':rel,'sha256':h(raw),'bytes':len(raw),'role':'Measured pinned reporting/classification/worker/cache/recipe or explicitly historical recipe context'})
for rel,digest in json.loads((REPAIR/'repair/source-hashes.json').read_text())['files'].items():
 raw=subprocess.check_output(['git','show',f'{HEAD}:{rel}'],cwd='/home/sgusev/repo/discopt-dev')
 assert h(raw)==digest,rel
 git_objects.append({'repository':'/home/sgusev/repo/discopt-dev','commit':HEAD,'path':rel,'sha256':h(raw),'bytes':len(raw),'role':'Exact repaired production/test source; immutable object, not live checkout'})
intake=json.loads((BENCH/'artifact-intake.json').read_text());pairs=[]
for name,v in intake['files'].items():
 d=Path(v['download']);c=Path(v['canonical']);pairs.append({'name':name,'download_sha256_matches_intake':h(d.read_bytes())==v['sha256'],'download_length_matches_intake':d.stat().st_size==v['bytes'],'canonical_equals_download':c.read_bytes()==d.read_bytes()})
assert all(all(v for k,v in p.items() if k!='name') for p in pairs)
run=json.loads((BENCH/'download/bench-41010901828/run.json').read_text())
full=json.loads((BENCH/'analysis-full/analysis.json').read_text());leads=json.loads((OUT/'analysis-raw-leads/analysis.json').read_text())
commands={'new_contextual_analysis':['PYTHONDONTWRITEBYTECODE=1','python3','-B','report/tools/analyze_run.py','report/data/discopt-book-star-cuts/41010901828','--affected',str(ORIGINAL/'raw-source-leads.txt'),'--self-comparison','report/data/discopt-baseline/40441271447','--historical-noise-reference','--summarize-affected','--label','discopt-book-star-r2-prospective-source-leads','--out',str(OUT/'analysis-raw-leads')], 'cwd':str(REPORT),'exit_code':0,'only_calculator_execution':'Existing full analysis was not rerun. No solver/build/benchmark operation.'}
(OUT/'calculation-command.json').write_text(json.dumps(commands,indent=2)+'\n')
result={'schema':1,'status':'PREPARATION_ONLY_NO_DATA_VERDICT','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'preparer':'/root/book_evidence_draft','no_children':True,'allowed_write_root':str(OUT),'source':{'solver':'discopt','baseline':BASE,'repaired_candidate':HEAD,'original_R1_candidate':'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c','R2_run':41010901828,'R1_run':40995788260,'exact_option':'DISCOPT_BOOK_CUTS=1','branch_default':'OFF','harness':HARNESS,'recipe':'ef1da1dff85c'},'recorded_R2_metadata':run,'analysis_roles':{'full_and_primary':str(BENCH/'analysis-full'),'contextual41leads':str(OUT/'analysis-raw-leads'),'primary_affected_count_recorded':full['affected']['instances'],'supporting_leads_count_recorded':leads['affected']['instances'],'independent_derivation':'NOT PERFORMED. This preparation inventories unreviewed coordinator/calculator output; independent reviewers must derive raw/CSV outcomes before reading it.'},'intake_only_checks':pairs,'candidate_manifest_members_inventoried':len(manifest['files']),'file_inventory':entries,'immutable_git_objects':git_objects,'missing_files':missing,'root_final_report_binding':{'status':'REQUIRED_AFTER_ACTUAL_REPORT_PUBLICATION','published_commit':None,'PDF_sha256':None,'actual_topic_and_result_components':None,'note':'Preparation-time worktree is changing and has pending additions. Original R1 current prose must not be represented as a reviewed R2 report. Root appends final report binding before delegation; each reviewer verifies actual final report/build/readback and source-history treatment.'}}
(OUT/'inventory.json').write_text(json.dumps(result,indent=2)+'\n')
print('inventory files',len(entries),'immutable Git objects',len(git_objects),'manifest members',len(manifest['files']),'missing',missing,'five intake/canonical pairs match')
