from pathlib import Path
import subprocess, hashlib, json, shutil
root=Path(__file__).resolve().parent
entries=[]
def put(dest,data,origin,commit=None):
 p=root/'inputs'/dest;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 entries.append(dict(path=str(p.relative_to(root)),origin=origin,commit=commit,sha256=hashlib.sha256(data).hexdigest(),bytes=len(data)))
repos={'discopt':('/home/sgusev/repo/discopt-dev','8740242d1688072bd9b444cc106a5b2370ccad86'), 'scip':('/home/sgusev/repo/scip-dev','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')}
files={'discopt':['crates/discopt-core/src/nl_parser.rs','crates/discopt-python/src/nl_bindings.rs','python/discopt/modeling/core.py','python/discopt/_relax/nl_reconstruction.py','python/discopt/_relax/psd_cuts.py','python/discopt/_relax/rlt_cuts.py','python/discopt/_relax/spatial_producer.py','python/discopt/_relax/milp_relaxation.py','python/discopt/solver_tuning.py','python/discopt/_relax/factorable_reform.py','python/discopt/_relax/uniform_relax.py','python/discopt/_relax/cutting_planes.py','python/discopt/_relax/mccormick_lp.py','crates/discopt-core/src/bnb/milp_driver.rs','crates/discopt-core/src/lp/cut_select.rs'], 'scip':['src/scip/reader_nl.cpp','src/scip/cons_nonlinear.c','src/scip/cons_nonlinear.h','src/scip/nlhdlr_quadratic.c','src/scip/nlhdlr_bilinear.c','src/scip/nlhdlr_soc.c','src/scip/sepa_rlt.c','src/scip/sepa_minor.c','src/scip/expr_pow.c','src/scip/misc_rowprep.c','src/scip/pub_misc_rowprep.h','src/scip/scip_var.c','src/scip/scip_lp.c','src/scip/set.c','src/scip/def.h','src/scip/scip_sepa.c','src/scip/scip_cut.c']}
for solver,paths in files.items():
 repo,sha=repos[solver]
 for path in paths:
  r=subprocess.run(['git','-C',repo,'show',f'{sha}:{path}'],capture_output=True)
  if r.returncode: print('MISSING',solver,path);continue
  put(Path(solver)/path,r.stdout,repo+':'+path,sha)
notes=Path('/home/sgusev/repo/minlp-notes')
for rel in ['research-20260929/publication/minlplib-status/pages/models/gms/waterno2_06.gms','research-20261026-joint-convexification/directions/pump-head-band-cuts/note.md','research-20261026-joint-convexification/directions/pump-head-band-cuts/SOURCE-ADDENDUM-parent.md','research-20261026-joint-convexification/directions/pump-head-band-cuts/certificate.json','research-20261026-joint-convexification/directions/pump-head-band-cuts/check_exact.py']:
 put(Path('notes')/rel,(notes/rel).read_bytes(),str(notes/rel))
for f in ['/home/sgusev/minlp-bench-data/minlplib/nl/waterno2_06.nl','/home/sgusev/repo/minlp-bench/solvers/discopt_worker.py','/home/sgusev/repo/minlp-bench/sets/full.txt','/home/sgusev/repo/minlp-bench/data/minlplib.sha256','/home/sgusev/minlp-bench-data/minlplib/instancedata.csv']:
 put(Path('official')/Path(f).name,Path(f).read_bytes(),f)
(root/'source-manifest.json').write_text(json.dumps(dict(frozen_solvers=repos,files=entries),indent=2)+'\n')
print('Captured',len(entries),'complete inputs')
