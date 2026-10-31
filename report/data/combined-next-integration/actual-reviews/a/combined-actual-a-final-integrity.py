from pathlib import Path
import hashlib,json,subprocess,collections,gzip,re
R=Path('/home/sgusev/worktrees/minlp-campaign-report');manifest_path='report/data/combined-next-integration/publication-inputs.json';mb=(R/manifest_path).read_bytes();m=json.loads(mb);sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda *a:subprocess.check_output(['git','-C',str(R),*a]);errors=[]
assert sha(mb)=='e8f1df26354baa9e16ddb58c07f586f369c8e01d56a1ec69336f4594aba6bd05'
idx={}
for entry in git('ls-files','--stage','-z').split(b'\0'):
 if not entry:continue
 meta,name=entry.split(b'\t',1);mode,oid,stage=meta.split();assert stage==b'0';idx[name.decode()]=oid.decode()
all_files={**m['files'],manifest_path:sha(mb)}
for name,h in all_files.items():
 b=(R/name).read_bytes()
 if sha(b)!=h:errors.append([name,'manifest'])
 oid=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
 if idx.get(name)!=oid:errors.append([name,'staged'])
# Prove indexed objects exist rather than merely comparing expected object IDs.
oids=sorted({idx[name] for name in all_files});out=subprocess.check_output(['git','-C',str(R),'cat-file','--batch-check'],input=('\n'.join(oids)+'\n').encode())
assert len(out.splitlines())==len(oids) and all(b' blob ' in line for line in out.splitlines())
staged=set(git('diff','--cached','--name-only','-z').decode().strip('\0').split('\0'))
if staged!=set(all_files):errors.append(['staged-membership',len(staged),len(all_files)])
protected=json.loads(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json').read_text())['files']
for name,h in protected.items():
 if sha((R/name).read_bytes())!=h:errors.append([name,'protected'])
 if name in staged:errors.append([name,'protected-staged'])
canonical={}
for name,h in m['canonical_files'].items():
 blob=git('cat-file','blob',idx[name]);canonical[name]=sha(blob)
 if canonical[name]!=h or blob!=(R/name).read_bytes():errors.append([name,'canonical-blob'])
# Independent append-prefix checks at both immutable historical authorities.
names=['report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-decisions/measured-decisions.json','report/decisions.csv']
prefixes=[]
for commit in ['8e5d98d82bf4d466caff7554a9fce2cf8d4eb734','a0234554e6d7906b4a3f6e89085dc95883e3253a']:
 for name in names:
  old=git('show',commit+':'+name);cur=(R/name).read_bytes()
  if name.endswith('.csv'):
   ok=cur.startswith(old);n=len(old.splitlines())
  else:
   a,b=json.loads(old),json.loads(cur)
   if isinstance(a,list):ok=b[:len(a)]==a;n=len(a)
   else:
    key='topics' if 'topics' in a else 'features';ok=b[key][:len(a[key])]==a[key];n=len(a[key])
  if not ok:errors.append([commit,name,'prefix'])
  prefixes.append({'commit':commit,'path':name,'records':n,'unchanged':ok})
# All complete evidence inventories, including their original files and payload decoding.
inv=[]
for name in ['report/data/path-seven-evidence/copy-omission-manifest.json','report/data/late-theory-addenda/copy-omission-manifest.json','report/data/cheap-quadratic-followup/copy-omission-manifest.json','report/data/scip-path-r1-evidence/copy-omission-manifest.json']:
 x=json.loads((R/name).read_text());count=collections.Counter()
 for row in x['files']:
  count[row['action']]+=1;b=Path(row['source']).read_bytes()
  if sha(b)!=row['source_sha256'] or len(b)!=row['source_bytes']:errors.append([row['source'],'inventory-source'])
  if row['action']=='omit':continue
  z=(R/row['destination']).read_bytes();expected=row.get('destination_sha256',row.get('payload_sha256'));size=row.get('destination_bytes',row.get('payload_bytes'))
  if sha(z)!=expected or len(z)!=size:errors.append([row['destination'],'inventory-payload'])
  dec=gzip.decompress(z) if (row.get('encoding')=='gzip' or row['action']=='gzip') else z
  if dec!=b:errors.append([row['destination'],'inventory-decoded'])
 inv.append({'path':name,'entries':len(x['files']),'actions':dict(count),'sha256':sha((R/name).read_bytes())})
assert len(canonical)==20 and len(protected)==476 and not errors,errors
out={'status':'PASS','manifest':manifest_path,'manifest_sha256':sha(mb),'PDF_sha256':sha((R/'report/main.pdf').read_bytes()),'frozen_input_files':len(m['files']),'staged_paths_including_manifest':len(staged),'indexed_blob_objects_verified':len(oids),'canonical_git_blobs':canonical,'protected_paths':len(protected),'protected_paths_staged':len(staged&set(protected)),'prefix_checks':prefixes,'inventories':inv,'errors':errors}
Path('/tmp/combined-actual-a-final-integrity.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ['canonical_git_blobs','prefix_checks','inventories']}));print(json.dumps(inv))
