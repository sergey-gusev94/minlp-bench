"""Fresh DC10 metadata/custody packaging only. Never imports saved programs."""
from pathlib import Path
import os,stat,json,hashlib,subprocess,tarfile,io,shutil,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
O=B/'report-dc10-proposal-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=O/'candidate/report/data/dc10-passive-mixed-port-gas'
P=B/'theory/passive-mixed-port-gas';I=B/'dc10-root-intake-20261031'
def digest(b):return hashlib.sha256(b).hexdigest()
def h(p):return digest(p.read_bytes())
def save(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
def record(p):return {'bytes':p.stat().st_size,'sha256':h(p)}
checks=[]
def ck(n,v):
 checks.append({'check':n,'pass':bool(v)})
 if not v:raise AssertionError(n)
ck('TASK checksum',h(B/'dc10-report-proposal-task-20261031/TASK.md')=='5ac234094674321175eecbd0d4aab7df3ba6f62758a0e593e20afb58c6d8b005')
ck('ROOT authorization checksum',h(I/'ROOT-intake.json')=='b11239c1cae07ae5008b19731fe44ad6e92c6c5764c27f9936e7f7f2914fadd4')
ck('published HEAD',git('rev-parse','HEAD').decode().strip()=='31ac5a4d6a1e1a15b22e210476ae07dd898a74ca')
seal=json.loads((P/'SEAL.json').read_text());target=json.loads((P/'review-target.json').read_text())
ck('seal original hash',h(P/'SEAL.json')=='7fbc74c662953751aa950ac8d50328b9f73c9a16b811de34349cb96f616c6746')
ck('manifest binding',h(P/'manifest.json')==seal['manifest_sha256']=='b43bc245de747b2a1eb1de5ade69ecb415596d6f29e87f63d9ebf53fe5d9781b')
ck('target binding',h(P/'review-target.json')==seal['review_target_sha256']=='02b4a03e1d2932a0bd6b9bafec9d18d641432e21122971fcadcba487c3c6ad50')
ck('content binding',h(P/'content-manifest.json')==target['content_manifest_sha256']=='942e0b203d10bfc43554c2b63d2ffff74b30a7d1b5d3e485bc03d5d25350fc63')
for name,count in [('manifest.json',193),('content-manifest.json',129)]:
 entries=json.loads((P/name).read_text())['files'];ck(name+' count',len(entries)==count)
 ck(name+' unique paths',len({x['path'] for x in entries})==count)
 for e in entries:
  q=P/e['path'];ck(name+' safe path '+e['path'],q.resolve().is_relative_to(P));ck(name+' '+e['path'],record(q)=={k:e[k] for k in ['bytes','sha256']})
ck('packet full physical coverage',{str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}=={e['path'] for e in json.loads((P/'manifest.json').read_text())['files']}|{'manifest.json','SEAL.json'})
for who in ['A','B']:
 v=json.loads((P/f'reviews/{who}/review.json').read_text())
 ck('review '+who,h(P/f'reviews/{who}/review.json')==seal['reviews'][who] and v['verdict']=='ACCEPT' and v['independent_non_author'] and v['complete_scoped_review'] and v['review_target_sha256']==h(P/'review-target.json'))
for e in target['primary']:
 ck('primary '+e['path'],record(P/e['path'])=={k:e[k] for k in ['bytes','sha256']})
intakeseal=json.loads((I/'independent/SEAL.json').read_text());root=json.loads((I/'ROOT-intake.json').read_text())
for f,k in [('output-manifest.json','manifest_sha256'),('receipt.json','receipt_sha256'),('review.md','review_sha256')]:
 ck('intake '+f,h(I/'independent'/f)==intakeseal[k])
ck('ROOT intake manifest',h(I/'independent/output-manifest.json')==root['independent_intake_manifest_sha256'])
ck('ROOT intake receipt',h(I/'independent/receipt.json')==root['independent_intake_receipt_sha256'])
for n,e in json.loads((I/'independent/output-manifest.json').read_text())['files'].items():ck('intake member '+n,record(I/'independent'/n)==e)
ic=json.loads((I/'independent/checks.json').read_text());ck('complete bounded intake checks',ic['status']=='PASS' and ic['count']==len(ic['checks'])==2589 and all(c['pass'] for c in ic['checks']))
pi=json.loads((I/'independent/packet-input-inventory.json').read_text());ck('intake packet inventory complete',len(pi)==195)
for n,e in pi.items():ck('intake packet binding '+n,record(P/n)==e)
# Read-only report guards; retain status/index bytes without refreshing the index.
protected=json.loads((B/'preserved-worktree.json').read_text());ck('protected root',protected['root']==str(R));ck('protected count',len(protected['files'])==476)
staged=git('diff','--cached','--name-only','-z');stagednames=set(staged.decode().split('\0'))
for n,want in protected['files'].items():ck('protected exact UNSTAGED '+n,h(R/n)==want and n not in stagednames)
G=O/'guards';G.mkdir()
(G/'initial-status.bin').write_bytes(git('status','--porcelain=v1','-z','--untracked-files=all'))
(G/'initial-staged.bin').write_bytes(staged)
idx=Path(git('rev-parse','--git-path','index').decode().strip());idx=idx if idx.is_absolute() else R/idx
(G/'initial-index.bin').write_bytes(idx.read_bytes())
# Metadata guard across all tracked report files, without copying or reviewing their content.
tracked=git('ls-files','-z','--','report','PROTOCOL.md','README.md').decode().split('\0')
guards={n:record(R/n) for n in tracked if n and (R/n).is_file()}
save(G/'untouched-report-files.json',guards)
save(G/'initial-state.json',{'head':git('rev-parse','HEAD').decode().strip(),'index_path':str(idx),'index':record(idx),'status':record(G/'initial-status.bin'),'staged':record(G/'initial-staged.bin'),'tracked_report_files':len(guards),'protected_count':476})
# Fresh data-only custody: original bytes plus directory/portable metadata and inode aliases.
sources={'packet':P,'intake':I,'task':B/'dc10-report-proposal-task-20261031'}
entries=[];aliases={}
for name,src in sources.items():
 for p in [src,*sorted(src.rglob('*'))]:
  s=p.lstat();rel=Path(name)/p.relative_to(src);e={'path':str(rel),'origin':str(p),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns,'uid':s.st_uid,'gid':s.st_gid}
  if stat.S_ISDIR(s.st_mode):e['kind']='directory'
  elif stat.S_ISREG(s.st_mode):
   e.update(kind='file',**record(p));key=(s.st_dev,s.st_ino)
   if key in aliases:e['hardlink_to']=aliases[key]
   else:aliases[key]=str(rel)
  else:raise AssertionError('unsupported original kind '+str(p))
  entries.append(e)
ck('195 packet physical files',sum(e['kind']=='file' and e['path'].startswith('packet/') for e in entries)==195)
D.mkdir(parents=True)
for e in entries:
 q=D/e['path'];q.parent.mkdir(parents=True,exist_ok=True)
 if e['kind']=='directory':q.mkdir(exist_ok=True)
 elif 'hardlink_to' in e:os.link(D/e['hardlink_to'],q)
 else:q.write_bytes(Path(e['origin']).read_bytes())
for e in reversed(entries):
 q=D/e['path'];os.chmod(q,e['mode']);os.utime(q,ns=(e['mtime_ns'],e['mtime_ns']))
save(D/'custody-inventory.json',{'schema':'dc10-complete-original-custody-v1','metadata_authority':'custody-originals.tar; inode numbers/atimes are host-specific and excluded','entries':entries,'known_hardlink_groups':[{'first':p,'aliases':[e['path'] for e in entries if e.get('hardlink_to')==p]} for p in sorted({e['hardlink_to'] for e in entries if 'hardlink_to' in e})]})
a=D/'custody-originals.tar'
with tarfile.open(a,'w',format=tarfile.PAX_FORMAT) as tf:
 for e in entries:
  t=tarfile.TarInfo(e['path']);t.mode=e['mode'];t.uid=e['uid'];t.gid=e['gid'];t.mtime=e['mtime_ns']//10**9;t.pax_headers={'mtime':str(e['mtime_ns']//10**9)+'.'+str(e['mtime_ns']%10**9).zfill(9),'DC10.mtime_ns':str(e['mtime_ns'])}
  if e['kind']=='directory':t.type=tarfile.DIRTYPE;tf.addfile(t)
  elif 'hardlink_to' in e:t.type=tarfile.LNKTYPE;t.linkname=e['hardlink_to'];tf.addfile(t)
  else:t.size=e['bytes'];tf.addfile(t,io.BytesIO(Path(e['origin']).read_bytes()))
ck('archive <=32MiB',a.stat().st_size<=32*1024*1024)
# New data-only roundtrip. Do not invoke archived recovery code.
T=O/'roundtrip';T.mkdir()
with tarfile.open(a) as tf:
 members=tf.getmembers();ck('archive exact path order',[m.name.rstrip('/') for m in members]==[e['path'] for e in entries])
 for m,e in zip(members,entries):
  q=T/e['path'];ck('safe archive path',q.resolve().is_relative_to(T));ck('tar metadata',m.mode==e['mode'] and m.uid==e['uid'] and m.gid==e['gid'] and int(m.pax_headers['DC10.mtime_ns'])==e['mtime_ns']);q.parent.mkdir(parents=True,exist_ok=True)
  if e['kind']=='directory':ck('tar directory',m.isdir());q.mkdir(exist_ok=True)
  elif 'hardlink_to' in e:ck('tar alias',m.islnk() and m.linkname==e['hardlink_to']);os.link(T/m.linkname,q)
  else:ck('tar regular',m.isfile());q.write_bytes(tf.extractfile(m).read())
 for e in reversed(entries):
  q=T/e['path'];os.chmod(q,e['mode']);os.utime(q,ns=(e['mtime_ns'],e['mtime_ns']))
for e in entries:
 for rootdir in [D,T]:
  q=rootdir/e['path'];s=q.stat();ck('roundtrip portable metadata '+str(q.relative_to(O)),stat.S_IMODE(s.st_mode)==e['mode'] and s.st_mtime_ns==e['mtime_ns'] and s.st_uid==e['uid'] and s.st_gid==e['gid'])
  if e['kind']=='file':ck('roundtrip bytes '+str(q.relative_to(O)),record(q)=={k:e[k] for k in ['bytes','sha256']})
  if 'hardlink_to' in e:ck('roundtrip hardlink '+str(q.relative_to(O)),s.st_ino==(rootdir/e['hardlink_to']).stat().st_ino)
# Keep task/protected authority originals as well.
shutil.copyfile(B/'preserved-worktree.json',D/'preserved-worktree.json')
save(O/'custody-roundtrip.json',{'status':'PASS','fresh_metadata_code':'prepare.py','archive':str(a.relative_to(O)),**record(a),'entries':len(entries),'physical_packet_files':195,'intake_files':sum(e['kind']=='file' and e['path'].startswith('intake/') for e in entries),'task_files':sum(e['kind']=='file' and e['path'].startswith('task/') for e in entries),'hardlink_aliases':sum('hardlink_to' in e for e in entries),'metadata_and_all_bytes_checked':True,'saved_program_execution':False})
save(O/'authentication-checks.json',{'status':'PASS','checks':checks})
print(json.dumps({'status':'PASS','checks':len(checks),'guarded_report_files':len(guards),'custody_entries':len(entries),'archive_bytes':a.stat().st_size,'hardlink_aliases':sum('hardlink_to' in e for e in entries)}))
