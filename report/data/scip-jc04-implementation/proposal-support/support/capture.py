from pathlib import Path
import collections,datetime,gzip,hashlib,json,re,subprocess
O=Path(__file__).resolve().parents[1]
W=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=W/'native-pilots/scip-jc04'
PUB='9b332a9fed93a04c11213296581c923cbefb78e5'
BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
F=Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
D='report/data/scip-jc04-implementation'
A=O/'apply'
T=A/D
T.mkdir(parents=True,exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):return Path(p).read_bytes()
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
def write(p,x):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
assert git(R,'rev-parse','HEAD').decode().strip()==PUB
preserve=W/'preserved-worktree.json'
assert sha(read(preserve))=='3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4'
pr=json.loads(read(preserve));assert len(pr['files'])==476
for f,h in pr['files'].items():assert sha(read(R/f))==h,f
write(O/'support/preservation-before.json',{'manifest_sha256':sha(read(preserve)),'files_verified':476,'scope':'Actual local bytes, including untracked user files; Git refs do not substitute for this inventory.','files':pr['files']})
# Index only the exact immutable published tree, never local dirty files.
blobpaths={}
for line in git(R,'ls-tree','-rz',PUB).split(b'\0'):
 if not line:continue
 meta,path=line.split(b'\t',1);mode,typ,blob=meta.split()
 if typ==b'blob':blobpaths.setdefault(blob.decode(),[]).append(path.decode())
refs={}
# Published omission manifests can name identity or reversible gzip references.
for paths in blobpaths.values():
 for path in paths:
  if not (path.endswith('copy-omission-manifest.json') or path.endswith('copy-manifest.json')):continue
  try:d=json.loads(git(R,'show',PUB+':'+path))
  except (ValueError,subprocess.CalledProcessError):continue
  for e in d.get('files',[]) if isinstance(d,dict) else []:
   if not isinstance(e,dict):continue
   h=e.get('source_sha256');dst=e.get('destination')
   if h and dst and e.get('action') in ['copy','gzip']:
    refs.setdefault(h,[]).append((dst,'gzip' if e.get('encoding')=='gzip' or e.get('action')=='gzip' else 'identity',path))
checkedrefs={};objects={};rows=[];by_source={};excluded=[]
def store_bytes(source,b,role,expected=None,original_relative=None,origin_git=None):
 h=sha(b)
 if expected:assert h==expected,(source,h,expected)
 key=(source,h)
 if key in by_source:
  e=by_source[key]
  if role not in e['roles']:e['roles'].append(role)
  return e
 e={'source':source,'source_sha256':h,'source_bytes':len(b),'roles':[role]}
 if original_relative is not None:e['original_relative_path']=original_relative
 if origin_git:e['source_git']=origin_git
 blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
 if blob in blobpaths:
  dest=sorted(blobpaths[blob],key=lambda x:(len(x),x))[0]
  assert git(R,'show',PUB+':'+dest)==b
  e.update(action='immutable-published-git-reference',repository=str(R),commit=PUB,path=dest,blob=blob,encoding='identity')
 else:
  found=None
  for dest,enc,manifest in refs.get(h,[]):
   k=(dest,enc)
   if k not in checkedrefs:
    try:
     raw=git(R,'show',PUB+':'+dest)
     dec=gzip.decompress(raw) if enc=='gzip' else raw
     checkedrefs[k]=(sha(dec),sha(raw),len(raw),hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest())
    except (subprocess.CalledProcessError,ValueError,OSError):checkedrefs[k]=None
   v=checkedrefs[k]
   if v and v[0]==h:
    found=dict(action='immutable-published-git-reference',repository=str(R),commit=PUB,path=dest,encoding=enc,payload_sha256=v[1],payload_bytes=v[2],blob=v[3],reference_inventory=manifest);break
  if found:e.update(found)
  elif origin_git:
   repo=Path(origin_git['repository']);assert git(repo,'cat-file','blob',origin_git['blob'])==b
   e.update(action='immutable-source-git-reference',repository=str(repo),commit=origin_git['commit'],path=origin_git['path'],blob=origin_git['blob'],encoding='identity')
  else:
   if h not in objects:
    enc='gzip' if len(b)>65536 or b'\0' in b[:2048] else 'identity'
    dst=f'{D}/objects/{h}'+('.gz' if enc=='gzip' else '.bin')
    raw=gzip.compress(b,mtime=0) if enc=='gzip' else b
    p=A/dst;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw)
    objects[h]={'destination':dst,'encoding':enc,'payload_sha256':sha(raw),'payload_bytes':len(raw)}
   e.update(action='gzip' if objects[h]['encoding']=='gzip' else 'copy',**objects[h])
 rows.append(e);by_source[key]=e
 return e
