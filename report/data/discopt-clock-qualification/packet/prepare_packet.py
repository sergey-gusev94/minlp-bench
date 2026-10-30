"""Collect immutable prior evidence and derive tables; never run a solver."""
from pathlib import Path
import ast, collections, datetime, hashlib, json, shutil, subprocess

O=Path(__file__).resolve().parent
B=O.parent.parent
R=Path('/home/sgusev/repo/discopt-dev')
H=Path('/home/sgusev/repo/minlp-bench')
HARNESS='255831890a6a446257916e8f9e2df039976a9456'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,data):
    p=O/p;p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(data,indent=2)+'\n')
inputs=[]
def retain(path,relative):
    path=Path(path);dest=O/'prior-evidence'/relative
    dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dest)
    assert sha(path)==sha(dest)
    inputs.append({'original':str(path),'retained':str(dest.relative_to(O)),
                   'sha256':sha(path),'bytes':path.stat().st_size})
    return dest

retain(H/'PROTOCOL.md',Path('protocol/PROTOCOL.md'))
families={
    'book-r1':B/'book-star-cuts/discopt/release-87540072/final-e6e0e0e8',
    'book-r2':B/'export-refusal-assessment/repair',
    'path-r1':B/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5',
}
historical=[]
for name,directory in families.items():
    for filename in ['off-summary.json','build-receipt.json','qualification.json','ready.json']:
        path=directory/filename
        if path.exists():retain(path,Path(name)/filename)
    files=sorted(p for p in (directory/'checks').iterdir() if p.is_file()
        and p.suffix in ['.json','.log']
        and p.name.startswith(('baseline-','candidate-off-')))
    assert len(files)==32,(name,len(files))
    for p in files:retain(p,Path(name)/'checks'/p.name)
    historical.append({'source':name,'old_control_records':16,'old_raw_files':len(files),
                       'retained_directory':f'prior-evidence/{name}',
                       'old_cases':['nvs13','nvs03','nvs04','gear'],
                       'new_cases':['nvs13','continuous'],
                       'disposition':'Original records and agreement retained. The 600-second records do not establish nonbinding internal seed deadlines. New authority is confined to the two predeclared native cases and all 16 new observations.'})
retain(B/'book-star-cuts/discopt/release-87540072/ready.json',Path('book-r1/parent-ready.json'))
retain(B/'book-star-cuts/discopt/release-87540072/source-audit/baseline-source-binding.json',Path('build-provenance/book-baseline-source.json'))
retain(B/'quadratic-path-cuts/discopt/release-35233f68/baseline-source-binding.json',Path('build-provenance/path-baseline-source.json'))
for filename in ['build.json','ready.json','implementation-draft.md','programs/native_controls.py',
    'results/nonbinding-nvs13-baseline-audit-600.json','results/budget-audit-600.log',
    'results/controls-nonbinding-summary.json','root-independent-preflight/review.md',
    'root-independent-preflight/receipt.json','root-independent-preflight/audit.py']:
    retain(B/'native-pilots/discopt-im02'/filename,Path('im02-reference')/filename)

# The harness source is read from its immutable Git object, not the active tree.
worker=subprocess.check_output(['git','show',HARNESS+':solvers/discopt_worker.py'],cwd=H).decode()
tree=ast.parse(worker)
hits=[]
for node in ast.walk(tree):
    if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)):
        body=ast.get_source_segment(worker,node)
        if 'r = model.solve(time_limit=time_limit, threads=1)' in body:
            hits.append((node.name,body))
assert hits
name,body=min(hits,key=lambda x:len(x[1]))
dest=O/'source-contracts/harness-discopt-worker.py';dest.write_text(body+'\n')
assert 'deterministic=' not in body
save('harness-source.json',{'commit':HARNESS,'path':'solvers/discopt_worker.py','function':name,
    'whole_file_sha256':hashlib.sha256(worker.encode()).hexdigest(),
    'retained_function':str(dest.relative_to(O)),'default_solve_call':'r = model.solve(time_limit=time_limit, threads=1)',
    'scope':'Normal-mode requested call only; no remote environment or broad runtime closure attestation.'})

auth=json.loads((O/'source-authentication.json').read_text())
source_supplement=[]
base=auth['states'][0]
for state in auth['states']:
    changed=[p for p in state['rust_and_build_Git_blobs']
        if state['rust_and_build_Git_blobs'][p]!=base['rust_and_build_Git_blobs'][p]]
    source=subprocess.check_output(['git','show',state['head']+':python/discopt/solver.py'],cwd=R)
    dest=O/'source-contracts'/state['id']/'solver.py.txt';dest.write_bytes(source)
    # All native-input changes must be named and SHA-bound by the prior build.
    if state['id'] in ['book-r1','path-r1']:
        receipt=json.loads(Path(state['qualified_prior_build_receipt']['path']).read_text())
        assert set(changed)==set(p for p in receipt['changed_files_sha256'] if p.startswith('crates/'))
    source_supplement.append({'id':state['id'],'head':state['head'],
        'native_build_input_changes_from_baseline':changed,'full_solver_source':str(dest.relative_to(O)),
        'solver_source_sha256':sha(dest),'native_input_scope_count':len(state['rust_and_build_Git_blobs']),
        'loaded_artifact_sha256':state['extension']['sha256']})
    ext=Path(state['extension']['path'])
    inputs.append({'original':str(ext),'retained':None,'sha256':sha(ext),'bytes':ext.stat().st_size,
        'reason':'Existing qualified immutable binary reused; no new build or duplicate binary retained.'})
