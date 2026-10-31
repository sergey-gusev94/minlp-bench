"""Independent saved-evidence and immutable-source audit. No solver import/run."""
from pathlib import Path
import ast,collections,hashlib,json,subprocess,sys
O=Path(__file__).resolve().parents[2]
R=Path('/home/sgusev/repo/discopt-dev')
BENCH=Path('/home/sgusev/repo/minlp-bench')
D=Path(__file__).resolve().parent
EXPECTED='90dff5c9d115a67260f4fe9c5c4c7b7b62dab2a2f3643198e621f742b68a97f8'
sha=lambda data:hashlib.sha256(data).hexdigest()
read=lambda rel:json.loads((O/rel).read_text())
commands=[]
def run(argv,cwd,input=None):
    commands.append({'argv':argv,'cwd':str(cwd),'input_sha256':None if input is None else sha(input)})
    return subprocess.check_output(argv,cwd=cwd,input=input)
manifest_bytes=(O/'payload-manifest.json').read_bytes()
assert sha(manifest_bytes)==EXPECTED
manifest=json.loads(manifest_bytes)
assert len(manifest['files'])==271
for entry in manifest['files']:
    data=(O/entry['path']).read_bytes()
    assert sha(data)==entry['sha256'] and len(data)==entry['bytes'],entry['path']
freeze=read('freeze.json');assert freeze['payload_manifest_sha256']==EXPECTED
auth=read('source-authentication.json')['states'];states={s['id']:s for s in auth}

# Authenticate the complete named source sets by immutable object reads, using one
# framed cat-file request per head rather than inspecting the active checkout.
source_counts={};native_changes={};helper_sources=[]
for state in auth:
    head=state['head']
    paths=run(['git','ls-tree','-r','--name-only',head],R).decode().splitlines()
    py=[p for p in paths if p.startswith('python/discopt/') and p.endswith('.py')]
    assert set(py)==set(state['python_sources'])
    native=[p for p in paths if (p.startswith('crates/') and (p.endswith('.rs') or p.endswith('Cargo.toml'))) or p in ['.cargo/config.toml','Cargo.lock','Cargo.toml','pyproject.toml']]
    assert set(native)==set(state['rust_and_build_Git_blobs'])
    refs=[head+':'+p for p in py+native]
    raw=run(['git','cat-file','--batch'],R,('\n'.join(refs)+'\n').encode())
    pos=0;blobs={}
    for path in py+native:
        end=raw.index(b'\n',pos);header=raw[pos:end].decode().split();pos=end+1
        assert len(header)==3 and header[1]=='blob'
        size=int(header[2]);body=raw[pos:pos+size];pos+=size
        assert raw[pos:pos+1]==b'\n';pos+=1;blobs[path]=body
        if path in state['python_sources']:assert sha(body)==state['python_sources'][path],(state['id'],path)
        else:assert header[0]==state['rust_and_build_Git_blobs'][path],(state['id'],path)
    assert pos==len(raw)
    source_counts[state['id']]={'Python':len(py),'Rust_build':len(native)}
    full=(O/'source-contracts'/state['id']/'solver.py.txt').read_bytes()
    assert full==blobs['python/discopt/solver.py']
    tree=ast.parse(full);helpers={}
    for node in tree.body:
        if isinstance(node,ast.FunctionDef) and node.name in ['_role2_horizon','_native_kernel_seed','_native_kernel_seed_candidates']:
            body=ast.get_source_segment(full.decode(),node)
            assert (O/'source-contracts'/state['id']/(node.name+'.py')).read_text()==body+'\n'
            helpers[node.name]=body
    assert len(helpers)==3;helper_sources.append(helpers)
    native_changes[state['id']]=[p for p in native if state['rust_and_build_Git_blobs'][p]!=auth[0]['rust_and_build_Git_blobs'][p]]
    assert sha(Path(state['extension']['path']).read_bytes())==state['extension']['sha256']
    old=Path(state['qualified_prior_build_receipt']['path'])
    assert sha(old.read_bytes())==state['qualified_prior_build_receipt']['sha256']
    receipt=json.loads(old.read_text())
    if state['id'] in ['book-r1','path-r1']:
        assert set(native_changes[state['id']])=={p for p in receipt['changed_files_sha256'] if p.startswith('crates/')}
        for p in native_changes[state['id']]:assert sha(blobs[p])==receipt['changed_files_sha256'][p]
        assert receipt['candidate_extension']['sha256']==state['extension']['sha256']
    elif state['id']=='book-r2':
        prior=receipt['unchanged_rust_and_build_source_git_blobs']
        assert set(native)-set(prior)=={'pyproject.toml'}
        assert all(state['rust_and_build_Git_blobs'][p]==v for p,v in prior.items())
        assert state['rust_and_build_Git_blobs']['pyproject.toml']==auth[0]['rust_and_build_Git_blobs']['pyproject.toml']
assert all(h==helper_sources[0] for h in helper_sources)
assert native_changes['baseline']==[]
assert all(len(native_changes[s])==2 for s in ['book-r1','book-r2','path-r1'])

