from pathlib import Path
import json,hashlib,os,stat,re,subprocess,collections,difflib,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'report-bt08-dc01-proposal-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'bt08-dc01-root-preflight-20261031/independent';N=P/'payload/report/data/bt08-dc01-proposal-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,z):(O/n).write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
def protected(stage):
 staged=set(x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x)
 for f,x in prot.items():ck(stage+' protected '+f,h(R/f)==x and f not in staged)
 dump('protected-'+stage+'.json',{'count':len(prot),'exact':True,'UNSTAGED':True,'allow_unrelated_ROOT_changes':True})
protected('entry')
ck('stipulated current HEAD at guard time',subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()=='b458640466936c2764738b2d2366c9ae372c155a')
seal=json.loads((P/'SEAL.json').read_text());ck('sealed manifest binding',h(P/'MANIFEST.json')==seal['manifest']['sha256']);ck('sealed application binding',h(P/'application-manifest.json')==seal['application']['sha256'])
ck('retention flags remain false',seal['retention_complete'] is False and seal['task_fully_compliant'] is False)
manifest=json.loads((P/'MANIFEST.json').read_text())
for x in manifest['files']:
 p=P/x['path'];ck('outer bytes '+x['path'],p.stat().st_size==x['bytes'] and h(p)==x['sha256']);ck('outer mode '+x['path'],stat.S_IMODE(p.stat().st_mode)==x['mode'])
listed={x['path'] for x in manifest['files']};actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() and not p.is_relative_to(P/'validation')}
late={'finish.stdout','finish.stderr'};controls={'MANIFEST.json','SEAL.json','ready.json','ROOT-APPLY.json'}
ck('explicit complete nonderived physical closure with late streams',actual==listed|late|controls)
dump('late-finalizer-streams.json',{f:{'bytes':(P/f).stat().st_size,'sha256':h(P/f),'scope':'Retained post-seal finalizer output outside original outer-manifest binding; ROOT must preserve it with this explicit qualification.'} for f in sorted(late)})
ready=json.loads((P/'ready.json').read_text());ck('ready binds seal',h(P/'SEAL.json')==ready['seal']['sha256']);ck('ready false retained',ready['ready_for_root_inspection'] is False)
pointer=json.loads((P/'ROOT-APPLY.json').read_text())
for k,f in [('ready','ready.json'),('application_manifest','application-manifest.json'),('handoff','HANDOFF.md')]:ck('terminal pointer '+f,h(P/f)==pointer[k]['sha256'] and (P/f).stat().st_size==pointer[k]['bytes'])
app=json.loads((P/'application-manifest.json').read_text());targets=[]
for x in app['operations']:
 target=Path(x['target']);source=Path(x['postimage']['path']);ck('target within R '+x['target'],target.is_relative_to(R));ck('source within P '+str(source),source.is_relative_to(P));targets.append(str(target))
 ck('application source '+str(source),source.stat().st_size==x['postimage']['bytes'] and h(source)==x['postimage']['sha256'])
 if x['action']=='create':ck('create absence '+str(target),not target.exists() and x['preimage'] is None)
 else:
  ck('sole edit is main',target==R/'report/main.tex' and x['action']=='edit')
  ck('main preimage exact',h(target)==x['preimage']['sha256'] and target.stat().st_size==x['preimage']['bytes'])
  ck('captured preimage exact',h(Path(x['preimage']['path']))==x['preimage']['sha256'])
