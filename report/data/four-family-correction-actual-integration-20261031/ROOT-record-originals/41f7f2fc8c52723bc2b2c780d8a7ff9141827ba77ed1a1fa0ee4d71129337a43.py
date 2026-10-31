from pathlib import Path
import os,stat,json,hashlib,subprocess,re,collections
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-dc03-dc06-proposal-20261031';O=B/'dc03-dc06-root-preflight-20261031/independent';E=P/'proposed/report/data/dc03-dc06-evidence-20261031'
roots={'DC03':B/'theory/finite-projection-order-mode-grids','DC06':B/'theory/recourse-catalogs-guarded-masters'}
checks=0
records={}
def ck(v,why):
 global checks
 checks+=1
 if not v:raise AssertionError(why)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
def bind(p,x,metadata=False):
 ck(p.is_file() and not p.is_symlink(),str(p))
 ck(p.stat().st_size==x['bytes'] and h(p)==x['sha256'],str(p))
 if metadata:
  s=p.stat();ck(stat.S_IMODE(s.st_mode)==x['mode'],('mode',str(p)));ck(s.st_mtime_ns==x['mtime_ns'],('mtime',str(p)))
def obj(kind,data):return hashlib.sha1(kind.encode()+b' '+str(len(data)).encode()+b'\0'+data).hexdigest()
ready=load(P/'ready.json');seal=load(P/'SEAL.json');manifest=load(P/'manifest.json');app=load(P/'application-manifest.json')
ck(ready['ready_for_root_inspection'] and not ready['actual_report_integration_reviewed'] and not ready['ready_for_code'],'ready scope')
ck(not seal['retention_complete'] and not seal['historical_task_fully_compliant'] and not seal['retention_losses_waived_or_repaired'],'history remains nonconforming')
for filename,key in [('SEAL.json','seal'),('manifest.json','manifest'),('application-manifest.json','application_manifest')]:bind(P/filename,ready[key])
for filename,key in [('manifest.json','manifest'),('application-manifest.json','application_manifest'),('component/component.pdf','component_PDF'),('readback-verification.json','readback')]:bind(P/filename,seal[key])
manifestpaths=set()
for e in manifest['entries']:
 q=P/e['path'];manifestpaths.add(e['path']);s=q.lstat();ck(stat.S_IMODE(s.st_mode)==e['mode'],('mode',e['path']));ck(s.st_mtime_ns==e['mtime_ns'],('mtime',e['path']))
 if e['type']=='file':bind(q,e)
 elif e['type']=='directory':ck(q.is_dir() and not q.is_symlink(),e['path'])
 elif e['type']=='symlink':ck(q.is_symlink() and os.readlink(q)==e['target'],e['path'])
 else:raise AssertionError(e['type'])
physical={str(q.relative_to(P)) for q in P.rglob('*')};ck(physical==manifestpaths|set(manifest['excluded_terminal_controls']),'complete physical member coverage')
auth=load(P/'authentication.json')
manifest_members={}
for m in auth['manifests']:
 q=Path(m['manifest']);bind(q,m['binding']);z=load(q);items=z.get('files',z.get('entries'));ck(items is not None,str(q))
 if isinstance(items,dict):items=[dict(v,path=k) for k,v in items.items()]
 for x in items:bind(q.parent/x['path'],x)
 manifest_members[str(q)]=len(items)
