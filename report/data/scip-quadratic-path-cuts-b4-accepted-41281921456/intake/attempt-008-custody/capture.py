from pathlib import Path
import json,hashlib,tarfile,subprocess
O=Path(__file__).resolve().parents[1]; A=Path(__file__).parent;S=O.parents[2];F=O.parents[1];R=Path('/home/sgusev/worktrees/minlp-campaign-report/report');W=Path('/home/sgusev/work/minlp-theory-speed-20261030');inputs={};fail=[]
def bind(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)};return b
def copy(p,q):
 b=bind(p);q=A/q;q.parent.mkdir(parents=True,exist_ok=True)
 with q.open('xb') as f:f.write(b)
 return b
# Original controls, reviews, manifests and retained failures: inventory all small non-runtime files.
roots=[F/'delegated/publish-two-queue-two',S/'parallel-topics-20261031/quadratic-path-cuts/local',S/'priority-source-reviews-20261031/quadratic-path-cuts-a',S/'priority-source-reviews-20261031/quadratic-path-cuts-b',S/'ROOT-review-adoptions-and-followups-20261101/delegated/quadratic-path-cuts-ordinary-build']
for root in roots:
 for p in root.rglob('*'):
  if p.is_file() and not p.is_symlink() and p.stat().st_size<15000000 and not set(p.relative_to(root).parts)&{'build','ordinary-build','baseline-runtime','source-view'} and p.suffix not in {'.bundle'} and p.name not in {'native'}:bind(p)
for n in ['ROOT-two-more-SCIP-release.json','ROOT-potts-diagonal-release.json','ROOT-path-cache-parser-reconciliation.json','ROOT-grid-receipt-retention-disposition.json','ROOT-four-result-readback-20261101/MANIFEST.json','ROOT-four-result-readback-20261101/quadratic-path-cuts.json']:copy(F/n,'authority/'+Path(n).name)
for n in ['actual-frozen-receipt.json']:
 copy(R/'data/scip-b4-actual-freeze-20261031'/n,'self/'+n)
selfdir=R/'data/scip-baseline-corrected-b4a481d9'
for p in selfdir.rglob('*'):
 if p.is_file():bind(p)
for n in ['results.jsonl','instances.csv','run.json','summary.json','report.md']:copy(selfdir/'41243606306'/n,'self/'+n)
for n in ['own-base.json','self-noise.json','self-evidence.md','review-status.json']:copy(selfdir/n,'self/'+n)
with tarfile.open(selfdir/'intake.tar.gz') as t:
 for n in ['inputs/instancedata.csv','inputs/bindings.json','inputs/harness/data/minlplib.sha256','inputs/transition/ROOT-adoption-judgment.json']:
  m=t.getmember('intake/'+n);assert m.isfile();q=A/'self-archive-members'/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(t.extractfile(m).read())
for n in ['topics/theory/quadratic-path-cuts.tex','features/scip-quadratic-path-cuts.tex','results/scip-quadratic-path-cuts.tex','topics/discussion/quadratic-path-cuts.tex','provenance/scip-quadratic-path-cuts.tex','topics/quadratic-path-cuts.tex','preamble/ot05-calibration.tex']:
 copy(R/n,'frozen-report/'+n)
b=copy(R/'main.tex','frozen-report/main.tex');(A/'current-preamble.tex').write_bytes(b.split(b'\\begin{document}')[0])
local=S/'parallel-topics-20261031/quadratic-path-cuts/local'
copy(local/'prospective.txt','prospective.txt');copy(local/'authority-cohort-binding.json','cohort-authority.json')
for n in ['census.json']:
 copy(W/'quadratic-path-cuts/scip/release-35233f68'/n,n)
copy(W/'quadratic-path-cuts/scip/native-pilot/declaration.json','declaration.json')
# Exact final candidate blobs, no source workspace selection.
repo='/home/sgusev/worktrees/minlp-scip-domain-zero-regression';sha='15e2f70100d06a7789e16d08263f157efb90b3d9'
paths=['Makefile','src/CMakeLists.txt','src/scip/scipdefplugins.c','src/scip/scipdefplugins.h','src/scip/sepa_pathcuts.c','src/scip/sepa_pathcuts.h','tests/src/sepa/pathcuts.c','src/scip/scip_cut.c','src/scip/sepastore.c','src/scip/scip_copy.c','src/scip/paramset.c','src/scip/scip_sol.c','src/scip/sol.c','src/scip/intervalarith.c']
objects=[]
for n in paths:
 cmd=['git','--no-optional-locks','-C',repo,'show',sha+':'+n];r=subprocess.run(cmd,capture_output=True);assert r.returncode==0
 p=A/'source-blobs'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(r.stdout);objects.append({'command':cmd,'sha256':hashlib.sha256(r.stdout).hexdigest()})
(A/'git-objects.json').write_text(json.dumps(objects,indent=2)+'\n')
(A/'INPUT-MANIFEST.json').write_text(json.dumps(inputs,indent=2)+'\n')
(A/'administrative-observations.json').write_text(json.dumps({'nonexistent_literal_H':'/home/sgusev/repo/minlp-bench25583189','actual_existing_git_store':'/home/sgusev/repo/minlp-bench','initial_literal_H_git_commands_failed':True,'no_checkout_or_ref_change':True,'unreceipted_early_read_only_discovery':'Initial SHA256, TASK, directory and text reads are in tool transcript. All produced files retained; no overwritten output.','network_attempts':4,'network_failed_attempts':0,'recovery_download_used':False},indent=2)+'\n')
print('bound files',len(inputs),'objects',len(objects))
