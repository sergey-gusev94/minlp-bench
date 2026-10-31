"""Read-only source/evidence preflight. No solver or scientific program imports."""
from pathlib import Path
import datetime,hashlib,json,subprocess

P=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02')
O=P/'root-independent-preflight'
REPO=Path('/home/sgusev/repo/discopt-dev')
BENCH=Path('/home/sgusev/repo/minlp-bench')
BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
HEAD='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
HARNESS='255831890a6a446257916e8f9e2df039976a9456'
sha=lambda b:hashlib.sha256(b).hexdigest()
file_sha=lambda p:sha(Path(p).read_bytes())
inputs={};commands=[]
def read(p):
    p=Path(p);raw=p.read_bytes();inputs[str(p)]=sha(raw);return raw
def js(p):return json.loads(read(p))
def git(ref,path,repo=REPO):
    args=['git','show',ref+':'+path];commands.append({'argv':args,'cwd':str(repo)})
    return subprocess.check_output(args,cwd=repo)
def dump(name,d):(O/name).write_text(json.dumps(d,indent=2)+'\n')

ready=js(P/'ready.json');assert ready['head']==HEAD and ready['base']==BASE
assert ready['status']=='QUALIFIED_LOCAL_PILOT_PR_PUBLISHED'
assert ready['options']['exact_cand_opts']=='DISCOPT_ONEHOT_TRANSPORT_FLOOR=1'
manifest=js(P/'manifest.json');assert manifest['head']==HEAD
assert file_sha(P/'manifest.json')==ready['frozen_payload_manifest']['sha256']
assert len(manifest['files'])==207
for e in manifest['files']:
    raw=read(P/e['path']);assert sha(raw)==e['sha256'] and len(raw)==e['bytes'],e['path']
freeze=js(P/'freeze.json');assert freeze['head']==HEAD and freeze['base']==BASE
for e in freeze['feature_files']:
    raw=git(HEAD,e['path']);assert sha(raw)==e['sha256'],e['path']
    oid=subprocess.check_output(['git','rev-parse',HEAD+':'+e['path']],cwd=REPO,text=True).strip();assert oid==e['git_blob']
changed=subprocess.check_output(['git','diff','--name-only',BASE,HEAD],cwd=REPO,text=True).splitlines()
assert set(changed)=={e['path'] for e in freeze['feature_files']}
build=js(P/'build.json');assert build['head']==HEAD and build['base']==BASE
assert len(build['unchanged_rust_and_build_blobs'])==140
for e in build['unchanged_rust_and_build_blobs']:
    a=git(BASE,e['path']);b=git(HEAD,e['path']);assert a==b,e['path']
    oid=subprocess.check_output(['git','rev-parse',BASE+':'+e['path']],cwd=REPO,text=True).strip();assert oid==e['git_blob']
native=build['native_extension'];assert file_sha(native['path'])==native['sha256']==ready['native_extension_sha256']
facility=build['prior_facility_receipt'];assert sha(read(facility['path']))==facility['sha256']
# Current installed baseline Python files are authenticated separately from the
# historical run receipts; no import or execution is performed.
pkg=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages')
tracked=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'--','python/discopt'],cwd=REPO,text=True).splitlines()
python_paths=[p for p in tracked if p.endswith('.py')]
for path in python_paths:assert read(pkg/path.removeprefix('python/'))==git(BASE,path),path
reviews=[];artifact_count=0
for review in ready['reviews']:
    assert review['verdict']=='PASS' and 'whole final' in review['scope']
    for role in ['receipt','report']:
        e=review[role];raw=read(P/e['path']);assert sha(raw)==e['sha256'] and len(raw)==e['bytes']
    r=js(P/review['receipt']['path'])
    assert r['head']==HEAD and r['base']==BASE and r['manifest_sha256']==file_sha(P/'manifest.json')
    assert r['whole_final_review'] and r['verdict']=='PASS'
    for e in review['all_review_artifacts']:
        raw=read(P/e['path']);assert sha(raw)==e['sha256'] and len(raw)==e['bytes'];artifact_count+=1
    reviews.append({'reviewer':r['reviewer'],'model':r['model'],'receipt':review['receipt'],'verdict':r['verdict']})
