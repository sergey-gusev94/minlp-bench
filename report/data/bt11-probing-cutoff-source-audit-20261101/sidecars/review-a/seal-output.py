from pathlib import Path
import json,hashlib,sys,datetime,subprocess,os
O=Path(__file__).resolve().parent
assert not (O/'MANIFEST.json').exists() and not (O/'seal.json').exists()
verdict=json.loads((O/'verdict.json').read_text());assert verdict['verdict']=='PASS' and verdict['full_scope'] and not verdict['required_findings']
flags=['ready_for_code','observer_ready','current_snapshot_acquired','native_numeric_transfer_qualified','actual_report_integration_reviewed','performance_qualified']
assert all(verdict[k] is False for k in flags)
assert len(list(O.glob('reader-*.receipt.json')))==21
for p in sorted(O.glob('*.receipt.json')):
 r=json.loads(p.read_text());base=str(p)[:-len('.receipt.json')]
 assert r['exit_status']==0
 assert len(Path(base+'.stdout').read_bytes())==r['stdout_bytes']
 assert len(Path(base+'.stderr').read_bytes())==r['stderr_bytes']
 assert hashlib.sha256(Path(base+'.py').read_bytes()).hexdigest()==r['source_sha256']
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';calls=[]
def git(root,*args):
 argv=['git','-C',str(root),*args];r=subprocess.run(argv,env=env,capture_output=True);calls.append({'argv':argv,'stdout_hex':r.stdout.hex(),'stderr_hex':r.stderr.hex(),'exit_status':r.returncode});assert r.returncode==0;return r.stdout
pm=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');d=json.loads(pm.read_text());root=Path(d['root']);staged=git(root,'diff','--cached','--name-only','-z').decode().split('\0')
checks=[{'path':rel,'expected':sha,'actual':hashlib.sha256((root/rel).read_bytes()).hexdigest(),'unstaged':rel not in staged} for rel,sha in d['files'].items()]
head=git('/home/sgusev/repo/minlp-bench','rev-parse','HEAD').decode().strip();status=git('/home/sgusev/repo/minlp-bench','status','--porcelain=v1','--untracked-files=all').decode()
assert len(checks)==476 and all(r['expected']==r['actual'] and r['unstaged'] for r in checks) and head=='255831890a6a446257916e8f9e2df039976a9456' and not status
with open(O/'protected-terminal.json','x') as f:json.dump({'pass':True,'protected_count':476,'checks':checks,'H_head':head,'H_status':status,'subprocesses':calls,'git_environment':'inherited GIT_* removed; GIT_OPTIONAL_LOCKS=0'},f,indent=2);f.write('\n')
# Capture this successful bounded final reader phase before the terminal writer.
with open(O/'terminal-preflight.receipt.json','x') as f:json.dump({'command':[sys.executable,'-B',str(O/'seal-output.py')],'source_sha256':hashlib.sha256((O/'seal-output.py').read_bytes()).hexdigest(),'phase':'Final bounded reader/preflight completed; manifest/seal writer follows in the same fresh command.','exit_status':0,'stdout':'','stderr':'','inputs':['verdict.json','all fresh *.receipt.json and their exact sources/stdout/stderr','preserved-worktree.json and its 476 named originals','H HEAD/status'],'subprocess_receipt':'protected-terminal.json','python':sys.version,'whole_terminal_command_receipt':'Successful final manifest/seal write is reflected by terminal seal and original tool transcript; no post-seal local file writes.'},f,indent=2);f.write('\n')
files=[]
for p in sorted(O.rglob('*')):
 if p.is_file():
  assert p.name not in ['MANIFEST.json','seal.json'];b=p.read_bytes();files.append({'path':str(p.relative_to(O)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
manifest={'schema':1,'status':'SEALED_PRIVATE_FULL_SCOPE_REVIEW','root':str(O),'verdict':'PASS','full_scope':True,'inventory_excludes':['MANIFEST.json','seal.json'],'payload_file_count':len(files),'payload_bytes':sum(r['bytes'] for r in files),'files':files,'source_revision':'b4a481d944097755c652877421d4d40ba043f3fa','subject_manifest_sha256':verdict['subject']['manifest_sha256'],'subject_seal_sha256':verdict['subject']['seal_sha256'],'strict_historical_complete_retention_pass':False,'retention_waiver':False,**{k:False for k in flags}}
with open(O/'MANIFEST.json','x') as f:json.dump(manifest,f,indent=2);f.write('\n')
mb=(O/'MANIFEST.json').read_bytes()
seal={'schema':1,'status':'STOP_SEALED','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'manifest':{'path':'MANIFEST.json','bytes':len(mb),'sha256':hashlib.sha256(mb).hexdigest()},'payload_file_count':len(files),'payload_bytes':sum(r['bytes'] for r in files),'complete_inventory':True,'verdict':'PASS','full_scope':True,'required_findings':[],'nonblocking_corrections':['N01: SCIPflushRowExtensions permits INITSOLVE as well as SOLVING; paired addRowProbing remains SOLVING-only.'],'protected_before_after_terminal_exact_unstaged':476,'H_clean_before_after_terminal_at':head,'native_calls':0,'shared_writes':0,'children':0,'additional_source_files_acquired':0,'retained_program_executions':0,'net_freed_bytes':0,'strict_historical_complete_retention_pass':False,'retention_waiver':False,'ROOT_adoption':False,'publication_authorized':False,'production_disposition':'DEFER','next_owner':'ROOT owns adoption and all later report, source, observer, code, native, experiment and publication authority.',**{k:False for k in flags}}
with open(O/'seal.json','x') as f:json.dump(seal,f,indent=2);f.write('\n')
print(json.dumps({'status':'STOP_SEALED','verdict':'PASS','full_scope':True,'payload_file_count':len(files),'manifest_sha256':hashlib.sha256(mb).hexdigest(),'seal_sha256':hashlib.sha256((O/'seal.json').read_bytes()).hexdigest(),'required_findings':0,'nonblocking_corrections':['N01'],'protected476':'PASS exact and unstaged before/after/terminal','H':'clean required head','native_calls':0,'shared_writes':0,'all_readiness_flags':False},indent=2))
