"""Freeze read-only evidence. No solver invocation, rebuild or checkout mutation."""
from pathlib import Path
import hashlib,json,shutil,subprocess,sys
R=Path(__file__).resolve().parent
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/budget-star-support')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(name,d):
 p=R/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
def copy(p,q):
 q=R/q;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
def cmd(args):
 p=subprocess.run(args,capture_output=True,text=True);return {'argv':args,'exit':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
root=Path('/home/sgusev/work/minlp-theory-speed-20261030/jc07-bt04-root')
release=root/'jc07-diagnostic-release.json'
assert sha(release)=='60ee486c9f2a48947b98e9c7fb991466fe2316f90ca490460cd6cc344572c50e'
gate=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/jc07-bt04-theory/root-integration.json')
assert sha(gate)=='150e11025295f50b9a27a859ee39d4fa9f7384e25a00f6e9bcff8efe8940660f'
rel=json.loads(release.read_text());pub=root/'published-verification.json';assert sha(pub)==rel['published_verification_sha256']
for p in [release,pub,gate]:copy(p,Path('inputs/root')/p.name)
for p in [Path('/home/sgusev/repo/minlp-notes/AGENTS.md'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/README.md'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/tools/README.md')]:copy(p,Path('inputs/context')/str(p).replace('/','_'))
seal=json.loads((A/'FINAL-SEAL.json').read_text());m=A/'content-manifest.json';assert sha(m)==seal['scientific_manifest']['sha256']
for e in json.loads(m.read_text())['files']:assert sha(A/e['path'])==e['sha256']
for rev in seal['fresh_independent_entire_final_reviews']:
 for k in ['report','receipt']:assert sha(A/rev[k]['path'])==rev[k]['sha256']
# Preserve the complete antecedent, including failures and both entire final reviews.
files=[]
for p in sorted(A.rglob('*')):
 if p.is_file():
  target=Path('inputs/budget-star-support')/p.relative_to(A);copy(p,target);files.append({'path':str(target),'sha256':sha(p),'bytes':p.stat().st_size})
save('inputs/antecedent-inventory.json',{'source':str(A),'files':files})
# Immutable Git reads only; no use of a mutable solver HEAD.
D='8740242d1688072bd9b444cc106a5b2370ccad86';S='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
paths={
'discopt':('discopt-dev',D,['crates/discopt-python/src/spatial_bindings.rs','crates/discopt-core/src/bnb/spatial_tree.rs','crates/discopt-core/src/bnb/spatial_kernel.rs','python/discopt/result.py','python/discopt/modeling/core.py','python/discopt/solver.py','python/discopt/_relax/spatial_producer.py','python/discopt/_relax/uniform_relax.py']),
'scip':('scip-dev',S,['src/scip/dialog_default.c','src/scip/cons_nonlinear.c','src/scip/reader_nl.cpp','src/scip/scip_solvingstats.c','src/scip/nlhdlr_quadratic.c'])}
records=[]
for solver,(repo,commit,ps) in paths.items():
 for path in ps:
  args=['git','-C','/home/sgusev/repo/'+repo,'show',commit+':'+path];p=subprocess.run(args,capture_output=True)
  rec={'solver':solver,'commit':commit,'source_path':path,'argv':args,'exit':p.returncode,'stderr':p.stderr.decode()}
  if p.returncode==0:
   q=R/'source'/solver/path;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(p.stdout);rec.update(path=str(q.relative_to(R)),sha256=sha(q))
  records.append(rec)
save('source/git-capture.json',records)
# Fresh authentication of immutable Discopt installed Python/build inputs/wheel.
dp=json.loads((A/'source/discopt-python-authentication.json').read_text());dr=json.loads((A/'source/discopt-rust-authentication.json').read_text());base=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline')
checks=[]
for e in dp['files']:
 p=base/'venv/lib/python3.12/site-packages'/e['source'].removeprefix('python/');checks.append({'path':str(p),'expected':e['installed_sha256'],'sha256':sha(p)})
for e in dr['build_source_files']:
 p=base/'src'/e['path'];checks.append({'path':str(p),'expected':e['frozen_sha256'],'sha256':sha(p)})
for p,expected in [(Path(dr['wheel']),dr['wheel_sha256']),(base/'venv/lib/python3.12/site-packages/discopt/_rust.abi3.so',dr['installed_extension_sha256'])]:checks.append({'path':str(p),'expected':expected,'sha256':sha(p)})
assert all(e['sha256']==e['expected'] for e in checks)
save('evidence/discopt-authentication.json',{'commit':D,'python_files':len(dp['files']),'build_inputs':len(dr['build_source_files']),'checks':checks,'limit':dr['limit']})
scip=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
rec=json.loads((A/'inputs/solvers/scip/snapshot-receipt.json').read_text());binary=scip/'release/bin/scip';expected=json.loads((A/'source/scip-command.json').read_text())['binary_sha256'];assert sha(binary)==expected
save('evidence/scip-authentication.json',{'commit':S,'binary':str(binary),'sha256':sha(binary),'receipt_sha256':sha(A/'inputs/solvers/scip/snapshot-receipt.json'),'file':cmd(['file',str(binary)]),'ldd':cmd(['ldd',str(binary)]),'immutable_snapshot_shared_libraries':[str(p) for p in (scip/'release').rglob('*.so*')],'limit':'Saved approved snapshot/build input provenance, not a rebuild or reproducible-toolchain attestation.'})
# Complete official NL identity, copied bytes and complete reader source-map record.
nl=Path('/home/sgusev/minlp-bench-data/minlplib/nl/ex2_1_8.nl');assert sha(nl)==sha(A/'source/ex2_1_8.nl');copy(nl,'source/ex2_1_8.nl')
models=json.loads((A/'source/default-read-models.json').read_text());src=next(x for x in models if x['name']=='ex2_1_8');save('source/ex2_1_8-model.json',src)
save('evidence/preflight.json',{'release_sha256':sha(release),'report_gate_sha256':sha(gate),'published_verification_sha256':sha(pub),'antecedent_content_manifest_sha256':sha(m),'source_nl_sha256':sha(nl),'native_observations_started':False,'readiness':False})
print('Verified release, published gate, complete antecedent, source captures and immutable baseline authentication.')
print('Git capture failures:',[e['source_path'] for e in records if e['exit']])
