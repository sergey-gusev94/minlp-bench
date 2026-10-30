from pathlib import Path
import subprocess,json,hashlib
R=Path(__file__).resolve().parent
N=Path('/home/sgusev/repo/minlp-notes')
records=[]
def save(data,dest,origin):
 p=R/'inputs'/dest;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 records.append(dict(path=str(p.relative_to(R)),origin=origin,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data)))
notes=['AGENTS.md','research-20261026-joint-convexification/directions/global-scout/note.md','research-20261026-joint-convexification/directions/global-scout/check.py','research-20261026-joint-convexification/directions/global-scout/check-results.json','research-20261026-joint-convexification/reviews/two-anchors-r1/review.md','research-20261026-joint-convexification/reviews/two-anchors-second-r1/review.md','research-20260922/curve-hulls/report.md','research-20260922/curve-hulls/review.txt','research-20260922/curve-hulls/code/curvehull.py','research-20260922/curve-hulls/code/model.py','research-20260922/curve-hulls/code/review/exact_cuts.py','research-20260922/curve-hulls/code/cuts_rounding_check.out','research-20260922/curve-hulls/code/checks_regen_s0.out','results/shared-variable-term-links.md','notes/shared-variable-terms-literature.md','paper-convex-order-hulls/sections/02-preliminaries.tex','paper-convex-order-hulls/sections/05-anchors.tex','paper-convex-order-hulls/sections/06-separation.tex','paper-convex-order-hulls/sections/10-discussion.tex']
for s in notes: save((N/s).read_bytes(),Path('notes')/s,str(N/s))
repos={'discopt':('8740242d1688072bd9b444cc106a5b2370ccad86',['python/discopt/modeling/core.py','python/discopt/_relax/uniform_relax.py','python/discopt/_relax/milp_relaxation.py','python/discopt/_relax/canonical_expr.py','python/discopt/_relax/affine_array.py','python/discopt/_relax/rlt_cuts.py','python/discopt/_relax/shor_sdp.py']), 'scip':('ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/reader_nl.cpp','src/scip/cons_nonlinear.c','src/scip/expr_pow.c','src/scip/expr_product.c','src/scip/nlhdlr_quotient.c','src/scip/nlhdlr_quadratic.c','src/scip/nlhdlr_xyz.c','src/scip/sepa_rlt.c'])}
for name,(rev,files) in repos.items():
 for s in files:save(subprocess.check_output(['git','-C',f'/home/sgusev/repo/{name}-dev','show',f'{rev}:{s}']),Path(name)/s,f'{name}@{rev}:{s}')
for p in [Path('/tmp/minlp-audit-older.md'),Path('/tmp/minlp-audit-joint.md'),Path('/home/sgusev/worktrees/minlp-campaign-report/PROTOCOL.md'),Path('/home/sgusev/work/minlp-theory-speed-20261030/root-authorization.json'),Path('/home/sgusev/work/minlp-theory-speed-20261030/theory-first-gate.md'),Path('/home/sgusev/work/minlp-theory-speed-20261030/protocol-preflight.md')]:save(p.read_bytes(),Path('authority')/p.name,str(p))
(R/'source-manifest.json').write_text(json.dumps(records,indent=2)+'\n')
print('captured',len(records),'inputs')
