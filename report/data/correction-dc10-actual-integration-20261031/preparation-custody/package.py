from pathlib import Path
import base64, datetime, gzip, hashlib, io, json, os, shutil, stat, subprocess, tarfile

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
O=B/'correction-dc10-preparation-custody-20261031'
ROOTS=[B/n for n in ['report-correction-progress-proposal-20261031','report-dc10-proposal-20261031','correction-progress-root-preflight-20261031','dc10-proposal-root-preflight-20261031']]
POLICY=B/'correction-dc10-integration-20261031/postimages/report/data/correction-dc10-actual-integration-20261031/local-heavy-captures.json'
LIMIT=32*1024*1024

def h(p):
    z=hashlib.sha256()
    with p.open('rb') as f:
        for a in iter(lambda:f.read(4*1024*1024),b''):z.update(a)
    return z.hexdigest()
def dump(n,v):
    p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
def attrs(p):
    try:names=os.listxattr(p,follow_symlinks=False)
    except OSError:names=[]
    return {n:base64.b64encode(os.getxattr(p,n,follow_symlinks=False)).decode() for n in sorted(names)}
def metadata(p):
    s=p.lstat()
    if stat.S_ISDIR(s.st_mode):kind='directory'
    elif stat.S_ISREG(s.st_mode):kind='file'
    elif stat.S_ISLNK(s.st_mode):kind='symlink'
    else:raise ValueError(('unsupported original kind',str(p),s.st_mode))
    v={'kind':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns,'xattrs':attrs(p)}
    if kind=='file':v.update(bytes=s.st_size,sha256=h(p))
    if kind=='symlink':v['link_target']=os.readlink(p)
    return v
def nodes(root):
    yield root
    for d,ds,fs in os.walk(root,followlinks=False):
        ds.sort();fs.sort()
        for n in ds:yield Path(d)/n
        for n in fs:yield Path(d)/n
def protected():
    a=json.loads((B/'preserved-worktree.json').read_text());r=Path(a['root'])
    staged=set(subprocess.check_output(['git','-C',str(r),'diff','--cached','--name-only','-z']).decode().split('\0'))
    for n,digest in a['files'].items():assert h(r/n)==digest and n not in staged,n
    return {'files':len(a['files']),'exact':True,'UNSTAGED':True,'authority_sha256':h(B/'preserved-worktree.json'),'check':'read-only git diff --cached --name-only -z; no Git mutation'}

class SplitWriter:
    def __init__(self):self.n=0;self.total=0;self.f=None;self.paths=[]
    def write(self,data):
        data=memoryview(data);length=len(data)
        while data:
            if self.f is None or self.f.tell()==LIMIT:
                if self.f:self.f.close()
                self.n+=1;p=O/'parts'/f'evidence.tar.gz.part-{self.n:04d}';p.parent.mkdir(exist_ok=True)
                self.f=p.open('wb');self.paths.append(p)
            count=min(len(data),LIMIT-self.f.tell());self.f.write(data[:count]);data=data[count:];self.total+=count
        return length
    def tell(self):return self.total
    def flush(self):
        if self.f:self.f.flush()
    def close(self):
        if self.f:self.f.close();self.f=None

class JoinReader:
    def __init__(self,paths):self.paths=iter(paths);self.f=None
    def read(self,n=-1):
        if n<0:return b''.join(iter(lambda:self.read(1024*1024),b''))
        out=[];remaining=n
        while remaining:
            if self.f is None:
                try:self.f=next(self.paths).open('rb')
                except StopIteration:break
            a=self.f.read(remaining)
            if not a:self.f.close();self.f=None;continue
            out.append(a);remaining-=len(a)
        return b''.join(out)
    def close(self):
        if self.f:self.f.close();self.f=None

assert not (O/'input-inventory.json').exists(),'Do not overwrite a custody attempt'
guard_entry=protected();dump('protected-entry.json',guard_entry)
policy=json.loads(POLICY.read_text());shutil.copy2(POLICY,O/'local-heavy-captures.original.json')
excluded={str(Path(x['retained_local_source']).resolve()):x for x in policy['retained_locally_not_in_Git']}
assert len(excluded)==16
print('Hashing explicit local-only captures as opaque bytes',flush=True)
for s,x in excluded.items():
    p=Path(s);assert p.is_file() and p.stat().st_size==x['bytes'] and h(p)==x['sha256'],s
inventory={};aliases={};first={};omissions=[];all_source={}
for root in ROOTS:
    for p in nodes(root):
        key=root.name+('/'+str(p.relative_to(root)) if p!=root else '')
        physical=str(p.resolve())
        if p.is_file() and not p.is_symlink() and physical in excluded:
            x=excluded[physical];omissions.append({'archive_path':key,'retained_local_source':str(p),'bytes':x['bytes'],'sha256':x['sha256'],'portable_in_Git':False});continue
        v=metadata(p);inventory[key]=v;all_source[key]=str(p)
        if v['kind']=='file':
            s=p.stat();inode=(s.st_dev,s.st_ino)
            if inode in first:aliases[key]=first[inode]
            else:first[inode]=key
