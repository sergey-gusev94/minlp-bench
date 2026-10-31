from pathlib import Path
import json,hashlib,stat,os,subprocess,re,ast,collections,shutil,gzip
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-final-three-jc10-dc05-dc09-proposal-20261031';O=B/'final-three-root-preflight-20261031/independent';S=P/'validation/fresh-reconstruction/current-report';target_presence=[]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hb(b):return hashlib.sha256(b).hexdigest()
def dump(p,x):assert not p.exists(),p;p.write_text(json.dumps(x,indent=2)+'\n')
checks=[]
def ck(label,value):checks.append({'check':label,'pass':bool(value)});assert value,label
def read(p):return json.loads(p.read_text())
def normitems(z):
 f=z.get('files',z.get('members',z.get('payloads')))
 if isinstance(f,dict):return f.items()
 return ((x.get('path',x.get('name')),x) for x in f)
def verify_manifest(root,z,label):
 n=0
 for f,x in normitems(z):
  p=root/f;s=p.lstat();ck(label+' bytes '+f,s.st_size==x['bytes'] and h(p)==x['sha256']);n+=1
 return n
entry_head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip();staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x};prot=read(B/'preserved-worktree.json')['files']
for f,x in prot.items():ck('protected entry '+f,h(R/f)==x and f not in staged)
seal=read(P/'SEAL.json');ck('exact enclosing seal',h(P/'SEAL.json')=='38cfed2f05b9f2c0d98af86b09f5f53b21639886f6c4a5c02634fc6f2e8224d0');ck('outer manifest binding',h(P/'output-manifest.json')==seal['output_manifest_sha256']);ck('receipt binding',h(P/'receipt.json')==seal['receipt_sha256']);ck('handoff binding',h(P/'HANDOFF.md')==seal['handoff_sha256']);ck('application binding',h(P/'application-UNAPPLIED.json')==seal['application_sha256']);ck('custody binding',h(P/'custody/index.json')==seal['custody_index_sha256'])
outer=read(P/'output-manifest.json');n=verify_manifest(P,outer,'outer');ck('4363 payloads',n==4363)
for f,x in outer['files'].items():
 p=P/f;s=p.lstat();ck('outer type '+f,stat.S_ISREG(s.st_mode) and not p.is_symlink());ck('outer mode '+f,stat.S_IMODE(s.st_mode)==x['mode']);ck('outer nsmtime '+f,s.st_mtime_ns==x['mtime_ns']);ck('outer Git cap '+f,s.st_size<=32*1024*1024)
physical={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() or p.is_symlink()};ck('complete physical outer closure',physical==set(outer['files'])|{'output-manifest.json','SEAL.json'})
app=read(P/'application-UNAPPLIED.json');ck('initial expected HEAD',entry_head==app['expected_HEAD']);ck('initial current main guard',h(S/'report/main.tex')==app['expected_main_tex_sha256']);ck('1840 new operations',len(app['operations'])==1840);targets=[]
for x in app['operations']:
 src=P/x['source'];dst=R/x['target'];ck('safe target '+x['target'],not Path(x['target']).is_absolute() and '..' not in Path(x['target']).parts and x['target'].startswith('report/'));ck('safe source '+x['source'],not Path(x['source']).is_absolute() and '..' not in Path(x['source']).parts);ck('payload op '+x['target'],src.is_file() and not src.is_symlink() and src.stat().st_size==x['bytes'] and h(src)==x['sha256']);target_presence.append({'target':x['target'],'present_after_coordinated_ROOT_application':dst.exists() or dst.is_symlink()});ck('safe ancestors '+x['target'],not any(a.is_symlink() for a in dst.parents if a.is_relative_to(R)));targets.append(x['target'])
ck('unique targets',len(set(targets))==len(targets));inc=(P/app['main_edit']['source']).read_text();ck('three exact includes',inc.splitlines()==['\\include{chapters/jc10-final-evidence}','\\include{chapters/dc05-final-evidence}','\\include{chapters/dc09-final-evidence}','']);ck('include hash',h(P/app['main_edit']['source'])==app['main_edit']['sha256']);ck('one appendix anchor',(S/'report/main.tex').read_text().count(app['main_edit']['unique_anchor'])==1)
for f,x in app['stale_guards'].items():
 p=Path(f);p=S/p.relative_to(R) if p.is_relative_to(R) else p;ck('captured entry authority '+f,h(p)==x)
