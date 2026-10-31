from pathlib import Path,PurePosixPath
import json,hashlib,subprocess,stat,os,csv,re,collections,gzip,io,tarfile,zipfile
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-scip-correction-results-41167673425';O=B/'scip-correction-results-root-preflight-20261031/independent';D=P/'proposed/report/data/scip-allocation-correction-41167673425';I=B/'scip-allocation-correction-DATA-intake-41167673425'
n=0

def ck(v,msg):
 global n
 n+=1
 if not v:raise AssertionError(msg)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hb(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text())
def dump(name,z):(O/name).write_text(json.dumps(z,indent=2)+'\n')
def safe(name):
 p=PurePosixPath(name);ck(not p.is_absolute() and '..' not in p.parts,'unsafe indexed path '+name)
 return p
# Current protected originals remain exact and outside the index delta; other ROOT paths may change.
prot=load(B/'preserved-worktree.json')['files']
for f,x in prot.items():ck(h(R/f)==x,'protected bytes '+f)
args=list(prot)
index={}
for rec in subprocess.check_output(['git','-C',str(R),'ls-files','--stage','-z','--',*args]).split(b'\0'):
 if rec:
  info,path=rec.split(b'\t',1);mode,oid,stage=info.split();ck(stage==b'0','protected unmerged');index[path.decode()]=(mode,oid)
head={}
for rec in subprocess.check_output(['git','-C',str(R),'ls-tree','-r','-z','HEAD','--',*args]).split(b'\0'):
 if rec:
  info,path=rec.split(b'\t',1);mode,kind,oid=info.split();head[path.decode()]=(mode,oid)
ck(index==head,'protected staged change')
seal=load(P/'SEAL.json');man=load(P/'output-manifest.json');ready=load(P/'ready.json');app=load(P/'ROOT-APPLY.json')
ck(h(P/'output-manifest.json')==seal['manifest_sha256'],'outer manifest');ck(h(P/'ready.json')==seal['ready_sha256'],'ready');ck(h(P/'ROOT-APPLY.json')==seal['root_apply_sha256'],'app');ck(len(man['files'])==seal['manifest_members']==5712,'outer count')
listed=set()
for x in man['files']:
 safe(x['path']);p=P/x['path'];listed.add(x['path']);s=p.lstat();ck(stat.S_IMODE(s.st_mode)==x['mode'],'mode '+x['path']);ck(s.st_mtime_ns==x['mtime_ns'],'mtime '+x['path'])
 if x['type']=='file':ck(p.is_file() and not p.is_symlink(),'regular '+x['path']);ck(s.st_size==x['bytes'] and h(p)==x['sha256'],'bytes '+x['path'])
 elif x['type']=='symlink':ck(p.is_symlink() and os.readlink(p)==x['link_target'],'link '+x['path'])
 else:raise AssertionError('Unexpected manifest type '+x['type'])
physical={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() or p.is_symlink()};ck(physical==listed|set(man['exact_top_level_excluded_controls']),'physical closure');ck(set(man['exact_top_level_excluded_controls'])=={'SEAL.json','output-manifest.json'},'exact self controls')
for name,digest in ready['bindings'].items():ck(h(P/name)==digest,'ready binding '+name)
for k in ['official_DATA_accepted','actual_report_integration_reviewed','baseline_transition_approved']:ck(ready[k] is False and seal[k] is False and app[k] is False,'closed gate '+k)
ck(ready['both_feature_holds'] and seal['both_feature_holds'] and app['both_feature_holds'],'both holds')
# Complete immutable intake and its own seal; do not execute its programs.
files={str(p.relative_to(I)):p for p in I.rglob('*') if p.is_file()};ck(len(files)==258,'intake count')
for f,p in files.items():ck(h(p)==h(D/'intake'/f),'intake exact '+f)
isel=load(D/'intake/SEAL.json');ck(h(D/'intake/output-manifest.json')==isel['manifest_sha256'],'intake manifest');ck(h(D/'intake/ready.json')==isel['ready_sha256'],'intake ready');ck(h(D/'intake/REPORT.md')==isel['report_sha256'],'intake report');ck(h(D/'intake/inputs/J/CAPTURE-SEAL.json')==seal['source_J_seal_sha256'],'J seal')
# Guarded operations are all exact, but current ROOT main/progress may be deliberately newer.
ck(len(app['operations'])==672,'operation count');guard=[];targets=set();edits=[]
for x in app['operations']:
 safe(x['target']);safe(x['payload']);ck(x['target'] not in targets,'duplicate target');targets.add(x['target']);src=P/x['payload'];dst=R/x['target'];ck(src.is_file() and src.stat().st_size==x['after_bytes'] and h(src)==x['after_sha256'],'operation payload '+x['target']);ck(src.stat().st_size<=32*1024*1024,'Git member size')
 if x['operation']=='add_absent':ck(not dst.exists() and not dst.is_symlink(),'new target already exists '+x['target']);ck(x['absence_marker_sha256']==hb(b'ABSENT\0'+x['target'].encode()),'absence marker')
 else:
  edits.append(x);old=subprocess.check_output(['git','-C',str(R),'show',app['report_context_head']+':'+x['target']]);ck(len(old)==x['before_bytes'] and hb(old)==x['before_sha256'],'captured parent '+x['target']);after=src.read_bytes()
  if x['operation']=='append_exact_prefix':
   ck(after.startswith(old),'progress prefix');extra=after[len(old):];ck(len(extra)==x['append_bytes'] and hb(extra)==x['append_sha256'],'exact appended pointer');dump('pointer-append.json',{'target':x['target'],'prefix_bytes':len(old),'append_sha256':hb(extra),'append_text':extra.decode(),'current_guard_matches':h(dst)==x['before_sha256']})
  elif x['operation']=='replace_exact':
   extra=b'\\include{chapters/scip-correction-results-41167673425}\n\n';ck(after==old.replace(b'\\appendix',extra+b'\\appendix',1),'main include only')
  else:raise AssertionError('unexpected operation')
  guard.append({'target':x['target'],'before_sha256':x['before_sha256'],'current_sha256':h(dst),'matches_captured_guard':h(dst)==x['before_sha256'],'disposition':'ROOT must explicitly compose only affected include/append against current bytes if guard is stale.'})
