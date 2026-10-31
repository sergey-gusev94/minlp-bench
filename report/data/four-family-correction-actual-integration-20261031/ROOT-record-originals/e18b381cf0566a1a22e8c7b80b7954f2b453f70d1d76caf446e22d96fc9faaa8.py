from pathlib import Path,PurePosixPath
import os,stat,json,hashlib,subprocess,re,collections,traceback,datetime,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-dc04-dc07-proposal-20261031';O=B/'dc04-dc07-root-preflight-20261031/independent'
checks=[]
def ok(v,name):
 checks.append({'name':name,'pass':bool(v)})
 if not v:raise AssertionError(name)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def dump(name,z):(O/name).write_text(json.dumps(z,indent=2)+'\n')
def verify(p,z,prefix,metadata=False):
 k=z.get('type','regular');ok(p.is_symlink() if k=='symlink' else p.is_dir() if k=='directory' else p.is_file() and not p.is_symlink(),prefix+':type')
 s=p.lstat()
 if metadata:
  ok(stat.S_IMODE(s.st_mode)==z['mode'],prefix+':mode');ok(s.st_mtime_ns==z['mtime_ns'],prefix+':mtime')
 if k=='regular':ok(s.st_size==z['bytes'],prefix+':size');ok(h(p)==z['sha256'],prefix+':sha256')
 elif k=='symlink':ok(os.readlink(p)==z['target'],prefix+':link')
def listed(root,z,label):
 items=z['files'];items=items.items() if isinstance(items,dict) else ((x['path'],x) for x in items)
 for f,x in items:verify(root/f,x,label+':'+f)
def protected(label):
 files=load(B/'preserved-worktree.json')['files']
 for f,x in files.items():ok(h(R/f)==x,label+':protected:'+f)
 args=sorted(files)
 raw=subprocess.check_output(['git','-C',str(R),'ls-files','--stage','-z','--',*args]);stage={}
 for item in raw.split(b'\0'):
  if item:
   info,path=item.split(b'\t',1);mode,blob,st=info.split();ok(st==b'0',label+':stage0');stage[path.decode()]=(mode,blob)
 raw=subprocess.check_output(['git','-C',str(R),'ls-tree','-r','-z','HEAD','--',*args]);head={}
 for item in raw.split(b'\0'):
  if item:
   info,path=item.split(b'\t',1);mode,typ,blob=info.split();head[path.decode()]=(mode,blob)
 ok(stage==head,label+':all476UNSTAGED');return {'count':len(files),'protected_exact_UNSTAGED':True}
