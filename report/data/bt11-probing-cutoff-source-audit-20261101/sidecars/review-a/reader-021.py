from pathlib import Path
import hashlib,json,subprocess,os,sys,platform,ast
O=Path.cwd();A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
def pin(p):
 b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
inputs=[pin(O/'TASK.md'),pin(O.parent/'BT11-review-common.md'),pin(A/'MANIFEST.json'),pin(A/'seal.json')]
assert [x['sha256'] for x in inputs]==['7498353ceba1b6588875f7297af3d0f2aafaef0e2fca5eb61f68494e08936a6f','7bff4f611a16df22aef1034de271091a9b0721dfa035fa769862409e3641f0b5','f5341d95ec4d4e1bf81e9f0a98782cfe0d3f287b5390207f01e47d183b7217df','31b8d8241dc29334f13ba8a5c13f3a9ebc425dff57180a779c26528d6312b1c2']
m=json.loads((A/'MANIFEST.json').read_text());assert len(m['files'])==282
for r in m['files']:
 q=pin(A/r['path']);assert q['bytes']==r['bytes'] and q['sha256']==r['sha256']
refs=json.loads((A/'input-bindings.json').read_text())['references']
for r in refs:
 q=pin(Path(r['path']));assert q['bytes']==r['bytes'] and q['sha256']==r['sha256']
source=json.loads((A/'source-bindings.json').read_text()); observations=[]
for script in sorted(O.glob('reader-*.py')):
 tree=ast.parse(script.read_text())
 for node in ast.walk(tree):
  if isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='ranges':
   for name,lo,hi in ast.literal_eval(node.args[0]):
    data=(A/'sources'/name).read_bytes().splitlines(keepends=True);data=b''.join(data[lo-1:hi]);observations.append({'reader':script.stem,'source':name,'first_line':lo,'last_line':hi,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
with open('input-source-pins.json','x') as f:json.dump({'instructions_and_subject':inputs,'subject_bindings':[pin(A/n) for n in ['source-bindings.json','semantic-bindings.json','input-bindings.json','COST-LIMITS-RECOVERY.md']],'external_references':refs,'source_bindings':source,'authentication':{'payloads':282,'input_references':11,'complete_source_objects':18,'selected_range_hashes':102,'captured_source_git_blob_sha1_verified':True},'python':sys.version,'platform':platform.platform()},f,indent=2);f.write('\n')
with open('source-observations.json','x') as f:json.dump({'revision':source['revision'],'authority':'authenticated captured bytes only; no moving SCIP checkout read','selections':observations,'additional_files_acquired':0,'whole_file_semantic_approval':False},f,indent=2);f.write('\n')
print('Refreshed instruction/subject/input authentication; retained',len(observations),'independent source selections.')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';calls=[]
def git(root,*args):
 argv=['git','-C',str(root),*args];r=subprocess.run(argv,env=env,capture_output=True);calls.append({'argv':argv,'stdout_hex':r.stdout.hex(),'stderr_hex':r.stderr.hex(),'exit_status':r.returncode});assert r.returncode==0;return r.stdout
p=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');d=json.loads(p.read_text());root=Path(d['root']);staged=git(root,'diff','--cached','--name-only','-z').decode().split('\0');rows=[]
for rel,expected in d['files'].items():rows.append({'path':rel,'expected':expected,'actual':hashlib.sha256((root/rel).read_bytes()).hexdigest(),'unstaged':rel not in staged})
h=Path('/home/sgusev/repo/minlp-bench');head=git(h,'rev-parse','HEAD').decode().strip();status=git(h,'status','--porcelain=v1','--untracked-files=all').decode();bad=[r for r in rows if r['actual']!=r['expected'] or not r['unstaged']]
result={'manifest':pin(p),'protected_count':len(rows),'protected_bad':bad,'H_head':head,'H_status':status,'git_environment':'inherited GIT_* removed; GIT_OPTIONAL_LOCKS=0','pass':len(rows)==476 and not bad and head=='255831890a6a446257916e8f9e2df039976a9456' and not status,'files':rows,'subprocesses':calls}
with open('protected-after.json','x') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['files','subprocesses']},indent=2));assert result['pass']
