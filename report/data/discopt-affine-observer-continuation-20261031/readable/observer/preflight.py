import json,pathlib,hashlib,subprocess,os,datetime
B=pathlib.Path(__file__).resolve().parent
D=pathlib.Path('/home/sgusev/repo/discopt-dev')
P=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030')
def ref(p):
 p=pathlib.Path(p)
 if p.is_symlink():return {'link':os.readlink(p)}
 b=p.read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def cmd(*a):return subprocess.check_output(a,text=True)
def save(n,x):(B/n).write_text(json.dumps(x,indent=2)+'\n')
old=json.loads((P/'diagnostics/discopt-cheap-quadratic-native/before.json').read_text())
protected=json.loads((P/'preserved-worktree.json').read_text())
assert len(protected['files'])==476
for p,h in protected['files'].items():assert ref(pathlib.Path(protected['root'])/p)['sha256']==h,p
st=cmd('git','-C',protected['root'],'status','--porcelain=v1','--untracked-files=all')
status={s[3:]:s[:2] for s in st.splitlines()}
assert all(status.get(p) in (' M','??') for p in protected['files'])
assert cmd('git','-C',str(D),'rev-parse','HEAD').strip()=='90d0dd45e64262ca1977cc7a8eaf3004b34b5200'
assert not cmd('git','-C',str(D),'status','--porcelain')
paths=set(old['checkout'])|set(old['installed_python'])|set(old['extension'])
# Preserve all prior checkout files including ignored outputs, plus all dependency source bytes.
paths|={str(p) for p in D.rglob('*') if p.is_file() and '.git' not in p.parts}
cargo=pathlib.Path.home()/'.cargo'
paths|={str(p) for root in ('registry/src','git/checkouts','registry/cache') for p in (cargo/root).rglob('*') if p.is_file()}
save('custody-before.json',{'files':{p:ref(p) for p in sorted(paths)},'protected_root':protected['root'],'protected':{p:{**ref(pathlib.Path(protected['root'])/p),'status':status[p]} for p in protected['files']},'branch':cmd('git','-C',str(D),'branch','--show-current').strip(),'head':cmd('git','-C',str(D),'rev-parse','HEAD').strip(),'refs':cmd('git','-C',str(D),'show-ref'),'extension_link':old['extension_link'],'extension_link_record':ref(D/'python/discopt/_rust.abi3.so')})
# Authenticate all sealed predecessor bytes, no scientific program execution/import.
verification={}
for sub in ('diagnostics/discopt-cheap-quadratic-native','theory/native-cheap-quadratic-strengthening'):
 root=P/sub;target=json.loads((root/'review-target.json').read_text());files=target['files'];bad=[]
 for p,r in files.items():
  if ref(root/p)!=r:bad.append(p)
 assert not bad,bad
 verification[sub]={'target':ref(root/'review-target.json'),'files_verified':len(files),'completion':json.loads((root/'completion.json').read_text())}
save('antecedents.json',verification)
save('host.json',{'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'rustc':cmd('rustc','-vV'),'cargo':cmd('cargo','-vV'),'cc':cmd('cc','--version'),'ld':cmd('ld','--version'),'uname':cmd('uname','-a'),'cpu':pathlib.Path('/proc/cpuinfo').read_text(),'env':{k:v for k,v in os.environ.items() if k.startswith(('RUST','CARGO','CC','CFLAGS','LD','PYO3'))}})
print('custody and antecedents verified',len(paths))
