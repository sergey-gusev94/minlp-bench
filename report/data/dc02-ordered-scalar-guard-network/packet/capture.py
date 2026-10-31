"""Freeze only named read-only notes and immutable git objects; no archive code runs."""
from pathlib import Path
import hashlib,json,subprocess
ROOT=Path(__file__).resolve().parent
NOTE=Path('/home/sgusev/repo/minlp-notes')
rows=[]
def save(data,dest,origin,**extra):
 p=ROOT/dest;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 rows.append(dict(path=dest,origin=origin,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data),**extra))
notes=['AGENTS.md','research-20261026-decomposition/directions/structured-guard-decomposition.md','research-20261026-decomposition/checks/structured_guard_decomposition/README.md','research-20261026-decomposition/checks/structured_guard_decomposition/source-manifest.json','research-20261026-decomposition/checks/structured_guard_decomposition/check_exact.py','research-20261026-decomposition/checks/structured_guard_decomposition/results.json','literature/papers/kozlov1980-the-polynomial-solvability-of-convex/fulltext.md','literature/papers/grotschel1988-geometric-algorithms-and-combinatorial-optimization/fulltext.md']
for rel in notes:
 p=NOTE/rel;b=p.read_bytes();save(b,'inputs/notes/'+rel,str(p),unchanged_at_capture=(b==p.read_bytes()))
p=Path('/home/sgusev/work/minlp-theory-speed-20261030/parallel-theory-next-20261031/DC02-TASK.md');save(p.read_bytes(),'inputs/DC02-TASK.md',str(p))
for name,repo,sha in [('discopt','/home/sgusev/repo/discopt-dev','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','/home/sgusev/repo/scip-dev','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
 for args,dest in [(['cat-file','commit',sha],f'inputs/source/{name}/commit.txt'),(['ls-tree','-r',sha],f'inputs/source/{name}/tree.txt')]:
  b=subprocess.check_output(['git','-C',repo]+args);save(b,dest,'git -C '+repo+' '+' '.join(args))
(ROOT/'inputs/capture-index.json').write_text(json.dumps(rows,indent=2)+'\n')
