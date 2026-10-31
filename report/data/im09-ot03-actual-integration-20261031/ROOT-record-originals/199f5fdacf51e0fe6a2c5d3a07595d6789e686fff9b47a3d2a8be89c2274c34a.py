"""Fresh stdlib metadata/custody only. Never imports or executes packet programs."""
from pathlib import Path
import os,json,hashlib,subprocess,shutil,stat
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'report-im09-ot03-proposal-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
def cp(a,b):b.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(a,b)
def git(*a):return subprocess.check_output(['git','-C',str(R),*a],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
checks=[]
def check(n,v):
 checks.append({'check':n,'pass':bool(v)})
 if not v:raise ValueError(n)
def bound(p,v):check('hash '+str(p),h(p)==v)
def members(root,entries):
 if isinstance(entries,dict):entries=[dict(path=k,**v) for k,v in entries.items()]
 names=[]
 for e in entries:
  n=e['path'];check('safe member '+n,not Path(n).is_absolute() and '..' not in Path(n).parts);p=root/n
  check('member bytes '+str(p),p.is_file() and p.stat().st_size==e['bytes']);bound(p,e['sha256']);names.append(n)
 check('unique members '+str(root),len(names)==len(set(names)));return set(names)
bound(B/'im09-ot03-report-proposal-task-20261031/TASK.md','c7d58facddd851cb127934c6a4364568e9430536c84b34145258da442a6394b3')
bound(B/'im09-ot03-report-intake-20261031/ROOT-intake.json','8fd70c979670218db132406a25a498d2d9ff641cf8d7930488dda04175967ced')
bound(R/'report/data/bt11-dc02-actual-integration-20261031/root-integration.json','20588f1754dff36ca3c7f09f396cd24d3de9b6c81db15081d6185de8ad42ae57')
check('current published HEAD',git('rev-parse','HEAD').decode().strip()=='5ede77e8a2be6f6df97e00109628b0e11da4b613')
inputs=[('IM09','affine-norm-cycle-shortcut','MANIFEST.json','SEAL.json','6a821b55570479dd1e69c9603c7c6706b50b69b2ef604318b035e4020c72af58','b71008a9e64ae25b0d77600c226c3b3d240c9987b945f0e92d7b165a59db1d97',198),('OT03','regional-augmented-lagrangian-floors','manifest.json','seal.json','aeaa4bbb298cf67399d6d294f9c0efe39d9f74aca839a32b91f5b47abf0266df','7ed6bcefbe163bce4771c699395f4c33ad68d2da86f458bed0affae92031f4c0',4041)]
source_roots=[]
for fam,topic,m,s,mh,sh,count in inputs:
 p=B/'theory'/topic;bound(p/m,mh);bound(p/s,sh);manifest=json.loads((p/m).read_text());seal=json.loads((p/s).read_text());names=members(p,manifest['files'])|{m,s}
 if fam=='IM09':names|=members(p,seal['files'])
 else:
  bound(p/'core-sha256.json','47d919c54abf1f4b3c940c85920534c696ffac855daf15f18dbc4a4ad6d4bf0b')
  members(p,json.loads((p/'core-sha256.json').read_text())['files']);members(p,json.loads((p/'evidence-manifest.json').read_text())['files'])
  for rev in ['A','B']:
   j=json.loads((p/f'reviews/{rev}/final-binding.json').read_text());members(p,j['reviewed_core_files']);members(p,j['artifacts'])
 physical={str(q.relative_to(p)) for q in p.rglob('*') if q.is_file()};check(f'{fam} complete physical {count}',physical==names and len(physical)==count)
 target=O/f'proposed/report/data/{fam.lower()}-{topic}/packet';shutil.copytree(p,target);source_roots.append((p,target))
 intake=B/f'{fam.lower()}-root-intake-20261031/independent';j=json.loads((intake/'SEAL.json').read_text());bound(intake/'output-manifest.json',j['manifest_sha256']);bound(intake/'receipt.json',j['receipt_sha256']);bound(intake/'review.md',j['review_sha256']);members(intake,json.loads((intake/'output-manifest.json').read_text())['files'])
 receipt=json.loads((intake/'receipt.json').read_text());check(f'{fam} ROOT PASS binding',receipt['verdict']=='PASS' and receipt['inputs']['packet_seal_sha256']==sh)
 target=target.parent/'ROOT-intake';shutil.copytree(intake,target);source_roots.append((intake,target))
# Exact three context-only originals remain separate from the IM09 packet.
resolver=[]
for i,e in enumerate(json.loads((B/'theory/affine-norm-cycle-shortcut/inputs/originals-index.json').read_text())):
 if 'path' not in e:
  p=Path(e['origin']);bound(p,e['sha256']);check('context original bytes',p.stat().st_size==e['bytes']);t=O/f'proposed/report/data/im09-affine-norm-cycle-shortcut/context-originals/{i:02d}-{p.name}';cp(p,t);source_roots.append((p,t));resolver.append({**e,'included_path':str(t.relative_to(O/'proposed/report')),'authority':'context only; no imported proof or native source authority'})
dump(O/'proposed/report/data/im09-affine-norm-cycle-shortcut/context-originals/resolver.json',resolver)
# Preserve full exact preparation/intake instructions and ROOT evidence, without unrelated corpus.
for n in ['im09-ot03-report-proposal-task-20261031','im09-ot03-report-intake-20261031','bt11-dc02-publication-20261031']:
 p=B/n;t=O/'inputs'/n;shutil.copytree(p,t);source_roots.append((p,t))
for n in ['report/main.tex','report/preamble/ot05-calibration.tex','report/data/bt11-dc02-actual-integration-20261031/root-integration.json','report/data/bt11-dc02-actual-integration-20261031/work-remaining.json']:
 p=R/n;t=O/'preimages'/n;cp(p,t);source_roots.append((p,t))
cp(B/'preserved-worktree.json',O/'guards/preserved-worktree.json')
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];check('476 protected originals',len(protected)==476)
index=git('ls-files','--stage','-z');staged=git('diff','--cached','--name-only','-z');(O/'guards/entry-index-stage.bin').write_bytes(index);(O/'guards/entry-staged-paths.bin').write_bytes(staged)
protected_index={};entries=index.split(b'\0');staged_names={x.decode() for x in staged.split(b'\0') if x}
for n,v in protected.items():
 bound(R/n,v);check('protected UNSTAGED '+n,n not in staged_names);protected_index[n]=[x.decode() for x in entries if x and x.split(b'\t',1)[1].decode()==n]
