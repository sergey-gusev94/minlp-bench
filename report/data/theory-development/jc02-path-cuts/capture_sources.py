from pathlib import Path
import hashlib,json,subprocess
P=Path(__file__).resolve().parent
N=Path('/home/sgusev/repo/minlp-notes')
R='research-20261026-joint-convexification/'
paths=['AGENTS.md',R+'directions/global-path-cut-separation/note.md',R+'directions/global-path-cut-separation/addenda/exact-plq-source-r1/addendum.md',R+'directions/global-path-cut-separation/addenda/exact-plq-source-r1/final-seal.json',R+'directions/positive-tree-lifts/note.md',R+'directions/path-cut-normalization-followup/note.md',R+'directions/path-cut-normalization-followup/analysis-child/threshold.md',R+'parent-checks/global-path-acceptance/acceptance.json',R+'parent-checks/path-normalization-acceptance/acceptance.json',R+'papers/positive-path/source-hashes.json',R+'PARENT-CHECKS.md',R+'reviews/positive-path-triples-first-r2/review.md',R+'reviews/positive-path-triples-second-r2/review.md','literature/papers/pia2026-treewidth-and-the-complexity-of/fulltext.md','literature/papers/pia2026-treewidth-and-the-complexity-of/original.pdf','literature/papers/monderer2016-spn-graphs-when-copositive-spn/original.pdf','literature/papers/monderer2016-spn-graphs-when-copositive-spn/fulltext.md','literature/papers/gardiner2010-convex-hull-algorithms-for-piecewise/fulltext.md','literature/papers/gardiner2010-convex-hull-algorithms-for-piecewise/original.pdf']
records=[]
for name in paths:
 b=(N/name).read_bytes(); dst=P/'antecedents'/'source-snapshot'/name; dst.parent.mkdir(parents=True,exist_ok=True); dst.write_bytes(b)
 records.append(dict(path=str(N/name),snapshot=str(dst.relative_to(P)),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),git_status=subprocess.check_output(['git','-C',str(N),'status','--porcelain','--',name],text=True).strip()))
for name in ['theory-first-gate.md','root-authorization.json','protocol-preflight.md','cuts-preflight.md']:
 src=P.parents[1]/name;b=src.read_bytes();dst=P/'antecedents'/name;dst.write_bytes(b);records.append(dict(path=str(src),snapshot=str(dst.relative_to(P)),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)))
for name in ['PROTOCOL.md','report/features/TEMPLATE.tex']:
 src=Path('/home/sgusev/worktrees/minlp-campaign-report')/name;b=src.read_bytes();dst=P/'antecedents'/Path(name).name;dst.write_bytes(b);records.append(dict(path=str(src),snapshot=str(dst.relative_to(P)),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)))
base_records=[]
for repo,sha,names in [('/home/sgusev/repo/discopt-dev','8740242d1688072bd9b444cc106a5b2370ccad86',['python/discopt/_relax/psd_cuts.py','python/discopt/_relax/mccormick_lp.py','python/discopt/_relax/rlt.py','python/discopt/solver.py']),('/home/sgusev/repo/scip-dev','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/sepa_interminor.c','src/scip/sepa_rlt.c','src/scip/cons_nonlinear.h'])]:
 for name in names:
  b=subprocess.check_output(['git','-C',repo,'show',sha+':'+name]);dst=P/'antecedents'/'baseline-source'/Path(repo).name/name;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(b);base_records.append(dict(repo=repo,commit=sha,path=name,snapshot=str(dst.relative_to(P)),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b)))
(P/'source-manifest.json').write_text(json.dumps(dict(notes_head_context_only=subprocess.check_output(['git','-C',str(N),'rev-parse','HEAD'],text=True).strip(),reproduction_authority='Exact captured working-file SHA256 bytes; notes HEAD does not reproduce untracked source files.',files=records,baseline_read_only_objects=base_records),indent=2)+'\n')
for acc in ['global-path-acceptance','path-normalization-acceptance']:
 data=json.loads((N/R/('parent-checks/'+acc+'/acceptance.json')).read_text())
 for name,h in data['pins'].items():
  assert hashlib.sha256((N/R/name).read_bytes()).hexdigest()==h,(acc,name)
print(json.dumps({'captured_sources':len(records),'baseline_objects':len(base_records),'acceptance_direct_pins':'all pass'}))
