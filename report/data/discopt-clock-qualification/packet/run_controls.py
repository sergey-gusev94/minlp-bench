"""Authenticate and run the fixed 16 observations; always restore the checkout."""
from pathlib import Path
import ast,datetime,hashlib,json,os,subprocess,sys,time
O=Path(__file__).resolve().parent
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
REPO=Path('/home/sgusev/repo/discopt-dev')
PYTHON=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python')
BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
INITIAL='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
BRANCH='feat/onehot-transport-floor'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(name,d):p=O/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
def git(*args):return subprocess.check_output(['git',*args],cwd=REPO)
def check_run(argv):
    p=subprocess.run(argv,cwd=REPO,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    if p.returncode:raise RuntimeError({'argv':argv,'stdout':p.stdout,'stderr':p.stderr})
    return {'argv':argv,'stdout':p.stdout,'stderr':p.stderr,'returncode':p.returncode}
assert git('rev-parse','HEAD').decode().strip()==INITIAL
assert git('branch','--show-current').decode().strip()==BRANCH
assert not git('status','--porcelain=v1','--untracked-files=normal')
symlink=REPO/'python/discopt/_rust.abi3.so';symlink_target=os.readlink(symlink)
initial_refs=git('show-ref').decode()
remote_refs=git('ls-remote','origin','refs/heads/main','refs/heads/feat/book-star-cuts','refs/heads/feat/quadratic-path-cuts','refs/heads/feat/onehot-transport-floor','refs/tags/baseline','refs/tags/baseline^{}').decode()
save('initial-checkout.json',{'head':INITIAL,'branch':BRANCH,'tracked_and_untracked_clean':True,'ignored_extension_link':str(symlink),'link_target':symlink_target,'local_refs':initial_refs,'remote_refs':remote_refs})
im_build=B/'native-pilots/discopt-im02/build.json'
rust_paths=[e['path'] for e in json.loads(im_build.read_text())['unchanged_rust_and_build_blobs']]
book_build=B/'book-star-cuts/discopt/release-87540072/final-e6e0e0e8/build-receipt.json'
path_build=B/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5/build-receipt.json'
repair_build=B/'export-refusal-assessment/repair/build-receipt.json'
book_doc=json.loads(book_build.read_text());path_doc=json.loads(path_build.read_text());repair_doc=json.loads(repair_build.read_text())
states=[
 {'id':'baseline','head':BASE,'extension':Path(json.loads(im_build.read_text())['native_extension']['resolved']),'extension_sha256':'8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224','build_receipt':im_build},
 {'id':'book-r1','head':'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c','extension':Path(repair_doc['candidate_extension']['path']),'extension_sha256':'9390e874d757cb9ffa9d0c5ff9221718758f77a17fd640888c4443838dde2b3d','build_receipt':book_build},
 {'id':'book-r2','head':'c16c3f4377dcb0c88a1e0a2d314ade7066c65437','extension':Path(repair_doc['candidate_extension']['path']),'extension_sha256':'9390e874d757cb9ffa9d0c5ff9221718758f77a17fd640888c4443838dde2b3d','build_receipt':repair_build},
 {'id':'path-r1','head':'194824b56f31a1a73c34911c09d44d0a73b7a6cd','extension':B/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5/candidate.abi3.so','extension_sha256':'41c74b64f0808787758754bd2385e6eab7700d88129a2b42d75a6d02bc45dd57','build_receipt':path_build},
]
authentication=[]
for state in states:
    assert sha(state['extension'])==state['extension_sha256']
    python_paths=[s for s in git('ls-tree','-r','--name-only',state['head'],'python/discopt').decode().splitlines() if s.endswith('.py')]
    state['python_sources']={p:hashlib.sha256(git('show',state['head']+':'+p)).hexdigest() for p in python_paths}
    rust={p:git('rev-parse',state['head']+':'+p).decode().strip() for p in rust_paths}
    # Exact changed native inputs agree with the already qualified build receipt.
    if state['id'] in ['book-r1','path-r1']:
        doc=book_doc if state['id']=='book-r1' else path_doc
        for p,h in doc['changed_files_sha256'].items():assert hashlib.sha256(git('show',state['head']+':'+p)).hexdigest()==h,p
    elif state['id']=='book-r2':
        prior=repair_doc['unchanged_rust_and_build_source_git_blobs']
        assert set(rust)-set(prior)=={'pyproject.toml'}
        assert all(rust[p]==blob for p,blob in prior.items())
        assert rust['pyproject.toml']==git('rev-parse',BASE+':pyproject.toml').decode().strip()
    elif state['id']=='baseline':
        assert rust=={e['path']:e['git_blob'] for e in json.loads(im_build.read_text())['unchanged_rust_and_build_blobs']}
    source=git('show',state['head']+':python/discopt/solver.py').decode();tree=ast.parse(source)
    contract={node.name:ast.get_source_segment(source,node) for node in tree.body if isinstance(node,(ast.FunctionDef,ast.AsyncFunctionDef)) and node.name in ['_role2_horizon','_native_kernel_seed','_native_kernel_seed_candidates']}
    assert len(contract)==3
    for name,body in contract.items():
        p=O/'source-contracts'/state['id']/(name+'.py');p.parent.mkdir(parents=True,exist_ok=True);p.write_text(body+'\n')
    authentication.append({'id':state['id'],'head':state['head'],'python_sources':state['python_sources'],'rust_and_build_Git_blobs':rust,
       'extension':{'path':str(state['extension']),'sha256':state['extension_sha256']},'qualified_prior_build_receipt':{'path':str(state['build_receipt']),'sha256':sha(state['build_receipt'])},
       'baseline_native_artifact_interchangeable':state['id']=='baseline','helper_source_hashes':{k:hashlib.sha256(v.encode()).hexdigest() for k,v in contract.items()}})
assert all(a['helper_source_hashes']==authentication[0]['helper_source_hashes'] for a in authentication)
save('source-authentication.json',{'status':'PASS','states':authentication,'scope':'All tracked package Python and140Rust/buildGit inputs authenticated. Existing per-source native build artifacts reused, not independently rebuilt. No transitive runtime rebuild attested.'})
plan=[]
for state in states:
    for case in ['continuous','nvs13']:
        for repeat in [1,2]:plan.append({'id':f"{state['id']}-{case}-{repeat}",'source':state['id'],'head':state['head'],'case':case,'repeat':repeat})
save('predeclared-plan.json',{'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'observations':plan,'settings':{'deterministic':True,'threads':1,'max_nodes':1,'time_limit':1e9,'DISCOPT_MILP_CONCURRENT_CROSS':'0','feature_flags':'all unset','external_process_limit_s':90},'case_selection':'Exactlythetwoalready-stableIM02finalOFFcases; nooutcome-selectedreplacement.'})
processes=[];switches=[];restore={}
try:
    for state in states:
        assert not git('status','--porcelain=v1','--untracked-files=normal')
        switches.append(check_run(['git','switch','--detach',state['head']]))
        assert git('rev-parse','HEAD').decode().strip()==state['head']
        assert all(sha(REPO/p)==h for p,h in state['python_sources'].items())
        assert os.readlink(symlink)==symlink_target
        for item in [x for x in plan if x['source']==state['id']]:
            job=O/'observations'/item['id'];job.mkdir(parents=True,exist_ok=False)
            cache=job/'empty-python-cache';cache.mkdir();tmp=job/'tmp';tmp.mkdir()
            spec={**item,'repository':str(REPO),'python_sources':state['python_sources'],'observer_sha256':sha(O/'observer.py')}
            (job/'job.json').write_text(json.dumps(spec,indent=2)+'\n')
            env=dict(os.environ)
            for k in list(env):
                if k.startswith('DISCOPT_'):env.pop(k)
            env.update(PYTHONPATH=str(REPO/'python'),PYTHONDONTWRITEBYTECODE='1',PYTHONPYCACHEPREFIX=str(cache),
                DISCOPT_MILP_CONCURRENT_CROSS='0',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',
                TMPDIR=str(tmp),XDG_CACHE_HOME=str(job/'runtime-cache'),NUMBA_CACHE_DIR=str(job/'numba-cache'),MPLCONFIGDIR=str(job/'matplotlib-cache'))
            argv=[str(PYTHON),'-B',str(O/'observer.py'),'--job',str(job),'--extension',str(state['extension']),'--extension-sha256',state['extension_sha256']]
            started=time.perf_counter();outcome='EXIT';code=None
            with (job/'stdout.log').open('wb') as out,(job/'stderr.log').open('wb') as err:
                try:
                    proc=subprocess.run(argv,cwd=job,env=env,stdout=out,stderr=err,timeout=90);code=proc.returncode
                except subprocess.TimeoutExpired:outcome='EXTERNAL_TIMEOUT';code=None
            process={**item,'argv':argv,'cwd':str(job),'outcome':outcome,'returncode':code,'wall_seconds':time.perf_counter()-started,
                     'stdout_sha256':sha(job/'stdout.log'),'stderr_sha256':sha(job/'stderr.log'),'result_present':(job/'result.json').is_file(),
                     'fresh_empty_cache_prefix':str(cache),'source_restored_between_processes':True}
            processes.append(process);save('processes.json',processes)
            print(json.dumps({'id':item['id'],'outcome':outcome,'returncode':code,'result_present':process['result_present']}),flush=True)
        assert not git('status','--porcelain=v1','--untracked-files=normal')
finally:
    # This block is required even for an observer failure or a timed process.
    restore['switch']=check_run(['git','switch',BRANCH])
    restore['head']=git('rev-parse','HEAD').decode().strip();restore['branch']=git('branch','--show-current').decode().strip()
    restore['status']=git('status','--porcelain=v1','--untracked-files=normal').decode()
    restore['ignored_extension_link_unchanged']=os.readlink(symlink)==symlink_target
    restore['all_local_refs_unchanged']=git('show-ref').decode()==initial_refs
    restore['remote_refs_after']=git('ls-remote','origin','refs/heads/main','refs/heads/feat/book-star-cuts','refs/heads/feat/quadratic-path-cuts','refs/heads/feat/onehot-transport-floor','refs/tags/baseline','refs/tags/baseline^{}').decode()
    restore['all_selected_remote_refs_unchanged']=restore['remote_refs_after']==remote_refs
    restore['PASS']=restore['head']==INITIAL and restore['branch']==BRANCH and not restore['status'] and restore['ignored_extension_link_unchanged'] and restore['all_local_refs_unchanged'] and restore['all_selected_remote_refs_unchanged']
    save('checkout-restoration.json',restore);save('checkout-switches.json',switches);assert restore['PASS'],restore
if len(processes)!=16:raise RuntimeError('Not all16declared observations completed; no invented data')
summaries={};keys=['status','objective','bound','node_count','root_bound','algorithm_route']
for case in ['continuous','nvs13']:
    rows=[]
    for item in [x for x in plan if x['case']==case]:
        path=O/'observations'/item['id']/'result.json'
        r=json.loads(path.read_text()) if path.exists() else None
        process=next(x for x in processes if x['id']==item['id'])
        rows.append({'id':item['id'],'source':item['source'],'qualified':bool(r and r['qualified'] and process['returncode']==0),
                     'result':None if r is None else {k:r['result'][k] for k in keys}})
    first=rows[0]['result'];summaries[case]={'observations':rows,'all_qualified':all(x['qualified'] for x in rows),'all_values_identical':first is not None and all(x['result']==first for x in rows)}
summary={'status':'PASS' if all(s['all_qualified'] and s['all_values_identical'] for s in summaries.values()) else 'UNQUALIFIED',
         'native_observations':len(processes),'cases':summaries,'checkout_restoration':restore['PASS'],'speed_claim':False,
         'scope':'Corrective local OFF qualification only; no source/runtime-default/baseline/tag, original DATA, original review or recommendation changed.'}
save('summary.json',summary);print(json.dumps({'status':summary['status'],'observations':16,'restored':restore['PASS']}))
if summary['status']!='PASS':sys.exit(1)
