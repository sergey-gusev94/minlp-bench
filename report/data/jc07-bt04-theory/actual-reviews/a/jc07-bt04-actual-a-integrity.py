from pathlib import Path
import collections,gzip,hashlib,json,subprocess
R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path('/home/sgusev/work/minlp-theory-speed-20261030');O=R/'report/data/jc07-bt04-theory'
def sha(data):return hashlib.sha256(data).hexdigest()
def git(ref,path):return subprocess.check_output(['git','show',ref+':'+path],cwd=R)
mp=O/'publication-inputs.json';m=json.loads(mp.read_text());mh=sha(mp.read_bytes());assert mh=='6782b78df99994eb63873cffedcf50d84d15c9c4796e7105b7f68d37acf97bb6'
files=dict(m['files']);files[str(mp.relative_to(R))]=mh
index={}
for line in subprocess.check_output(['git','ls-files','-s','-z'],cwd=R).split(b'\0'):
 if line:
  meta,path=line.split(b'\t',1);mode,oid,stage=meta.decode().split();assert stage=='0';index[path.decode()]=oid
for p,h in files.items():
 raw=(R/p).read_bytes();assert sha(raw)==h,p
 assert index[p]==hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest(),p
staged=set(x for x in subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0') if x)
assert staged==set(files),(len(staged),len(files))
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];assert len(prot)==476
assert all(sha((R/p).read_bytes())==h for p,h in prot.items());assert not staged&set(prot)
changed=set(x for x in subprocess.check_output(['git','diff','HEAD','--name-only','--diff-filter=M','-z'],cwd=R).decode().split('\0') if x)
allowed={'report/main.tex','report/main.pdf','report/README.md','report/chapters/development-status.tex','report/data/measured-topic-extension/tranche.json','report/tools/measured_extension.py','report/tools/README.md'}
assert changed-set(prot)==allowed,changed-set(prot)
old=json.loads(git('HEAD','report/data/measured-topic-extension/tranche.json'));now=json.loads((R/'report/data/measured-topic-extension/tranche.json').read_text());newpending=now['pending'][-2:];assert len(now['pending'])==len(old['pending'])+2 and now['pending'][:-2]==old['pending'];now['pending']=old['pending'];assert now==old
oldcode=git('HEAD','report/tools/measured_extension.py').decode();newcode=(R/'report/tools/measured_extension.py').read_text();import re
assert re.sub(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]{64}'$",'PIN',oldcode)==re.sub(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]{64}'$",'PIN',newcode)
tranche_sha=sha((R/'report/data/measured-topic-extension/tranche.json').read_bytes());assert tranche_sha=='5a432553fa2d10b4de137ae51c60d0a2b77d698efa13177bca9f74186da39a47'
assert 'HISTORY_SHA256 = None' in (R/'report/tools/source_history.py').read_text();assert not (R/'report/data/source-history/revisions.json').exists()
canon=json.loads(git('HEAD','report/data/combined-next-integration/publication-inputs.json'))['canonical_files']
for p,h in canon.items():assert sha(git('HEAD',p))==h and sha((R/p).read_bytes())==h
c=collections.Counter();refs={};entries=json.loads((O/'copy-omission-manifest.json').read_text())['files']
for e in entries:
 raw=Path(e['source']).read_bytes();assert sha(raw)==e['source_sha256'] and len(raw)==e['source_bytes'];c[e['action']]+=1
 if e['action'] in ['copy','gzip']:
  dat=(R/e['destination']).read_bytes();assert sha(dat)==e['payload_sha256'] and len(dat)==e['payload_bytes'];assert (gzip.decompress(dat) if e['action']=='gzip' else dat)==raw
 elif e['action']=='reference':
  key=(e['reference_repository'],e['reference_commit'],e['reference_path'])
  if key not in refs:refs[key]=subprocess.check_output(['git','show',key[1]+':'+key[2]],cwd=key[0])
  assert refs[key]==raw
 else:assert e['action']=='omit' and e.get('reason',e.get('omission_reason')) is not None,e
science=0;reviewers=[]
for slug,sealname,reviewkey,leaf in [('budget-star-support','FINAL-SEAL.json','fresh_independent_entire_final_reviews','report-component.tex'),('pform-batch-screens','seal.json','final_entire_packet_reviews','bt04.tex')]:
 p=B/'theory'/slug;content=json.loads((p/'content-manifest.json').read_text());ch=sha((p/'content-manifest.json').read_bytes());s=json.loads((p/sealname).read_text());science+=len(content['files'])
 for e in content['files']:assert sha((p/e['path']).read_bytes())==e['sha256']
 assert (p/leaf).read_bytes()==(R/f'report/chapters/evidence/{slug}.tex').read_bytes()
 for rev in s[reviewkey]:
  assert rev['verdict']=='PASS';reviewers.append(rev['identity'])
  for key in ['receipt','report']:assert sha((p/rev[key]['path']).read_bytes())==rev[key]['sha256']
assert len(entries)==420 and science==366 and len(set(reviewers))==4
print(json.dumps({'status':'PASS','manifest_sha256':mh,'payloads':len(m['files']),'exact_staged_Git_blobs':len(files),'preserved_files':len(prot),'protected_staged':0,'modified_existing_paths':sorted(allowed),'original_admissions_unchanged':True,'pending_only':newpending,'tranche_sha256':tranche_sha,'validator_change':'pin only','successor_descriptor':False,'canonical_HEAD_and_disk_blobs':len(canon),'inventory':dict(c),'immutable_reference_objects':len(refs),'scientific_content_files':science,'four_final_topic_reviewers':reviewers,'author_leaves_exact':2,'PDF_sha256':sha((R/'report/main.pdf').read_bytes())},indent=2))
