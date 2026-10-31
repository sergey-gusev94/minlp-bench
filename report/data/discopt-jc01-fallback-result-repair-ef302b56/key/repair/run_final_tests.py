import datetime,hashlib,json,os,subprocess,sys,time
from pathlib import Path
O=Path(__file__).parent;old=O.parent/'discopt-jc01-source-certificate';D=Path('/home/sgusev/repo/discopt-dev')
kind=sys.argv[1]
stem='final-'+kind
select={
'focused':['python/tests/test_reciprocal_resource.py','python/tests/test_1244_bound_valid.py','python/tests/test_gap_convergence.py','python/tests/test_1561_certified_incumbent_verify_point.py','python/tests/test_1345_flag_retirement_audit.py','python/tests/test_1610_solve_leaves_model_unchanged.py','python/tests/test_1313_sensitivity_incumbent.py','python/tests/test_1322_sensitivity_stale_reference.py','python/tests/test_issue911_convex_kernel_budget.py','python/tests/test_844_lp_spatial_deadline.py','python/tests/test_844_fallback_keeps_proved_infeasible.py','python/tests/test_rust_extension_not_shadowed.py'],
'smoke':['-m','smoke','-n','4'],
'adversarial':['-m','slow','python/tests/test_adversarial_recent_fixes.py'],
'negative':['python/tests/test_reciprocal_resource.py','-k','expired_fallback_keeps_result_and_owner_metadata or nested_early_return_proof_uses_outer_deadline or final_proof_guard_after_fingerprint_and_duals'],
}[kind]
runtime=old/'runtime-sealed' if kind=='negative' else O/'runtime-final'
env=os.environ.copy();overrides={'PYTHONPATH':':'.join(map(str,[runtime,old/'test-deps312',old/'test-extras'])),'PYTHONDONTWRITEBYTECODE':'1','OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'};env.update(overrides)
argv=['/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python','-B','-m','pytest','-q','-p','no:cacheprovider','-o','addopts=',*select]
receipt={'source_manifest_sha256':hashlib.sha256((O/'source.json').read_bytes()).hexdigest(),'runtime':str(runtime),'argv':argv,'cwd':str(D),'overrides':overrides,'started':datetime.datetime.now(datetime.timezone.utc).isoformat()}
p=O/(stem+'-command.json');assert not p.exists();p.write_text(json.dumps(receipt,indent=2)+'\n')
t=time.perf_counter()
with (O/(stem+'.log')).open('x') as out:r=subprocess.run(argv,cwd=D,env=env,stdout=out,stderr=subprocess.STDOUT)
receipt.update(returncode=r.returncode,wall=time.perf_counter()-t,finished=datetime.datetime.now(datetime.timezone.utc).isoformat());p.write_text(json.dumps(receipt,indent=2)+'\n');print(kind,r.returncode,receipt['wall'])
raise SystemExit(r.returncode)