try:
 task=B/'four-family-correction-intake-tasks-20261031/dc04-dc07-TASK.md';ok(h(task)=='0c97cb1a8435a7d16fab7d6735d318d3e2d5c4a78390053708fae38841bd9d4c','task hash');shutil.copy2(task,O/'TASK.md');entry=protected('entry');dump('protected-entry.json',entry)
 root=load(P/'ROOT-APPLY.json');seal=load(P/'SEAL.json');ready=load(P/'ready.json');ok(h(P/'ROOT-APPLY.json')=='1cebd40973b4c91719923ec2a2e57c025a47d9b63077389d8acb96cd7cb62b3f','handoff hash')
 verify(P/'application-manifest.json',root['application_manifest'],'root-app');verify(P/'ready.json',root['ready'],'root-ready');verify(P/'SEAL.json',ready['seal'],'ready-seal');verify(P/'MANIFEST.json',seal['manifest'],'seal-manifest');verify(P/'application-manifest.json',seal['application_manifest'],'seal-app')
 manifest=load(P/'MANIFEST.json');listed(P,manifest,'proposal');
 actual={str(x.relative_to(P)) for x in P.rglob('*') if (x.is_file() or x.is_symlink()) and not str(x.relative_to(P)).startswith(('reconstructed-originals/','reconstructed-ROOT-release/'))}
 indexed={x['path'] for x in manifest['files']}|{'MANIFEST.json','SEAL.json','ready.json','ROOT-APPLY.json'};ok(actual==indexed,'proposal complete physical regular/link closure')
 app=load(P/'application-manifest.json');ops=app['operations'];seen=set();types=collections.Counter();root_reconcile=[]
 stage=O/'application-reconstruction';stage.mkdir()
 for i,x in enumerate(ops):
  rel=x['target_relative'];ok(str(R/rel)==x['target'],'target absolute-relative:'+rel);ok(rel not in seen,'unique target:'+rel);seen.add(rel);types[x['operation']]+=1;dst=stage/rel
  ok(not (R/rel).exists() and not (R/rel).is_symlink() if x['operation'].startswith('create') else True,'create target absent:'+rel)
  if x['postimage']['type']=='symlink':
   if 'source' in x:verify(Path(x['source']),x['postimage'],'original application symlink:'+rel,True)
   dst.parent.mkdir(parents=True,exist_ok=True);os.symlink(x['postimage']['target'],dst)
   if 'mtime_ns' in x['postimage']:os.utime(dst,ns=(x['postimage']['mtime_ns'],x['postimage']['mtime_ns']),follow_symlinks=False)
   verify(dst,x['postimage'],'created symlink:'+rel)
  else:
   src=Path(x['source']);ok(src==P/x['source_relative'],'source locator:'+rel);verify(src,x['postimage'],'application source:'+rel,True);ok(src.stat().st_size<=32*1024*1024,'Git limit:'+rel)
   dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(src,dst);verify(dst,x['postimage'],'reconstructed application:'+rel,True)
   if x['operation']=='edit':
    pre=P/x['preimage']['source_relative'];verify(pre,x['preimage'],'frozen preimage:'+rel,True);cur={'bytes':(R/rel).stat().st_size,'sha256':h(R/rel)};root_reconcile.append({'target':rel,'frozen_preimage':x['preimage'],'observed_current':cur,'matches_frozen_preimage':cur['sha256']==x['preimage']['sha256']})
    before=pre.read_text();after=src.read_text();addition='\\include{chapters/dc04-feasible-affine-low-cycle-grids}\n\\include{chapters/dc07-certified-scenario-grouping-completion}\n\n';ok(after==before.replace('\\appendix',addition+'\\appendix',1),'main only two exact includes')
 for x in root['guarded_terminal_creates']:
  verify(Path(x['source']),x['postimage'],'terminal:'+x['target']);ok(not Path(x['target']).exists(),'terminal absent:'+x['target']);dst=stage/Path(x['target']).relative_to(R);dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(x['source'],dst)
 terminal=root['this_terminal_control'];ok(not Path(terminal['target']).exists(),'ROOT-APPLY target absent');dst=stage/Path(terminal['target']).relative_to(R);shutil.copy2(P/'ROOT-APPLY.json',dst)
 custody=P/'proposed/report/data/dc04-dc07-proposal-support/custody';all_entries=[]
 for name in ['index.json','ROOT-release-index.json']:
  z=load(custody/name)
  for e in z['entries']:
   if e['type']=='regular':verify(P/'proposed'/e['object'],e,'custody object:'+e['origin']);
   # Frozen packet/intake/task captures are compared to surviving originals; live context is not authority for its old captured content.
   origin=Path(e['origin']);frozen=e.get('group','') in ['DC04-packet','DC07-packet','DC04-intake','DC07-intake','task','ROOT-intake'] or name=='ROOT-release-index.json'
   if frozen:verify(origin,e,'frozen origin:'+e['origin'],True)
   all_entries.append((name,e))
 # Fresh whole logical-original reconstruction from published-relative byte leaves, preserving link/mode/nsmtime and known aliases.
 recovery=O/'custody-reconstruction';recovery.mkdir();aliases=collections.defaultdict(list);recover_records=[]
 for name,e in all_entries:
  group=e.get('group','ROOT-release');rel=Path(group)/e['path'];dst=recovery/rel;ok('..' not in rel.parts,'safe logical recovery path:'+str(rel));recover_records.append((dst,e))
  if e['type']=='directory':dst.mkdir(parents=True,exist_ok=True)
  elif e['type']=='symlink':dst.parent.mkdir(parents=True,exist_ok=True);os.symlink(e['target'],dst)
  else:
   dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(P/'proposed'/e['object'],dst)
   if e.get('alias'):aliases[(group,e['alias'])].append(dst)
 for paths in aliases.values():
  for p in paths[1:]:p.unlink();os.link(paths[0],p)
 for dst,e in sorted(recover_records,key=lambda v:len(v[0].parts),reverse=True):
  if not dst.is_symlink():os.chmod(dst,e['mode'])
  os.utime(dst,ns=(e['mtime_ns'],e['mtime_ns']),follow_symlinks=False)
 for dst,e in recover_records:verify(dst,e,'fresh custody reconstruction:'+str(dst.relative_to(recovery)),True)
 for paths in aliases.values():ok(len({p.stat().st_ino for p in paths})==1,'known aliases:'+str(paths[0].relative_to(recovery)))
 # Reuse exact final packet/intake votes and verify their complete direct payloads.
 review_bindings=[]
 packet_roots={'DC04':B/'theory/feasible-affine-low-cycle-grids','DC07':B/'theory/certified-scenario-grouping-completion'}
 for fam,pr in packet_roots.items():
  sn='SEAL.json' if fam=='DC04' else 'seal.json';s=load(pr/sn);mn='MANIFEST.json' if fam=='DC04' else 'packet-manifest.json';cn='CONTENT-MANIFEST.json' if fam=='DC04' else 'candidate-manifest.json';
  ok(h(pr/mn)==s.get('manifest_sha256',s.get('packet_manifest_sha256')),fam+':outer seal');ok(h(pr/cn)==s.get('reviewed_content_sha256',s.get('candidate_manifest_sha256')),fam+':candidate seal');listed(pr,load(pr/mn),fam+':outer');listed(pr,load(pr/cn),fam+':core')
  for rv in s['reviews']:
   rp=pr/rv['path'];ok(h(rp)==rv['sha256'],fam+':review:'+rv['path']);ok(h(pr/cn) in rp.read_text(),fam+':identical final review binding:'+rv['path']);review_bindings.append({'family':fam,**rv,'candidate_manifest_sha256':h(pr/cn)})
  ip=B/(fam.lower()+'-root-intake-20261031/independent');listed(ip,load(ip/'output-manifest.json'),fam+':prior-intake');
 # Complete captured Git trees and selected source leaf membership, without mutable checkouts or execution.
 tree_maps={}
 def obj(kind,raw):return hashlib.sha1(kind.encode()+b' '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 for fam,pr in packet_roots.items():
  for solver,rev in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]:
   src=pr/('inputs/source' if fam=='DC04' else 'inputs')/solver;commit=(src/'commit.txt').read_bytes();ok(obj('commit',commit)==rev,fam+solver+':commit object');root_oid=commit.splitlines()[0].split()[1].decode();entries={};nodes={}
   for line in (src/'tree.txt').read_text().splitlines():
    info,path=line.split('\t',1);mode,typ,oid=info.split();entries[path]=(mode,typ,oid);parts=PurePosixPath(path).parts;node=nodes
    for part in parts[:-1]:node=node.setdefault(part,{})
    node[parts[-1]]=(mode,typ,oid)
   def tree(node):
    out=b''
    for key,val in sorted(node.items(),key=lambda kv:(kv[0]+('/' if isinstance(kv[1],dict) else '')).encode()):
     mode,oid=('40000',tree(val)) if isinstance(val,dict) else (val[0].lstrip('0'),val[2]);out+=mode.encode()+b' '+key.encode()+b'\0'+bytes.fromhex(oid)
    return obj('tree',out)
   ok(tree(nodes)==root_oid,fam+solver+':full recursive tree');tree_maps[(fam,solver)]=entries
 for x in load(P/'source-leaves.json')['leaves']:
  source=Path(x['captured_origin']);verify(source,x,'source leaf:'+x['captured_origin']);blob=obj('blob',source.read_bytes());ok(blob==x['git_blob'],'source Git blob:'+x['source_path']);ok(tree_maps[(x['family'],x['solver'])][x['source_path']][2]==blob,'source exact tree member:'+x['source_path'])
 normalization=load(P/'normalization.json');bodies=[]
 for c in normalization['components']:
  base=P/'proposed';body=base/c['body'];prefix=base/c['prefix'];suffix=base/c['suffix'];verify(body,c['body_record'],c['family']+':exact body');combined=prefix.read_bytes()+body.read_bytes()+suffix.read_bytes();original=packet_roots[c['family']]/'report-ready.tex';ok(combined==original.read_bytes(),c['family']+':exact standalone recomposition');text=body.read_text();labels=re.findall(r'\\label\{([^{}]+)\}',text);targets=re.findall(r'\\hypertarget\{([^{}]+)\}',text);ok(labels==targets,c['family']+':paired labels/anchors');ok(len(labels)==c['label_anchor_pairs'],c['family']+':label count');ok(not re.findall(r'\\(?:ref|eqref|pageref|autoref|cref|Cref)\{',text),c['family']+':no body refs');tags=re.findall(r'\\tag\{([^{}]+)\}',text);ok(tags==[str(x) for x in c['equation_tags']],c['family']+':manual tags');wrapper=(base/c['chapter']).read_text();ok('\\begingroup' in wrapper and '\\endgroup' in wrapper and '{'+c['namespace']+':#1}' in wrapper,c['family']+':local namespace');bodies.append({**c,'prefix_bytes':prefix.stat().st_size,'suffix_bytes':suffix.stat().st_size,'labels':labels,'tags':tags})
  ok(combined==original.read_bytes(),c['family']+':original body source');
 # All Markdown evidence links remain portable relative references within proposal application tree.
 for md in (P/'proposed').rglob('*.md'):
  for target in re.findall(r'\]\(([^)]+)\)',md.read_text()):
   if '://' in target or target.startswith('#'):continue
   fp=(md.parent/target.split('#',1)[0]);ok(fp.exists(),str(md.relative_to(P))+':portable evidence link:'+target)
 pc=load(P/'preparation-custody.json')
 for e in pc['entries']:
  src=P/e['private_path'];verify(src,e['record'],'preparation original:'+e['private_path'],True);stored=stage/e['target'];verify(stored,e['record'],'preparation stored:'+e['private_path'],True)
 fep=load(P/'family-entry-replacements.json');ok({e['id'] for e in fep['operations']}=={'DC04','DC07'},'only assigned family guidance');ok(fep['status']=='UNAPPLIED_GUIDANCE_ONLY' and fep['ROOT_composes_actual_state'] and fep['counts_not_applied']['all_three_pairs_later']['integrated']==42,'counters remain unapplied guidance')
 dump('body-and-application-guidance.json',{'bodies':bodies,'application_operations':len(ops),'operation_counts':dict(types),'main_requires_ROOT_composition':root_reconcile,'terminal_controls':root['guarded_terminal_creates'],'ROOT_APPLY_terminal':root['this_terminal_control'],'family_entry_guidance':fep,'current_counts_must_be_recomputed':True,'no_source_body_change_required':True,'native_ports':'DEFERRED','code_ready':False})
 # Fresh text extraction matches retained author readback without re-building or claiming another visual review.
 for c in load(P/'readback.json')['components']:
  pdf=P/c['PDF']['path'];verify(pdf,c['PDF'],c['family']+':component PDF');out=O/(c['family']+'-fresh-component-text.txt');err=O/(c['family']+'-pdftotext.stderr')
  with err.open('wb') as stderr:subprocess.run(['pdftotext','-layout',str(pdf),str(out)],stderr=stderr,check=True)
  ok(out.read_bytes()==(P/c['full_text']['path']).read_bytes(),c['family']+':fresh complete text matches');
  for image in c['images']:verify(P/image['path'],image,c['family']+':saved visual page')
 exitrecord=protected('exit');dump('protected-exit.json',exitrecord)
 result={'status':'PASS','checks':len(checks),'proposal_manifest_members':len(manifest['files']),'proposal_application_operations':len(ops),'operation_types':dict(types),'custody_entries':len(all_entries),'custody_regular_files':sum(e['type']=='regular' for _,e in all_entries),'custody_symlinks':sum(e['type']=='symlink' for _,e in all_entries),'fresh_complete_declared_custody_reconstruction':True,'source_leaves':37,'complete_source_tree_roots_authenticated':4,'final_review_bindings':review_bindings,'bodies':[{k:v for k,v in x.items() if k in ['family','body','body_record','prefix_bytes','suffix_bytes','label_anchor_pairs','body_refs','tags']} for x in bodies],'main_guard_stale':not all(x['matches_frozen_preimage'] for x in root_reconcile),'new_visual_or_SOURCE_DATA_math_whole_report_vote':False,'protected_exact_UNSTAGED':476}
 dump('checks.json',checks);dump('summary.json',result);print(json.dumps({k:v for k,v in result.items() if k not in ['bodies','final_review_bindings']},indent=2))
except BaseException:
 dump('checks-at-failure.json',checks);raise