ck('445 distinct operations',len(targets)==len(set(targets))==445)
main=(R/'report/main.tex').read_text();candidate=(P/'payload/report/main.tex').read_text();addition='\\include{chapters/bt08-dc01-bt08}\n\\include{chapters/bt08-dc01-dc01}\n'
ck('only two main includes',candidate==main.replace('\n\\appendix\n','\n'+addition+'\n\\appendix\n',1) and candidate.count(addition)==1)
(O/'main-application.diff').write_text(''.join(difflib.unified_diff(main.splitlines(True),candidate.splitlines(True),fromfile='current/main.tex',tofile='proposed/main.tex')))
# Input and preparation custody, stored bytes and saved reconstruction. No reconstruction program is run.
custody_summaries=[]
for filename,reconstruction,isprep in [('custody-index.json',P/'validation/reconstructed',False),('preparation-index.json',P/'validation/preparation-reconstructed',True)]:
 index=json.loads((N/filename).read_text());entries=index['entries'];types=collections.Counter(e['type'] for e in entries);seen=set();aliases=[]
 for i,e in enumerate(entries):
  original=Path(e['path']);ck(filename+' absolute source '+str(i),original.is_absolute());ck(filename+' unique path '+str(i),e['path'] not in seen);seen.add(e['path'])
  recovered=reconstruction/(original.relative_to(P) if isprep else str(original).lstrip('/'))
  ck(filename+' recovered type '+str(i),(recovered.is_dir() if e['type']=='directory' else recovered.is_symlink() if e['type']=='symlink' else recovered.is_file()))
  st=recovered.lstat();ck(filename+' recovered mode '+str(i),stat.S_IMODE(st.st_mode)==e['mode']);ck(filename+' recovered nsmtime '+str(i),st.st_mtime_ns==e['mtime_ns'])
  if e['type']=='file':
   data=b''
   for j,chunk in enumerate(e['chunks']):
    obj=(N/chunk['object']).resolve();ck(filename+' object contained '+str(i)+':'+str(j),obj.is_relative_to(P));ck(filename+' chunk bytes '+str(i)+':'+str(j),obj.stat().st_size==chunk['bytes'] and h(obj)==chunk['sha256']);data+=obj.read_bytes()
   ck(filename+' original complete bytes '+str(i),len(data)==e['bytes'] and hashlib.sha256(data).hexdigest()==e['sha256'])
   ck(filename+' recovered complete bytes '+str(i),recovered.stat().st_size==e['bytes'] and h(recovered)==e['sha256'])
   if original.is_file():ck(filename+' current original bytes '+str(i),original.stat().st_size==e['bytes'] and h(original)==e['sha256'])
   if e.get('known_within_capture_alias_of'):aliases.append((recovered,e['known_within_capture_alias_of']))
  elif e['type']=='symlink':ck(filename+' link '+str(i),os.readlink(recovered)==e['target'])
 expected={str((Path(e['path']).relative_to(P) if isprep else Path(str(e['path']).lstrip('/')))) for e in entries if e['type']!='directory'}
 actual_recovered={str(q.relative_to(reconstruction)) for q in reconstruction.rglob('*') if q.is_file() or q.is_symlink()}
 ck(filename+' reconstruction file closure',expected==actual_recovered)
 ck(filename+' no claimed aliases in selected capture',not aliases)
 custody_summaries.append({'index':filename,'entries':len(entries),'types':dict(types),'saved_reconstruction_all_bytes_mode_nsmtime_exact':True,'new_recovery_execution':False,'known_alias_groups':len(aliases)})
dump('custody-checks.json',custody_summaries)
# Existing substantive and outer manifests; all used packet/core/intake bytes authenticate.
def manifest_check(path):
 z=json.loads(path.read_text());rows=list(z['files'].items()) if isinstance(z['files'],dict) else [(x['path'],x) for x in z['files']]
 for name,x in rows:
  q=path.parent/name;ck('authority member '+str(path)+':'+name,q.stat().st_size==x['bytes'] and h(q)==x['sha256'])
 return len(rows)
auth=json.loads((P/'authentication.json').read_text());authorities=[]
for x in auth['checks']:
 p=Path(x['manifest']);ck('authority manifest '+str(p),p.stat().st_size==x['bytes'] and h(p)==x['sha256']);ck('authority count '+str(p),manifest_check(p)==x['members']);authorities.append({'path':str(p),'sha256':h(p),'members':x['members']})
