from pathlib import Path
import os,json,hashlib,stat,struct,zlib,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=B/'report-final-three-jc10-dc05-dc09-proposal-20261031'
def sha(x):return hashlib.sha256(x).hexdigest()
def put(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2,ensure_ascii=False)+'\n')
def hashfile(p):return sha(p.read_bytes())
expected={'remote-publication.json':'7b7ba59a02627170f7b2bd8f50a667c6601a18855d14864bb3e185a1724d5333','TASK.md':'b265094083b32156d56e7662f42ec9a24d96d75b98896567eac0f95bc77572f8','root-integration.json':'6c9b2779db716d8456d3b4b60ba5106cc7c83fc6ee3799d52f257fffb6cde9d6','work-remaining.json':'2459d564a9532890fcca6f23b3d7af21c9c07557fd71d2e102709da2cbdb1f34','main.pdf':'cb5a3ec36a9dcd3fe5d99d34268d8831e43c853cfe605b1fb37ca6e9808211a5'}
D=R/'report/data/four-family-correction-actual-integration-20261031'
files=[B/'four-family-correction-publication-20261031/remote-publication.json',B/'final-three-report-task-20261031/TASK.md',D/'root-integration.json',D/'work-remaining.json',R/'report/main.pdf']
for p in files:assert hashfile(p)==expected[p.name],p
G=Path((R/'.git').read_text().strip().split(': ',1)[1]); C=(G/(G/'commondir').read_text().strip()).resolve()
ref=(G/'HEAD').read_text().strip()[5:];head=(C/ref).read_text().strip();assert head=='da4bda3c1621c1fbb9724018f53f392b81df1712'
# Read loose Git objects only as immutable data; no Git executable or mutation.
object_reads={}
pack_indices=[]
for ip in sorted((C/'objects/pack').glob('*.idx')):
 d=ip.read_bytes();assert d[:8]==b'\xfftOc'+struct.pack('>I',2)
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
  data=zlib.decompress(p.read_bytes());kind,rest=data.split(b' ',1);size,body=rest.split(b'\0',1);assert len(body)==int(size)
  object_reads[str(p)]=hashfile(p)
 else:
  path,offset=packed_location(oid);kind,body=unpack_at(path,offset)
  object_reads['packed:'+oid]={'pack':path.name,'offset':offset,'kind':kind.decode(),'body_sha256':sha(body)}
 data=kind+b' '+str(len(body)).encode()+b'\0'+body
 assert hashlib.sha1(data).hexdigest()==oid
 return kind,body
kind,commit=obj(head);assert kind==b'commit';root=commit.splitlines()[0].split()[1].decode()
cache={}
def tree(oid):
 if oid in cache:return cache[oid]
 kind,data=obj(oid);assert kind==b'tree';out={};i=0
 while i<len(data):
  sp=data.index(b' ',i);zero=data.index(b'\0',sp);out[data[sp+1:zero].decode()]=(data[i:sp].decode(),data[zero+1:zero+21].hex());i=zero+21
 cache[oid]=out;return out
def at(path):
 oid=root
 for part in path.split('/'):
  entry=tree(oid).get(part)
  if entry is None:return None
  mode,oid=entry
 return mode,oid
idx=(G/'index').read_bytes();assert idx[:4]==b'DIRC';version,n=struct.unpack('>II',idx[4:12]);assert version in (2,3);i=12;indexed={}
for _ in range(n):
 start=i;mode=struct.unpack('>I',idx[i+24:i+28])[0];oid=idx[i+40:i+60].hex();flags=struct.unpack('>H',idx[i+60:i+62])[0];i+=62
 if version==3 and flags&0x4000:i+=2
 end=idx.index(b'\0',i);name=idx[i:end].decode();i=start+((end+1-start+7)//8)*8;indexed[name]=(mode,oid,(flags>>12)&3)
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];assert len(prot)==476
for name,h in prot.items():
 assert hashfile(R/name)==h,name
 ent=indexed.get(name);native=at(name)
 if ent is None:assert native is None,name
 else:assert ent[2]==0 and native and int(native[0],8)==ent[0] and native[1]==ent[1],name