assert len(reviews)==2 and reviews[0]['reviewer']!=reviews[1]['reviewer']
tests=read(P/'results/tests-r3.log').decode();assert '36 passed' in tests and 'Unknown config option: timeout' in tests
cohort=js(P/'cohort.json');names=read(P/'affected.txt').decode().splitlines()
assert len(names)==len(set(names))==cohort['affected_count']==103
assert sha(read(P/'affected.txt'))==cohort['affected_sha256']
full=git(HARNESS,'sets/full.txt',BENCH).decode().splitlines();full=[s for s in full if s and not s.startswith('#')]
assert len(full)==1609 and set(names)<=set(full) and 'crossdock_15x7' in names
source=ready['loaded_source'];fixture=Path('/home/sgusev/minlp-bench-data/minlplib/nl/crossdock_15x7.nl')
assert sha(read(fixture))==source['NL_sha256']
on=js(P/ready['native']['actual_default_route_final_head']['path'])
assert on['mode']=='on' and on['feature_imported'] and on['fixture_sha256']==source['NL_sha256']
assert on['result']['bound_valid'] and on['result']['root_bound']==13091.9999999851
assert on['result']['algorithm_route'].startswith('native-spatial')
assert any(e['phase']=='producer' and e['floor']==13092 and e['stored_rhs']==-13092 and e['row_nnz']==2793 and e['row_equals_negative_complete_objective'] for e in on['events'])
assert any(e['phase']=='actual_rust_call' and e['default_route_unchanged'] and e['last_rhs']==-13092 for e in on['events'])
for module,info in on['modules'].items():
    if module=='discopt._rust':assert info['sha256']==native['sha256'];continue
    rel='python/'+module.replace('.','/')+('/__init__.py' if module=='discopt' else '.py')
    assert sha(git(HEAD,rel))==info['sha256'],rel
off={}
for case in ['continuous','nvs13']:
    observations=[]
    for mode,ref in [('baseline',BASE),('off',HEAD)]:
        for repeat in [1,2]:
            d=js(P/f'results/nonbinding-{case}-{mode}-{repeat}.json')
            assert d['settings']=={'deterministic':True,'threads':1,'max_nodes':1,'time_limit':1e9,'DISCOPT_MILP_CONCURRENT_CROSS':'0'}
            assert d['elapsed']<60 and not d['feature_imported']
            assert d['result']['algorithm_route'].startswith('native-spatial')
            assert d['actual_internal_horizons'] and all(e['future'] and e['actual_deadline']>e['perf_counter'] for e in d['actual_internal_horizons'])
            assert d['actual_seed_completion'] and all(e['nonbinding_deadline'] and e['entered']+e['seconds']<e['deadline'] for e in d['actual_seed_completion'])
            assert d['actual_nlp_calls'] and all(e['max_wall_time'] is None or e['seconds']<e['max_wall_time'] for e in d['actual_nlp_calls'])
            for module,info in d['modules'].items():
                if module=='discopt._rust':assert info['sha256']==native['sha256'];continue
                rel='python/'+module.replace('.','/')+('/__init__.py' if module=='discopt' else '.py')
                assert sha(git(ref,rel))==info['sha256']
            observations.append({k:d['result'][k] for k in ['status','objective','bound','node_count','root_bound','algorithm_route']})
    assert all(v==observations[0] for v in observations)
    off[case]={'repeats':4,'all_equal':True,'value':observations[0],'future_seed_horizons_and_completed_work':True,'nonbinding_NLP_calls':True,'floor_module_absent':True}