sourcebind=read(B/'four-family-correction-locator-delta-20261031/actual-input-binding.json');ck('binding provenance',h(B/'four-family-correction-locator-delta-20261031/actual-input-binding.json')==app['source_bindings_sha256']);ck('865 inputs',len(sourcebind['source_inputs'])==865)
for f,x in sourcebind['source_inputs'].items():ck('entry report source '+f,h(S/f)==x['sha256'])
# Complete new body normalization and family-local contracts.
bodymeta={};models={'jc10':('selected-conic-common-law-hulls',0,None,31817,'846dd563daa7de00906612c2b768d39de7bfd77b92a607dbe404f1fe10021d49',11,list(range(1,9))),'dc05':('certified-local-response-tables',1980,45431,43451,'2aa82d12c780f6f16c77636c3c0ba65be24b54ff6d8d4fc42980769baf9b717b',16,[]),'dc09':('fixed-charge-flow-approximation-compiler',522,42512,41990,'fce2e6e81e47bc568746a1355a079693d09edf3070c51670d197b52ab862b396',0,[])}
for fam,(folder,start,end,size,sha,pairs,tags) in models.items():
 original=B/'theory'/folder/'report-ready.tex';data=original.read_bytes();body=data[start:end];dest=P/'proposal/report/chapters/evidence'/(fam+'-complete-body.tex');ck('exact source body '+fam,dest.read_bytes()==body and len(body)==size and hb(body)==sha);ck('standalone recomposition '+fam,data[:start]+dest.read_bytes()+(data[end:] if end is not None else b'')==data)
 txt=body.decode();labels=re.findall(r'\\label\{([^}]+)\}',txt);anchors=re.findall(r'\\hypertarget\{([^}]+)\}',txt);refs=re.findall(r'\\(?:ref|eqref|autoref|hyperref)\b',txt);actualtags=[int(x) for x in re.findall(r'\\tag\{(\d+)\}',txt)];ck('label/target pairs '+fam,len(labels)==pairs and labels==anchors);ck('no body refs '+fam,not refs);ck('manual tags '+fam,actualtags==tags)
 wrapper=P/'proposal/report/chapters'/(fam+'-final-evidence.tex');w=wrapper.read_text();ck('body included '+fam,'\\input{chapters/evidence/'+fam+'-complete-body}' in w);ck('group-local helper '+fam,w.count('\\begingroup')==1 and w.count('\\endgroup')==1);ck('explicit native deferral '+fam,'Both native ports remain DEFERRED' in w and 'native\\_speed\\_established=false' in w)
 bodymeta[fam]={'body_path':str(dest.relative_to(P/'proposal')),'bytes':size,'sha256':sha,'source':str(original),'offsets':[start,len(data) if end is None else end],'prefix_bytes':start,'suffix_bytes':0 if end is None else len(data)-end,'label_anchor_pairs':pairs,'labels':labels,'ordinary_body_refs':len(refs),'manual_tags':actualtags,'verbatim_blocks':txt.count('\\begin{verbatim}'),'wrapper':str(wrapper.relative_to(P/'proposal')),'wrapper_sha256':h(wrapper),'exact_recomposition':True}
rows=read(P/'proposal'/app['family_rows_guidance']);snapshot=read(R/rows['target_current_snapshot']);ck('family snapshot pin',h(R/rows['target_current_snapshot'])==rows['expected_snapshot_sha256']);v=json.loads(json.dumps(snapshot));ck('only three replacements',len(rows['replacements'])==3 and {x['family'] for x in rows['replacements']}=={'JC10','DC05','DC09'})
for x in rows['replacements']:
 i=x['array_index'];ck('exact old row '+x['family'],v['families'][i]==x['expected_current_row']);v['families'][i]=x['proposed_row_if_ROOT_adopts'];leaf=v['families'][i]['report_leaf'];ck('row body hash '+x['family'],h(P/'proposal'/leaf['path'])==leaf['sha256']);ck('row native flags '+x['family'],not v['families'][i]['ready_for_code'] and not v['families'][i]['native_speed_established'])
