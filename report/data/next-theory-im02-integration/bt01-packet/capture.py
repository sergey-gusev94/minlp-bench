from pathlib import Path
import hashlib,json,subprocess,re
P=Path(__file__).resolve().parent
N=Path('/home/sgusev/repo/minlp-notes')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path('/home/sgusev/repo/discopt-dev'); S=Path('/home/sgusev/repo/scip-dev')
inv=[]
def save(data,dest,meta):
 p=P/'inputs'/dest;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 inv.append(dict(path=str(p.relative_to(P)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),**meta))
def local(root,rel,kind):
 data=(root/rel).read_bytes(); tracked=subprocess.run(['git','-C',str(root),'ls-files','--error-unmatch','--',rel],capture_output=True).returncode==0
 save(data,Path(kind)/rel,dict(origin=str(root/rel),authority='local bytes; HEAD insufficient',tracked=tracked))
notes=['AGENTS.md','research-20261026-bound-tightening/directions/amortized-dual/RESULTS.md','research-20261026-bound-tightening/directions/amortized-dual/check_transport.py','research-20261026-bound-tightening/directions/amortized-dual/VERIFICATION.md','research-20261026-bound-tightening/directions/facet-migration/main.md','research-20261026-bound-tightening/reviews/ACCEPTED.md']
notes += [str(p.relative_to(N)) for p in (N/'research-20261026-bound-tightening/reviews').glob('*amortized*.md')]
notes += [str(p.relative_to(N)) for p in (N/'research-20261026-bound-tightening/reviews').glob('*facet*.md')]
for r in ['dual-fusion/RESULTS.md','dual-fusion/LOCAL-AUDIT.md','scalar-cache-closure/main.md']:
 if (N/'research-20261026-bound-tightening/directions'/r).exists():notes.append('research-20261026-bound-tightening/directions/'+r)
notes += ['paper-adaptive-obbt/sections/constraints.tex','paper-adaptive-obbt/appendices/numerical-validation.tex','paper-adaptive-obbt/appendices/parametric-proofs.tex','paper-adaptive-obbt/evidence/literature-audit.md','research-20261003-adaptive-obbt/theory/constrained-obbt.md','research-20261003-adaptive-obbt/theory/remaining-benefit.md','research-20261003-adaptive-obbt/theory/effort-allocation.md','research-20261003-adaptive-obbt/CLOSEOUT.md','research-20260922/iterated-obbt/theory.md','research-20260922/iterated-obbt/proofs-12-11.md','research-20260922/iterated-obbt/literature.md','research-20260922/iterated-obbt/literature-cluster.md','research-20261009-broad/literature-dual-bound-survey.md','research-20261022-structural-oracles/theory/residual.md','results/mccormick-gap-degeneracy-bound.md','results/mccormick-hereditary-density-characterization.md','research-20261008-discopt/certificate-theory.md','research-20261008-discopt/certificate-block-repair.md','literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md']
for rel in sorted(set(notes)):
 if not (N/rel).exists():raise FileNotFoundError(rel)
 local(N,rel,'notes')
for repo,sha,files,name in [(D,'8740242d1688072bd9b444cc106a5b2370ccad86',['python/discopt/_relax/obbt.py','python/discopt/_relax/mccormick_lp.py','python/discopt/solver.py','crates/discopt-core/src/bnb/obbt_sweep.rs'],'discopt'),(S,'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/prop_obbt.c','src/scip/prop_genvbounds.c','src/scip/prop_genvbounds.h'],'scip'),(R,'9b332a9fed93a04c11213296581c923cbefb78e5',['PROTOCOL.md','report/chapters/theory-roadmap.tex','report/chapters/development-status.tex','report/data/theory-roadmap/candidates.json','report/data/theory-roadmap/bound-audit.md','report/data/theory-roadmap/solvers-audit.md'],'report')]:
 for rel in files:
  data=subprocess.check_output(['git','-C',str(repo),'show',f'{sha}:{rel}'])
  blob=subprocess.check_output(['git','-C',str(repo),'rev-parse',f'{sha}:{rel}'],text=True).strip()
  save(data,Path(name)/rel,dict(repository=str(repo),commit=sha,blob=blob,authority='immutable Git object'))
for rel in ['launch-release.json','published-verification.json']:
 path=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-batch-next')/rel
 save(path.read_bytes(),Path('release')/rel,dict(origin=str(path),authority='local ROOT receipt'))
p=Path('/home/sgusev/work/minlp-theory-speed-20261030/residual-preflight.md');save(p.read_bytes(),Path('context/residual-preflight.md'),dict(origin=str(p),authority='earlier bounded source opinion, independently rechecked'))
# Preserve complete antecedent native experiment, not only its author's summary.
e='research-20261003-adaptive-obbt/experiments'
for rel in ['RESULTS.md']:
 local(N,e+'/'+rel,'notes')
for sub in ['runs/campaign-01','frozen']:
 for f in sorted((N/e/sub).rglob('*')):
  if f.is_file() and '__pycache__' not in f.parts:local(N,str(f.relative_to(N)),'notes')
(P/'input-inventory.json').write_text(json.dumps(dict(notes_HEAD=subprocess.check_output(['git','-C',str(N),'rev-parse','HEAD'],text=True).strip(),files=inv),indent=2)+'\n')
print(len(inv),'snapshots',sum(x['bytes'] for x in inv),'bytes')