bad=js(P/'results/nonbinding-nvs13-baseline-audit-600.json')
assert any(not e['future'] for e in bad['actual_internal_horizons']) and not bad['actual_seed_completion']
solver=git(BASE,'python/discopt/solver.py').decode();assert git(HEAD,'python/discopt/solver.py').decode()==solver
assert 'if not _tuning().deterministic:\n        return seconds' in solver
worker=git(HARNESS,'solvers/discopt_worker.py',BENCH).decode()
assert 'r = model.solve(time_limit=time_limit, threads=1)' in worker and 'deterministic=' not in worker
args=['gh','pr','view','27','-R','sergey-gusev94/discopt-dev','--json','url,state,headRefName,headRefOid,baseRefName,baseRefOid,body,reviews,statusCheckRollup']
commands.append({'argv':args,'cwd':str(REPO)})
remote=json.loads(subprocess.check_output(args,cwd=REPO,text=True))
assert remote['headRefOid']==HEAD and remote['baseRefOid']==BASE and remote['baseRefName']=='main' and remote['state']=='OPEN'
assert remote['headRefName']=='feat/onehot-transport-floor' and 'DISCOPT_ONEHOT_TRANSPORT_FLOOR=1' in remote['body']
assert all(n in remote['body'] for n in names)
dump('remote-pr.json',remote)
for p,h in inputs.items():assert file_sha(p)==h,p
result={'status':'PASS_FOR_STANDARD_COMPARISON','reviewer':'/root/im02_predispatch_preflight','model':'gpt-6.1-sol','reasoning_effort':'ultra','source':HEAD,'baseline':BASE,'option':'DISCOPT_ONEHOT_TRANSPORT_FLOOR=1','payload_manifest_sha256':file_sha(P/'manifest.json'),'payload_files':207,'feature_Git_files':len(changed),'unchanged_Rust_build_blobs':140,'installed_baseline_Python_files_checked':len(python_paths),'review_artifacts_checked':artifact_count,'two_whole_final_reviews':reviews,'native_fixed_row':{'RHS':-13092,'nonzeros':2793,'new_columns':0,'effective_numerical_bound':on['result']['root_bound'],'ordinary_Rust_route':True,'timed_activation_not_OFF_control':True},'OFF':off,'tests_recorded':36,'expected_cohort':{'count':103,'activation_target':'crossdock_15x7','full_side_effects':1609,'raw_header_set_not_exhaustive_activation_cover':True},'clock_issue':{'genuine_inherited_deterministic_duration_absolute_mismatch':True,'normal_benchmark_mode_uses_unchanged_absolute_deadline':True,'fixed_1e9_control_qualification_independent_of_old600claim':True,'wrong_answer_or_feature_needed_repair_established':False,'performance_only_shared_bug_baseline_move_required':False,'older_book_path_nonbinding600claims_need_erratum_or_requalification':True},'server_activation':{'standard_artifact_marker':False,'not_pre_dispatch_gate_under_protocol_section6':True,'not_yet_established':True,'required_before_per_instance_feature_activation_or_causal_attribution':True},'remote':{k:remote[k] for k in ['url','state','headRefName','headRefOid','baseRefName','baseRefOid']},'GitHub_checks':len(remote['statusCheckRollup']),'GitHub_reviews':len(remote['reviews']),'source_changes_required_before_bounded_first_comparison':[],'ROOT_actual_implementation_report_publication':'Pending report obligation; PROTOCOL3 pre-run gates are local qualification, two PR reviews and prospective cohort. Full theory/report gate977 already passed. ROOT may release the frozen-source run while finishing current implementation-report integration; no DATA or server activation is inferred.','release_authority':'ROOT only','run_profile':{'solver':'discopt','candidate':'feat/onehot-transport-floor','base':'baseline','set':'full','time_limit':60,'cand_opts':'DISCOPT_ONEHOT_TRANSPORT_FLOOR=1','base_opts':[],'fresh_base':False,'workers':24,'cpus':'automatic'},'read_only_input_files':len(inputs),'input_hashes_unchanged':True,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'operations':{'solver_or_test_or_build_runs':0,'scientific_program_imports_or_reruns':0,'shared_source_or_index_mutations':0,'remote_mutations_dispatch_watch_merge':0,'children':0},'limits':['Finite local qualification does not establish native global soundness, independent wheel reproduction, remote executable/dependency closure, server activation, original optimum or speed.','The current source/code audit does not replace ROOT actual-report integration or later two official DATA reviews.','Old600controls are preserved adverse history and not current OFF authority.','No historical DATA value or source-specific decision is changed by the clock diagnosis.']}
dump('input-bindings.json',inputs);dump('commands.json',commands);dump('audit.json',result)
print(json.dumps({k:result[k] for k in ['status','payload_files','feature_Git_files','unchanged_Rust_build_blobs','installed_baseline_Python_files_checked','review_artifacts_checked','read_only_input_files']}))