ck('other42/order exact',[x for x in snapshot['families'] if x['family'] not in {'JC10','DC05','DC09'}]==[x for x in v['families'] if x['family'] not in {'JC10','DC05','DC09'}]);ck('seven admissions exact',v['accepted_first_admissions']==snapshot['accepted_first_admissions'] and len(v['accepted_first_admissions'])==7);ck('all45 if adopted',sum(bool(x['full_report_theory_packet']) for x in v['families'])==45)
# Current complete custody: fresh independent data-only reconstruction, no stored programs.
idx=read(P/'custody/index.json');recon=O/'fresh-reconstruction-v3';ck('new reconstruction target',not recon.exists());recon.mkdir();entrykeys=set();filescount=0;originaldir_drift=[];original_file_checks=0
for x in idx['entries']:
 root=x['root'];rel=x['path'];ck('safe custody path '+root+'/'+rel,root in idx['roots'] and not Path(rel).is_absolute() and '..' not in Path(rel).parts);key=(root,rel);ck('unique custody entry '+root+'/'+rel,key not in entrykeys);entrykeys.add(key);dst=recon/root/rel
 if x['type']=='directory':dst.mkdir(parents=True,exist_ok=True)
 elif x['type']=='file':
  dst.parent.mkdir(parents=True,exist_ok=True);payload=bytearray();offset=0
  for part in x['parts']:
   src=P/'custody'/part['locator'];raw=src.read_bytes();ck('part '+root+'/'+rel+' '+str(offset),part['offset']==offset and len(raw)==part['bytes'] and hb(raw)==part['sha256'] and len(raw)<=idx['part_limit_bytes']);payload.extend(raw);offset+=len(raw)
  ck('whole custody bytes '+root+'/'+rel,offset==x['bytes'] and hb(payload)==x['sha256']);dst.write_bytes(payload);filescount+=1
 else:raise AssertionError(('unexpected type',x['type']))
for x in sorted(idx['entries'],key=lambda y:len(Path(y['path']).parts),reverse=True):
 p=recon/x['root']/x['path'];os.chmod(p,x['mode']);os.utime(p,ns=(x['mtime_ns'],x['mtime_ns']))
for x in idx['entries']:
 p=recon/x['root']/x['path'];s=p.lstat();ck('recovered type '+x['root']+'/'+x['path'],('directory' if p.is_dir() else 'file')==x['type'] and not p.is_symlink());ck('recovered metadata '+x['root']+'/'+x['path'],stat.S_IMODE(s.st_mode)==x['mode'] and s.st_mtime_ns==x['mtime_ns'])
 original=(S if x['root']=='current-report' else Path(idx['roots'][x['root']]['original_path']))/x['path'];osrc=original.lstat()
 if x['type']=='file':
  ck('recovered hash '+x['root']+'/'+x['path'],s.st_size==x['bytes'] and h(p)==x['sha256']);ck('surviving original '+x['root']+'/'+x['path'],not original.is_symlink() and osrc.st_size==x['bytes'] and h(original)==x['sha256'] and stat.S_IMODE(osrc.st_mode)==x['mode'] and osrc.st_mtime_ns==x['mtime_ns']);original_file_checks+=1
 elif stat.S_IMODE(osrc.st_mode)!=x['mode'] or osrc.st_mtime_ns!=x['mtime_ns']:originaldir_drift.append({'root':x['root'],'path':x['path'],'captured_mode':x['mode'],'current_mode':stat.S_IMODE(osrc.st_mode),'captured_mtime_ns':x['mtime_ns'],'current_mtime_ns':osrc.st_mtime_ns})
actual={(root,str(p.relative_to(recon/root))) for root in idx['roots'] for p in [recon/root,*sorted((recon/root).rglob('*'))]};ck('fresh reconstruction exact closure',actual==entrykeys);ck('no known alias/symlink assertion',idx['known_hardlink_alias_groups']==[] and not any(x['type']=='symlink' for x in idx['entries']));ck('2389 custody regular files',filescount==2389);ck('2884 custody entries',len(entrykeys)==2884)
# Revalidate all declared nested manifests (read as data only).
finalbinding=read(P/'validation/final-evidence-bindings.json');nested=[]
for x in finalbinding['manifests']:
 root=Path(idx['roots'][x['root']]['original_path']);mp=root/x['manifest'];ck('nested manifest binding '+x['root']+'/'+x['manifest'],h(mp)==x['manifest_sha256']);count=verify_manifest(root,read(mp),x['root']+'/'+x['manifest']);ck('nested count '+x['manifest'],count==x['verified_members']);nested.append({'root':x['root'],'manifest':x['manifest'],'sha256':h(mp),'members':count})
