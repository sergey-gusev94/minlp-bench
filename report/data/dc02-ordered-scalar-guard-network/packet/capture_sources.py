from pathlib import Path
import json,hashlib,subprocess
r=Path(__file__).resolve().parent
specs=[('discopt','/home/sgusev/repo/discopt-dev','8740242d1688072bd9b444cc106a5b2370ccad86',['python/discopt/gdp/propagate.py','python/discopt/_relax/quadratic_form.py','crates/discopt-core/src/presolve/implied_bounds.rs','crates/discopt-core/src/presolve/cliques.rs','crates/discopt-core/src/presolve/fbbt.rs']),('scip','/home/sgusev/repo/scip-dev','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf',['src/scip/presol_implics.c','src/scip/cons_indicator.c','src/scip/cons_linear.c','src/scip/nlhdlr_quadratic.c','src/scip/cons_varbound.c'])]
index=[]
for name,repo,commit,paths in specs:
 tree=(r/f'inputs/source/{name}/tree.txt').read_text()
 for path in paths:
  spec=commit+':'+path;b=subprocess.check_output(['git','-C',repo,'show',spec])
  blob=subprocess.check_output(['git','-C',repo,'rev-parse',spec]).decode().strip()
  assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==blob
  assert '\t'+path+'\n' in tree
  dest=f'inputs/source/{name}/{path}';p=r/dest;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
  index.append(dict(path=dest,repo=repo,commit=commit,source_path=path,blob=blob,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),complete_file=True))
(r/'inputs/source-index.json').write_text(json.dumps(index,indent=2)+'\n')
print([(x['source_path'],x['bytes']) for x in index])
