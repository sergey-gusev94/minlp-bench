from pathlib import Path
import hashlib,json,subprocess,datetime,csv
ROOT=Path(__file__).parent;CHECK=Path('/home/sgusev/repo/discopt-dev');FINAL=ROOT/'final-e6e0e0e8'
HEAD='e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c';BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def cmd(*x):return subprocess.check_output(x,cwd=CHECK,text=True).strip()
assert cmd('git','rev-parse','HEAD')==HEAD and not cmd('git','status','--porcelain')
changed=cmd('git','diff','--name-only',BASE,HEAD).splitlines();files={p:sha(CHECK/p) for p in changed}
report=Path('/home/sgusev/worktrees/minlp-campaign-report');release=Path('/home/sgusev/work/minlp-theory-speed-20261030/jc03-implementation-release.json');a=json.loads(release.read_text());gate=Path(a['root_gate_path']);g=json.loads(gate.read_text());assert sha(gate)==a['root_gate_sha256'] and g['root_report_gate']=='PASS' and g['ready_for_code'];assert sha(report/'report/topics/theory/book-star-cuts.tex')==a['published_theory_sha256']
reviews=[]
for who in ['a','b']:
 p=ROOT/'reviews'/f'whole-{who}-e6e0e0e8.json';r=json.loads(p.read_text());assert r['head']==HEAD and r['verdict']=='PASS'
 # Support explicit reviewer receipt vocabulary; demand exact changed-file set.
 hashes=r.get('files_sha256',r.get('source_files_sha256',r.get('files',{})));assert hashes==files,(p,hashes)
 reviews.append({'path':str(p),'sha256':sha(p),'reviewer':r.get('reviewer'),'scope':r.get('review_kind',r.get('scope')),'head':HEAD,'files_sha256':hashes})
EXT=CHECK/'python/discopt/_rust.abi3.so';BASEENV=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline');baseline_ext=BASEENV/'venv/lib/python3.12/site-packages/discopt/_rust.abi3.so'
fp0=json.loads(next(Path('/home/sgusev/build-scip/minlp-campaign-20261027/target-baseline/release/.fingerprint').glob('discopt-python-*/lib-_rust.json')).read_text());fp1=json.loads(next((ROOT/'target/release/.fingerprint').glob('discopt-python-*/lib-_rust.json')).read_text())
config_keys=['rustc','features','declared_features','target','profile','path','rustflags','config','compile_kind'];assert all(fp0[k]==fp1[k] for k in config_keys)
build={'source_base':BASE,'source_head':HEAD,'changed_files_sha256':files,'baseline_source_receipt':{'path':str(ROOT/'source-audit/baseline-source-binding.json'),'sha256':sha(ROOT/'source-audit/baseline-source-binding.json')},'baseline_extension':{'path':str(baseline_ext),'sha256':sha(baseline_ext)},'candidate_extension':{'path':str(EXT.resolve()),'sha256':sha(EXT)},'matched_cargo_fingerprint_fields':{k:fp1[k] for k in config_keys},'source_import':'PYTHONPATH=/home/sgusev/repo/discopt-dev/python with ignored extension symlink to exact candidate Rust release build','python':'/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python','test_python':'/home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python','build_command':"CC=/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps/bin/x86_64-conda-linux-gnu-cc CXX=/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps/bin/x86_64-conda-linux-gnu-c++ CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_LINKER=/home/sgusev/build-scip/highs-node-lp/bench-home/conda/discopt-deps/bin/x86_64-conda-linux-gnu-cc RUSTFLAGS='-L native=/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/static-libs' CARGO_TARGET_DIR="+str(ROOT/'target')+' cargo build --release -p discopt-python','build_log':str(ROOT/'production-build-bounded-query.log'),'build_log_sha256':sha(ROOT/'production-build-bounded-query.log'),'rustc':cmd('rustc','-vV'),'dependency_lock_sha256':sha(CHECK/'Cargo.lock'),'dependencies_python_pins_sha256':sha('/home/sgusev/repo/minlp-bench/solvers/discopt-constraints.txt')}
(FINAL/'build-receipt.json').write_text(json.dumps(build,indent=2))
assert '55 passed, 2 deselected' in (FINAL/'tests.log').read_text()
off=json.loads((FINAL/'off-summary.json').read_text());assert len(off)==4 and all(v['identical'] and v['no_feature_import'] and not v['errors'] for v in off.values())
metadata={r['name']:r for r in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),delimiter=';')}
activation=[]
for name in ['nvs13','nvs18','st_iqpbk1']:
 p=FINAL/'checks'/f'activation-{name}-0.json';r=json.loads(p.read_text());assert 'error' not in r,r.get('error');assert r['extension_sha256']==sha(EXT);assert r['env']['DISCOPT_BOOK_CUTS']=='1';assert r['solve_kwargs']==dict(time_limit=600,threads=1,deterministic=True,max_nodes=1)
 returned=sum(len(c['rows']) for x in r['book'] for c in x['calls']);assert returned==8
 assert r['outcome']['algorithm_route'].startswith('native-spatial:')
 if r['outcome']['objective'] is not None:assert r['source_point_check']['ok'];assert abs(r['source_point_check']['objective']-r['outcome']['objective'])<1e-6
 reference=float(metadata[name]['primalbound']);assert r['outcome']['root_bound']<=reference+1e-6
 assert r['wall_budget_check_s']<600
 activation.append({'name':name,'path':str(p),'sha256':sha(p),'exported_native_rows':returned,'outcome':r['outcome'],'source_point_check':r.get('source_point_check'),'reference':reference,'root_bound_below_reference':True,'nonbinding_outer_budget':True})
