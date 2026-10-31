"""Private stdlib custody/document preparation. Never import or run input programs."""
from pathlib import Path, PurePosixPath
import collections, datetime, gzip, hashlib, io, json, os, stat, subprocess, tarfile, zipfile

O=Path(__file__).resolve().parent
B=O.parent; R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=B/'native-pilots/discopt-jc01-source-certificate'
ROOTS={'source':P,'dispatch':B/'native-pilots/discopt-jc01-root-dispatch','preflight':B/'jc01-root-dispatch-preflight'}
NS='report/data/discopt-jc01-qualified-41125218340'
D=O/'proposed'/NS; S=O/'support'; S.mkdir(); D.mkdir(parents=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def info(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':sha(b)}
def write(p,j):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n')
def load(p):return json.loads(p.read_bytes())
def git(p,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(p),*args],env={**os.environ,'GIT_OPTIONAL_LOCKS':'0'})
anchors={str(P/'ready.json'):'246d869526d8b94e10667c6cd9c9988423d2ac506c2c8746d061e2a91828bbfc',str(P/'CONTENT.json'):'f490f1f4c5696aca985f32ba05263a973b798aa1d2cf5d6c68e2b455d457d2ff',str(P/'SEAL.json'):'0cd0179e093cd79baca000b8e491e80366ab7d3e504caca17f61176b9fee01c4',str(ROOTS['dispatch']/'ROOT-dispatch-seal.json'):'81f891ce223cbf2a8e036b8a85970d12ae68eb4d0f7b4a05666049342c352aac',str(R/'report/data/ot02-jc04-side-count-correction-r2/publication-inputs.json'):'6e8fbea37db943fa818c57991eb56a88f254dd8696965d6bdb6b0e8fd6148757',str(R/'report/main.pdf'):'cf27018a940f95acf4ce1400e18b8635456e8b500b7665b988a8ef63e1e325ea'}
for p,h in anchors.items():assert info(Path(p))['sha256']==h,p
write(S/'anchors.json',anchors)
protected=load(B/'preserved-worktree.json');assert len(protected['files'])==476
for p,h in protected['files'].items():assert info(R/p)['sha256']==h,p
staged=set(git(R,'diff','--cached','--name-only','-z').decode().split('\0'))
assert not staged.intersection(protected['files'])
write(S/'protected-before.json',protected)
shared=set(protected['files'])|{'PROTOCOL.md','report/README.md','report/main.pdf','report/data/ot02-jc04-side-count-correction-r2/publication-inputs.json','report/data/ot02-jc04-side-count-correction-r2/work-remaining.json'}
shared|={p.relative_to(R).as_posix() for p in (R/'report').rglob('*') if p.is_file() and p.suffix in ('.tex','.sty','.cls')}
pub=load(R/'report/data/ot02-jc04-side-count-correction-r2/publication-inputs.json')
# Preserve every frozen publication binding in addition to its manifest identity.
pf=pub['publication_files']
if isinstance(pf,dict): shared|={p for p in pf if isinstance(p,str) and (R/p).is_file()}
else: shared|={x['path'] for x in pf if (R/x['path']).is_file()}
write(S/'shared-before.json',{p:info(R/p) for p in sorted(shared)})
repos=[R,Path('/home/sgusev/repo/minlp-bench'),Path('/home/sgusev/repo/discopt-dev'),Path('/home/sgusev/repo/scip-dev'),Path('/home/sgusev/repo/minlp-notes')]
state={}
for repo in repos:
 if not (repo/'.git').exists():continue
 idx=Path(git(repo,'rev-parse','--path-format=absolute','--git-path','index').decode().strip())
 state[str(repo)]={'head':git(repo,'rev-parse','HEAD').decode().strip(),'refs':git(repo,'show-ref').decode(),'index_path':str(idx),'index':info(idx)}
write(S/'git-before.json',state)
owner='report/chapters/jc01-cardinality-anchors.tex'
(S/'owner-preimage.tex').write_bytes((R/owner).read_bytes())
for rel in ['PROTOCOL.md','report/README.md','report/main.tex','report/preamble/ot05-calibration.tex','report/chapters/evidence/jc01-cardinality-anchors.tex','report/chapters/evidence/jc01-exact-resource-certificate.tex','report/data/ot02-jc04-side-count-correction-r2/work-remaining.json']:
 q=S/'context'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((R/rel).read_bytes())

records=[]; first={}; directories=[]
for root,base in ROOTS.items():
 for dp,dns,fns in os.walk(base,followlinks=False):
  for name in sorted(dns+fns):
   p=Path(dp)/name;st=p.lstat();rel=p.relative_to(base).as_posix()
   x={'root':root,'path':rel,'mode':stat.S_IMODE(st.st_mode),'mtime_ns':st.st_mtime_ns,'original_device':st.st_dev,'original_inode':st.st_ino}
   if stat.S_ISDIR(st.st_mode):x['physical_type']='directory';directories.append(x);continue
   assert stat.S_ISREG(st.st_mode) or stat.S_ISLNK(st.st_mode),str(p)
   if p.is_symlink():
    x.update(physical_type='symlink',target=os.readlink(p));raw=os.fsencode(x['target']);x.update(link_text_bytes=len(raw),link_text_sha256=sha(raw))
   else:
    raw=p.read_bytes();h=sha(raw);x.update(physical_type='regular',bytes=len(raw),sha256=h,object=h);first.setdefault(h,p)
   records.append(x)
write(D/'physical-recovery-map.json',{'roots':{k:str(v) for k,v in ROOTS.items()},'files':records,'directories':directories,'no_basename_exclusions':True})
# Validate original source layers and every dependency, including excluded outer controls.
verified=[]
def manifest(base,rel):
 j=load(base/rel)
 for x in j['files']:assert info(base/x['path'])=={'bytes':x['bytes'],'sha256':x['sha256']},str(base/x['path'])
 verified.append({'manifest':str(base/rel),'members':len(j['files']),**info(base/rel)})
manifest(P,'CONTENT.json');manifest(P,'SEAL.json')
for x in load(P/'test-dependency-inventory.json'):assert info(P/x['path'])=={'bytes':x['bytes'],'sha256':x['sha256']}
for r in (1,2):manifest(P/f'reviews/round{r}/frozen','CONTENT.json')
ds=load(ROOTS['dispatch']/'ROOT-dispatch-seal.json')
for x in ds['files']:assert info(Path(x['absolute_path']))=={'bytes':x['bytes'],'sha256':x['sha256']},x['absolute_path']
for x in load(P/'ready.json')['whole_final_reviews']:
 for k in ('receipt','review','output_manifest'):assert info(P/x[k])['sha256']==x[k+'_sha256']
 assert x['vote']=='PASS' and x['full_scope'] and x['unconditional']
write(S/'input-manifest-verification.json',{'status':'PASS_METADATA_ONLY','manifests':verified,'dependency_entries':len(load(P/'test-dependency-inventory.json')),'dispatch_entries':len(ds['files'])})

# Existing report convention: hash-keyed objects with lossless gzip parts. Reuse
# exact existing report files and existing individual gzip parts; no new framework.
wanted={h:p.stat().st_size for h,p in first.items()}; sizes=set(wanted.values())
reuse={};reuse_candidates=[]
for p in sorted((R/'report/data').rglob('*')):
 if not p.is_file() or p.is_symlink():continue
 n=p.stat().st_size
 if n<262144 or n not in sizes:continue
 h=info(p)['sha256']
 if h in wanted:reuse.setdefault(h,{'bytes':n,'sha256':h,'storage':'report_file','path':p.relative_to(R).as_posix()})
for mp in (R/'report/data').glob('*/objects.json'):
 for h,x in load(mp).items():
  if h not in wanted or h in reuse or x['storage']!='local_gzip_parts':continue
  parts=[]
  for part in x['parts']:
   q=mp.parent/part['path'];assert info(q)=={k:part[k] for k in ('bytes','sha256')}
   parts.append({**part,'path':q.relative_to(R).as_posix()})
  raw=gzip.decompress(b''.join((R/x['path']).read_bytes() for x in parts));assert len(raw)==wanted[h] and sha(raw)==h
  reuse[h]={'bytes':len(raw),'sha256':h,'storage':'report_gzip_parts','parts':parts,'stored_bytes':x['stored_bytes'],'stored_sha256':x['stored_sha256']}
objects={}
for h,p in first.items():
 if h in reuse:objects[h]=reuse[h];continue
 raw=p.read_bytes();data=gzip.compress(raw,compresslevel=6,mtime=0);parts=[]
 for i,start in enumerate(range(0,len(data),32*1024*1024),1):
  chunk=data[start:start+32*1024*1024];rel=f'objects/{h}.gz.part{i:03}';q=D/rel;q.parent.mkdir(exist_ok=True);q.write_bytes(chunk);parts.append({'path':rel,'bytes':len(chunk),'sha256':sha(chunk)})
 objects[h]={'bytes':len(raw),'sha256':h,'storage':'local_gzip_parts','parts':parts,'stored_bytes':len(data),'stored_sha256':sha(data)}
write(D/'objects.json',objects)

# Inventory nested containers without executing, extracting, or omitting history.
containers=[]
for h,p in first.items():
 if not p.name.lower().endswith(('.gz','.tgz','.tar','.zip','.whl')):continue
 raw=p.read_bytes();x={'physical_object':h,'example_path':str(p),'physical':info(p)}
 payload=raw
 if raw[:2]==b'\x1f\x8b':
  payload=gzip.decompress(raw);x['gzip_decoded']={'bytes':len(payload),'sha256':sha(payload)}
 if p.name.lower().endswith(('.tar','.tgz','.tar.gz')):
  members=[]
  with tarfile.open(fileobj=io.BytesIO(payload),mode='r:') as t:
   for m in t:
    a={'path':m.name,'type':m.type.decode('ascii'),'mode':m.mode,'bytes':m.size,'linkname':m.linkname}
    if m.isfile():a['sha256']=sha(t.extractfile(m).read())
    members.append(a)
  x['tar_members']=members
 elif raw[:4]==b'PK\x03\x04':
  with zipfile.ZipFile(io.BytesIO(raw)) as z:
   x['zip_members']=[{'path':a.filename,'mode':a.external_attr>>16,'bytes':a.file_size,'sha256':sha(z.read(a))} for a in z.infolist()]
 containers.append(x)
write(D/'container-identities.json',containers)
extension=load(P/'source.json')['reused_extension'];link=Path(extension['link'])
assert link.is_symlink() and os.readlink(link)==extension['target'] and str(link.resolve())==extension['resolved'] and info(link)['sha256']==extension['sha256']
write(D/'external-symlink-identities.json',{'scope':'Original source evidence identity; physical runtime copies are in the recovery map, not a recreated baseline installation.','extension':extension,'captured_lstat_mode':stat.S_IMODE(link.lstat().st_mode),'runtime_evidence':load(P/'runtime-sealed.json')['native_binary']})

leaf='report/chapters/evidence/discopt-jc01-qualified-source.tex'
q=O/'proposed'/leaf;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((P/'report-ready.tex').read_bytes())
assert info(q)=={'bytes':20194,'sha256':'413b0881c1d3da6d0cff4ccae92e38d2d5694a24240eba35e47271890e9e3fda'}
# Complete historical exact command receipts, rendered without changing sealed text.
commands=[]
for p in sorted(P.glob('candidate3-*-command.json')):
 commands.append({'path':p.relative_to(P).as_posix(),'receipt':load(p),**info(p)})
write(D/'local-command-index.json',{'suite_commands':commands,'OFF_plan':load(P/'candidate3-controls/control-plan.json'),'OFF_processes':load(P/'candidate3-controls/control-processes.json'),'OFF_environment_source':{'path':'run_candidate3_controls.py',**info(P/'run_candidate3_controls.py')},'native_command_source':{'path':'candidate3-worker.time',**info(P/'candidate3-worker.time')},'commands_are_historical_not_instructions_to_execute':True})
for rel in ['ready.json','qualification.json','report.md','reviews/round3/a/receipt.json','reviews/round3/a/review.md','reviews/round3/b/receipt.json','reviews/round3/b/review.md','candidate3-targeted-command.json','candidate3-focused-command.json','candidate3-smoke-command.json','candidate3-adversarial-command.json','seal_subject.py','run_candidate3_controls.py']:
 q=D/'readable'/rel;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes((P/rel).read_bytes())
write(D/'metadata-delta-proposal.json',{'apply_automatically':False,'ROOT_reconcile_intervening_admissions':True,'existing_family':'JC01','existing_slot':'Discopt JC01','capture_time':{'families':27,'remaining':18,'slots':90,'accepted_OFF':5,'qualified_without_accepted_measurement':1,'other_reviewed':48,'unreviewed':36},'proposed_later':{'families':27,'remaining':18,'slots':90,'accepted_OFF':5,'qualified_without_accepted_measurement':2,'other_reviewed':47,'unreviewed':36},'main_counts_unchanged':{'topics':24,'implementation_assessments':45,'ON':13,'OFF':32},'registry_ledger_history_advice_changes':False,'status':'Qualified source; standard comparison queued, in_progress at sealed observation; performance UNMEASURED; no accepted measurement.'})
write(D/'gate-context.json',{'source_ready':info(P/'ready.json'),'source_CONTENT':info(P/'CONTENT.json'),'source_SEAL':info(P/'SEAL.json'),'dispatch_seal':info(ROOTS['dispatch']/'ROOT-dispatch-seal.json'),'run':ds['run'],'sealed_observed_status':ds['observed_run_status'],'server_activation':'PENDING_ACTUAL_ARTIFACTS','source_baseline_runtime_cache_resolution':'PENDING_ACTUAL_ARTIFACTS','performance':'UNMEASURED','actual_report_integration_reviewed':False,'new_DATA_judgment_admission_code_release':False,'current_R2_actual_gate_separate':True,'whole_final_reviews':load(P/'ready.json')['whole_final_reviews'],'ROOT_profile':load(ROOTS['dispatch']/'ROOT-pre-dispatch.json')['profile']})
summary={'regular_files':sum(x['physical_type']=='regular' for x in records),'symlinks':sum(x['physical_type']=='symlink' for x in records),'directories':len(directories),'logical_bytes':sum(x.get('bytes',0) for x in records),'unique_objects':len(objects),'reused_objects':len(reuse),'new_compressed_parts':sum(len(x.get('parts',[])) for x in objects.values() if x['storage']=='local_gzip_parts'),'new_stored_bytes':sum(x.get('stored_bytes',0) for x in objects.values() if x['storage']=='local_gzip_parts'),'roots':{k:sum(x['root']==k for x in records) for k in ROOTS},'containers':len(containers),'max_part_bytes':max(p['bytes'] for x in objects.values() if x['storage']=='local_gzip_parts' for p in x['parts']),'closure_missing':[],'scientific_native_execution':0,'children':0}
write(D/'custody-summary.json',summary)
print(json.dumps(summary,indent=2))
