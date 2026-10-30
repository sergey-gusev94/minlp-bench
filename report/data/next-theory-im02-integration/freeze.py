"""Freeze owned actual-report inputs and preserve pre-existing user files."""
from pathlib import Path
import datetime, gzip, hashlib, json, re, shutil, subprocess, sys
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'report-followup-9b332a9'
O=R/'report/data/next-theory-im02-integration'
PARENT='9b332a9fed93a04c11213296581c923cbefb78e5'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*args): return subprocess.check_output(['git','-C',str(R),*args])
def write(p,j): p.write_text(json.dumps(j,indent=2)+'\n')
assert git('rev-parse','HEAD').decode().strip()==PARENT
protected=json.loads((B/'preserved-worktree.json').read_text())['files']
assert len(protected)==476 and all(sha(R/p)==h for p,h in protected.items())
paths=set(json.loads((D/'publication-paths.json').read_text()))
manifest_rel=str((O/'publication-inputs.json').relative_to(R))
paths.discard(manifest_rel)
v=O/'root-validation'; v.mkdir(exist_ok=True)
for n in ['followup-9b-structure-final.json','followup-9b-structure-final.log',
 'followup-9b-test_measured_extension.py.log','followup-9b-test_source_history.py.log',
 'followup-9b-test_decision_impact_table.py.log','followup-9b-main-build-first.log',
 'followup-9b-main-build-final.log']:
 shutil.copyfile(Path('/tmp')/n,v/n)
text=Path('/tmp/followup-9b-main.txt')
(v/'main-readback.txt.gz').write_bytes(gzip.compress(text.read_bytes(),mtime=0))
for n in [430,447,548,642]: shutil.copyfile(Path(f'/tmp/followup-9b-page-{n}.png'),v/f'readback-page-{n}.png')
write(v/'preparation-and-readback.json',{
 'scope':'Administrative integration only; no native or scientific replay by ROOT.',
 'first_build_failure':'The byte-identical Pandoc JC08 leaf requires tightlist. A local wrapper macro fixed the first build failure without editing the author leaf.',
 'later_layout_correction':'A long ROOT-authored option literal used path formatting to remove overflow. Final full build has no overfull, undefined or multiply-defined warning.',
 'text_readback_original_sha256':sha(text),'text_readback_gzip':'main-readback.txt.gz',
 'actual_visual_pages':[430,447,548,642],
 'scope_of_reviews':'Both new whole-actual-report reviews remain pending; no official IM02 DATA vote or new implementation release.'})
shutil.copyfile(Path(__file__),O/'freeze.py')
write(O/'root-final-corrections.json',{
 'schema':1,'input_report_commit':PARENT,
 'authority':'Application records retain proposal and intermediate transport hashes. This record and publication-inputs bind final ROOT-integrated bytes.',
 'root_changes':['Add BT01, IM03, JC06 and JC08 full author theory leaves and complete evidence.',
 'Record the accepted OFF book R2 source successor without changing first-admission history or counts.',
 'Add the full unaccepted IM02 observation without DATA admission.',
 'Add the qualified SCIP JC04 implementation, independent preflight and dated dispatch checkpoint.',
 'Preserve complete IM06 and OT02 diagnostic leaves and separate seed-deadline engineering evidence.',
 'Update tranche pin, planning and current summary prose to21 completed and24 remaining families.',
 'Use only local wrapper compatibility/layout fixes; original author mathematical leaves remain byte-identical.',
 'Whole-actual review A found stale current README opening claims. ROOT corrected its current counts and bookR2/IM02/OT02 statuses; dated historical guide remains explicit.'],
 'old_proposals_and_original_history_preserved':True,'merge_authorized':False,
 'book_R2_DATA_ROOT_judgment':'OFF; final actual integration admission still pending',
 'IM02_DATA_accepted':False,'new_native_implementation_release':False})
paths.update(str(p.relative_to(R)) for p in v.rglob('*') if p.is_file())
paths.update(str((O/n).relative_to(R)) for n in ['freeze.py','root-final-corrections.json'])
paths.update(['report/main.pdf','report/features/generated/decision-impact.tex'])
canonical={}
for rel in ['report/data/discopt-book-star-cuts/40995788260','report/data/discopt-book-star-cuts/41010901828',
 'report/data/discopt-quadratic-path-cuts/41002436370','report/data/scip-quadratic-path-cuts/41010769189']:
 files=git('ls-tree','-r','--name-only',PARENT,'--',rel).decode().splitlines(); assert len(files)==5
 for p in files:
  assert (R/p).read_bytes()==git('show',PARENT+':'+p);canonical[p]=sha(R/p)