# Read exact command/result/stream records and independently calculate comparisons.
plan=read('predeclared-plan.json');processes=read('processes.json')
assert len(plan['observations'])==len(processes)==16
assert len({p['id'] for p in processes})==16
expected_plan={(s,c,r) for s in states for c in ['continuous','nvs13'] for r in [1,2]}
assert {(j['source'],j['case'],j['repeat']) for j in plan['observations']}==expected_plan
rows=[];by_case=collections.defaultdict(list);totals=collections.Counter();nlp_statuses=collections.Counter()
min_horizon=float('inf');min_nlp_slack=float('inf');max_walls={}
for j in plan['observations']:
    base=Path('observations')/j['id'];job=read(base/'job.json');r=read(base/'result.json')
    proc=next(p for p in processes if p['id']==j['id'])
    assert all(job[k]==j[k] for k in j)
    assert job['head']==states[j['source']]['head']
    assert job['python_sources']==states[j['source']]['python_sources']
    assert job['observer_sha256']==sha((O/'observer.py').read_bytes())
    assert proc['returncode']==0 and proc['outcome']=='EXIT' and proc['result_present']
    assert proc['cwd']==str(O/base)
    assert proc['argv'][1]=='-B' and proc['argv'][2]==str(O/'observer.py')
    assert proc['argv'][3:5]==['--job',str(O/base)]
    assert proc['argv'][5:7]==['--extension',states[j['source']]['extension']['path']]
    assert proc['argv'][7:9]==['--extension-sha256',states[j['source']]['extension']['sha256']]
    assert sha((O/base/'stdout.log').read_bytes())==proc['stdout_sha256']
    assert sha((O/base/'stderr.log').read_bytes())==proc['stderr_sha256']
    assert not (O/base/'stderr.log').read_bytes()
    out=json.loads((O/base/'stdout.log').read_text())
    assert out['job']==j['id'] and out['qualified'] and out['result']==r['result']
    assert r['settings']=={'deterministic':True,'threads':1,'max_nodes':1,'time_limit':1e9,'DISCOPT_MILP_CONCURRENT_CROSS':'0','feature_flags':'all unset'}
    assert r['DISCOPT_environment']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0'}
    assert r['unexpected_DISCOPT_flags']=={} and r['feature_modules_imported']==[]
    assert r['dont_write_bytecode'] and r['PYCACHEPREFIX']==proc['fresh_empty_cache_prefix']
    assert not list(Path(r['PYCACHEPREFIX']).rglob('*'))
    assert r['entered']<5e8 and r['finished']>r['entered']
    assert r['wall_seconds']==r['finished']-r['entered']
    assert r['wall_seconds']<proc['wall_seconds']<90
    assert len(r['horizon_calls'])==len(r['seed_calls'])==1
    h=r['horizon_calls'][0];seed=r['seed_calls'][0]
    assert r['entered']<=h['entered']<=h['returned']<r['finished']
    assert h['requested']>h['returned']
    assert h['actual']>h['returned'] and h['role1_deadline']>h['returned']
    assert abs(h['actual']-h['role1_remaining'])<0.1
    assert seed['deadline']==h['actual']
    assert seed['completed_naturally'] and seed['deadline_unexpired_at_completion']
    assert seed['entered']<seed['finished']<seed['deadline']
    assert seed['yielded']=={'continuous':2,'nvs13':11}[j['case']]
    assert len(r['NLP_calls'])=={'continuous':18,'nvs13':33}[j['case']]
    for n in r['NLP_calls']:
        assert n['seconds']==n['finished']-n['entered']
        assert 0<n['seconds']<n['max_wall_time']
        assert n['status'] in ['SolveStatus.OPTIMAL','SolveStatus.ERROR']
        min_nlp_slack=min(min_nlp_slack,n['max_wall_time']-n['seconds'])
        nlp_statuses[(j['case'],n['status'])]+=1
    assert len(r['native_calls'])==2
    for call in r['native_calls']:
        assert call['max_nodes']==1 and not call['book_callback_present'] and not call['path_callback_present']
        assert call['seconds']==call['finished']-call['entered']
        assert 0<call['seconds']<call['time_limit_s']
        assert call['returned_status'] in ['optimal','node_limit']
    assert r['native_extension']['path']==r['native_extension']['loaded_path']==states[j['source']]['extension']['path']
    assert r['native_extension']['sha256']==states[j['source']]['extension']['sha256']
    for name,entry in r['modules'].items():
        if entry['path'].endswith('.py'):
            rel=str(Path(entry['path']).relative_to('/home/sgusev/repo/discopt-dev'))
            assert entry['sha256']==states[j['source']]['python_sources'][rel]
        elif name=='discopt._rust':assert entry['sha256']==states[j['source']]['extension']['sha256']
        else:raise AssertionError((name,entry))
    assert r['qualified'] and all(r['checks'].values())
    assert r['result']['node_count']==1 and r['result']['algorithm_route'].startswith('native-spatial')
    by_case[j['case']].append(r['result'])
    min_horizon=min(min_horizon,h['actual']-h['returned'])
    max_walls[j['case']]=max(max_walls.get(j['case'],0),r['wall_seconds'])
    totals.update({'observations':1,'horizon_calls':1,'seed_generators':1,'NLP_calls':len(r['NLP_calls']),'native_calls':len(r['native_calls'])})
    rows.append({'id':j['id'],'status':'PASS','result':r['result'],'horizon_margin':h['actual']-h['returned'],'seed_yields':seed['yielded']})