ck(len(edits)==2,'sole two existing edits');dump('application-preflight.json',{'operations':672,'add_absent':670,'edits':guard,'ROOT_source_parent':app['report_context_head'],'current_HEAD':subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip(),'all_new_targets_absent':True,'all_exact_payloads_verified':True,'literal_application_permitted':all(g['matches_captured_guard'] for g in guard)})
# Retained metadata and source archive can be decoded using data-only stdlib operations.
inputs=load(D/'preparation/input-index.json')
for x in inputs['files']:
 safe(x['copy']);p=P/x['copy'];s=p.lstat();ck(stat.S_IMODE(s.st_mode)==x['mode'] and s.st_mtime_ns==x['mtime_ns'],'input metadata '+x['copy'])
 if x['type']=='file':ck(p.stat().st_size==x['bytes'] and h(p)==x['sha256'],'input bytes '+x['copy'])
 elif x['type']=='symlink':ck(os.readlink(p)==x['link_target'],'input symlink')
 else:raise AssertionError('input type')
resolver=load(D/'logical-path-resolver.json')
for x in resolver['intake_aliases']:ck(h(D/x['copy'])==x['sha256'],'logical alias '+x['copy'])
archive=load(D/'source-archive/index.json');parts=[]
for x in archive['parts']:
 safe(x['path']);p=D/x['path'];ck(p.stat().st_size==x['bytes'] and h(p)==x['sha256'],'archive part');parts.append(p.read_bytes())
compressed=b''.join(parts);ck(hb(compressed)==archive['gzip_sha256'],'compressed archive');raw=gzip.decompress(compressed);ck(len(raw)==archive['bytes'] and hb(raw)==archive['sha256'],'source archive decoded')
identity=load(D/'intake/inputs/source-authority/source-identity.json');ck(identity['archive_sha256']==archive['sha256'],'source identity archive');ck(h(D/'intake/inputs/source-authority/from-ab5.patch')==identity['patch_sha256'],'exact AB5 patch');member_map={};by_name={x['path']:x for x in archive['members']}
with tarfile.open(fileobj=io.BytesIO(raw),mode='r:') as tf:
 ts=tf.getmembers();ck(len(ts)==len(by_name)==3186,'source member count')
 for t in ts:
  safe(t.name);x=by_name[t.name];ck(t.size==x['bytes'] and t.mode==x['mode'] and t.mtime==x['mtime_seconds'] and t.linkname==x['link_target'] and t.type.decode()==x['type'],'tar metadata '+t.name)
  if t.isfile():
   data=tf.extractfile(t).read();ck(hb(data)==x['sha256'],'tar contents '+t.name);member_map[t.name]=(b'100755' if t.mode&0o111 else b'100644',data)
  elif t.issym():
   # Link resolution is interpreted relative to its parent, confined to this source root.
   cur=list(PurePosixPath(t.name).parent.parts)
   for bit in PurePosixPath(t.linkname).parts:
    if bit=='..':ck(bool(cur),'link escapes source');cur.pop()
    elif bit!='.':cur.append(bit)
   member_map[t.name]=(b'120000',t.linkname.encode())
  else:ck(t.isdir(),'unexpected tar node')
for f,digest in identity['sources'].items():ck(hb(member_map[f][1])==digest,'changed source '+f)
# Reconstruct the Git root from all archived tracked files/symlinks, without reading a mutable checkout.
tree={}
for name,(mode,data) in member_map.items():
 cur=tree;bits=name.split('/')
 for b in bits[:-1]:cur=cur.setdefault(b,{})
 cur[bits[-1]]=(mode,hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).digest())
def tree_hash(cur):
 rows=[]
 for name,v in cur.items():
  if isinstance(v,dict):mode=b'40000';oid=tree_hash(v);key=(name+'/').encode()
  else:mode,oid=v;key=name.encode()
  rows.append((key,mode+b' '+name.encode()+b'\0'+oid))
 payload=b''.join(v for _,v in sorted(rows));return hashlib.sha1(b'tree '+str(len(payload)).encode()+b'\0'+payload).digest()