assert len(canonical)==20
im02=R/'report/data/discopt-onehot-transport-floor/41036228871'
newcanonical={str(p.relative_to(R)):sha(p) for p in im02.iterdir() if p.is_file()}
assert len(newcanonical)==5,newcanonical
protected_set=set(protected)
assert not paths&protected_set
assert all((R/p).is_file() for p in paths)
dirty=set(git('diff','--name-only').decode().splitlines())
assert dirty<=paths|protected_set,sorted(dirty-paths-protected_set)
for start in range(0,len(paths),100):
 subprocess.run(['git','-C',str(R),'add','-f','--',*sorted(paths)[start:start+100]],check=True)
staged=set(git('diff','--cached','--name-only').decode().splitlines())
assert staged<=paths|{manifest_rel} and not staged&protected_set
sys.path.insert(0,str(R/'report/tools'))
from check_topic_report import include_graph
graph=include_graph(R/'report','main.tex')
deps={str(p.relative_to(R)):sha(p) for p in graph['visited']};assert len(deps)==731
pdfinfo=subprocess.check_output(['pdfinfo',str(R/'report/main.pdf')]).decode()
pages=int(re.search(r'^Pages:\s+(\d+)$',pdfinfo,re.M).group(1));assert pages==1148
planning=json.loads((O/'work-remaining.json').read_text());assert planning['counts']['completed_report_theory_packets']==21
for row in planning['families']:
 if 'report_leaf' in row: assert sha(R/row['report_leaf']['path'])==row['report_leaf']['sha256']
manifest={
 'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'input_report_commit':PARENT,'scope':'Whole actual report integration; book R2 source admission OFF; IM02 observation unaccepted; no automatic new native release.',
 'publication_files':{p:sha(R/p) for p in sorted(paths)},'actual_main_graph':deps,
 'canonical_prior_artifacts':canonical,'canonical_new_unaccepted_IM02_artifacts':newcanonical,
 'protected_files':{'inventory':str(B/'preserved-worktree.json'),'sha256':sha(B/'preserved-worktree.json'),'unchanged_and_unstaged':476},
 'tranche_sha256':sha(R/'report/data/measured-topic-extension/tranche.json'),
 'source_history_sha256':sha(R/'report/data/source-history/revisions.json'),
 'PDF':{'path':'report/main.pdf','sha256':sha(R/'report/main.pdf'),'pages':pages,'text_readback':True,'root_visual_pages':[430,447,548,642]},
 'main_counts':{'topics':22,'implementations':43,'on':13,'off':30},
 'planning':planning['counts'],'focused_tests':{'admission':19,'source_history':19,'impact':4,'all_pass':True},
 'source_history_successors':1,'extension_measurements':4,
 'R2_official_DATA_accepted':True,'R2_ROOT_judgment':'OFF','IM02_official_DATA_accepted':False,
 'merge_authorized':False,'excluded_to_avoid_circularity':['publication-inputs.json itself','fresh actual review receipts','ROOT final integration gate','post-freeze staged-reader validation']}
write(O/'publication-inputs.json',manifest)
subprocess.run(['git','-C',str(R),'add','--',manifest_rel],check=True)
paths.add(manifest_rel);write(D/'publication-paths.json',sorted(paths))
# Check all owned staged blobs in a single batch process.
proc=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for p in sorted(paths):
 proc.stdin.write((':'+p+'\n').encode());proc.stdin.flush()
 header=proc.stdout.readline().decode().strip().split();assert len(header)==3,(p,header)
 data=proc.stdout.read(int(header[2]));assert proc.stdout.read(1)==b'\n'
 assert data==(R/p).read_bytes(),p
proc.stdin.close();assert proc.wait()==0
assert all(sha(R/p)==h for p,h in protected.items())
print(json.dumps({'status':'FROZEN_FOR_TWO_ACTUAL_REVIEWS','manifest':str(O/'publication-inputs.json'),
 'manifest_sha256':sha(O/'publication-inputs.json'),'publication_payloads':len(manifest['publication_files']),
 'staged_changed_files':len(staged)+1,'main_sources':len(deps),'PDF_sha256':sha(R/'report/main.pdf'),
 'canonical_artifacts':len(canonical)+len(newcanonical),'protected_unchanged_and_unstaged':476}))
