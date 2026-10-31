from pathlib import Path
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-final-three-jc10-dc05-dc09-proposal-20261031')
p=O/'scripts/prepare.py';s=p.read_text();(O/'history/prepare-v1.py').write_text(s)
for n in ['stdout','stderr']:(O/'validation'/('prepare.'+n)).rename(O/'history'/('prepare-v1.'+n))
a=s.index('def obj(oid):');b=s.index('kind,commit=obj(head)')
replacement='''pack_indices=[]
for ip in sorted((C/'objects/pack').glob('*.idx')):
 d=ip.read_bytes();assert d[:8]==b'\\xfftOc'+struct.pack('>I',2)
 n=struct.unpack('>I',d[8+255*4:8+256*4])[0]
 pack_indices.append((ip,d,n))
def packed_location(oid):
 target=bytes.fromhex(oid)
 for ip,d,n in pack_indices:
  lo=0;hi=n
  while lo<hi:
   mid=(lo+hi)//2;cur=d[1032+20*mid:1032+20*(mid+1)]
   if cur<target:lo=mid+1
   else:hi=mid
  if lo<n and d[1032+20*lo:1032+20*(lo+1)]==target:
   pos=1032+24*n+4*lo;off=struct.unpack('>I',d[pos:pos+4])[0]
   if off&0x80000000:off=struct.unpack('>Q',d[1032+28*n+8*(off&0x7fffffff):1032+28*n+8*(off&0x7fffffff)+8])[0]
   return ip.with_suffix('.pack'),off
 raise KeyError(oid)
def vint(data,i):
 v=0;shift=0
 while True:
  x=data[i];i+=1;v|=(x&127)<<shift
  if x<128:return v,i
  shift+=7
def delta(base,d):
 n,i=vint(d,0);assert n==len(base);size,i=vint(d,i);out=bytearray()
 while i<len(d):
  op=d[i];i+=1
  if op&128:
   off=0;count=0
   for k in range(4):
    if op&(1<<k):off|=d[i]<<(8*k);i+=1
   for k in range(3):
    if op&(1<<(4+k)):count|=d[i]<<(8*k);i+=1
   if count==0:count=65536
   assert off+count<=len(base);out.extend(base[off:off+count])
  else:assert op;out.extend(d[i:i+op]);i+=op
 assert len(out)==size;return bytes(out)
def unpack_at(path,off):
 with path.open('rb') as f:
  f.seek(off);x=f.read(1)[0];typ=(x>>4)&7;size=x&15;shift=4
  while x&128:x=f.read(1)[0];size|=(x&127)<<shift;shift+=7
  baseref=None;baseoff=None
  if typ==6:
   x=f.read(1)[0];distance=x&127
   while x&128:x=f.read(1)[0];distance=((distance+1)<<7)|(x&127)
   baseoff=off-distance
  elif typ==7:baseref=f.read(20).hex()
  decoder=zlib.decompressobj();buf=[]
  while not decoder.eof:
   chunk=f.read(65536);assert chunk;buf.append(decoder.decompress(chunk))
  data=b''.join(buf);assert len(data)==size
 if typ in (6,7):
  kind,base=unpack_at(path,baseoff) if typ==6 else obj(baseref)
  return kind,delta(base,data)
 return {1:b'commit',2:b'tree',3:b'blob',4:b'tag'}[typ],data
def obj(oid):
 p=C/'objects'/oid[:2]/oid[2:]
 if p.exists():
  data=zlib.decompress(p.read_bytes());kind,rest=data.split(b' ',1);size,body=rest.split(b'\\0',1);assert len(body)==int(size)
  object_reads[str(p)]=hashfile(p)
 else:
  path,offset=packed_location(oid);kind,body=unpack_at(path,offset)
  object_reads['packed:'+oid]={'pack':path.name,'offset':offset,'kind':kind.decode(),'body_sha256':sha(body)}
 data=kind+b' '+str(len(body)).encode()+b'\\0'+body
 assert hashlib.sha1(data).hexdigest()==oid
 return kind,body
'''
s=s[:a]+replacement+s[b:];p.write_text(s)
