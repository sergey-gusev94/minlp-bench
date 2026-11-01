import sys, os, json, hashlib, subprocess
from pathlib import Path
OUT=Path(__file__).resolve().parent
AUTHOR=OUT.parent.parent/'ROOT-two-independent-source-theory-tasks-20261101'/'dc07-scflp-affine-residual-tensor'
ENV={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; ENV['GIT_OPTIONAL_LOCKS']='0'
def git(root,*args):
    p=subprocess.run(['git','-C',str(root),*args],env=ENV,capture_output=True,check=True)
    return p.stdout

def identity(path):
    b=Path(path).read_bytes(); return {'path':str(path),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def guard():
    p=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
    d=json.loads(p.read_bytes()); root=Path(d['root']); rows=[]
    staged=git(root,'diff','--cached','--name-only','-z').decode().split('\0')
    for rel,h in d['files'].items():
        r=identity(root/rel); r.update(expected_sha256=h,hash_matches=r['sha256']==h,staged=rel in staged); rows.append(r)
    hroot='/home/sgusev/repo/minlp-bench'; head=git(hroot,'rev-parse','HEAD').decode().strip(); status=git(hroot,'status','--porcelain=v1','--untracked-files=all').decode()
    result={'version':sys.version,'phase':sys.argv[1],'protected_manifest':identity(p),'protected_count':len(rows),'protected':rows,'H':{'path':hroot,'head':head,'status':status},'git_environment':'all inherited GIT_* removed; GIT_OPTIONAL_LOCKS=0','global_R_immutability_claimed':False}
    result['pass']=len(rows)==476 and all(r['hash_matches'] and not r['staged'] for r in rows) and head=='255831890a6a446257916e8f9e2df039976a9456' and not status
    print(json.dumps(result,indent=2)); assert result['pass']
def auth():
    m=json.loads((AUTHOR/'MANIFEST.json').read_bytes()); print('MANIFEST keys',list(m))
    rows=[]
    for r in m['files']:
        got=identity(AUTHOR/r['path']); assert all(got[k]==r[k] for k in ('bytes','sha256')); rows.append(got)
    expected={r['path'] for r in m['files']}|{'MANIFEST.json','seal.json'}
    assert {p.name for p in AUTHOR.iterdir() if p.is_file()}==expected
    ext=m.get('external_references',m.get('external_files'))
    print('EXTERNAL field', type(ext).__name__)
    if ext is None: print(json.dumps({k:v for k,v in m.items() if k!='files'},indent=2)); return
    er=[]
    for r in ext:
        got=identity(r['path']); assert all(got[k]==r[k] for k in ('bytes','sha256')); er.append(got)
    sources=m.get('immutable_source_objects',m.get('source_objects'))
    print('SOURCE field',type(sources).__name__)
    result={'version':sys.version,'author_manifest':identity(AUTHOR/'MANIFEST.json'),'author_seal':identity(AUTHOR/'seal.json'),'payload':rows,'external':er,'source_records':sources,'remaining_metadata':{k:v for k,v in m.items() if k not in ('files','external_references','external_files','immutable_source_objects','source_objects')}}
    with (OUT/'authenticated-inputs-v1.json').open('x') as f: json.dump(result,f,indent=2); f.write('\n')
    print(json.dumps({'payload_count':len(rows),'external_count':len(er),'source_records':sources,'remaining_metadata':result['remaining_metadata']},indent=2))
if sys.argv[1] in ('before','after'): guard()
elif sys.argv[1]=='auth': auth()
else: raise ValueError(sys.argv)
