"""Recompute the saved qualification without importing or running Discopt."""
from pathlib import Path
import collections, hashlib, json
O=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((O/'predeclared-plan.json').read_text())
processes=json.loads((O/'processes.json').read_text())
auth=json.loads((O/'source-authentication.json').read_text())
states={s['id']:s for s in auth['states']}
assert len(plan['observations'])==len(processes)==16
assert collections.Counter((i['source'],i['case']) for i in plan['observations'])==collections.Counter({(s,c):2 for s in states for c in ['continuous','nvs13']})
values={};totals=collections.Counter();margins=[]
for item in plan['observations']:
    p=next(p for p in processes if p['id']==item['id'])
    dpath=O/'observations'/item['id'];r=json.loads((dpath/'result.json').read_text())
    assert p['outcome']=='EXIT' and p['returncode']==0 and p['result_present']
    assert sha(dpath/'stdout.log')==p['stdout_sha256'] and sha(dpath/'stderr.log')==p['stderr_sha256']
    assert r['job']['head']==states[item['source']]['head']==item['head']
    assert r['job']['observer_sha256']==sha(O/'observer.py')
    assert {k:r['settings'][k] for k in ['deterministic','threads','max_nodes','time_limit','DISCOPT_MILP_CONCURRENT_CROSS']}=={k:plan['settings'][k] for k in ['deterministic','threads','max_nodes','time_limit','DISCOPT_MILP_CONCURRENT_CROSS']}
    assert r['native_extension']['sha256']==states[item['source']]['extension']['sha256']
    assert Path(r['native_extension']['loaded_path']).resolve()==Path(states[item['source']]['extension']['path']).resolve()
    assert r['result']['algorithm_route'].startswith('native-spatial')
    assert r['result']['status'] in ['optimal','node_limit']
    assert r['result']['node_count']==1
    assert r['DISCOPT_environment']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0'}
    assert not r['feature_modules_imported'] and not r['unexpected_DISCOPT_flags']
    assert r['dont_write_bytecode'] and not list(Path(r['PYCACHEPREFIX']).rglob('*'))
    assert p['wall_seconds']<90 and r['wall_seconds']<60
    assert len(r['horizon_calls'])==len(r['seed_calls'])==1
    for x in r['horizon_calls']:
        assert x['actual']>x['returned'] and x['role1_deadline']>x['returned']
        # Capture the actual mismatched duration, not a synthetic replaced deadline.
        assert abs(x['actual']-x['role1_remaining'])<.1
        margins.append(x['actual']-x['returned'])
    for x in r['seed_calls']:
        assert x['completed_naturally'] and x['yielded']>0 and x['finished']<x['deadline']
    assert len(r['NLP_calls'])=={'continuous':18,'nvs13':33}[item['case']]
    assert sum(x['yielded'] for x in r['seed_calls'])=={'continuous':2,'nvs13':11}[item['case']]
    for x in r['NLP_calls']:
        assert x['seconds']==x['finished']-x['entered']
        assert x['max_wall_time'] is not None and 0<x['seconds']<x['max_wall_time']
        assert 'TIME' not in x['status'].upper()
    assert len(r['native_calls'])==2
    for x in r['native_calls']:
        assert x['seconds']==x['finished']-x['entered']
        assert x['max_nodes']==1 and 0<x['seconds']<x['time_limit_s']
        assert x['returned_status'] in ['optimal','node_limit']
        assert not x['book_callback_present'] and not x['path_callback_present']
    for name,m in r['modules'].items():
        if m['path'].endswith('.py'):
            rel=str(Path(m['path']).relative_to('/home/sgusev/repo/discopt-dev'))
            assert m['sha256']==states[item['source']]['python_sources'][rel]
    assert r['qualified'] and all(r['checks'].values())
    v=r['result'];keys=['status','objective','bound','node_count','root_bound','algorithm_route']
    row={k:v[k] for k in keys}
    if item['case'] not in values:values[item['case']]=row
    assert row==values[item['case']],item['id']
    totals.update({'observations':1,'horizons':len(r['horizon_calls']),'seeds':len(r['seed_calls']),
                   'NLP_calls':len(r['NLP_calls']),'native_calls':len(r['native_calls'])})
rest=json.loads((O/'checkout-restoration.json').read_text())
assert rest['PASS'] and rest['head']=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
assert rest['status']=='' and rest['all_local_refs_unchanged'] and rest['all_selected_remote_refs_unchanged']
for e in json.loads((O/'external-inputs.json').read_text()):
    p=O/e['retained'] if e['retained'] else Path(e['original'])
    assert sha(p)==e['sha256'] and p.stat().st_size==e['bytes'],str(p)
out={'status':'PASS','counts':dict(totals),'minimum_actual_horizon_margin_seconds':min(margins),
     'exact_matched_results':values,'no_native_import_or_execution':True}
print(json.dumps(out,indent=2))
