#!/usr/bin/env python3
"""Fresh bounded custody and immutable-source reader; no solver/checker logic."""
import hashlib, json, os, re, subprocess, sys, traceback
from pathlib import Path
OUT=Path(__file__).resolve().parent
BASE=OUT.parent
AUTHOR=BASE.parent/'ROOT-two-independent-source-theory-tasks-20261101/bt11-current-bound-filter-authority'
ENV={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
ENV['GIT_OPTIONAL_LOCKS']='0'
REV='b4a481d944097755c652877421d4d40ba043f3fa'
SOURCE=Path('/home/sgusev/repo/scip-dev')
def digest(b): return hashlib.sha256(b).hexdigest()
def binding(p):
 p=Path(p); b=p.read_bytes(); return {'path':str(p),'bytes':len(b),'sha256':digest(b)}
def write(name,d): (OUT/name).write_text(json.dumps(d,indent=2)+'\n')
commands=[]
def git(root,*args):
 argv=['git','-C',str(root),*args]; r=subprocess.run(argv,env=ENV,capture_output=True)
 commands.append({'argv':argv,'returncode':r.returncode,'stdout_bytes':len(r.stdout),'stdout_sha256':digest(r.stdout),'stderr':r.stderr.decode()})
 if r.returncode: raise RuntimeError(commands[-1])
 return r.stdout
def protect():
 p=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'); d=json.loads(p.read_text()); root=Path(d['root'])
 staged=git(root,'diff','--cached','--name-only','-z').decode().split('\0')
 rows=[]
 for name,h in d['files'].items():
  x=binding(root/name); x.update(expected_sha256=h,exact=x['sha256']==h,staged=name in staged); rows.append(x)
 head=git('/home/sgusev/repo/minlp-bench','rev-parse','HEAD').decode().strip()
 status=git('/home/sgusev/repo/minlp-bench','status','--porcelain=v1','--untracked-files=all').decode()
 return {'manifest':binding(p),'protected':rows,'count':len(rows),'H_head':head,'H_status':status,'unprotected_R_status':'excluded; not an input','passed':len(rows)==476 and all(x['exact'] and not x['staged'] for x in rows) and head=='255831890a6a446257916e8f9e2df039976a9456' and status==''}
def auth():
 expected={'MANIFEST.json':'0d6e13d35e5745dd2dc58536c439e294f9b3cbac8426353adc31dde4263d20b2','seal.json':'ea3758c21bf687172d6cc834fe185d135f674b22a5c4120bd90f48d68ddd8d54'}
 result={'top':[],'payloads':{},'external':[],'sources':[]}
 for name,h in expected.items():
  x=binding(AUTHOR/name); x['exact']=x['sha256']==h; result['top'].append(x); assert x['exact']
  d=json.loads((AUTHOR/name).read_text()); rows=[]
  for entry in d['files']:
   x=binding(AUTHOR/entry['path']); x['exact']=x['sha256']==entry['sha256'] and x['bytes']==entry['bytes']; rows.append(x); assert x['exact']
  result['payloads'][name]=rows
 refs={}
 for name,key in [('input-source-bindings-v1.json','bindings'),('recovery-verification-v1.json','external_complete_bindings_rechecked'),('instruction-bindings-v1.json','bindings'),('intake-v1.json','bindings')]:
  for e in json.loads((AUTHOR/name).read_text())[key]:
   ref=e.get('expected',e); path=e['path']; sha=ref.get('sha256',e.get('expected_sha256',e.get('sha256'))); refs[path]=(sha,e.get('bytes'))
 for path,(sha,size) in sorted(refs.items()):
  x=binding(path); x['exact']=x['sha256']==sha and (size is None or x['bytes']==size); result['external'].append(x); assert x['exact']
 inp=json.loads((AUTHOR/'input-source-bindings-v1.json').read_text())
 for e in inp['sources']:
  raw=git(SOURCE,'cat-file','blob',REV+':'+e['source_path']); blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
  x={'source_path':e['source_path'],'revision':REV,'blob':blob,'bytes':len(raw),'sha256':digest(raw)}; x['exact']=blob==e['blob'] and x['sha256']==e['sha256'] and len(raw)==e['bytes']; assert x['exact']; result['sources'].append(x)
 for path,sha in [(OUT/'TASK.md','f9923be26ff0a94e36f76363ce87ee00afc7e17bede828553b3078ed87cbc683'),(BASE/'REVIEW-COMMON.md','313fcf7139cff422a2e79197dbf9a00fdbf60327e3a69344670d66384dd69e80'),(BASE/'ROOT-intake.json','cc3cd9606f229663c41e48bdfbf4f781bbb3b9a107e820e6eea8fddfc603ba0a'),(BASE/'ROOT-obbt-selected-owner-excerpt.txt','32ec307e3a3fcb18cd8fbdf1a0c52c10eef187c0d68b7d544471612efa075fb9')]:
  x=binding(path); x['exact']=x['sha256']==sha; result['top'].append(x); assert x['exact']
 result['direct_indexed_files']=len(inp['bindings']); result['passed']=True
 return result
mode=sys.argv[1]; tag=sys.argv[2]; receipt={'program':binding(__file__),'python':sys.version,'argv':sys.argv,'git_environment':'all inherited GIT_* stripped; GIT_OPTIONAL_LOCKS=0','commands':commands}
try:
 if mode=='protect': receipt['result']=protect()
 elif mode=='auth': receipt['result']=auth()
 elif mode=='source':
  file=sys.argv[3]; assert file in ['prop_obbt.c','scip_lp.c','lp.c','var.c']; raw=git(SOURCE,'cat-file','blob',REV+':src/scip/'+file); lines=raw.decode().splitlines(); output=[]
  for spec in sys.argv[4:]:
   if re.fullmatch(r'\d+-\d+',spec):
    a,b=map(int,spec.split('-')); output.extend(f'{i}: {lines[i-1]}' for i in range(a,b+1))
   else:
    rx=re.compile(spec); output.extend(f'{i}: {line}' for i,line in enumerate(lines,1) if rx.search(line))
  text='\n'.join(output)+'\n'; (OUT/(tag+'.stdout.txt')).write_text(text); receipt['result']={'source_path':'src/scip/'+file,'revision':REV,'complete_bytes':len(raw),'complete_sha256':digest(raw),'selections':sys.argv[4:],'stdout':binding(OUT/(tag+'.stdout.txt'))}; print(text,end='')
 else: raise ValueError(mode)
 receipt['status']=0
except Exception:
 receipt['status']=1; receipt['failure']=traceback.format_exc(); print(receipt['failure'])
write(tag+'.receipt.json',receipt)
if mode!='source': print(json.dumps({'status':receipt['status'],'receipt':str(OUT/(tag+'.receipt.json')),'passed':receipt.get('result',{}).get('passed')}))
sys.exit(receipt['status'])