ck(tree_hash(tree).hex()==identity['tree'],'complete candidate Git tree')
# Existing source decisions are reused exactly, never reissued as current votes.
accept=load(D/'intake/inputs/scip-allocation-correction-dispatch-20261031/ROOT-source-acceptance.json');ck(accept['candidate']==identity['head'] and accept['base']==identity['base'],'source acceptance identity')
for v in accept['two_unconditional_SOURCE_reviews']:
 base=D/'intake/inputs/source-authority';ck(h(base/v['receipt'])==v['receipt_sha256'] and h(base/v['review'])==v['review_sha256'],'SOURCE receipt bytes');ck(v['subject_manifest_sha256']==h(base/'subject-manifest.json'),'SOURCE subject binding');ck(v['verdict']=='UNCONDITIONAL_SOURCE_PASS','recorded source status')
own=load(D/'own-history/index.json')
for x in own['files']:
 safe(x['gzip']);blob=D/'own-history'/x['gzip'];ck(h(blob)==x['gzip_sha256'],'history compressed');data=gzip.decompress(blob.read_bytes());ck(len(data)==x['bytes'] and hb(data)==x['sha256'],'history recovery');orig=P/x['original_private_path'];ck(orig.read_bytes()==data,'history original equivalence')
# Raw ZIPs: all 13 members decode to indexed exact copies. Standard run files are the bench ZIP bytes.
zips=[('13030118495-bench-41167673425','13030118495-bench-41167673425.zip'),('workflow-logs','workflow-logs.zip')];zip_count=0
for tag,name in zips:
 members=load(D/('intake/authentication/'+tag+'.members.json'));idx={x['name']:x for x in members}
 with zipfile.ZipFile(D/'intake/inputs/J/raw'/name) as z:
  ck(set(z.namelist())==set(idx),'ZIP closure '+tag)
  for item in z.infolist():
   x=idx[item.filename];data=z.read(item.filename);ck(len(data)==x['bytes'] and hb(data)==x['sha256'] and item.CRC==x['crc'],'ZIP member '+item.filename);ck((D/'intake'/x['copy']).read_bytes()==data,'extracted ZIP copy');zip_count+=1
   if tag.startswith('1303'):ck((D/'41167673425'/item.filename).read_bytes()==data,'standard run copy')
# Primary rendered source table directly joins every CSV field; no reclassification or decision.
rows=list(csv.DictReader((D/'41167673425/instances.csv').open()));ck(len(rows)==1609,'paired CSV rows');rawrows=[json.loads(t) for t in (D/'41167673425/results.jsonl').read_text().splitlines()];ck(len(rawrows)==3218,'raw arms');ck(collections.Counter(x['name'] for x in rawrows)==collections.Counter({x['instance']:2 for x in rows}),'complete paired raw identities')
table=P/'proposed/report/chapters/evidence/scip-correction-41167673425/all-pairs.tex';lines=[s for s in table.read_text().splitlines() if s.startswith('\\texttt{\\seqsplit{')];ck(len(lines)==1609,'primary TeX rows')
for source,line in zip(rows,lines):
 cells=line.split(' & ');name=cells[0][len('\\texttt{\\seqsplit{'):-2].replace('\\_','_');ck(name==source['instance'],'TeX row identity');vals=cells[1:];vals[-1]=re.sub(r'\s+\\\\.*$','',vals[-1]);expected=[source[k] or '--' for k in ['base_class','base_time','base_gap','base_nodes','cand_class','cand_time','cand_gap','cand_nodes']];ck(vals==expected,'TeX primary field '+name)
limits=[x for x in rows if x['base_class']=='limit' and x['cand_class']=='limit'];ck(len(limits)==800,'limit rows');ck(sum(bool(x['ref_primal']) for x in limits)==757,'finite reference cells');ck(table.read_text().count('sense ')==800,'all supplemental row sources')
# All binding snapshots stay unmodified at exit.
for f,x in prot.items():ck(h(R/f)==x,'exit protected '+f)
dump('checks.json',{'status':'PASS_BOUNDED_PRIVATE_PREFLIGHT','checks':n,'manifest_members':5712,'application_operations':672,'source_archive_members_decoded':3186,'source_tree_reconstructed':identity['tree'],'source_files_and_symlinks':len(member_map),'input_index_files':len(inputs['files']),'history_objects_decoded':len(own['files']),'ZIP_members_decoded':zip_count,'pairs':1609,'raw_arms':3218,'primary_table_rows_exact':1609,'limit_rows':800,'reference_cells':757,'official_DATA_vote':False,'actual_report_integration_reviewed':False,'baseline_transition_approved':False,'both_feature_holds':True,'protected_exact_UNSTAGED':476})
print(json.dumps({'status':'PASS','checks':n,'application_guard_composition_required':any(not x['matches_captured_guard'] for x in guard)}))