def add(p,role,expected=None,original_relative=None,origin_git=None):
 return store_bytes(str(p),read(p),role,expected,original_relative,origin_git)
final=json.loads(read(P/'final-manifest.json'));content=json.loads(read(P/'content-manifest.json'));ready=json.loads(read(P/'ready.json'))
assert sha(read(P/'final-manifest.json'))=='3d311fdbad93853322f6c0b67d77e47dcc3d165f481d846526381258f62e8e8a'
assert sha(read(P/'content-manifest.json'))=='d25abf5d233e559ac12a1e0bf08b4f465bb401fea3121905fcf20b0be19badb8'
assert len(final['files'])==212 and len(content['files'])==174
packetset=set(final['files'])|{'final-manifest.json','ready.json','seal.json'}
for f in sorted(packetset):add(P/f,'original-native-packet',final['files'].get(f),f)
for f,h in content['files'].items():assert sha(read(P/f))==h,f
# Explicitly exclude later ROOT work from the author capture, retaining its ownership.
for p in sorted(P.rglob('*')):
 if p.is_file() and str(p.relative_to(P)) not in packetset:
  rel=str(p.relative_to(P))
  assert rel.startswith('root-'),rel
  excluded.append({'source':str(p),'original_relative_path':rel,'action':'excluded-later-ROOT-work','reason':'Outside the sealed author packet; active independent preflight/PR-body/dispatch work belongs in a separate dated ROOT checkpoint. No content/status from it is inferred here.'})
upstream=json.loads(read(P/'upstream-before.json'))
for p,h in sorted(upstream.items()):add(p,'original-theory-diagnostic-OT02-dependency',h)
# Complete baseline source identity, with published references preferred over source Git.
for x in json.loads(read(P/'baseline-source-manifest.json')):
 b=git('/home/sgusev/repo/scip-dev','cat-file','blob',x['blob'])
 store_bytes(str(F/'source'/x['path']),b,'immutable-AB5-source',x['sha256'],origin_git={'repository':'/home/sgusev/repo/scip-dev','commit':BASE,'path':x['path'],'blob':x['blob']})
receipt=json.loads(read(F/'snapshot-receipt.json'));add(F/'snapshot-receipt.json','AB5-build-receipt')
for x in receipt['files']:
 if x.get('mode')=='release':
  add(x['snapshot'],'authenticated-AB5-release-input',x['sha256'])
# Direct native/runtime dependencies and exact local input corpus.
build=json.loads(read(P/'build.json'))
for p,h in build['direct_libraries'].items():add(p,'recorded-direct-build-library',h)
corpus=json.loads(read(P/'full1609-identities.json'));assert len(corpus)==1609
for x in corpus:add(Path('/home/sgusev/minlp-bench-data/minlplib/nl')/x['name'],'full1609-frozen-input',x['sha256'])
# Capture all hash-bound external paths in the original upstream JSON records.
# Package-relative paths already belong to the exhaustive original packet inventories.
external=[]
def scan(x,owner):
 if isinstance(x,list):
  for a in x:scan(a,owner)
 elif isinstance(x,dict):
  if isinstance(x.get('path'),str) and x['path'].startswith('/') and isinstance(x.get('sha256'),str) and len(x['sha256'])==64:
   external.append((x['path'],x['sha256'],owner))
  for k,v in x.items():
   if k.startswith('/') and isinstance(v,str) and re.fullmatch('[0-9a-f]{64}',v):external.append((k,v,owner))
   scan(v,owner)
for p in [P/f for f in packetset if f.endswith('.json')]+[Path(p) for p in upstream if p.endswith('.json')]:
 try:scan(json.loads(read(p)),str(p))
 except (ValueError,UnicodeDecodeError):pass