# Independently reconstruct complete source-root Git tree identities from retained listings.
commits={'discopt':'8740242d1688072bd9b444cc106a5b2370ccad86','scip':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'}
trees={}
for family,base in roots.items():
 for solver,commit in commits.items():
  treepath=base/('inputs/source/'+solver+'/tree.txt' if family=='DC03' else 'inputs/'+solver+'-tree.txt')
  commitraw=(roots['DC06']/('inputs/'+solver+'-commit.txt')).read_bytes();ck(obj('commit',commitraw)==commit,('commit',family,solver));expected=commitraw.splitlines()[0].split()[1].decode()
  entries={};nested={}
  for line in treepath.read_bytes().splitlines():
   info,name=line.split(b'\t',1);mode,kind,oid=info.split();parts=name.decode().split('/');ck(all(x and x not in ['.','..'] for x in parts),'safe tree path');ck(name.decode() not in entries,'unique tree leaf');entries[name.decode()]={'mode':mode,'kind':kind,'oid':oid.decode()};node=nested
   for p in parts[:-1]:node=node.setdefault(p,{})
   ck(parts[-1] not in node,'unique trie leaf');node[parts[-1]]=(mode,bytes.fromhex(oid.decode()))
  def treehash(node):
   payload=b''
   for name,v in sorted(node.items(),key=lambda x:(x[0]+('/' if isinstance(x[1],dict) else '')).encode()):
    mode,oid=(b'40000',bytes.fromhex(treehash(v))) if isinstance(v,dict) else v
    payload+=mode+b' '+name.encode()+b'\0'+oid
   return obj('tree',payload)
  ck(treehash(nested)==expected,('root tree',family,solver));trees[(family,solver)]=entries
source_records=[]
for x in auth['source_blobs']:
 q=roots[x['family']]/x['leaf'];bind(q,x);ck(obj('blob',q.read_bytes())==x['git_blob'],('blob',x['leaf']));solver='discopt' if x['commit']==commits['discopt'] else 'scip';ck(x['commit']==commits[solver],'allowed source commit');ck(trees[(x['family'],solver)][x['source_path']]['oid']==x['git_blob'],('tree membership',x['source_path']));source_records.append(x)
# Complete current source captures resolve through portable data objects, with recorded metadata.
index=load(E/'custody/index.json');counts=collections.Counter();retained_object_locations=[]
for e in index['entries']:
 counts[e['type']]+=1;q=Path(e['path']);mutable_context=q==R/'report/main.tex' or str(q).startswith('/home/sgusev/repo/minlp-bench/.git/worktrees/minlp-campaign-report/');s=q.lstat()
 if not mutable_context:ck(stat.S_IMODE(s.st_mode)==e['mode'],('original mode',e['path']));ck(s.st_mtime_ns==e['mtime_ns'],('original mtime',e['path']))
 reconstructed=P/'reconstruction'/e['path'].lstrip('/');rs=reconstructed.lstat();ck(stat.S_IMODE(rs.st_mode)==e['mode'] and rs.st_mtime_ns==e['mtime_ns'],('reconstruction metadata',e['path']))
 if e['type']=='file':
  
  if not mutable_context:bind(q,e)
  bind(E/'custody'/e['object'],e);bind(reconstructed,e);retained_object_locations.append(e['object'])
 elif e['type']=='directory':ck(q.is_dir() and reconstructed.is_dir(),'captured/reconstructed directory')
 else:ck(q.is_symlink() and os.readlink(q)==e['target'] and reconstructed.is_symlink() and os.readlink(reconstructed)==e['target'],'symlink preservation')
prep=load(E/'preparation-custody.json')
for e in prep['entries']:
 q=P/'preparation-reconstruction'/Path(e['path']).relative_to(P);s=q.lstat();ck(stat.S_IMODE(s.st_mode)==e['mode'] and s.st_mtime_ns==e['mtime_ns'],('preparation metadata',e['path']))
 if e['type']=='file':bind(q,e);bind(P/'proposed'/e['object'],e)
 elif e['type']=='directory':ck(q.is_dir(),str(q))
 else:ck(q.is_symlink() and os.readlink(q)==e['target'],str(q))
# Application payloads and stale guards are checked without any shared write.
operations=[]
for op in app['file_operations']:
 bind(P/op['payload'],op['postimage']);ck((P/op['payload']).stat().st_size<=33554432,'Git size limit');ck(not Path(op['target']).is_absolute() and '..' not in Path(op['target']).parts,'safe target')
 if op['operation']=='create':ck(op['preimage']=={'absent':True},'typed absent guard')
 elif op['operation']=='edit':bind(P/op['preimage']['payload'],op['preimage']);ck(op['target']=='report/main.tex','sole existing main edit')
 else:raise AssertionError(op['operation'])
 operations.append(op['target'])
ck(len(operations)==len(set(operations))==460,'unique 460 targets');ck(sum(x['operation']=='create' for x in app['file_operations'])==459,'459 creates')
main=next(x for x in app['file_operations'] if x['target']=='report/main.tex');old=(P/main['preimage']['payload']).read_bytes();new=(P/main['payload']).read_bytes();includes=b'\\include{chapters/dc03-final-evidence}\n\\include{chapters/dc06-final-evidence}\n\n';ck(old.count(b'\\appendix')==1,'one appendix');ck(new==old.replace(b'\\appendix',includes+b'\\appendix'),'only assigned includes')
scoped=app['scoped_json_edit'];bind(P/scoped['expected_file_preimage']['payload'],scoped['expected_file_preimage']);oldjson=(P/scoped['expected_file_preimage']['payload']).read_bytes();result=oldjson
for op in sorted(scoped['operations'],key=lambda x:x['byte_offset'],reverse=True):
 for k in ['preimage','postimage']:bind(P/op[k]['payload'],op[k])
 off=op['byte_offset'];a=(P/op['preimage']['payload']).read_bytes();b=(P/op['postimage']['payload']).read_bytes();ck(result[off:off+len(a)]==a,'exact JSON span');result=result[:off]+b+result[off+len(a):]
ck(len(result)==scoped['reference_postimage']['bytes'] and hashlib.sha256(result).hexdigest()==scoped['reference_postimage']['sha256'],'reference scoped postimage')
a=json.loads(oldjson);b=json.loads(result);ck(a['counts']==b['counts'],'reference counts deliberately unchanged');changed=[x['family'] for x,y in zip(a['families'],b['families']) if x!=y];ck(changed==['DC03','DC06'],'only assigned family records')
ck(a['accepted_first_admissions']==b['accepted_first_admissions'],'accepted first admissions untouched')
# Normalization is invertible; all body tokens, costs and evidence remain unchanged.
normal=load(E/'normalization.json');body_records={}
for family,x in normal.items():
 parts=[]
 for k in ['prefix','body','suffix']:
  q=E/'normalization'/family/(k+'.tex');bind(q,x[k]);parts.append(q.read_bytes())
 original=Path(x['source']);bind(original,x['source_binding']);ck(b''.join(parts)==original.read_bytes(),'invertible source boundaries');body=parts[1].decode();labels=re.findall(r'\\label\{([^}]+)\}',body);targets=re.findall(r'\\hypertarget\{([^}]+)\}',body);ck(labels==x['labels'],'all expected labels');ck(set(labels)==set(targets) and len(labels)==len(set(labels)),'paired original labels/targets');ck(not re.findall(r'\\(?:ref|eqref|pageref|autoref|nameref)\{',body),'zero body refs');tags=re.findall(r'\\tag\{([^}]+)\}',body);ck(tags==x['explicit_tags'],'manual tags')
 wrapper=P/'proposed/report/chapters'/('dc03-final-evidence.tex' if family=='DC03' else 'dc06-final-evidence.tex');s=wrapper.read_text();ck(s.count('\\begingroup')==s.count('\\endgroup')==1,'helper group');ck('\\makeatletter' in s and '\\makeatother' in s,'atletter group');ck(x['namespace'] in s and '\\theHequation' in s,'namespaced labels and equation destinations');ck('\\c@secnumdepth=-\\maxdimen' in s,'local primitive numbering');ck('Unresolved original-retention limitation' in s and 'overwritten' in s and 'ROOT' in s,'visible disclosure');ck('DEFERRED' in s and 'ready\\_for\\_code=false' in s,'native deferral')
 if family=='DC03':ck('not authenticated surviving originals' in s and 'unaccepted and unwaived' in s,'DC03 retention qualification')
 else:ck('retention\\_complete=false' in s and 'task\\_fully\\_compliant=false' in s and 'no BT07 exception' in s,'DC06 retention qualification')
 body_records[family]={'source':str(original),'source_binding':x['source_binding'],'prefix':x['prefix'],'body':x['body'],'suffix':x['suffix'],'namespace':x['namespace'],'labels':labels,'body_refs':0,'explicit_tags':tags,'wrapper':str(wrapper.relative_to(P/'proposed'))}
# Existing final reviews bind the same frozen candidate; no new mathematical vote.
reviews=[]
for name in ['A','B']:
 q=roots['DC03']/'reviews'/name/'final-review.json';z=load(q);ck(z['candidate_manifest_sha256']==h(roots['DC03']/'candidate-manifest.json'),'DC03 final review candidate');reviews.append({'family':'DC03','reviewer':name,'path':str(q),'sha256':h(q),'review_md_sha256':h(q.with_suffix('.md')),'candidate_manifest_sha256':z['candidate_manifest_sha256']})
q=roots['DC06']/'reviews/math/final-review-status.json';z=load(q);ck(z['candidate_manifest_sha256']==h(roots['DC06']/'candidate-manifest.json') and z['math_and_affected_contracts']=='ACCEPT' and not z['retention_complete'],'DC06 math final bound qualified acceptance');ck(z['review_sha256']==h(q.parent/'final-review.md'),'math review exact');reviews.append({'family':'DC06','reviewer':'math','path':str(q),'sha256':h(q),'review_md_sha256':h(q.parent/'final-review.md'),'candidate_manifest_sha256':z['candidate_manifest_sha256']})
q=roots['DC06']/'reviews/contracts/final-packaging-verification.json';z=load(q);ck(z['candidate_sha256']==h(roots['DC06']/'candidate-manifest.json') and z['core_body_unchanged'] and z['retention_verdict']=='NONCONFORMING','DC06 contract final bound qualified acceptance');reviews.append({'family':'DC06','reviewer':'contracts','path':str(q),'sha256':h(q),'review_md_sha256':h(q.parent/'final-review.md'),'candidate_manifest_sha256':z['candidate_sha256']})
# Saved component readback is not promoted to our own visual vote.
readback=load(P/'readback-verification.json');bind(P/readback['PDF']['path'],readback['PDF']);bind(P/readback['complete_text']['path'],readback['complete_text']);ck(len(readback['pages'])==23 and readback['all_23_pages_personally_visually_inspected'],'saved full author readback');ck(all(x['page']==x['alias_page'] for x in readback['labels_and_aliases']),'all29 saved aliases correct');ck(len(readback['labels_and_aliases'])==29,'29 aliases');ck(readback['body_reference_count']==0,'saved zero refs')
with (O/'pdfinfo.txt').open('wb') as out,(O/'pdfinfo.stderr').open('wb') as err:subprocess.run(['pdfinfo',str(P/'component/component.pdf')],stdout=out,stderr=err,check=True)
ck(re.search(rb'Pages:\s+23\b',(O/'pdfinfo.txt').read_bytes()) is not None,'PDF23pages')
# Protect user work even while ROOT legitimately changes other report paths/index.
protected=load(B/'preserved-worktree.json')['files'];ck(len(protected)==476,'476 protected originals')
for f,digest in protected.items():ck(h(R/f)==digest,('protected',f))
staged=subprocess.check_output(['git','-C',str(R),'--literal-pathspecs','diff','--cached','--name-only','-z','--',*protected]);ck(not staged,'protected files unstaged')
current_main=h(R/'report/main.tex');captured_main=main['preimage']['sha256'];head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()
report={'status':'PASS_BOUNDED_PRIVATE_PREFLIGHT_WITH_EXPLICIT_COMPOSITION_AND_HISTORY_LIMITS','checks':checks,'manifest_members':len(manifest['entries']),'manifest_physical_paths_complete':True,'source_manifest_members':manifest_members,'source_blob_records':len(source_records),'tree_counts':{f+'_'+s:len(v) for (f,s),v in trees.items()},'capture_counts':dict(counts),'capture_entries':len(index['entries']),'live_mutable_context_originals_not_required_to_match_current':['report/main.tex','Git index','Git HEAD'],'all_stored_historical_context_objects_and_reconstructions_verified':True,'preparation_entries':len(prep['entries']),'file_operations':460,'creates':459,'sole_existing_file':'report/main.tex','scoped_family_replacements':['DC03','DC06'],'captured_parent':app['expected_published_parent'],'observed_current_HEAD':head,'captured_main_sha256':captured_main,'observed_current_main_sha256':current_main,'main_guard_is_stale':current_main!=captured_main,'current_count_composition_required':True,'bodies':body_records,'existing_final_reviews':reviews,'history_losses_unwaived':True,'ready_for_code':False,'native_ports':'DEFERRED separately for both solvers and both families','new_mathematical_SOURCE_DATA_visual_whole_report_native_or_release_vote':False,'protected_exact_UNSTAGED':476}
(O/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':checks,'manifest_entries':len(manifest['entries']),'source_blobs':len(source_records),'capture_entries':len(index['entries']),'main_stale':current_main!=captured_main}))
