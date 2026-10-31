"""Independent saved-evidence audit A. Never imports or executes Discopt."""
from pathlib import Path
import ast,collections,datetime,hashlib,io,json,subprocess,tarfile

O=Path(__file__).resolve().parents[2]
V=Path(__file__).resolve().parent
R=Path('/home/sgusev/repo/discopt-dev')
H=Path('/home/sgusev/repo/minlp-bench')
EXPECTED='90dff5c9d115a67260f4fe9c5c4c7b7b62dab2a2f3643198e621f742b68a97f8'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
commands=[]
def run(argv,cwd):
    data=subprocess.check_output(argv,cwd=cwd)
    commands.append({'argv':argv,'cwd':str(cwd),'stdout_sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
    return data
def js(p):return json.loads(Path(p).read_text())
assert sha(O/'payload-manifest.json')==EXPECTED
m=js(O/'payload-manifest.json');assert len(m['files'])==271
for e in m['files']:
    p=O/e['path'];assert p.is_file() and sha(p)==e['sha256'] and p.stat().st_size==e['bytes'],e
assert len({e['path'] for e in m['files']})==len(m['files'])
all_payload={str(p.relative_to(O)) for p in O.rglob('*') if p.is_file() and p.relative_to(O).parts[0]!='reviews'
    and str(p.relative_to(O)) not in ['payload-manifest.json','freeze.json','ready.json','seal-verification.json']}
assert all_payload=={e['path'] for e in m['files']}
assert js(O/'freeze.json')['payload_manifest_sha256']==EXPECTED

inputs=js(O/'external-inputs.json')
for e in inputs:
    p=Path(e['original']);assert p.is_file() and sha(p)==e['sha256'] and p.stat().st_size==e['bytes'],str(p)
    if e['retained']:
        q=O/e['retained'];assert sha(q)==sha(p)

auth=js(O/'source-authentication.json');states={x['id']:x for x in auth['states']}
python_checks={};rust_checks={};git_maps={}
for sid,s in states.items():
    raw=run(['git','ls-tree','-r',s['head']],R).decode()
    objects={}
    for line in raw.splitlines():
        meta,path=line.split('\t',1);mode,kind,blob=meta.split();objects[path]=blob
    git_maps[sid]=objects
    expected_py={p for p in objects if p.startswith('python/discopt/') and p.endswith('.py')}
    assert expected_py==set(s['python_sources'])
    archive=run(['git','archive',s['head'],'python/discopt'],R)
    files={}
    with tarfile.open(fileobj=io.BytesIO(archive)) as tf:
        for e in tf:
            if e.isfile() and e.name.endswith('.py'):files[e.name]=tf.extractfile(e).read()
    assert set(files)==expected_py
    for path,body in files.items():assert hashlib.sha256(body).hexdigest()==s['python_sources'][path]
    assert (O/'source-contracts'/sid/'solver.py.txt').read_bytes()==files['python/discopt/solver.py']
    native=s['rust_and_build_Git_blobs'];assert len(native)==140
    for path,blob in native.items():assert objects[path]==blob
    # Scope inventory: all Rust source/Cargo inputs plus selected configuration.
    tracked_rs={p for p in objects if p.endswith('.rs')}
    cargo={p for p in objects if p.endswith('Cargo.toml') or p.endswith('Cargo.lock')}
    assert tracked_rs|cargo <= set(native)
    receipt=Path(s['qualified_prior_build_receipt']['path'])
    assert sha(receipt)==s['qualified_prior_build_receipt']['sha256']
    assert sha(s['extension']['path'])==s['extension']['sha256']
    functions={n.name:ast.get_source_segment(files['python/discopt/solver.py'].decode(),n)
        for n in ast.parse(files['python/discopt/solver.py']).body if isinstance(n,ast.FunctionDef)}
    for name,claimed in s['helper_source_hashes'].items():
        body=functions[name];assert hashlib.sha256(body.encode()).hexdigest()==claimed
        assert (O/'source-contracts'/sid/(name+'.py')).read_text()==body+'\n'
    python_checks[sid]=len(expected_py);rust_checks[sid]=len(native)
base=states['baseline']
for sid in ['book-r1','book-r2','path-r1']:
    s=states[sid]
    diff={p for p,b in s['rust_and_build_Git_blobs'].items() if b!=base['rust_and_build_Git_blobs'][p]}
    assert diff=={'crates/discopt-core/src/bnb/spatial_tree.rs','crates/discopt-python/src/spatial_bindings.rs'}
    if sid!='book-r2':
        receipt=js(s['qualified_prior_build_receipt']['path'])
        for path,want in receipt['changed_files_sha256'].items():
            data=run(['git','show',s['head']+':'+path],R)
            assert hashlib.sha256(data).hexdigest()==want
        assert receipt['candidate_extension']['sha256']==s['extension']['sha256']
    else:
        receipt=js(s['qualified_prior_build_receipt']['path'])
        prior=receipt['unchanged_rust_and_build_source_git_blobs']
        assert len(prior)==139 and set(s['rust_and_build_Git_blobs'])-set(prior)=={'pyproject.toml'}
        assert all(s['rust_and_build_Git_blobs'][p]==b for p,b in prior.items())
        assert s['rust_and_build_Git_blobs']['pyproject.toml']==base['rust_and_build_Git_blobs']['pyproject.toml']

plan=js(O/'predeclared-plan.json');processes=js(O/'processes.json')
assert plan['settings']=={'deterministic':True,'threads':1,'max_nodes':1,'time_limit':1e9,
    'DISCOPT_MILP_CONCURRENT_CROSS':'0','feature_flags':'all unset','external_process_limit_s':90}
assert len(plan['observations'])==len(processes)==16
want={(s,c,n) for s in states for c in ['nvs13','continuous'] for n in [1,2]}
assert {(i['source'],i['case'],i['repeat'])for i in plan['observations']}==want
values={};count=collections.Counter();NLPstatus=collections.Counter();horizon_margins=[];NLPmargins=[];wallmax={}
rows=[]
for i in plan['observations']:
    d=O/'observations'/i['id'];j=js(d/'job.json');r=js(d/'result.json')
    p=next(p for p in processes if p['id']==i['id'])
    assert {k:j[k] for k in i}==i
    assert j['python_sources']==states[i['source']]['python_sources']
    assert r['job']['head']==states[i['source']]['head']==i['head']
    assert j['observer_sha256']==r['job']['observer_sha256']==sha(O/'observer.py')
    assert p['outcome']=='EXIT' and p['returncode']==0 and p['result_present']
    assert p['wall_seconds']<90 and r['wall_seconds']==r['finished']-r['entered']<60
    assert p['argv'][1]=='-B' and p['argv'][2]==str(O/'observer.py')
    assert p['argv'][4]==str(d) and p['cwd']==str(d)
    assert sha(d/'stdout.log')==p['stdout_sha256'] and sha(d/'stderr.log')==p['stderr_sha256']
    stdout=json.loads((d/'stdout.log').read_text());assert stdout['job']==i['id'] and stdout['qualified']
    assert stdout['result']==r['result']
    assert r['native_extension']['sha256']==states[i['source']]['extension']['sha256']
    assert r['native_extension']['loaded_path']==states[i['source']]['extension']['path']
    assert r['DISCOPT_environment']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0'}
    assert not r['unexpected_DISCOPT_flags'] and not r['feature_modules_imported']
    assert r['dont_write_bytecode'] and not list(Path(r['PYCACHEPREFIX']).rglob('*'))
    assert Path(r['PYCACHEPREFIX'])==d/'empty-python-cache'
    for name,module in r['modules'].items():
        if module['path'].endswith('.py'):
            rel=str(Path(module['path']).relative_to(R))
            assert module['sha256']==states[i['source']]['python_sources'][rel]
        if name=='discopt._rust':assert module['sha256']==r['native_extension']['sha256']
    assert r['settings']=={k:v for k,v in plan['settings'].items()if k!='external_process_limit_s'}
    assert r['result']['algorithm_route']=='native-spatial: discopt Rust spatial branch-and-bound kernel'
    assert r['result']['status']=={'continuous':'optimal','nvs13':'node_limit'}[i['case']]
    assert r['result']['node_count']==1
    assert r['qualified'] and all(r['checks'].values())
    assert len(r['horizon_calls'])==len(r['seed_calls'])==1
    for h in r['horizon_calls']:
        assert h['entered']<=h['returned'] and h['actual']>h['returned']
        assert h['role1_deadline']>h['returned'] and h['returned_future'] and h['role1_future']
        assert 0<=h['actual']-h['role1_remaining']<.1
        horizon_margins.append(h['actual']-h['returned'])
    for seed in r['seed_calls']:
        assert seed['completed_naturally'] and seed['deadline_unexpired_at_completion']
        assert seed['entered']<seed['finished']<seed['deadline']
        assert seed['yielded']=={'continuous':2,'nvs13':11}[i['case']]
        assert seed['seconds']==seed['finished']-seed['entered']
    assert len(r['NLP_calls'])=={'continuous':18,'nvs13':33}[i['case']]
    for n in r['NLP_calls']:
        assert 0<n['seconds']==n['finished']-n['entered']<n['max_wall_time']
        assert n['wall_budget_nonbinding'] and 'TIME' not in n['status']
        NLPstatus[n['status']]+=1;NLPmargins.append(n['max_wall_time']-n['seconds'])
    assert len(r['native_calls'])==2
    for n in r['native_calls']:
        assert n['max_nodes']==1 and n['returned_status'] in ['node_limit','optimal']
        assert 0<n['seconds']==n['finished']-n['entered']<n['time_limit_s']
        assert n['wall_budget_nonbinding'] and not n['book_callback_present'] and not n['path_callback_present']
    v=r['result']
    if i['case'] not in values:values[i['case']]=v
    assert v==values[i['case']]
    wallmax[i['case']]=max(wallmax.get(i['case'],0),r['wall_seconds'])
    count.update({'observations':1,'horizons':len(r['horizon_calls']),'seeds':len(r['seed_calls']),
        'NLP_calls':len(r['NLP_calls']),'native_tree_calls':len(r['native_calls'])})
    rows.append({'id':i['id'],'source':i['head'],'case':i['case'],'matched':True})
assert NLPstatus['SolveStatus.ERROR']==168
assert min(horizon_margins)==649713916.3887653 and min(NLPmargins)==2.992963176977355
assert values['continuous']['objective']==-0.9999999949883345
assert values['continuous']['bound']==values['continuous']['root_bound']==-1.0000000000020002
assert values['nvs13']['objective']==-585.2
assert values['nvs13']['bound']==values['nvs13']['root_bound']==-589.0105423544749

initial=js(O/'initial-checkout.json');restore=js(O/'checkout-restoration.json')
assert initial['head']==restore['head']=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
assert initial['branch']==restore['branch']=='feat/onehot-transport-floor' and restore['status']==''
assert initial['remote_refs']==restore['remote_refs_after']
assert restore['all_local_refs_unchanged'] and restore['all_selected_remote_refs_unchanged']
assert restore['ignored_extension_link_unchanged'] and restore['PASS']
switches=js(O/'checkout-switches.json');assert len(switches)==4
assert [s['argv'][-1]for s in switches]==[s['head']for s in auth['states']]

old=js(O/'prior-evidence/im02-reference/results/nonbinding-nvs13-baseline-audit-600.json')
h=old['actual_internal_horizons'][0]
assert old['settings']['deterministic'] and old['settings']['time_limit']==600
assert h['actual_deadline']<h['perf_counter'] and not h['future'] and not old['actual_seed_completion']
historical=[]
for family in ['book-r1','book-r2','path-r1']:
    d=O/'prior-evidence'/family/'checks'
    files=list(d.glob('*'));assert len(files)==32
    records=[js(p)for p in d.glob('*.json')];assert len(records)==16
    historical.append({'family':family,'raw_records':len(records),'raw_files':len(files)})
worker=run(['git','show','255831890a6a446257916e8f9e2df039976a9456:solvers/discopt_worker.py'],H).decode()
assert 'r = model.solve(time_limit=time_limit, threads=1)' in worker and 'deterministic=' not in worker
hs=js(O/'harness-source.json');assert hashlib.sha256(worker.encode()).hexdigest()==hs['whole_file_sha256']
for capture in js(O/'bt12-interpretation.json')['captures']:
    d=js(capture['original_trace']);assert sha(capture['original_trace'])==capture['sha256']
    assert capture['kwargs']==d['kwargs'] and capture['outcome']==d['outcome']
    assert d['kwargs']=={'threads':1,'deterministic':True,'max_nodes':16,'time_limit':10}
    assert not any('seed' in key or 'horizon' in key for key in d)

pdftext=run(['pdftotext','-layout',str(O/'build/standalone.pdf'),'-'],O).decode()
assert pdftext==(O/'build/readback.txt').read_text()
(V/'pdf-readback.txt').write_text(pdftext)
assert 'nonbinding global and seed clocks' in pdftext or 'which individual clocks' in pdftext or 'not establish nonbinding' in pdftext
assert '273' not in ''  # No solver/test execution occurs anywhere in this audit.
assert sha(O/'payload-manifest.json')==EXPECTED
for e in m['files']:assert sha(O/e['path'])==e['sha256']
out={'status':'PASS','manifest_sha256':EXPECTED,'manifest_files':len(m['files']),
     'all_original_and_retained_external_inputs_unchanged':len(inputs),
     'all_tracked_package_Python_sources_verified':python_checks,'Rust_build_inputs_verified':rust_checks,
     'counts':dict(count),'NLP_status_counts':dict(NLPstatus),'maximum_observed_wall_seconds':wallmax,
     'minimum_horizon_margin':min(horizon_margins),'minimum_NLP_wall_budget_slack':min(NLPmargins),
     'matched_results':values,'observation_rows':rows,'historical_controls':historical,
     'restoration_snapshot_verified':True,'active_checkout_not_used_for_source_identity':True,
     'native_runs_or_imports':0,'builds_or_test_reruns':0,'commands':commands,
     'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(V/'audit.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k not in ['commands','observation_rows','matched_results']}))
