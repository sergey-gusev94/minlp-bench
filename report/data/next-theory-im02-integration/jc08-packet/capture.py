from pathlib import Path
import subprocess,json,hashlib
P=Path(__file__).resolve().parent
N=Path('/home/sgusev/repo/minlp-notes')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
rows=[]
def save(dst,b,origin,**kw):
 p=P/'inputs'/dst;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 rows.append(dict(path=str(p.relative_to(P)),origin=origin,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),**kw))
def local(base,rel,group):
 p=base/rel;save(Path(group)/rel,p.read_bytes(),str(p))
def git(repo,sha,rel,group):
 b=subprocess.check_output(['git','-C',str(repo),'show',sha+':'+rel]);oid=subprocess.check_output(['git','-C',str(repo),'rev-parse',sha+':'+rel],text=True).strip()
 save(Path(group)/rel,b,str(repo)+':'+sha+':'+rel,commit=sha,blob=oid)
J='research-20261026-joint-convexification/'
for d in ['directions/one-core-submodular-oracle','directions/one-core-submodular-leaves']:
 for f in sorted((N/J/d).iterdir()):
  if f.is_file():local(N,str(f.relative_to(N)),'notes')
for rel in ['AGENTS.md',J+'parent-checks/one-core-submodular-oracle-acceptance/acceptance.json',J+'parent-checks/one-core-submodular-acceptance/acceptance.json',J+'parent-checks/signed-star-polynomial-acceptance/acceptance.json',J+'directions/signed-torso-width/note.md',J+'directions/star-shared-pair-upper-rate/leaf-remainder/localization/report.md']:
 local(N,rel,'notes')
for label in ['oracle','leaves']:
 pins=json.loads((N/J/('directions/one-core-submodular-'+label) /'source-pins.json').read_text())
 for item in pins['sources']:
  rel=item['path']
  if (N/rel).is_file() and not any(r['path']=='inputs/notes/'+rel for r in rows):local(N,rel,'notes')
# Historical whole reviews are evidence, not new votes.
for d in ['one-core-submodular-oracle-first-r1','one-core-submodular-oracle-second-r1','one-core-submodular-oracle-third-r1','one-core-submodular-oracle-prior-r1']:
 q=N/J/'reviews'/d
 for name in ['review.md','report.md','FINAL-SEAL.json']:
  if (q/name).is_file():local(N,str((q/name).relative_to(N)),'notes')
local(N,'literature/papers/burer2025-on-the-semidefinite-representability-of/original.pdf','notes')
S='9b332a9fed93a04c11213296581c923cbefb78e5'
rels=['PROTOCOL.md','report/chapters/theory-roadmap.tex','report/data/theory-roadmap/candidates.json','report/data/theory-roadmap/joint-audit.md','report/data/theory-roadmap/solvers-audit.md']
for family in ['boolean-exact','potts-elimination','integer-energy','finite-energy-cover','matching-certificate']:
 rels += ['report/topics/theory/'+family+'.tex','report/topics/discussion/'+family+'.tex']
 for solver in ['discopt','scip']:
  rels.append('report/features/'+solver+'-'+('boolean-lowreach' if solver=='scip' and family=='boolean-exact' else family)+'.tex')
for rel in rels:git(R,S,rel,'report')
for solver,sha,rels in [
 ('discopt','8740242d1688072bd9b444cc106a5b2370ccad86',['python/discopt/qubo_primal.py','python/discopt/solver.py','python/discopt/serialize.py','python/discopt/_relax/problem_classifier.py','python/discopt/_relax/rlt_cuts.py','python/discopt/_relax/psd_cuts.py','python/discopt/_relax/uniform_relax.py','python/discopt/modeling/core.py','crates/discopt-core/src/decomp/mincut.rs','crates/discopt-core/src/bnb/spatial_propagate.rs']),
 ('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/cons_nonlinear.c','src/scip/nlhdlr_bilinear.c','src/scip/nlhdlr_quadratic.c','src/scip/sepa_rlt.c','src/scip/expr_pow.c','src/scip/scip_sol.c','src/scip/scip_var.c','src/scip/prop_obbt.c'])]:
 for rel in rels:git(Path('/home/sgusev/repo')/(solver+'-dev'),sha,rel,solver)
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
for f in ['onecore-preflight.md','minlp-next-onecore-preflight-receipt.json','minlp-onecore-sign-scan.py','minlp-onecore-sign-scan.json','minlp-onecore-sign-scan.log','report-batch-next/launch-release.json','report-batch-next/published-verification.json']:
 local(B,f,'context')
M=Path('/home/sgusev/minlp-bench-data/minlplib')
names=['autocorr_bern20-03','autocorr_bern25-03','crossdock_15x7','crossdock_15x8','sonet22v5','sonet23v4','sonet24v5','sonet25v6','sonetgr17','ex2_1_1','ex2_1_9','ex4_1_8','hs62','sporttournament14','st_bsj3','st_e01','st_e09']
for name in names:local(M,'nl/'+name+'.nl','models')
local(M,'instancedata.csv','models')
notes_status=subprocess.check_output(['git','-C',str(N),'status','--porcelain','--untracked-files=normal','--',J+'directions/one-core-submodular-oracle',J+'directions/one-core-submodular-leaves'],text=True)
(P/'source-inventory.json').write_text(json.dumps(dict(notes_head=subprocess.check_output(['git','-C',str(N),'rev-parse','HEAD'],text=True).strip(),notes_status=notes_status,notes_head_is_not_publication=True,files=rows),indent=2)+'\n')
print('snapshots',len(rows),'bytes',sum(r['bytes'] for r in rows))
