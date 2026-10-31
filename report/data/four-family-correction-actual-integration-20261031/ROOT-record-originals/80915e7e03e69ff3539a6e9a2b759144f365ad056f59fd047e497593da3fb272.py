"""New read-only hash/index/object guard; invokes no Git command."""
from pathlib import Path
import hashlib,json,stat,struct,zlib
O=Path(__file__).resolve().parent;B=O.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
G=Path((R/'.git').read_text().strip().removeprefix('gitdir: '));common=(G/(G/'commondir').read_text().strip()).resolve()
hb=(G/'HEAD').read_text().strip();head=(common/hb.removeprefix('ref: ')).read_text().strip() if hb.startswith('ref: ') else hb
def obj(sha):
 b=zlib.decompress((common/'objects'/sha[:2]/sha[2:]).read_bytes());return b.split(b'\0',1)[1]
tree=obj(head).split(b'\n',1)[0].split()[1].decode()
cache={}
def entries(sha):
 if sha not in cache:
  data=obj(sha);d={};pos=0
  while pos<len(data):
   nul=data.index(b'\0',pos);mode,name=data[pos:nul].split(b' ',1);d[name.decode()]=(mode.decode(),data[nul+1:nul+21].hex());pos=nul+21
  cache[sha]=d
 return cache[sha]
def leaf(rel):
 sha=tree
 for part in Path(rel).parts:mode,sha=entries(sha)[part]
 return mode,sha
index=(G/'index').read_bytes();magic,version,count=struct.unpack('!4sII',index[:12]);assert magic==b'DIRC' and version==2
pos=12;stage={}
for _ in range(count):
 start=pos;fields=struct.unpack('!10I20sH',index[pos:pos+62]);flags=fields[-1];pos+=62;end=index.index(b'\0',pos);name=index[pos:end].decode();pos=start+((end-start+1+7)//8)*8
 stage[name]=(fields[6],fields[10].hex(),(flags>>12)&3)
protected=json.loads((B/'preserved-worktree.json').read_bytes());assert len(protected['files'])==476
rows=[]
for rel,sha in protected['files'].items():
 p=R/rel;b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==sha,rel
 mode,hs=leaf(rel);assert rel in stage and stage[rel][1]==hs and stage[rel][2]==0,rel
 assert stage[rel][0]==int(mode,8),rel
 rows.append({'path':rel,'sha256':sha,'exact':True,'index_equals_HEAD_UNSTAGED':True})
out={'head':head,'protected':476,'protected_exact_UNSTAGED':True,'checks':rows,'no_git_command_or_mutation':True,'unrelated_ROOT_updates_allowed':True}
dest=O/'validation';dest.mkdir(exist_ok=True);n=len(list(dest.glob('protected-guard-*.json')));(dest/f'protected-guard-{n}.json').write_text(json.dumps(out,indent=2)+'\n')
print('476 protected originals exact and UNSTAGED; current context',head)
