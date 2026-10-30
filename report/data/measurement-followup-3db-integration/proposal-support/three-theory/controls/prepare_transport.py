"""Transport bytes and inspect documentary bindings. Never execute source programs."""
from pathlib import Path
import hashlib,json,gzip,subprocess,re,collections
OUT=Path(__file__).resolve().parents[1]
BASE=OUT.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
COMMIT='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
DATA=OUT/'proposed/report/data/im08-bt02-bt10-theory'
PACKETS={'IM08':'interface-preserving-dominance','BT02':'face-first-protected-box','BT10':'pooling-floor-event-transfer'}
def sha(b):return hashlib.sha256(b).hexdigest()
def ident(b):return {'bytes':len(b),'sha256':sha(b)}
def write_json(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def git(*args,cwd=R):return subprocess.check_output(['git',*args],cwd=cwd)
def blob(b):return hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()
# Only named source files, no environment or directory-corpus duplication.
sources=[]; byid={}; seals=[]
for fam,slug in PACKETS.items():
 p=BASE/'theory'/slug
 for f in sorted(p.rglob('*')):
  if f.is_file():
   if f.is_symlink():raise ValueError('unexpected symlink '+str(f))
   b=f.read_bytes(); rec={'id':fam+':packet:'+str(f.relative_to(p)),'family':fam,'kind':'packet','origin':str(f),'original_relative_path':str(f.relative_to(p)),**ident(b)}
   sources.append((rec,b));byid[rec['id']]=(rec,b)
 seals.append({'family':fam,'packet_root':str(p),'files':[{'path':str(f.relative_to(p)),**ident(f.read_bytes())} for f in sorted(p.rglob('*')) if f.is_file()]})
# External BT10 dependencies are not contained in the packet: capture all named records.
bt10=json.loads((BASE/'theory/pooling-floor-event-transfer/source-manifest.json').read_text())
for f in bt10['local_files']:
 p=Path(f['path']);b=p.read_bytes()
 if ident(b)!={'bytes':f['bytes'],'sha256':f['sha256']}:raise ValueError('external source identity '+str(p))
 rec={'id':'BT10:external:'+str(p),'family':'BT10','kind':'external_named_source','origin':str(p),**ident(b)}
 sources.append((rec,b));byid[rec['id']]=(rec,b)
for f in bt10['native_blobs']:
 b=git('show',f['commit']+':'+f['path'],cwd=Path(f['repository']))
 if ident(b)!={'bytes':f['bytes'],'sha256':f['sha256']} or blob(b)!=f['blob_oid']:raise ValueError('native identity')
 rec={'id':'BT10:native:'+f['repository']+':'+f['path'],'family':'BT10','kind':'native_frozen_blob','origin':f['repository']+'@'+f['commit']+':'+f['path'],'native_reference':f,**ident(b)}
 sources.append((rec,b));byid[rec['id']]=(rec,b)
# Parse every scientific/review JSON and verify every listed final/past payload entry.
bindings=[]
for fam,slug in PACKETS.items():
 p=BASE/'theory'/slug
 names={'IM08':['payload-manifest.json'],'BT02':['content-manifest.json'],'BT10':['review-target.json','history/r1/review-target.json']}[fam]
 for n in names:
  m=json.loads((p/n).read_text()); records=m.get('records',m.get('files',[]))
  # Historical manifest paths are relative to the historical directory.
  root=(p/n).parent
  for x in records:
   q=root/x['path'];b=q.read_bytes()
   if sha(b)!=x['sha256'] or ('bytes' in x and len(b)!=x['bytes']):raise ValueError('payload '+str(q))
  bindings.append({'family':fam,'manifest':n,**ident((p/n).read_bytes()),'verified_records':len(records)})
 # Frozen local source snapshots are authoritative even if mutable origin differs later.
 sm=json.loads((p/'source-manifest.json').read_text())
 for x in sm.get('records',sm.get('files',[])):
  name=x.get('snapshot',x.get('path'));q=p/name;b=q.read_bytes()
  if sha(b)!=x['sha256'] or ('bytes' in x and len(b)!=x['bytes']):raise ValueError('snapshot '+str(q))
# Index published names by Git blob OID. Published gzip references are tested after decoding.
tree=[]; rawrefs=collections.defaultdict(list)
for line in git('ls-tree','-r','--long',COMMIT).decode().splitlines():
 lhs,path=line.split('\t',1); mode,typ,oid,size=lhs.split()
 if typ=='blob':
  row={'path':path,'blob_oid':oid,'bytes':int(size)};tree.append(row);rawrefs[oid].append(row)
wanted={r['sha256'] for r,b in sources};gzrefs={}
gzrows=[x for x in tree if x['path'].endswith('.gz')]
proc=subprocess.Popen(['git','cat-file','--batch'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for row in gzrows:
 proc.stdin.write((row['blob_oid']+'\n').encode());proc.stdin.flush()
 header=proc.stdout.readline().decode().split();nb=int(header[2]);b=proc.stdout.read(nb);assert proc.stdout.read(1)==b'\n'
 try:d=gzip.decompress(b)
 except (OSError,EOFError):continue
 h=sha(d)
 if h in wanted:gzrefs.setdefault(h,{**row,'encoded_sha256':sha(b),'decoded_bytes':len(d),'decoded_sha256':h})
proc.stdin.close();proc.wait()
# Exact full author leaves are the body that will actually be included by the future report.
leaf_paths={};leaves=[]
for fam,slug in PACKETS.items():
 src=BASE/'theory'/slug/'report.tex';b=src.read_bytes()
 if b'\\documentclass' in b or b'\\begin{document}' in b:raise ValueError('unexpected standalone body')
 target=OUT/'proposed/report/chapters/evidence'/('im08-bt02-bt10-'+fam.lower()+'.tex');target.write_bytes(b)
 leaf_paths[fam]=str(target.relative_to(OUT/'proposed'))
 leaves.append({'family':fam,'source':str(src),'destination':leaf_paths[fam],**ident(b),'byte_identical':True,'body_extraction':False,'body_start_byte':0,'body_end_byte_exclusive':len(b)})
# Preserve every original packet path in a map. Large old reference bytes use immutable 3db refs.
inventory=[];stored={}
for rec,b in sources:
 x=dict(rec)
 # Packet author originals are preserved in the actual included author leaf, without a second copy.
 if rec['kind']=='packet' and rec['original_relative_path']=='report.tex':
  x['disposition']='included_author_leaf';x['destination']=leaf_paths[rec['family']]
 elif blob(b) in rawrefs:
  ref=sorted(rawrefs[blob(b)],key=lambda r:(len(r['path']),r['path']))[0]
  x['disposition']='immutable_published_git_ref';x['reference']={'repository':str(R),'commit':COMMIT,**ref,'encoding':'identity','decoded_sha256':sha(b),'decoded_bytes':len(b)}
 elif sha(b) in gzrefs:
  x['disposition']='immutable_published_git_ref';x['reference']={'repository':str(R),'commit':COMMIT,**gzrefs[sha(b)],'encoding':'gzip'}
 elif sha(b) in stored:
  x['disposition']='identical_transported_bytes';x.update(stored[sha(b)])
 else:
  if rec['kind']=='packet':rel='packets/'+rec['family']+'/'+rec['original_relative_path']
  else:rel='external/'+sha(b)[:16]+'/'+Path(rec['origin'].split(':')[-1]).name
  compress=len(b)>30000
  if compress:rel+='.gz';encoded=gzip.compress(b,compresslevel=9,mtime=0)
  else:encoded=b
  target=DATA/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(encoded)
  t={'destination':str(target.relative_to(OUT/'proposed')),'encoding':'gzip' if compress else 'identity','encoded_sha256':sha(encoded),'encoded_bytes':len(encoded)}
  x['disposition']='copy';x.update(t);stored[sha(b)]=t
 inventory.append(x)
write_json(DATA/'transport-inventory.json',{'schema':1,'scope':'Every packet file plus all 169 BT10 named local sources and six exact native blobs. No original file is altered. Deduplicated references preserve exact decoded bytes.','published_report_commit':COMMIT,'records':inventory,'omissions':[],'excluded_environment':'No virtualenv, complete repository/corpus, build environment, unlisted directories or recreated historical timing payloads are copied.'})
write_json(DATA/'author-leaf-identities.json',{'schema':1,'leaves':leaves,'new_preamble_requirements':[],'existing_requirements':['amsmath','amssymb','seqsplit','xurl/hyperref'],'label_strategy':'Three existing unique author labels retained; three new wrapper labels use the im08-bt02-bt10 prefix; no theorem environments or global macros introduced.'})
write_json(OUT/'controls/source-seal.json',{'schema':1,'packet_snapshots':seals,'external_sources':[r for r,b in sources if r['kind']!='packet'],'source_programs_executed':False})
# Context captures are contextual preimages only, never replacement files.
ctx=[]
for name in ['report/main.tex','README.md','report/chapters/development-status.tex','report/chapters/theory-roadmap.tex','report/chapters/evidence/current-work-remaining.tex','report/data/next-theory-im02-integration/work-remaining.json']:
 b=(R/name).read_bytes();dest=OUT/'context/root-at-read'/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
 pub=git('show',COMMIT+':'+name)
 ctx.append({'path':name,**ident(b),'context_copy':str(dest.relative_to(OUT)),'published_preimage':{'commit':COMMIT,**ident(pub)},'policy':'context only; ROOT merges its current text; do not replace or require the full worktree unchanged'})
write_json(OUT/'preimages.json',{'schema':1,'root':str(R),'published_report_commit':COMMIT,'contextual_preimages':ctx,'protected_preexisting_files':476,'policy':'No overwrite of any preexisting path. ROOT JC04/clock/FVextra edits are expected and preserved; no whole-worktree status equality condition.'})
# Read and parse all retained text as transport; the review log distinguishes semantic reading from hash inventory.
readrecords=[]
for rec,b in sources:
 try:t=b.decode('utf-8')
 except UnicodeDecodeError:
  readrecords.append({'id':rec['id'],'format':'binary','bytes':len(b)});continue
 row={'id':rec['id'],'format':'utf-8','lines':len(t.splitlines()),'characters':len(t),'bytes':len(b)}
 if Path(rec.get('original_relative_path',rec['origin'])).suffix=='.json':
  try:v=json.loads(t);row['json_valid']=True;row['top_level_type']=type(v).__name__
  except json.JSONDecodeError:row['json_valid']=False
 readrecords.append(row)
write_json(OUT/'logs/documentary-intake.json',{'schema':1,'records':readrecords,'payload_bindings':bindings,'all_bytes_read':True,'source_checker_or_solver_execution':False,'limit':'Reading/parsing/hash checks preserve and inspect documentary evidence; they do not rerun or independently prove the scientific receipts or establish whole-solver source review.'})
write_json(OUT/'logs/transport-preparation.json',{'schema':1,'source_records':len(sources),'packet_files':sum(r['kind']=='packet' for r,b in sources),'external_named_files':169,'external_native_blobs':6,'dispositions':dict(collections.Counter(r['disposition'] for r in inventory)),'raw_source_bytes':sum(len(b) for r,b in sources),'stored_distinct_objects':len(stored),'published_gzip_objects_inspected':len(gzrows),'payload_manifest_bindings':bindings,'scientific_programs_executed':0,'root_writes':0})
print(json.dumps({'source_records':len(sources),'leaves':leaves,'dispositions':dict(collections.Counter(r['disposition'] for r in inventory))},indent=2))
