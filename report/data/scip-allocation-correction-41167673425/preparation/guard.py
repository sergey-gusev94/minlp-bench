"""New read-only hash/index/object guard; invokes no Git command."""
from pathlib import Path
import hashlib,json,stat,struct,zlib
O=Path(__file__).resolve().parent;B=O.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
G=Path((R/'.git').read_text().strip().removeprefix('gitdir: '));common=(G/(G/'commondir').read_text().strip()).resolve()
hb=(G/'HEAD').read_text().strip();head=(common/hb.removeprefix('ref: ')).read_text().strip() if hb.startswith('ref: ') else hb
packs=[];object_cache={};offset_cache={}
for idx in sorted((common/'objects/pack').glob('*.idx')):
 data=idx.read_bytes();assert data[:8]==b'\xfftOc\0\0\0\2'
 n=struct.unpack('!I',data[8+255*4:8+256*4])[0];names=data[1032:1032+20*n];base=1032+24*n
 offsets=struct.unpack('!'+str(n)+'I',data[base:base+4*n]);large=base+4*n;mapping={}
 for k,offset in enumerate(offsets):
  if offset&0x80000000:offset=struct.unpack('!Q',data[large+8*(offset&0x7fffffff):large+8*(offset&0x7fffffff)+8])[0]
  mapping[names[k*20:k*20+20].hex()]=offset
 packs.append((idx.with_suffix('.pack'),mapping))
def delta(base,d):
 def vint(pos):
  out=0;shift=0
  while True:
   b=d[pos];pos+=1;out|=(b&127)<<shift
   if not b&128:return out,pos
   shift+=7
 old,pos=vint(0);size,pos=vint(pos);assert old==len(base);out=bytearray()
 while pos<len(d):
  op=d[pos];pos+=1
  if op&128:
   off=0;length=0
   for j in range(4):
    if op&(1<<j):off|=d[pos]<<(8*j);pos+=1
   for j in range(3):
    if op&(16<<j):length|=d[pos]<<(8*j);pos+=1
   length=length or 65536;out.extend(base[off:off+length])
  else:assert op;out.extend(d[pos:pos+op]);pos+=op
 assert len(out)==size;return bytes(out)
def packed(path,offset):
 key=(path,offset)
 if key in offset_cache:return offset_cache[key]
 with path.open('rb') as f:
  f.seek(offset);b=f.read(1)[0];kind=(b>>4)&7;size=b&15;shift=4
  while b&128:b=f.read(1)[0];size|=(b&127)<<shift;shift+=7
  base=None
  if kind==6:
   b=f.read(1)[0];distance=b&127
   while b&128:b=f.read(1)[0];distance=((distance+1)<<7)+(b&127)
   base=packed(path,offset-distance)
  elif kind==7:base=obj(f.read(20).hex())
  dec=zlib.decompressobj();blocks=[]
  while not dec.eof:blocks.append(dec.decompress(f.read(65536)))
 data=b''.join(blocks);assert len(data)==size
 if base is not None:data=delta(base,data)
 offset_cache[key]=data;return data
def obj(sha):
 if sha in object_cache:return object_cache[sha]
 p=common/'objects'/sha[:2]/sha[2:]
 if p.exists():data=zlib.decompress(p.read_bytes()).split(b'\0',1)[1]
 else:
  for path,m in packs:
   if sha in m:data=packed(path,m[sha]);break
  else:raise KeyError('object absent: '+sha)
 object_cache[sha]=data;return data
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
 try:mode,hs=leaf(rel)
 except KeyError:mode=None;hs=None
 if hs is None:assert rel not in stage,rel
 else:
  assert rel in stage and stage[rel][1]==hs and stage[rel][2]==0,rel
  assert stage[rel][0]==int(mode,8),rel
 rows.append({'path':rel,'sha256':sha,'exact':True,'index_equals_HEAD_UNSTAGED':True,'untracked_in_HEAD_and_index':hs is None})
out={'head':head,'protected':476,'protected_exact_UNSTAGED':True,'checks':rows,'no_git_command_or_mutation':True,'unrelated_ROOT_updates_allowed':True}
dest=O/'validation';dest.mkdir(exist_ok=True);n=len(list(dest.glob('protected-guard-*.json')));(dest/f'protected-guard-{n}.json').write_text(json.dumps(out,indent=2)+'\n')
print('476 protected originals exact and UNSTAGED; current context',head)