for p in (FINAL/'checks').glob('*.json'):
 r=json.loads(p.read_text());assert 'error' not in r and r['wall_budget_check_s']<600
 if 'candidate-off' in p.name:assert r['extension_sha256']==sha(EXT)
 if 'baseline' in p.name:assert r['extension_sha256']==sha(baseline_ext)
cohort=json.loads((ROOT/'structural-census.json').read_text());assert cohort['affected_count']==1609 and cohort['raw_source_leads_count']==41
packet={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'base':BASE,'head':HEAD,'files_sha256':files,'theory_sha256':a['published_theory_sha256'],'release_sha256':sha(release),'gate_sha256':sha(gate),'published_report_checkpoint':a['published_report_commit'],'build':{'path':str(FINAL/'build-receipt.json'),'sha256':sha(FINAL/'build-receipt.json')},'reviews':reviews,'tests':{'command':'PYTHONPATH=python /home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python -B -m pytest python/tests/test_book_cuts.py python/tests/test_spatial_native_kernel.py python/tests/test_1236_native_kernel_root_metrics.py python/tests/test_native_kernel_vector_vars.py -q','result':'55 passed, 2 deselected','log':str(FINAL/'tests.log'),'sha256':sha(FINAL/'tests.log')},'activation':activation,'off':{'path':str(FINAL/'off-summary.json'),'sha256':sha(FINAL/'off-summary.json'),'instances':list(off),'repeats_per_build':2,'identical_status_objective_bound_nodes':True,'feature_not_imported':True,'settings':{'DISCOPT_MILP_CONCURRENT_CROSS':'0','deterministic':True,'threads':1,'max_nodes':1,'time_limit':600},'nonbinding_outer_time':True,'internal_budget_scope':'Deterministic operation caps; all repeated values match. Finite evidence is not a guarantee for arbitrary future inputs.'},'cohort':{'path':str(ROOT/'structural-census.json'),'sha256':sha(ROOT/'structural-census.json'),'affected_list':str(ROOT/'affected.txt'),'affected_list_sha256':sha(ROOT/'affected.txt'),'affected_count':1609,'raw_leads_list':str(ROOT/'raw-source-leads.txt'),'raw_leads_sha256':sha(ROOT/'raw-source-leads.txt'),'raw_leads_count':41},'cand_opts':'DISCOPT_BOOK_CUTS=1','actual_default':'OFF','commands_runner':{'path':str(FINAL/'run_checks.py'),'sha256':sha(FINAL/'run_checks.py'),'one_solve_path':str(FINAL/'check_one.py'),'one_solve_sha256':sha(FINAL/'check_one.py')},'local_only_no_speed_claim':True}
(FINAL/'qualification.json').write_text(json.dumps(packet,indent=2));print('PASS all local/source/review qualification gates',HEAD)
