"""New read-only byte capture. Does not import or execute captured programs."""
from pathlib import Path
import subprocess, hashlib, json, shutil
P=Path(__file__).resolve().parent
records=[]
def put(data,dst,origin,**kw):
 p=P/dst;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 records.append(dict(copy=dst,origin=origin,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),**kw))
def git(repo,rev,path):
 data=subprocess.check_output(['git','-C',repo,'show',rev+':'+path])
 dst='inputs/source/'+('discopt/' if 'discopt' in repo else 'scip/' if 'scip' in repo else 'report/')+path
 put(data,dst,f'git:{repo}@{rev}:{path}',blob=subprocess.check_output(['git','-C',repo,'rev-parse',rev+':'+path],text=True).strip())
for name,repo,rev,paths in [
 ('discopt','/home/sgusev/repo/discopt-dev','8740242d1688072bd9b444cc106a5b2370ccad86',[
 'crates/discopt-core/src/bnb/spatial_propagate.rs','crates/discopt-core/src/bnb/spatial_tree.rs','crates/discopt-core/src/presolve/fbbt.rs','crates/discopt-core/src/presolve/fbbt_fp.rs','crates/discopt-core/src/bnb/convex_kernel.rs','crates/discopt-core/src/bnb/mod.rs']),
 ('scip','/home/sgusev/repo/scip-dev','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',[
 'src/scip/cons_nonlinear.c','src/scip/cons_nonlinear.h','src/scip/expr_pow.c','src/scip/expr_sum.c','src/scip/expr_product.c','src/scip/nlhdlr_soc.c','src/scip/nlhdlr_quadratic.c']),
 ('report','/home/sgusev/worktrees/minlp-campaign-report','f3be14920181387a7ec71b1fa7ee6c6d3438bb25',[
 'report/data/theory-roadmap/candidates.json','report/data/theory-roadmap/solvers-audit.md'])]:
 listing=subprocess.check_output(['git','-C',repo,'ls-tree','-r',rev])
 put(listing,'inputs/context/'+name+'-git-tree.txt',f'git ls-tree -r {rev}',tree=subprocess.check_output(['git','-C',repo,'rev-parse',rev+'^{tree}'],text=True).strip())
 for path in paths:git(repo,rev,path)
notes=Path('/home/sgusev/repo/minlp-notes')
for path in ['AGENTS.md','research-20261026-decomposition/directions/native-mixed-port-gas-completion.md','research-20261026-decomposition/checks/native_multiport_gap_prior/scout.md','research-20261026-decomposition/checks/native_mixed_port_gas_completion/input-receipts.json','literature/papers/vuffray2015-monotonicity-of-dissipative-flow-networks/original.pdf','literature/papers/gro2017-algorithmic-results-for-potential-based/original.pdf']:
 put((notes/path).read_bytes(),'inputs/notes/'+path,str(notes/path))
task=Path('/home/sgusev/work/minlp-theory-speed-20261030/parallel-theory-next-20261031/DC10-TASK.md')
put(task.read_bytes(),'inputs/context/DC10-TASK.md',str(task))
(P/'inputs/receipts.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps({'captured':len(records),'source_checkout_reads':False,'immutable_solver_revisions':True}))