dump(O/'guards/protected-entry-index.json',protected_index)
# Capture directory and original metadata before any further reads, including known aliases.
records=[];aliases={}
for source,target in source_roots:
 paths=[source]+sorted(source.rglob('*')) if source.is_dir() else [source]
 for p in paths:
  t=target/p.relative_to(source) if source.is_dir() else target;s=p.lstat();kind='symlink' if p.is_symlink() else 'directory' if p.is_dir() else 'file'
  rec={'origin':str(p),'included':str(t.relative_to(O)),'type':kind,'mode':stat.S_IMODE(s.st_mode),'uid':s.st_uid,'gid':s.st_gid,'mtime_ns':s.st_mtime_ns,'atime_ns':s.st_atime_ns,'ctime_ns':s.st_ctime_ns,'device':s.st_dev,'inode':s.st_ino,'nlink':s.st_nlink}
  if kind=='file':rec.update(bytes=s.st_size,sha256=h(p));check('copied original '+str(p),h(t)==rec['sha256']);aliases.setdefault((s.st_dev,s.st_ino),[]).append(str(p))
  if kind=='symlink':rec['target']=os.readlink(p)
  records.append(rec)
dump(O/'custody/source-inventory.json',{'records':records,'known_physical_alias_groups':[v for v in aliases.values() if len(v)>1],'limits':'Exact bytes, paths, directories, mode, uid/gid, timestamps and physical alias identities recorded. Recovery restores mode/uid/gid and atime/mtime; device/inode/ctime remain recorded identities, not values assignable by ordinary filesystem APIs. Original metadata capture occurred after authentication reads; earlier atime is not claimed.'})
dump(O/'custody/source-roots.json',[{'origin':str(a),'included':str(b.relative_to(O))} for a,b in source_roots])
dump(O/'guards/input-authentication.json',{'status':'PASS','checks':checks,'saved_programs_executed':False,'packet_files':{'IM09':198,'OT03':4041}})
print(json.dumps({'status':'PASS','metadata_checks':len(checks),'original_metadata_records':len(records),'source_roots':len(source_roots)}))