root_intake=B/'six-theory-report-intake-20261031/ROOT-intake.json';ck('ROOT release exact',root_intake.stat().st_size==auth['root_intake']['bytes'] and h(root_intake)==auth['root_intake']['sha256'])
for fam,path,sealname,mkey,mname in [('BT08',B/'theory/inexact-forest-endpoint-profiles','SEAL.json','content_manifest_sha256','CONTENT-MANIFEST.json'),('DC01',B/'theory/exact-indicator-core-hub-oracles','seal.json','content_manifest_sha256','content-manifest.json')]:
 s=json.loads((path/sealname).read_text());core=h(path/mname);ck('core '+fam,s[mkey]==core)
 for v in s['reviews']:
  p=path/v['path'];ck('final review '+str(p),h(p)==v['sha256'])
  if p.suffix=='.json':ck('review core '+str(p),json.loads(p.read_text())['content_manifest_sha256']==core)
  else:ck('review prose core '+str(p),core in p.read_text())
 if fam=='BT08':
  for reviewer in ['a','b']:
   p=path/'reviews'/reviewer/'final-content-verification.json';z=json.loads(p.read_text());ck('BT08 final full rehash '+reviewer,(z.get('content_manifest_sha256') or z.get('manifest_sha256'))==core and z['status']=='PASS' and z.get('listed_files_rehashed',z.get('all_files_verified'))==255)
 else:
  for reviewer in ['A','B']:
   z=json.loads((path/'reviews'/reviewer/'final-review.json').read_text());ck('DC01 explicit final pass '+reviewer,z['status']=='PASS' and z['ready_for_code'] is False)
for fam in ['bt08','dc01']:
 p=B/(fam+'-root-intake-20261031/independent');s=json.loads((p/'SEAL.json').read_text());ck('ROOT intake manifest '+fam,(s.get('manifest_sha256') or s.get('output_manifest_sha256'))==h(p/'output-manifest.json'));ck('ROOT intake receipt '+fam,s['receipt_sha256']==h(p/'receipt.json'))
dump('reused-authorities.json',authorities)
# Exact body normalization and isolated render adapters.
bodymeta=[]
for fam,size,sha in [('bt08',42613,'b007115ec8d75c63a6eadb5c35cd2cc0ac5dd28d120a06c6c31e2e255929fdc6'),('dc01',35346,'9e3e64d41d1099287a1db4d8f88ae299a67c85720f4c83261dd888aef986e459')]:
 p=N/'normalization'/fam;body=p/'body.tex';ck('exact body '+fam,body.stat().st_size==size and h(body)==sha)
 if fam=='bt08':ck('BT08 original source recompose',(p/'article-prefix.tex').read_bytes()+body.read_bytes()+(p/'article-suffix.tex').read_bytes()==(B/'theory/inexact-forest-endpoint-profiles/report-ready.tex').read_bytes())
 else:
  prefix=(p/'standalone-prefix.tex').read_bytes();suffix=(p/'standalone-suffix.tex').read_bytes();ck('DC01 original wrapper recompose',prefix+(p/'standalone-input-command.tex').read_bytes()+suffix==(B/'theory/exact-indicator-core-hub-oracles/standalone.tex').read_bytes());ck('DC01 exact snippet',body.read_bytes()==(B/'theory/exact-indicator-core-hub-oracles/report-ready.tex').read_bytes());ck('DC01 derived expansion',prefix+body.read_bytes()+suffix==(p/'expanded-standalone-derived.tex').read_bytes())
 text=body.read_text();labels=re.findall(r'\\label\{([^}]+)\}',text);anchors=re.findall(r'\\hypertarget\{([^}]+)\}',text);refs=re.findall(r'\\(?:eqref|ref|pageref|autoref)\{([^}]+)\}',text);ck('expected label count '+fam,len(labels)==(13 if fam=='bt08' else 14));ck('matching anchors '+fam,labels==anchors);ck('no body refs '+fam,not refs)
 wrapper=(P/'payload/report/chapters'/('bt08-dc01-'+fam+'.tex')).read_text();ck('group-local secnumdepth '+fam,'\\csname c@secnumdepth\\endcsname=-1' in wrapper and '\\setcounter{secnumdepth}' not in wrapper);ck('namespace '+fam,f'{{{fam}:#1}}' in wrapper);ck('local small/sloppy '+fam,'\\begingroup\n\\small\n\\sloppy' in wrapper)
 bodymeta.append({'family':fam,'bytes':size,'sha256':sha,'labels':labels,'anchors':anchors,'body_refs':len(refs),'manual_tags':re.findall(r'\\tag\{([^}]+)\}',text)})