save('source-supplement.json',{'status':'PASS','states':source_supplement,
    'scope':'Complete selected 140 Rust/build Git input comparison plus prior exact changed-input build receipts; prior build reproducibility is not independently re-executed.'})

bt=[]
retain(B/'theory/integer-cutoff-events/diagnostics/summary.json',Path('bt12/summary.json'))
for name in ['ex1221-r3','nvs05-r3','ex2_1_8']:
    p=B/'theory/integer-cutoff-events/diagnostics'/name/'trace.json'
    d=json.loads(p.read_text())
    inputs.append({'original':str(p),'retained':None,'sha256':sha(p),'bytes':p.stat().st_size,
        'reason':'Read-only scope check. Trace summary below is derived; full trace remains at original source.'})
    bt.append({'case':name,'original_trace':str(p),'sha256':sha(p),'kwargs':d['kwargs'],
        'outcome':d['outcome'],'trace_keys':list(d),
        'seed_clock_or_seed_completion_readback_present':False})
save('bt12-interpretation.json',{'captures':bt,'scope':'The deterministic 10-second traces share the helper if that consumer is reached. They do not record seed-clock reach or completion, so no affected/unaffected classification follows. Integer final Python routes do not prove the native seed consumer was never visited. The continuous discovery route is native, but its seed-clock state is also unrecorded. No BT12 rerun, code change, absence or performance conclusion.'})
save('historical-scope.json',{'families':historical,'original_votes_and_DATA_rewritten':False,
    'replacement_is_same_setting_as_old':False,'replacement_time_limit':1e9,
    'old_outer_only_flags':'nonbinding_outer_time / nonbinding_outer_budget are preserved as recorded. They do not alone assert a measured future seed deadline; the insufficient full qualification interpretation is corrected.'})
save('external-inputs.json',inputs)

rows=[]
for p in sorted((O/'observations').glob('*/result.json')):
    d=json.loads(p.read_text())
    rows.append({'id':d['job']['id'],'source':d['job']['source'],'case':d['job']['case'],
        'result':d['result'],'all_checks':all(d['checks'].values()),'wall_seconds':d['wall_seconds'],
        'minimum_actual_horizon_margin':min(x['actual']-x['returned'] for x in d['horizon_calls']),
        'seed_yields':sum(x['yielded'] for x in d['seed_calls']),
        'seed_natural_completion_before_deadline':all(x['completed_naturally'] and x['finished']<x['deadline'] for x in d['seed_calls']),
        'NLP_calls':len(d['NLP_calls']),'NLP_statuses':dict(collections.Counter(x['status'] for x in d['NLP_calls'])),
        'NLP_minimum_budget_margin':min(x['max_wall_time']-x['seconds'] for x in d['NLP_calls'] if x['max_wall_time'] is not None),
        'native_calls':len(d['native_calls']),'feature_modules':d['feature_modules_imported']})
save('clock-and-result-table.json',{'observations':rows,'counts':{'native_processes':16,
    'horizon_calls':16,'seed_generators':16,'NLP_calls':408,'native_tree_calls':32},
    'NLP_status_caveat':'Each nvs13 observation returns 21 NLP ERROR and 12 OPTIMAL outcomes; each continuous observation returns 18 OPTIMAL outcomes. These internal failures are retained and are not reported as successful NLP solves. All calls return far before their observed wall budgets; the source seed generator completes naturally.'})
save('failures.json',{'pre_native_authentication_attempt':{'program':'attempts/run_controls-auth-r1.py',
    'record':'attempts/auth-r1-failure.txt','outcome':'ASSERTION_FAILURE_BEFORE_SWITCH_OR_NATIVE_RUN',
    'reason':'The older repair manifest has 139 Rust/build paths while the current selected input scope has 140. The one extra path is pyproject.toml, unchanged from baseline. Dictionary equality was an invalid schema comparison.',
    'correction':'Compare every prior entry, require exactly the one additional pyproject.toml path, and check that path against baseline. All native runs occurred after the correction.'},
    'packet_preparation_attempt':{'program':'attempts/prepare_packet-harness-path-r1.py',
        'record':'attempts/packet-preparation-failure.txt',
        'reason':'Incorrect immutable harness source filename; read-only function assertion failed. Corrected to solvers/discopt_worker.py before deriving the normal-mode scope.'},
    'native_timeouts':0,'missing_native_observations':0,'unqualified_controls':0,
    'internal_NLP_error_outcomes_retained':168,'solver_fix_performed':False})
save('commands.json',{'driver_entry_point':'run_controls.py','driver_program_sha256':sha(O/'run_controls.py'),
    'observer_program_sha256':sha(O/'observer.py'),
    'process_commands':'processes.json contains each exact native child argv, cwd, watchdog outcome and raw stdout/stderr hashes; job.json contains the source mapping. Environment construction is literal in run_controls.py.',
    'pre_native_failed_entry_point':'attempts/run_controls-auth-r1.py',
    'checkout_commands':'checkout-switches.json and checkout-restoration.json contain all actual git switch argv/results. Initial and restored local/selected remote refs are retained.',
    'read_only_packet_preparation':['python prepare_packet.py','python verify_saved.py'],
    'no_remote_mutation_commands':True,'no_solver_rerun_for_packet_preparation':True})
print(json.dumps({'status':'PASS','retained_inputs':len(inputs),'observations':len(rows),'source_states':len(source_supplement)}))