for c,values in by_case.items():assert len(values)==8 and all(v==values[0] for v in values)
assert nlp_statuses[('nvs13','SolveStatus.ERROR')]==168
assert nlp_statuses[('nvs13','SolveStatus.OPTIMAL')]==96
assert nlp_statuses[('continuous','SolveStatus.OPTIMAL')]==144
assert min_horizon==649713916.3887653 and min_nlp_slack==2.992963176977355

# Original records and retained copies agree, including historical600 controls.
external=read('external-inputs.json')
for e in external:
    original=Path(e['original']);assert sha(original.read_bytes())==e['sha256']
    assert original.stat().st_size==e['bytes']
    if e['retained']:assert (O/e['retained']).read_bytes()==original.read_bytes()
old_cases={}
for family in ['book-r1','book-r2','path-r1']:
    raw=sorted((O/'prior-evidence'/family/'checks').glob('*.json'))
    assert len(raw)==16
    case_rows=collections.defaultdict(list)
    for p in raw:
        d=json.loads(p.read_text());assert d['solve_kwargs']['time_limit']==600 and d['solve_kwargs']['deterministic']
        assert 'actual_internal_horizons' not in d
        case_rows[d['name']].append(tuple(d['outcome'][k] for k in ['status','objective','bound','node_count','root_bound']))
    assert set(case_rows)=={'nvs13','nvs03','nvs04','gear'}
    assert all(len(v)==4 and all(x==v[0] for x in v) for v in case_rows.values())
    old_cases[family]={c:list(v[0]) for c,v in case_rows.items()}
old=read('prior-evidence/im02-reference/results/nonbinding-nvs13-baseline-audit-600.json')
assert old['settings']['time_limit']==600 and old['settings']['deterministic']
h=old['actual_internal_horizons'][0]
assert h['actual_deadline']<h['perf_counter'] and not h['future'] and old['actual_seed_completion']==[]

# Exact immutable normal worker and the restoration snapshot.
harness=read('harness-source.json')
worker=run(['git','show',harness['commit']+':'+harness['path']],BENCH)
assert sha(worker)==harness['whole_file_sha256']
assert b'r = model.solve(time_limit=time_limit, threads=1)' in worker and b'deterministic=' not in worker
before=read('initial-checkout.json');after=read('checkout-restoration.json')
assert after['PASS'] and after['head']==before['head']=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
assert after['branch']==before['branch']=='feat/onehot-transport-floor' and after['status']==''
assert after['remote_refs_after']==before['remote_refs']
assert after['all_local_refs_unchanged'] and after['ignored_extension_link_unchanged']
assert [s['argv'] for s in read('checkout-switches.json')]==[['git','switch','--detach',s['head']] for s in auth]
assert after['switch']['argv']==['git','switch','feat/onehot-transport-floor']

# Independently extract the already-built PDF; do not rebuild it.
pdf=run(['pdftotext','-layout',str(O/'build/standalone.pdf'),'-'],O).decode()
assert pdf==(O/'build/readback.txt').read_text()
assert pdf.count('\f')==3
assert read('build/verification.json')['final_warning_lines']==[]
assert 'Overfull' not in (O/'build/standalone.log').read_text()
report=(O/'report.md').read_text();tex=(O/'report-ready.tex').read_text()
assert 'declared 10-second' in report and 'declared 10-second' in tex
assert 'under binding\nglobal budgets' not in tex
assert '\\label{chap:discopt-clock-qualification}' in tex
assert '168 internal errors' in pdf and '649713916.3887653' in pdf
assert sha((O/'payload-manifest.json').read_bytes())==EXPECTED

out={'status':'PASS','reviewer_task':'/root/discopt_prior_off_requalification/whole_evidence_b',
    'manifest_sha256':EXPECTED,'manifest_files':len(manifest['files']),
    'source_counts':source_counts,'native_changes':native_changes,'observations':rows,
    'counts':dict(totals),'minimum_actual_horizon_margin':min_horizon,
    'minimum_NLP_wall_slack':min_nlp_slack,'max_whole_solve_walls':max_walls,
    'NLP_status_counts':{str(k):v for k,v in nlp_statuses.items()},'historical_results':old_cases,
    'external_bindings':len(external),'pdf_pages':3,'no_solver_import_or_execution':True,
    'source_mutations':0,'remote_actions':0,'checkout_switches':0,'commands':commands}
(D/'audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','manifest_sha256','manifest_files','source_counts','counts','external_bindings','pdf_pages']}))
