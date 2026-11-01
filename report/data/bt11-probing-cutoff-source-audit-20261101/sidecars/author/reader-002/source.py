import os,sys,json,pathlib,hashlib,subprocess,datetime,traceback
out=pathlib.Path.cwd(); log=out/'reader-002'; log.mkdir()
(log/'source.py').write_text(SOURCE)
(log/'version.json').write_text(json.dumps({'python':sys.version,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}))
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; env['GIT_OPTIONAL_LOCKS']='0'
trans=[]; inputs=[]
def git(root,args):
 c=['git','-C',str(root)]+args
 p=subprocess.run(c,env=env,capture_output=True)
 trans.append({'argv':c,'stdout_hex':p.stdout.hex(),'stderr':p.stderr.decode(),'returncode':p.returncode})
 if p.returncode: raise RuntimeError(str(c))
 return p.stdout
try:
 pm=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'); b=pm.read_bytes(); m=json.loads(b); root=pathlib.Path(m['root'])
 checks=[{'path':p,'expected':h,'actual':hashlib.sha256((root/p).read_bytes()).hexdigest()} for p,h in m['files'].items()]
 staged=git(root,['diff','--cached','--name-only','-z']).decode().split('\0')
 protected_staged=[p for p in staged if p in m['files']]
 hroot=pathlib.Path('/home/sgusev/repo/minlp-bench')
 hhead=git(hroot,['rev-parse','HEAD']).decode().strip(); hstatus=git(hroot,['status','--porcelain=v1','--untracked-files=all']).decode()
 result={'protected_count':len(checks),'all_exact':all(x['expected']==x['actual'] for x in checks),'protected_staged':protected_staged,'checks':checks,'H_root':str(hroot),'H_head':hhead,'H_status':hstatus,'H_expected':'255831890a6a446257916e8f9e2df039976a9456'}
 (out/'protected-before.json').write_text(json.dumps(result,indent=2))
 assert len(checks)==476 and result['all_exact'] and not protected_staged
 assert hhead==result['H_expected'] and hstatus==''
 print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))
 a=json.loads((out.parent/'ROOT-BT11-contract-adoption.json').read_bytes())
 for d in a['accepted_documents'][:1]:
  p=pathlib.Path(d['path']); b=p.read_bytes(); assert len(b)==d['bytes'] and hashlib.sha256(b).hexdigest()==d['sha256']; inputs.append(d); print('\nDOCUMENT '+str(p)+'\n'+b.decode())
except BaseException:
 traceback.print_exc(); raise
finally:
 (log/'input.json').write_text(json.dumps(inputs,indent=2)); (log/'subprocess.json').write_text(json.dumps(trans,indent=2))