# Authenticate immutable commit/tree roots and every selected blob without Git calls.
def gitobj(typ,b):return hashlib.sha1(typ+b' '+str(len(b)).encode()+b'\0'+b).hexdigest()
def tree_entries(p):
 out={}
 for line in p.read_bytes().splitlines():
  meta,name=line.split(b'\t',1);mode,typ,oid=meta.split()
  if name.startswith(b'"'):name=ast.literal_eval('b'+name.decode('ascii'))
  ck('flat leaf '+str(p)+' '+name.decode('utf8','surrogateescape'),typ in {b'blob',b'commit'} and name not in out);out[name]=(mode,oid.decode())
 return out
def root_tree(entries):
 root={}
 for path,record in entries.items():
  curr=root;parts=path.split(b'/')
  for part in parts[:-1]:curr=curr.setdefault(part,{})
  ck('unique tree terminal '+path.decode('utf8','surrogateescape'),parts[-1] not in curr);curr[parts[-1]]=record
 def rec(node):
  payload=b''
  for name,v in sorted(node.items(),key=lambda kv:kv[0]+(b'/' if isinstance(kv[1],dict) else b'')):
   mode,oid=(b'40000',rec(v)) if isinstance(v,dict) else v;payload+=mode.lstrip(b'0')+b' '+name+b'\0'+bytes.fromhex(oid)
  return gitobj(b'tree',payload)
 return rec(root)
trees={};treeproof=[]
for fam,(folder,*_) in models.items():
 root=B/'theory'/folder
 for solver,commit in [('discopt','8740242d1688072bd9b444cc106a5b2370ccad86'),('scip','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf')]+([('report','b458640466936c2764738b2d2366c9ae372c155a')] if fam=='jc10' else []):
  cp=root/'logs'/(solver+'-commit.stdout') if fam=='jc10' else root/'inputs/source'/solver/'commit.txt';tp=root/'logs'/(solver+'-tree.stdout') if fam=='jc10' else root/'inputs/source'/solver/'tree.txt';b=cp.read_bytes();ck('exact commit '+fam+'/'+solver,gitobj(b'commit',b)==commit);flat=tree_entries(tp);rt=root_tree(flat);expected=b.splitlines()[0].split()[1].decode();ck('complete tree root '+fam+'/'+solver,rt==expected);trees[(fam,solver)]=flat;treeproof.append({'family':fam,'solver':solver,'commit':commit,'tree':rt,'leaves':len(flat),'listing_sha256':h(tp)})
blobproof=[]
for fam,(folder,*_) in models.items():
 root=B/'theory'/folder
 if fam=='jc10':
  records=[]
  for x in read(root/'originals/index.json'):
   ck('JC10 original record '+x['retained'],h(root/x['retained'])==x['sha256'] and (root/x['retained']).stat().st_size==x['bytes'])
   if x['original'].startswith('git:'):
    path=x['original'].split('@',1)[1].split(':',1)[1];solver='discopt' if 'discopt-dev@' in x['original'] else 'scip' if 'scip-dev@' in x['original'] else 'report';records.append((solver,path,x['retained'],x))
 elif fam=='dc05':records=[(x['solver'],x['original'],x['frozen'],x) for x in read(root/'inputs/source-index.json')]
 else:records=[(x['solver'],x['path'],x['retained'],x) for x in read(root/'results/source-evidence.json')['identities']]
 for solver,path,retained,x in records:
  raw=(root/retained).read_bytes();oid=gitobj(b'blob',raw);ck('blob bytes '+fam+'/'+retained,len(raw)==x['bytes'] and hb(raw)==x['sha256']);ck('tree membership '+fam+'/'+retained,trees[(fam,solver)][path.encode()][1]==oid);ck('blob ID '+fam+'/'+retained,oid==x.get('git_blob',oid));blobproof.append({'family':fam,'solver':solver,'path':path,'retained':retained,'bytes':len(raw),'sha256':hb(raw),'git_blob':oid})