bindpath=B/'four-family-correction-locator-delta-20261031/actual-input-binding.json';binding=json.loads(bindpath.read_text());gate=json.loads((D/'root-integration.json').read_text());work=json.loads((D/'work-remaining.json').read_text())
assert hashfile(bindpath)==gate['actual_input_binding_sha256']
for name,x in binding['source_inputs'].items():
 p=R/name;assert p.stat().st_size==x['bytes'] and hashfile(p)==x['sha256'],name
assert gate['SCIP_comparison']['official_DATA_accepted'] is False and gate['both_feature_comparison_holds_remain']
assert work['counts']['completed_report_theory_packets']==42
preflight={'status':'PASS','recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'HEAD':head,'bindings':{str(p):hashfile(p) for p in files},'actual_source_binding_sha256':hashfile(bindpath),'verified_source_inputs':len(binding['source_inputs']),'protected_exact_UNSTAGED':476,'protected_indexed_unchanged_from_HEAD':sum(p in indexed for p in prot),'protected_untracked':sum(p not in indexed for p in prot),'index_sha256':sha(idx),'Git_commands':0,'Git_objects_read_as_data':object_reads,'SCIP_official_DATA_accepted':False,'ROOT_outcome_judgment_pending':True,'baseline_transition_approved':False,'both_feature_holds_remain':True}
put(O/'controls/preflight.json',preflight)
# Complete packets/intakes and original tasks, plus exact current source/PDF and controls.
roots={}
for family,name in [('jc10','selected-conic-common-law-hulls'),('dc05','certified-local-response-tables'),('dc09','fixed-charge-flow-approximation-compiler')]:
 roots['packet-'+family]=(B/'theory'/name,None)
 roots['intake-'+family]=(B/(family+'-root-intake-20261031')/'independent',None)
rootaccept=json.loads((B/'four-family-correction-publication-20261031/ROOT-final-three-intake.json').read_text())
for f in ['jc10','dc05','dc09']:assert hashfile(roots['intake-'+f][0]/'output-manifest.json')==rootaccept['families'][f]['manifest_sha256']
# Verify original existing manifest subjects without executing any saved program.
manifestchecks=[]
for key,filename in [('packet-jc10','MANIFEST.json'),('packet-dc05','content-manifest.json'),('packet-dc05','seal.json'),('packet-dc09','manifest.json')]:
 p=roots[key][0];z=json.loads((p/filename).read_text());members=z.get('files',z.get('members'))
 if members is None:
  manifestchecks.append({'root':key,'manifest':filename,'sha256':hashfile(p/filename),'verified':'bound by authenticated intake; schema retained'});continue
 items=members.items() if isinstance(members,dict) else [(x['path'],x) for x in members]
 count=0
 for name,x in items:
  q=p/name
  if isinstance(x,str):assert hashfile(q)==x
  else:
   if 'sha256' in x:assert hashfile(q)==x['sha256'],q
   if 'bytes' in x:assert q.stat().st_size==x['bytes'],q
  count+=1
 manifestchecks.append({'root':key,'manifest':filename,'sha256':hashfile(p/filename),'verified_members':count})
put(O/'validation/existing-manifest-checks.json',manifestchecks)
taskpaths=[B/'final-three-report-task-20261031/TASK.md',B/'preserved-worktree.json']
taskpaths += [B/'parallel-theory-next-20261031'/(f+'-TASK.md') for f in ['JC10','DC05','DC09']]
taskpaths += [B/'four-family-correction-intake-tasks-20261031'/(f+'-TASK.md') for f in ['jc10','dc05','dc09']]
taskpaths += [B/'four-family-correction-publication-20261031'/n for n in ['remote-publication.json','ROOT-final-three-intake.json','next-private-work-bindings.json','ROOT-review-acceptance.json','ROOT-preflight-acceptance.json','final-inputs.json']]
taskpaths += [bindpath]
roots['task-and-ROOT-controls']=(B,[p.relative_to(B) for p in taskpaths])
roots['current-report']=(R,[Path(p) for p in binding['source_inputs']]+[Path('report/main.pdf'),Path('report/data/four-family-correction-actual-integration-20261031/root-integration.json'),Path('report/data/four-family-correction-actual-integration-20261031/work-remaining.json')])
# Include protected originals as data, without claiming full unrelated current report custody.
roots['protected-originals']=(R,[Path(p) for p in prot])
entries=[];aliases={};objectset={};limit=16*1024*1024
for key,(base,selected) in roots.items():
 chosen={Path('.')}
 if selected is None:
  for path,dirs,fs in os.walk(base,followlinks=False):
   for n in dirs+fs:chosen.add((Path(path)/n).relative_to(base))
 else:
  for rel in selected:
   chosen.add(rel);chosen.update(rel.parents)
 for rel in sorted(chosen,key=str):
  p=base/rel;s=p.lstat();e={'root':key,'path':str(rel),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns}
  if stat.S_ISDIR(s.st_mode):e['type']='directory'
  elif stat.S_ISLNK(s.st_mode):e.update(type='symlink',target=os.readlink(p))
  elif stat.S_ISREG(s.st_mode):
   data=p.read_bytes();h=sha(data);parts=[]
   for off in range(0,len(data),limit):
    part=data[off:off+limit];ph=sha(part);loc='objects/'+ph[:2]+'/'+ph+'.part';dst=O/'custody'/loc
    if not dst.exists():dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(part)
    parts.append({'offset':off,'bytes':len(part),'sha256':ph,'locator':loc})
   e.update(type='file',bytes=len(data),sha256=h,parts=parts)
   aliases.setdefault((s.st_dev,s.st_ino),[]).append((key,str(rel)))
  else:raise AssertionError(('unsupported physical type',p))
  entries.append(e)
known=[v for v in aliases.values() if len(v)>1]
inventory={'schema':1,'roots':{k:{'original_path':str(v[0]),'selection':'complete recursive surviving tree' if v[1] is None else 'exact selected inputs and all parent directory metadata'} for k,v in roots.items()},'entries':entries,'known_hardlink_alias_groups':[{'id':'alias-'+str(i+1),'members':[{'root':r,'path':p} for r,p in v]} for i,v in enumerate(known)],'fields_not_promised':['uid','gid','ACL','original inode','unknown aliases','atime','ctime'],'saved_content_execution_or_import':False,'part_limit_bytes':limit,'missing_historical_originals_authenticated':False}
put(O/'custody/index.json',inventory)
# Exact body extraction, invertible envelopes, no source-token transformations.
body_specs={'jc10':(0,31817,'846dd563daa7de00906612c2b768d39de7bfd77b92a607dbe404f1fe10021d49'),'dc05':(1980,45431,'2aa82d12c780f6f16c77636c3c0ba65be24b54ff6d8d4fc42980769baf9b717b'),'dc09':(522,42512,'fce2e6e81e47bc568746a1355a079693d09edf3070c51670d197b52ab862b396')}
body_meta={}
for f,(start,end,h) in body_specs.items():
 raw=(roots['packet-'+f][0]/'report-ready.tex').read_bytes();body=raw[start:end];assert sha(body)==h
 (O/'proposal/report/chapters/evidence'/(f+'-complete-body.tex')).write_bytes(body)
 env=O/'proposal/report/data/final-three-jc10-dc05-dc09-20261031'/f;env.mkdir()
 for n,data in [('article-prefix.tex',raw[:start]),('article-suffix.tex',raw[end:])]: (env/n).write_bytes(data)
 assert raw[:start]+body+raw[end:]==raw
 body_meta[f]={'original_sha256':sha(raw),'original_bytes':len(raw),'start':start,'end':end,'body_bytes':len(body),'body_sha256':h,'prefix_bytes':start,'prefix_sha256':sha(raw[:start]),'suffix_bytes':len(raw)-end,'suffix_sha256':sha(raw[end:]),'unchanged':True}
put(O/'controls/body-bindings.json',body_meta)
print(json.dumps({'preflight':'PASS','HEAD':head,'source_inputs':len(binding['source_inputs']),'protected_exact_UNSTAGED':476,'custody_entries':len(entries),'regular_files':sum(e['type']=='file' for e in entries),'unique_parts':len(list((O/'custody/objects').rglob('*.part'))),'body_bindings':body_meta}))
