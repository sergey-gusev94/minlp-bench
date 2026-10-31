from pathlib import Path
import subprocess,hashlib,json
ROOT=Path(__file__).resolve().parent;R=ROOT/'repair';REPO=Path('/home/sgusev/repo/discopt-dev')
BASE='8740242d1688072bd9b444cc106a5b2370ccad86';OLD='e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c';HEAD='c16c3f4377dcb0c88a1e0a2d314ade7066c65437'
def git(*args):return subprocess.check_output(['git','-C',str(REPO),*args])
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def write(name,obj): (ROOT/name).write_text(json.dumps(obj,indent=2)+'\n')
assert git('rev-parse','HEAD').decode().strip()==HEAD
assert not git('status','--porcelain').strip()
changes=git('diff','--name-only',BASE,HEAD).decode().splitlines()
source_hashes={}
for name in changes:
 data=git('show',HEAD+':'+name);assert data==(REPO/name).read_bytes()
 dest=R/'source'/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
 source_hashes[name]=hashlib.sha256(data).hexdigest()
write('repair/source-hashes.json',{'base':BASE,'head':HEAD,'files':source_hashes})
rust={}
for name in git('ls-files').decode().splitlines():
 if name.startswith(('crates/','.cargo/')) or name in ('Cargo.lock','Cargo.toml','rust-toolchain.toml','rust-toolchain'):
  a=git('rev-parse',OLD+':'+name).decode().strip();b=git('rev-parse',HEAD+':'+name).decode().strip();assert a==b,name
  assert git('show',HEAD+':'+name)==(REPO/name).read_bytes()
  rust[name]=a
prior=ROOT.parent/'book-star-cuts/discopt/release-87540072/final-e6e0e0e8/build-receipt.json'
old=json.loads(prior.read_text());candidate=R/'candidate.abi3.so'
assert digest(candidate)==old['candidate_extension']['sha256']==digest(old['candidate_extension']['path'])
installed=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages')
installed_hashes={}
for name in git('ls-tree','-r','--name-only',BASE,'python/discopt').decode().splitlines():
 if not name.endswith('.py'):continue
 p=installed/name.removeprefix('python/')
 assert p.exists(),name
 data=git('show',BASE+':'+name);assert p.read_bytes()==data,name
 installed_hashes[name]=digest(p)
write('repair/build-receipt.json',{'head':HEAD,'base':BASE,'prior_head':OLD,'mode':'REUSE_EXACT_UNCHANGED_RUST_BUILD_FOR_PYTHON_ONLY_REPAIR','candidate_extension':{'path':str(candidate),'sha256':digest(candidate)},'prior_build_receipt':{'path':str(prior),'sha256':digest(prior)},'unchanged_rust_and_build_source_git_blobs':rust,'configuration':old['matched_cargo_fingerprint_fields'],'baseline_extension':old['baseline_extension'],'baseline_installed_python_sources_sha256':installed_hashes,'candidate_python_source':str(REPO/'python'),'changed_files_sha256':source_hashes,'limitation':'No new Rust compilation; every tracked Rust/build input matches the authenticated prior book build. This is book, never path or pristine baseline.'})
off=json.loads((R/'off-summary.json').read_text());assert len(off)==4
assert all(v['identical'] and v['no_feature_import'] and not v['errors'] for v in off.values())
for p in (R/'checks').glob('*.json'):
 rec=json.loads(p.read_text());assert 'error' not in rec
 assert rec['wall_budget_check_s']<600
 assert rec['solve_kwargs']==dict(time_limit=600,threads=1,deterministic=True,max_nodes=1)
 assert rec['env']['DISCOPT_MILP_CONCURRENT_CROSS']=='0'
 if p.name.startswith('baseline-'):assert rec['extension_sha256']==old['baseline_extension']['sha256']
 else:assert rec['extension_sha256']==digest(candidate)
a=json.loads((R/'checks/activation-nvs13-0.json').read_text())
assert a['env']['DISCOPT_BOOK_CUTS']=='1'
assert a['source_point_check']['ok']
calls=[c for b in a['book'] for c in b['calls']];assert len(calls)==1 and len(calls[0]['rows'])>0
assert a['native'][-1]['book_callback']
write('repair/qualification.json',{'head':HEAD,'base':BASE,'switch':'DISCOPT_BOOK_CUTS=1','default':'OFF','tests':{'command':'PYTHONPATH=python PYTHONDONTWRITEBYTECODE=1 DISCOPT_MILP_CONCURRENT_CROSS=0 /home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python -B -m pytest python/tests/test_book_cuts.py python/tests/test_spatial_native_kernel.py python/tests/test_1236_native_kernel_root_metrics.py python/tests/test_native_kernel_vector_vars.py -q','result':'56 passed, 2 deselected in 18.89s','log_sha256':digest(R/'tests.log'),'old_exporter_negative_control':'new native regression fails with OverflowError, 1 failed in 0.20s','negative_control_log_sha256':digest(R/'regression-before.log')},'activation':{'case':'nvs13','exact_option':'DISCOPT_BOOK_CUTS=1','native_callback_count':len(calls),'exported_rows':len(calls[0]['rows']),'source_point_verified':True,'timing_claim':False},'repeated_off':{'cases':list(off),'repetitions_per_source':2,'sources':[BASE,HEAD],'keys':['status','objective','bound','node_count'],'all_identical':True,'feature_import_absent':True,'nonbinding_time_limit_s':600,'deterministic':True,'max_nodes':1,'DISCOPT_MILP_CONCURRENT_CROSS':'0'},'prospective_cohort':{'source':'inherited unchanged conservative full1609 cohort from original feature, preserved pre-outcome declaration','affected_list':str(ROOT.parent/'book-star-cuts/discopt/release-87540072/affected.txt'),'sha256':digest(ROOT.parent/'book-star-cuts/discopt/release-87540072/affected.txt')},'review_gate':'Two fresh whole source reviews, including GPT gpt-6.1-sol, required in seal.json before publication.','dispatch_authority':False,'merge_authority':False,'default_move_authority':False,'path_source_changed':False,'prior_run_disposition':'R1 40995788260 remains accepted DATA/OFF at e6e0e0e8; current source needs root source-revision comparison; no speed improvement claimed.'})
print('Source/build/activation/repeated-OFF qualification authenticated; Rust/build files:',len(rust),'baseline Python files:',len(installed_hashes),'rows:',len(calls[0]['rows']))