# Distinct final nonauthor opinions bind exact same final payload per family.
reviewproof=[]
jroot=B/'theory'/models['jc10'][0];target=h(jroot/'review-target.json');mv=read(jroot/'reviews/math/verdict.json');cv=read(jroot/'reviews/contract/review-manifest.json');ck('JC10 math target',target in [v for v in mv.values() if isinstance(v,str)]);ck('JC10 contract target',cv['target_sha256']==target)
for rel in ['reviews/math/review.md','reviews/contract/review.md']:reviewproof.append({'family':'JC10','review':rel,'sha256':h(jroot/rel),'target_sha256':target,'scope':'Existing qualified mathematical/affected-contract review only'})
droot=B/'theory'/models['dc05'][0];target=h(droot/'content-manifest.json')
for r in ['A','B']:
 z=read(droot/'reviews'/r/'final-binding.json');ck('DC05 final target '+r,z['content_manifest_sha256']==target and z['decision']=='accept_scoped_with_limitations');rp=droot/'reviews'/r/'review.md';expected=z.get('complete_review_sha256',z.get('review_sha256'));ck('DC05 review prose '+r,h(rp)==expected);reviewproof.append({'family':'DC05','review':str(rp.relative_to(droot)),'sha256':h(rp),'target_sha256':target,'scope':'Existing final scoped acceptance with limits'})
droot=B/'theory'/models['dc09'][0];target=h(droot/'candidate-manifest.json')
for r in ['A','B']:
 z=read(droot/'reviews'/r/'review.json');ck('DC09 final target '+r,z['candidate_manifest_sha256']==target and z['verdict'].startswith('ACCEPT'));rp=droot/'reviews'/r/'review.md';reviewproof.append({'family':'DC09','review':str(rp.relative_to(droot)),'sha256':h(rp),'target_sha256':target,'scope':'Existing conditional theory/affected-contract review only'})
# PDF text/metadata carriage only, no new personal image vote or LaTeX build.
pdf=P/'render/component-v1/component.pdf';r=read(P/'validation/component-readback.json');ck('component PDF hash',h(pdf)==r['PDF_sha256']);ck('29 full author page receipts',len(r['pages'])==29 and all(x['personally_text_read'] and x['personally_image_viewed'] for x in r['pages']));ck('recorded clean component presentation',r['overfull_boxes']==0 and r['missing_glyph_warnings']==0 and r['reference_or_duplicate_destination_warnings']==0);ck('scope false actual integration',not r['actual_report_integration_reviewed'])
final_staged={q.decode() for q in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if q}
for f,x in prot.items():ck('protected exit '+f,h(R/f)==x and f not in final_staged)
summary={'status':'PASS_BOUNDED_FINAL_EVIDENCE_PREFLIGHT','checks':len(checks),'outer_members':n,'application_new_file_ops':len(targets),'body_metadata':bodymeta,'custody':{'entries':len(entrykeys),'files':filescount,'directories':len(entrykeys)-filescount,'symlinks':0,'known_hardlink_alias_groups':0,'full_fresh_data_only_reconstruction':True,'source_or_authenticated_capture_regular_files_reverified':original_file_checks,'current_report_regular_source_compared_to_authenticated_capture_after_ROOT_advance':True,'original_directory_metadata_drift':originaldir_drift,'portable_limits':idx['fields_not_promised']},'nested_manifests':nested,'source_commit_tree_roots':treeproof,'selected_blob_records':len(blobproof),'final_reviews':reviewproof,'visible_adoption_requirement':'New preparation first-pass PDF/aux/log loss needs outside-body ROOT adoption/custody disclosure; exact bodies unchanged. ROOT has confirmed planned wrappers satisfy this.','initial_HEAD':entry_head,'coordinated_ROOT_advance':{'current_targets_present':sum(x['present_after_coordinated_ROOT_application'] for x in target_presence),'initial_absence_currentmain_and_865_input_checks_passed_before_ROOT_apply_in_audit_v2_prefix':True,'v2_original_program_sha256':h(O/'audit-v2.py'),'v2_original_failure_log_sha256':h(O/'audit-v2.stderr'),'checkpoint_scope':'V2 completed all initial app/body/current-source and reconstruction/original comparisons; it stopped at nested JC10 payload-schema handling. ROOT then applied with fresh own guards. V3 verifies authenticated captured context rather than imposing a live report freeze.'},'protected_exact_UNSTAGED':476,'no_new_proof_SOURCE_DATA_visual_native_or_release_vote':True}
dump(O/'body-metadata.json',bodymeta);dump(O/'source-bindings.json',{'trees':treeproof,'blobs':blobproof});dump(O/'review-bindings.json',reviewproof);(O/'checks.json.gz').write_bytes(gzip.compress((json.dumps(checks,separators=(',',':'))+'\n').encode(),mtime=0));dump(O/'authentication.json',summary);print(json.dumps({k:v for k,v in summary.items() if k in ['status','checks','outer_members','application_new_file_ops','selected_blob_records','protected_exact_UNSTAGED']}))