for p,h,owner in sorted(set(external)):
 if (p,h) in by_source:continue
 path=Path(p)
 if path.is_file() and sha(read(path))==h:add(path,'hash-bound-external-dependency',h)
 else:
  # Exact historical dependency may have moved; resolve by content from the published tree.
  for dest,enc,manifest in refs.get(h,[]):
   try:raw=git(R,'show',PUB+':'+dest);b=gzip.decompress(raw) if enc=='gzip' else raw
   except (subprocess.CalledProcessError,OSError):continue
   if sha(b)==h:store_bytes(p,b,'historical-hash-bound-dependency',h);break
  else:excluded.append({'source':p,'source_sha256':h,'referenced_by':owner,'action':'omitted-external-recorded-dependency','reason':'Historical external path is absent or has different current bytes; original binding is preserved. This proposal makes no new build/runtime or relocated-replay attestation.'})
# Exact release authority and gate before code, retrieved from immutable report if superseded.
release=W/'next-launch-briefs/released-scip-jc04.json';add(release,'ROOT-before-code-release','8ef01f31b7b9cec6440d39d5de3bf9ba38acf7754369e2d5bf9eafc058ba84c3')
rd=json.loads(read(release));gatepath=rd['theory_and_diagnostic_actual_report_gate'];rel=str(Path(gatepath).relative_to(R));b=git(R,'show',rd['published_report_commit']+':'+rel)
store_bytes('report@'+rd['published_report_commit']+':'+rel,b,'actual-report-gate-before-code',rd['gate_sha256'],origin_git={'repository':str(R),'commit':rd['published_report_commit'],'path':rel,'blob':git(R,'rev-parse',rd['published_report_commit']+':'+rel).decode().strip()})
for f,h in rd['components_sha256'].items():
 b=git(R,'show',rd['published_report_commit']+':'+f);store_bytes('report@'+rd['published_report_commit']+':'+f,b,'before-code-published-science',h)
for n in ['next-launch-briefs/common.md','next-launch-briefs/scip-jc04.md','jc07-bt04-root/published-verification.json']:
 if (W/n).is_file():add(W/n,'ROOT-release-context')
add(preserve,'local-user-file-custody-manifest')
for f in ['PROTOCOL.md','README.md','report/README.md','report/tools/README.md','report/main.tex','report/chapters/shared-scalar-graphs.tex','report/chapters/evidence/shared-scalar-graphs.tex','report/chapters/late-native-diagnostics.tex','report/chapters/development-status.tex']:
 add(R/f,'report-context')
write(T/'copy-omission-manifest.json',{'schema':1,'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'All 215 sealed author packet files, all 316 before-manifest theory/diagnostic/OT02 files, complete 2928-file AB5 source identity, 439 release inputs, direct libraries, full 1609 NL inputs, hash-bound external dependencies and explicit omissions. Existing exact published 9b332a9f objects preferred; no original writer/checker/native/solver run executed.','published_report_commit':PUB,'original_packet_count':len(packetset),'files':rows,'omissions':excluded,'runtime_limit':'Preserved original commands and path/hash identities do not promise relocated execution, a fresh full rebuild or transitive runtime attestation.'})
write(T/'original-input-identities.json',{'schema':1,'packet_root':str(P),'packet_files':{f:sha(read(P/f)) for f in sorted(packetset)},'content_manifest_sha256':sha(read(P/'content-manifest.json')),'final_manifest_sha256':sha(read(P/'final-manifest.json')),'ready_sha256':sha(read(P/'ready.json')),'upstream_before_sha256':sha(read(P/'upstream-before.json')),'upstream_files':upstream,'release_receipt_sha256':sha(read(release)),'preserved_worktree_sha256':sha(read(preserve)),'published_report_commit':PUB,'published_PDF_sha256':'6699a9d44cbc333aa184ebf4031d51420ec325d883062ed56c6c08b4b4e60a68','published_PDF_pages':1028,'last_actual_ROOT_gate_sha256':'52615f7c0f2b4204ce9185bdd920a1d27992cbc4d9e442833e5c8f68d59df741','custody_sha256':'6477c1119bc28ebcbad39bf061e74e681bf946df4b6e1430bdbd7e3c15da8c92'})
write(O/'support/capture-summary.json',{'captured_entries':len(rows),'actions':dict(collections.Counter(x['action'] for x in rows)),'omissions':len(excluded),'omission_actions':dict(collections.Counter(x['action'] for x in excluded)),'stored_objects':len(objects),'stored_payload_bytes':sum(x['payload_bytes'] for x in objects.values()),'original_packet_files':len(packetset),'source_manifest_files':2928,'release_files':439,'corpus_files':1609,'original_payload_hashes_verified':174,'final_manifest_hashes_verified':212})
print(json.dumps(json.loads(read(O/'support/capture-summary.json')),indent=2))