dump('body-metadata.json',bodymeta)
family=json.loads((P/'family-proposal.json').read_text());work=json.loads((R/family['parent_path']).read_text());ck('parent snapshot bytes/hash',(R/family['parent_path']).stat().st_size==family['parent']['bytes'] and h(R/family['parent_path'])==family['parent']['sha256']);ck('current36family',work['counts']['completed_report_theory_packets']==36)
changed=[];proposed=json.loads(json.dumps(work))
for x in family['replacements']:
 i=next(i for i,z in enumerate(work['families']) if z['family']==x['family']);ck('family preimage '+x['family'],work['families'][i]==x['expected_row']);proposed['families'][i]=x['proposed_row'];changed.append(x['family']);leaf=Path(x['source_leaf']);ck('declared source leaf '+x['family'],h(P/'payload'/leaf)==x['body_sha256'])
ck('only two named families',changed==['BT08','DC01']);ck('other43same',[x for x in proposed['families'] if x['family'] not in changed]==[x for x in work['families'] if x['family'] not in changed]);ck('38true final records',sum(x['full_report_theory_packet'] for x in proposed['families'])==38)
keys=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for name,values in [('discopt',[4,0,34,7]),('scip',[3,0,35,7])]:ck('fresh hypothetical slots '+name,[collections.Counter(x['ports'][name] for x in proposed['families'])[k] for k in keys]==values)
# Final PDF text and retained candidate history, not a second personal visual pass.
read=json.loads((P/'personal-readback.json').read_text());pdf=P/'component/main.pdf';valid=json.loads((P/'component-validation.json').read_text());ck('final PDF bytes',pdf.stat().st_size==valid['PDF']['bytes'] and h(pdf)==valid['PDF']['sha256']);ck('author personally viewed22pages',len(read['pages'])==22 and all(x['personally_viewed'] for x in read['pages']))
for x in read['pages']:
 p=P/'component'/('final-page-'+str(x['page']).zfill(2)+'.png');ck('author page raster '+str(x['page']),p.stat().st_size==x['image']['bytes'] and h(p)==x['image']['sha256'])
fresh=O/'fresh-component-text.txt'
with (O/'pdftotext.stderr').open('wb') as err:subprocess.run(['pdftotext','-layout',str(pdf),str(fresh)],stdout=subprocess.DEVNULL,stderr=err,check=True)
ck('fresh final text exact',fresh.stat().st_size==read['full_extracted_text']['bytes'] and h(fresh)==read['full_extracted_text']['sha256'])
for i in range(1,7):
 p=P/'history'/('component-pass-'+str(i));ck('retained candidate PDF '+str(i),(p/'main.pdf').is_file());ck('retained candidate log '+str(i),(p/'main.log').is_file())
log=(P/'component/main.log').read_text();critical=[s for s in log.splitlines() if any(x in s for x in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical final component diagnostics',not critical);ck('frozen over warning disclosed','Foreign command' in valid['remaining_warning'])
protected('exit');dump('checks.json',{'checks':checks,'total':len(checks),'all_pass':True});dump('summary.json',{'status':'PASS_BOUNDED_FINAL_EVIDENCE_PREFLIGHT_WITH_HISTORY_QUALIFICATION','checks':len(checks),'outer_manifest_members':len(manifest['files']),'late_unbound_streams':sorted(late),'operations':len(app['operations']),'custody':custody_summaries,'bodies':bodymeta,'component_PDF_sha256':h(pdf),'final_text_exact':True,'source_PDF_code_or_Git_mutation':False,'lost_derived_text_and_aux_not_recovered':True,'strict_complete_own_history_task_compliance':False,'ROOT_limited_evidence_disposition_and_visible_wrapper_note_needed':True})
print(json.dumps({'status':'PASS','checks':len(checks),'outer':len(manifest['files']),'operations':len(app['operations']),'strict_history_compliance':False,'ready_flag_unchanged':False}))
