from pathlib import Path
import base64,hashlib,json,os,stat,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');O=B/'affine-observer-next-intake-20261031/custody';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def sha(p):
 d=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):d.update(block)
 return d.hexdigest()
def dump(n,x):(O/n).write_text(json.dumps(x,indent=2)+'\n')
a=json.loads((O/'archive.json').read_text());inv=json.loads((O/'original-inventory.json').read_text());rr=json.loads((O/'roundtrip.json').read_text());assert rr['status']=='PASS';assert not (O/'temporary-roundtrip-recovery').exists()
byroot={r['label']:Path(r['source']) for r in inv['roots']};stream=hashlib.sha256()
for part in a['parts']:
 p=O/part['path'];assert p.stat().st_size==part['bytes']<=32*1024*1024 and sha(p)==part['sha256']
 with p.open('rb') as f:
  for block in iter(lambda:f.read(1024*1024),b''):stream.update(block)
assert stream.hexdigest()==a['gzip_stream_sha256']==rr['archive_sha256']
for label,root in byroot.items():
 expected={r['path'] for r in inv['records'] if r['path']==label or r['path'].startswith(label+'/')};actual={label}|{str(Path(label)/p.relative_to(root)) for p in root.rglob('*')};assert actual==expected
for rec in inv['records']:
 pp=Path(rec['path']);p=byroot[pp.parts[0]].joinpath(*pp.parts[1:]);s=p.lstat()
 assert (stat.S_IMODE(s.st_mode),s.st_uid,s.st_gid,s.st_mtime_ns)==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns']),rec['path']
 assert {k:base64.b64encode(os.getxattr(p,k)).decode() for k in os.listxattr(p)}==rec['xattrs']
 if rec['kind']=='file':assert s.st_size==rec['bytes'] and sha(p)==rec['sha256']
 if 'hardlink_alias_of' in rec:
  ap=Path(rec['hardlink_alias_of']);q=byroot[ap.parts[0]].joinpath(*ap.parts[1:]);qs=q.stat();assert (s.st_dev,s.st_ino)==(qs.st_dev,qs.st_ino)
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,h in pro.items():assert sha(R/n)==h and n not in staged
failure='No packaging or recovery failure occurred. package.stderr is empty. The completed scientific packets retain their own historical failures unchanged inside the archive. All recovered programs were treated as data and were never imported or executed.\n'
(O/'failures.md').write_text(failure)
(O/'README.md').write_text('''This transport preserves both complete frozen physical diagnostic/theory directories. It is not a new scientific, SOURCE, DATA or performance review. All 1,994 original files, 472 directories and 54 original hardlink aliases recover exactly. Eight ordered parts form one gzip stream containing a PAX tar. No content-dedup alias is inferred from equal bytes. Original directory entries, empty directories, modes, uid/gid, nanosecond mtime and xattrs were reconstructed and checked. atime, ctime, inode, device and nlink records are observations; portable recovery does not recreate those identities.\n\nOriginal archive and object files are opaque members. None was run or imported. package.py and check-and-seal.py are new stdlib custody helpers authored for this task; only these fresh helpers ran. package.py includes the fresh data-only recovery check. A future reader can recover from ordered parts and original-inventory.json without executing any packaged scientific/recovery program. All originals were verified again after the recovery check; no shared report/source/index/ref/default/tag/merge changes occurred.\n''')
ready={'schema':1,'ready_for_root_apply':True,'scope':'Lossless opaque evidence custody only; no scientific/source/DATA/code-release vote.','source_roots':inv['roots'],'files':rr['files'],'directories':rr['directories'],'original_hardlink_aliases':rr['hardlink_aliases'],'archive_parts':len(a['parts']),'gzip_stream_bytes':a['gzip_stream_bytes'],'gzip_stream_sha256':a['gzip_stream_sha256'],'inventory_sha256':sha(O/'original-inventory.json'),'roundtrip_sha256':sha(O/'roundtrip.json'),'all476_protected_exact_UNSTAGED':True,'new_native_processes_solves_operations':0,'saved_program_execution_or_import':False,'shared_report_edits':False,'children':0,'destination':'report/data/discopt-affine-observer-continuation-20261031/custody/','self_binding':'OUTPUT-MANIFEST.json binds this ready file; SEAL.json binds the manifest. Both control files are excluded from their own file table.'}
dump('ready.json',ready)
expected={p.name for p in O.iterdir() if p.is_file()}|{'ROOT-APPLY.md','OUTPUT-MANIFEST.json','SEAL.json'}
inst='\n'.join('- `'+x+'`' for x in sorted(expected))
(O/'ROOT-APPLY.md').write_text('''Install only this frozen transport; do not run the original archived programs.\n\nThe target is `/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-affine-observer-continuation-20261031/custody/`. It must be absent before application. No existing shared file needs an edit. Preserve the original 476 report files exact and UNSTAGED. ROOT may independently verify SEAL.json, OUTPUT-MANIFEST.json and every member hash using fresh stdlib byte reads, then copy these literal files to the target (ordinary copy2 is sufficient because portable original metadata is stored inside the archive and inventory):\n\n'''+inst+'''\n\n`OUTPUT-MANIFEST.json` lists every ordinary output file with byte hash and metadata; it excludes itself and `SEAL.json` to avoid cycles. The full application file set is that table plus those two controls. Reject any unexpected extra file, missing member or hash mismatch. ROOT remains responsible for actual report integration, literal staging, publication and release decisions.\n\nRecovery contract: concatenate the eight parts in the order stated by archive.json, verify each part and the complete gzip-stream hash, and read the PAX tar as data. The archive contains exactly the two labelled source roots and their physical entries. For recovery, retain recorded original hardlinks, create directories/regular files without executing them, and apply portable metadata from original-inventory.json; restore directory times after all child creation. Compare exact sets, every file hash and mode/uid/gid/ns-mtime/xattrs plus each declared original alias. package.py performed this full fresh recovery and removed the temporary verification tree. No external source path is needed to recover the frozen originals.\n\nThe original full-size source tar files and compiled libraries remain unchanged as opaque members. Normal gzip compression is used without a second content-dedup layer; eight parts are individually no larger than32MiB. Inventory atime/ctime/inode/device/nlink are observations, not promised new-filesystem identities. The prior source/report review scopes, holds and deferred code-readiness flags remain unchanged.\n''')
actual={p.name for p in O.iterdir() if p.is_file()};assert actual==expected-{'OUTPUT-MANIFEST.json','SEAL.json'},actual^expected
records={}
for p in sorted(O.iterdir()):
 assert p.is_file();s=p.stat();records[p.name]={'bytes':s.st_size,'sha256':sha(p),'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns}
dump('OUTPUT-MANIFEST.json',{'schema':1,'scope':'Complete custody-author output closure, not the archive original-entry inventory.','files':records,'self_cycle_exclusions':['OUTPUT-MANIFEST.json','SEAL.json']})
dump('SEAL.json',{'schema':1,'status':'PASS','output_manifest':{'path':'OUTPUT-MANIFEST.json','bytes':(O/'OUTPUT-MANIFEST.json').stat().st_size,'sha256':sha(O/'OUTPUT-MANIFEST.json')},'ready':{'path':'ready.json','sha256':sha(O/'ready.json')},'application_file_count':len(records)+2,'no_saved_program_execution_or_import':True})
print(json.dumps({'status':'SEALED','files':len(records)+2,'archive_parts':len(a['parts']),'gzip_bytes':a['gzip_stream_bytes'],'manifest_sha256':sha(O/'OUTPUT-MANIFEST.json'),'seal_sha256':sha(O/'SEAL.json'),'ready_sha256':sha(O/'ready.json')}))