dump('input-inventory.json',{'roots':[str(p) for p in ROOTS],'files_and_directories':inventory,'included_hardlink_aliases':aliases,'explicit_local_only_omissions_within_roots':omissions,'policy_sha256':h(POLICY),'not_in_Git':policy['limitations'],'metadata_scope':'Modes, uid/gid, exact nanosecond mtime, xattrs and included hardlink aliases; original atime/ctime/device/inode identity is not a restoration promise.'})
dump('local-archive-authentication.json',{'captures':list(excluded.values()),'all_16_opaque_byte_hashes_match':True,'policy_sha256':h(POLICY),'no_archive_expansion':True})
print('Included nodes',len(inventory),'omitted explicit physical archives',len(omissions),'aliases',len(aliases),flush=True)
writer=SplitWriter()
with gzip.GzipFile(filename='',fileobj=writer,mode='wb',mtime=0,compresslevel=6) as g:
    with tarfile.open(fileobj=g,mode='w|',format=tarfile.PAX_FORMAT) as t:
        for key,v in inventory.items():
            p=Path(all_source[key]);i=tarfile.TarInfo(key);i.mode=v['mode'];i.uid=v['uid'];i.gid=v['gid'];i.uname='';i.gname='';i.mtime=v['mtime_ns']//10**9
            i.pax_headers={'mtime':f"{v['mtime_ns']//10**9}.{v['mtime_ns']%10**9:09d}"}
            if v['kind']=='directory':i.type=tarfile.DIRTYPE;t.addfile(i)
            elif v['kind']=='symlink':i.type=tarfile.SYMTYPE;i.linkname=v['link_target'];t.addfile(i)
            elif key in aliases:i.type=tarfile.LNKTYPE;i.linkname=aliases[key];t.addfile(i)
            else:
                i.type=tarfile.REGTYPE;i.size=v['bytes']
                with p.open('rb') as f:t.addfile(i,f)
writer.close()
parts=[];stream=hashlib.sha256()
for p in writer.paths:
    assert p.stat().st_size<=LIMIT
    with p.open('rb') as f:
        for a in iter(lambda:f.read(4*1024*1024),b''):stream.update(a)
    parts.append({'path':str(p.relative_to(O)),'bytes':p.stat().st_size,'sha256':h(p)})
dump('archive-parts.json',{'format':'one concatenated tar.gz stream','part_ceiling_bytes':LIMIT,'parts':parts,'stream_sha256':stream.hexdigest(),'compressed_bytes':sum(x['bytes'] for x in parts),'original_nodes':len(inventory),'included_original_files':sum(v['kind']=='file' for v in inventory.values()),'explicit_local_only_omissions':omissions})
print('Archive parts',len(parts),'compressed bytes',sum(x['bytes'] for x in parts),flush=True)
recover=O/'roundtrip';recover.mkdir();seen=[];reader=JoinReader(writer.paths)
with tarfile.open(fileobj=reader,mode='r|gz') as t:
    for item in t:
        key=item.name;assert key in inventory and key not in seen,key;seen.append(key)
        dest=recover/key;assert dest.is_relative_to(recover)
        v=inventory[key]
        assert item.mode==v['mode'] and item.uid==v['uid'] and item.gid==v['gid'],key
        if item.isdir():assert v['kind']=='directory';dest.mkdir(parents=True,exist_ok=True)
        elif item.issym():assert v['kind']=='symlink' and item.linkname==v['link_target'];dest.parent.mkdir(parents=True,exist_ok=True);dest.symlink_to(item.linkname)
        elif item.islnk():assert aliases[key]==item.linkname;dest.parent.mkdir(parents=True,exist_ok=True);os.link(recover/item.linkname,dest)
        else:
            assert item.isfile() and v['kind']=='file' and item.size==v['bytes'],key
            dest.parent.mkdir(parents=True,exist_ok=True)
            with t.extractfile(item) as f,dest.open('wb') as out:shutil.copyfileobj(f,out,1024*1024)
reader.close();assert set(seen)==set(inventory)
for key in sorted(inventory,key=lambda n:n.count('/'),reverse=True):
    v=inventory[key];p=recover/key
    os.chown(p,v['uid'],v['gid'],follow_symlinks=False)
    if v['kind']!='symlink':os.chmod(p,v['mode'])
    for n,value in v['xattrs'].items():os.setxattr(p,n,base64.b64decode(value),follow_symlinks=False)
    os.utime(p,ns=(v['mtime_ns'],v['mtime_ns']),follow_symlinks=False)
for key,v in inventory.items():assert metadata(recover/key)==v,('recovery',key)
for key,target in aliases.items():
    a=(recover/key).stat();b=(recover/target).stat();assert (a.st_dev,a.st_ino)==(b.st_dev,b.st_ino)
for key,v in inventory.items():assert metadata(Path(all_source[key]))==v,('original changed',key)
for s,x in excluded.items():
    p=Path(s);assert p.stat().st_size==x['bytes'] and h(p)==x['sha256'],('local capture changed',s)
guard_exit=protected();dump('protected-exit.json',guard_exit)
dump('roundtrip.json',{'status':'PASS_COMPLETE_INCLUDED_ORIGINALS','included_nodes':len(inventory),'included_files':sum(v['kind']=='file' for v in inventory.values()),'included_directories':sum(v['kind']=='directory' for v in inventory.values()),'included_symlinks':sum(v['kind']=='symlink' for v in inventory.values()),'included_hardlink_aliases':len(aliases),'all_included_bytes_and_portable_metadata_match':True,'all_four_input_roots_unchanged':True,'all16_local_heavy_captures_still_authenticate':True,'local_only_files_within_roots_not_recovered':omissions,'archive_parts_sha256':h(O/'archive-parts.json'),'inventory_sha256':h(O/'input-inventory.json'),'protected_exact_UNSTAGED':guard_exit['files'],'no_saved_program_native_or_scientific_execution':True,'Git_mutation_shared_writes_or_experiment_access':False})
print('PASS full data-only recovery and unchanged inputs/protected476',flush=True)
