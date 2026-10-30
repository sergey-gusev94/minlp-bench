"""Read-only capture of authorized local evidence and immutable Git objects; no imports of owners."""
from pathlib import Path
import hashlib,json,re,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030'); O=B/'theory/onehot-compact-threshold-followup'; entries=[]
def save(dst,data,origin,**kw):
 p=O/'inputs'/dst;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 entries.append(dict(path=str(p.relative_to(O)),origin=str(origin),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),**kw))
def local(p,dst):save(dst,p.read_bytes(),p)
def git(repo,rev,path,dst):
 data=subprocess.check_output(['git','-C',str(repo),'show',rev+':'+path]);save(dst,data,repo,commit=rev,git_path=path);return data
old=B/'theory/onehot-transport-monge'
for p in old.rglob('*'):
 if p.is_file() and (p.suffix in ['.md','.json','.py','.txt','.tex','.nl','.cip','.html'] or p.suffix=='.rs') and 'initial-content' not in p.parts:
  local(p,Path('antecedent')/p.relative_to(old))
for name in ['a','b']:
 d=B/('official-data-reviews/discopt-im02-41036228871-'+name)
 for p in d.rglob('*'):
  if p.is_file() and p.suffix in ['.md','.json','.csv','.jsonl']:
   local(p,Path('official-data')/name/p.relative_to(d))
for p in [B/'official-data-reviews/root-im02-intake-3db/ROOT-judgment.json', B/'next-launch-after-followup/im02-compact-followup-task.txt',B/'next-launch-after-followup/im02-compact-root-release.json']:
 local(p,Path('authorization')/p.name)
pilot=B/'native-pilots/discopt-im02'
for rel in ['implementation-draft.md','failures.json','ready.json','manifest.json','results/loaded-source.json','results/source-consumer-cost.json','results/qualify-on-crossdock_15x7-long-r3.json','results/qualify-on-crossdock_15x7-frozen.json','reviews/a/review.md','reviews/b/review.md','benchmark-41036228871/preparation/intake-report.md','benchmark-41036228871/analysis/source-qualification-binding.json','benchmark-41036228871/analysis/cost-inventory.json','benchmark-41036228871/analysis/losses-and-large-slowdowns.json','benchmark-41036228871/analysis/base-identity.json']:
 local(pilot/rel,Path('pilot')/rel)
report=Path('/home/sgusev/worktrees/minlp-campaign-report'); rev='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'; seen=set()
def leaf(path):
 if path in seen:return
 seen.add(path);data=git(report,rev,path,Path('published')/path)
 for x in re.findall(rb'\\(?:input|include)\{([^}]+)\}',data):
  q=x.decode();q=q if q.endswith('.tex') else q+'.tex';leaf('report/'+q)
leaf('report/chapters/onehot-transport-monge.tex')
for name in ['cardinality-core','concave-cardinality','binary-aliases','potts-elimination','assignment-flow','count-frontier','binary-count-forest']:
 git(report,rev,'report/topics/theory/'+name+'.tex',Path('published/report/topics/theory')/(name+'.tex'))
disc=Path('/home/sgusev/repo/discopt-dev'); base='8740242d1688072bd9b444cc106a5b2370ccad86'
paths=['python/discopt/solver.py','python/discopt/solver_tuning.py','python/discopt/modeling/core.py','python/discopt/_relax/rlt.py','python/discopt/_relax/rlt_cuts.py','crates/discopt-core/src/bnb/spatial_kernel.rs','crates/discopt-core/src/bnb/spatial_tree.rs','crates/discopt-core/src/bnb/mccormick_patch.rs','crates/discopt-core/src/bnb/convex_quad_cuts.rs','crates/discopt-core/src/nl_parser.rs','crates/discopt-core/src/expand.rs','python/discopt/_relax/mccormick_lp.py','python/discopt/_relax/primal_heuristics.py','python/discopt/_relax/spatial_producer.py','python/discopt/_relax/uniform_relax.py','python/discopt/_relax/binary_multilinear_reform.py','python/discopt/_relax/presolve_pipeline.py','python/discopt/_relax/psd_cuts.py','python/discopt/_relax/incremental_mccormick.py']
for p in paths:git(disc,base,p,Path('frozen/discopt')/p)
for p in ['python/discopt/solver.py','python/discopt/_relax/onehot_floor.py','python/discopt/_relax/spatial_producer.py']:
 git(disc,'90d0dd45e64262ca1977cc7a8eaf3004b34b5200',p,Path('frozen/candidate')/p)
scip=Path('/home/sgusev/repo/scip-dev')
for p in ['src/scip/reader_nl.cpp','src/scip/cons_nonlinear.c','src/scip/sepa_rlt.c','src/scip/cons_setppc.c','src/scip/nlhdlr_quadratic.c','src/scip/expr_product.c','src/scip/presol_implint.c']:
 git(scip,'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',p,Path('frozen/scip')/p)
(O/'source-manifest.json').write_text(json.dumps(entries,indent=2)+'\n')
print(json.dumps(dict(captured=len(entries),bytes=sum(x['bytes'] for x in entries),published_leaves=len(seen)),indent=2))
