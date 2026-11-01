import os,sys,json,pathlib,hashlib,subprocess,datetime
out=pathlib.Path.cwd(); log=out/'reader-027'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; env['GIT_OPTIONAL_LOCKS']='0'; calls=[]
def git(root,args):
 argv=['git','-C',str(root)]+args; p=subprocess.run(argv,env=env,capture_output=True); calls.append({'argv':argv,'stdout_hex':p.stdout.hex(),'stderr_hex':p.stderr.hex(),'status':p.returncode})
 if p.returncode: raise RuntimeError(argv)
 return p.stdout
try:
 mpath=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'); mb=mpath.read_bytes(); m=json.loads(mb); root=pathlib.Path(m['root'])
 checks=[{'path':p,'expected':h,'actual':hashlib.sha256((root/p).read_bytes()).hexdigest()} for p,h in m['files'].items()]
 staged=git(root,['diff','--cached','--name-only','-z','--']+list(m['files'])).decode().split('\0'); staged=[p for p in staged if p]
 hr=pathlib.Path('/home/sgusev/repo/minlp-bench'); head=git(hr,['rev-parse','HEAD']).decode().strip(); hs=git(hr,['status','--porcelain=v1','--untracked-files=all']).decode()
 gv=git(hr,['--version']).decode().strip()
 receipt={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'protected_manifest':{'path':str(mpath),'bytes':len(mb),'sha256':hashlib.sha256(mb).hexdigest()},'protected_count':len(checks),'all_exact':all(x['expected']==x['actual'] for x in checks),'protected_staged':staged,'checks':checks,'H_root':str(hr),'H_head':head,'H_status':hs,'H_expected':'255831890a6a446257916e8f9e2df039976a9456','git_version':gv,'inherited_GIT_removed':True,'GIT_OPTIONAL_LOCKS':'0'}
 with (out/'protected-after.json').open('x') as f: json.dump(receipt,f,indent=2)
 assert len(checks)==476 and receipt['all_exact'] and not staged and head==receipt['H_expected'] and not hs
 print(json.dumps({k:v for k,v in receipt.items() if k!='checks'},indent=2))
 bindings=json.loads((out/'source-bindings.json').read_bytes()); verified=[]
 for d in bindings['files']:
  b=(out/'sources'/pathlib.Path(d['source_path']).name).read_bytes()
  assert len(b)==d['bytes'] and hashlib.sha256(b).hexdigest()==d['sha256'] and hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==d['blob']
  verified.append(d['source_path'])
 assert len(verified)==18
 inp=json.loads((out/'input-bindings.json').read_bytes())
 for d in inp['references']:
  b=pathlib.Path(d['path']).read_bytes(); assert len(b)==d['bytes'] and hashlib.sha256(b).hexdigest()==d['sha256']
 for p in [out/'Findings.json',out/'semantic-bindings.json']:
  d=json.loads(p.read_bytes()); assert all(d[k] is False for k in ['ready_for_code','observer_ready','actual_report_integration_reviewed','performance_qualified'])
 ds=json.loads((out.parent/'ROOT-BT11-contract-adoption.json').read_bytes()); review=ds['independent_reviews'][1]['review']
 print('\nFULL REVIEW B REREAD\n'+pathlib.Path(review['path']).read_text())
 with (out/'custody-final.json').open('x') as f: json.dump({'status':'PASS_BOUNDED_CUSTODY_ONLY','source_files_verified':verified,'external_inputs_verified':len(inp['references']),'protected_files_exact_unstaged':476,'H_clean_required_head':True,'production_or_math_vote':False},f,indent=2)
 (log/'input.json').write_text(json.dumps({'protected_manifest':str(mpath),'H':str(hr),'source_bindings':'source-bindings.json','input_bindings':'input-bindings.json','full_review_reread':review},indent=2))
finally:
 (log/'subprocess.json').write_text(json.dumps(calls,indent=2))
