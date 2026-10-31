"""Snapshot immutable objects and all saved antecedents; never import a solver."""
import hashlib,json,subprocess,shutil
from pathlib import Path
O=Path(__file__).resolve().parent
R=O.parents[1]
D=R/'quadratic-path-cuts/discopt/improvement-investigation'
def sha(b):return hashlib.sha256(b).hexdigest()
def git(repo,*a):return subprocess.check_output(['git','-C',str(repo),*a])
def main():
 records={};objects={}
 files=set(p for p in D.rglob('*') if p.is_file())
 old=json.loads((D/'input-manifest.json').read_text())
 for p,v in old['inputs'].items():
  p=Path(p);assert sha(p.read_bytes())==v['sha256'];files.add(p)
 for s in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md','cuts-preflight.md','handoffs/native-cheap-quadratic-followup.md']:files.add(R/s)
 files.add(Path('/home/sgusev/repo/minlp-bench/PROTOCOL.md'))
 for p in sorted(files):
  b=p.read_bytes(); dest=O/'inputs'/p.relative_to('/');dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
  records[str(dest.relative_to(O))]={'origin':str(p),'sha256':sha(b),'bytes':len(b)}
 base='8740242d1688072bd9b444cc106a5b2370ccad86';scip='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
 disc=['python/discopt/_relax/'+p+'.py' for p in ['psd_cuts','mccormick_lp','uniform_relax','spatial_producer','lp_spatial_bb','bilinear']]
 disc.remove('python/discopt/_relax/bilinear.py')
 disc+=['python/discopt/solver.py','crates/discopt-python/src/spatial_bindings.rs']+['crates/discopt-core/src/bnb/'+p+'.rs' for p in ['spatial_tree','spatial_kernel','convex_quad_cuts','mccormick_patch']]
 sp=['src/scip/'+p+'.c' for p in ['expr_pow','expr_product','nlhdlr_default','nlhdlr_bilinear','nlhdlr_convex','nlhdlr_quadratic','sepa_minor','sepa_interminor','sepa_rlt','cons_nonlinear','scipdefplugins']]
 for label,repo,rev,paths in [('discopt',Path('/home/sgusev/repo/discopt-dev'),base,disc),('scip',Path('/home/sgusev/repo/scip-dev'),scip,sp),('harness',Path('/home/sgusev/repo/minlp-bench'),'255831890a6a446257916e8f9e2df039976a9456',['solvers/discopt_worker.py'])]:
  assert git(repo,'rev-parse',rev+'^{commit}').decode().strip()==rev
  for p in paths:
   b=git(repo,'show',rev+':'+p);dest=O/'immutable'/label/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
   objects[str(dest.relative_to(O))]={'repo':str(repo),'commit':rev,'path':p,'blob':git(repo,'rev-parse',rev+':'+p).decode().strip(),'sha256':sha(b),'bytes':len(b)}
 (O/'input-manifest.json').write_text(json.dumps({'inputs':records,'objects':objects,'baseline_discopt':base,'baseline_scip':scip,'all_old_external_inputs_verified':True},indent=2)+'\n')
 print(json.dumps({'captured_inputs':len(records),'immutable_objects':len(objects)}))
if __name__=='__main__':main()
