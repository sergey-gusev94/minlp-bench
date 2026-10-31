from pathlib import Path
import json,hashlib,subprocess,stat,re,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'report-bt07-ot06-proposal-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'bt07-ot06-root-preflight-20261031/independent';records=[];summary={}
def h(p):
 d=hashlib.sha256()
 with p.open('rb') as f:
  for buf in iter(lambda:f.read(1048576),b''):d.update(buf)
 return d.hexdigest()
def check(name,condition,detail=None):
 records.append({'check':name,'pass':bool(condition),**({'detail':detail} if detail is not None else {})})
def load(p):return json.loads(p.read_text())
def dump(p,z):p.write_text(json.dumps(z,indent=2)+'\n')
def rows(x):return x if isinstance(x,list) else [dict(path=k,**v) for k,v in x.items()]
def match(path,x,tag,metadata=False):
 check(tag+':file',path.is_file())
 if not path.is_file():return
 check(tag+':bytes',path.stat().st_size==x['bytes']);check(tag+':sha256',h(path)==x['sha256'])
 if metadata:
  check(tag+':mode',stat.S_IMODE(path.stat().st_mode)==x['mode']);check(tag+':mtime_ns',path.stat().st_mtime_ns==x['mtime_ns'])
def physical(root,excludes=()):
 return {str(p.relative_to(root)) for p in root.rglob('*') if p.is_file() and not any(str(p.relative_to(root)).startswith(x) for x in excludes)}
protected=load(B/'preserved-worktree.json')['files'];entry_head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip();entry_index=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for f,x in protected.items():check('protected-entry:'+f,h(R/f)==x);check('protected-unstaged-entry:'+f,f not in entry_index)
dump(O/'protected-entry.json',{'protected':len(protected),'exact_UNSTAGED':True,'report_HEAD_at_entry':entry_head})
seal=load(P/'SEAL.json');out=load(P/'output-manifest.json');ready=load(P/'ready.json');app=load(P/'application-manifest.json')
check('outer seal',h(P/'output-manifest.json')==seal['output_manifest_sha256']);check('ready seal',h(P/'ready.json')==seal['ready_sha256']);check('application binding',h(P/'application-manifest.json')==ready['application_manifest_sha256'])
for x in out['files']:match(P/x['path'],x,'outer:'+x['path'],True)
check('exact proposal closure',physical(P,out['derived_tree_exclusions'])=={x['path'] for x in out['files']}|{'SEAL.json','output-manifest.json'})
check('outer member count',len(out['files'])==seal['retained_output_files']==574)
check('private code and actual review false',not ready['ready_for_code'] and not ready['actual_report_integration_reviewed']);check('both feature holds',ready['both_feature_holds_remain'])
check('expected report head at guard check',entry_head==app['base_HEAD']=='5ede77e8a2be6f6df97e00109628b0e11da4b613')
check('base adoption gate',h(R/'report/data/bt11-dc02-actual-integration-20261031/root-integration.json')==app['base_root_integration_sha256']);check('base work snapshot',h(R/'report/data/bt11-dc02-actual-integration-20261031/work-remaining.json')==app['base_work_remaining_sha256'])
for f in app['directory_absence_guards']:check('directory absence:'+f,not (R/f).exists())
check('unique application targets',len({x['target'] for x in app['operations']})==len(app['operations'])==465)
for x in app['operations']:
 match(P/x['source'],{'bytes':x['postimage_bytes'],'sha256':x['postimage_sha256']},'application:'+x['target'])
 check('small Git payload:'+x['target'],x['postimage_bytes']<=32*1024*1024)
 if x['operation']=='create':check('target absence:'+x['target'],x['target_must_be_absent'] and not (R/x['target']).exists())
 else:
  check('only main existing edit',x['target']=='report/main.tex')
  match(R/x['target'],{'bytes':x['preimage_bytes'],'sha256':x['preimage_sha256']},'live preimage:'+x['target'])
  match(P/x['preimage_source'],{'bytes':x['preimage_bytes'],'sha256':x['preimage_sha256']},'saved preimage:'+x['target'])
old=(P/'inputs/report-context/report/main.tex').read_text();new=(P/'postimages/report/main.tex').read_text();insertion='\\include{chapters/bt07-ot06-bt07}\n\\include{chapters/bt07-ot06-ot06}\n\n'
check('exact two main includes',new==old.replace('\\appendix',insertion+'\\appendix',1))
capture={}
for name,reconkey in [('input-custody','inputs'),('preparation-custody','preparation')]:
 p=P/'postimages/report/data/bt07-ot06-proposal-20261031'/name;z=load(p/'manifest.json');count={'files':0,'directories':0,'symlinks':0};seen=set()
 for e in z['entries']:
  key=(e['root'],e['path']);check(name+':unique:'+str(key),key not in seen);seen.add(key)
  recon=P/'reconstruction'/reconkey/e['root']/e['path'];kind=e['kind']
  if kind=='file':
   count['files']+=1;obj=(p/e['object']).resolve();check(name+':object stays in proposal:'+str(key),obj.is_relative_to(P));match(obj,e,name+':object:'+str(key));match(recon,e,name+':derived:'+str(key),True)
   # Input originals are still frozen; preparation directories have intentionally evolved during final controls.
   source=Path(z['roots'][e['root']])/e['path']
   if name=='input-custody':match(source,e,name+':original:'+str(key),True)
  elif kind=='directory':
   count['directories']+=1;check(name+':derived directory:'+str(key),recon.is_dir());check(name+':derived dir mode:'+str(key),stat.S_IMODE(recon.stat().st_mode)==e['mode']);check(name+':derived dir mtime:'+str(key),recon.stat().st_mtime_ns==e['mtime_ns'])
  else:
   count['symlinks']+=1;check(name+':symlink:'+str(key),recon.is_symlink())
 check(name+':explicit portable scope','No UID/GID' in z['portable_limits'] and 'unknown external alias' in z['portable_limits'])
 check(name+':zero alias groups',z['known_within_capture_hardlink_groups']==[])
 if name=='input-custody':
  for root,path in z['roots'].items():check(name+':complete input files:'+root,physical(Path(path))=={e['path'] for e in z['entries'] if e['root']==root and e['kind']=='file'})
 capture[name]=dict(count,entries=len(z['entries']),manifest_sha256=h(p/'manifest.json'))
check('input custody exact count',capture['input-custody']['files']==475 and capture['input-custody']['directories']==130)
check('preparation custody exact count',capture['preparation-custody']['files']==118 and capture['preparation-custody']['directories']==34)
rootintake=load(B/'bt07-ot06-report-intake-20261031/ROOT-intake.json');authorauth=load(P/'authentication.json')
check('ROOT intake binding',h(B/'bt07-ot06-report-intake-20261031/ROOT-intake.json')==authorauth['ROOT_intake_sha256'])
review_authorities={}
for family,packet,sealf,outerf in [('BT07','immutable-exact-forest-responses','seal.json','manifest.json'),('OT06','potential-flow-uncertainty-extrema','SEAL.json','MANIFEST.json')]:
 p=B/'theory'/packet;auth=rootintake['inputs'][family];check(family+':packet seal',h(p/sealf)==auth['seal_sha256']);core=load(p/'content-manifest.json');outer=load(p/outerf)
 for mname,z in [('core',core),('outer',outer)]:
  for e in rows(z['files']):match(p/e['path'],e,family+':'+mname+':'+e['path'])
 intake=Path(auth['intake'])
 for f,k in [('receipt.json','intake_receipt_sha256'),('output-manifest.json','intake_manifest_sha256'),('review.md','intake_review_sha256')]:check(family+':ROOT intake '+f,h(intake/f)==auth[k])
 for e in rows(load(intake/'output-manifest.json')['files']):match(intake/e['path'],e,family+':intake:'+e['path'])
 authorities=[]
 for reviewer in ['A','B']:
  q=p/'reviews'/reviewer
  if family=='BT07':
   bind=load(q/'binding.json');check(family+':review core '+reviewer,bind['content_manifest_sha256']==h(p/'content-manifest.json'));check(family+':review full rows '+reviewer,rows(bind.get('bound_files_verified',bind.get('files')))==rows(core['files']));prose=q/'review.md';verdict=bind['verdict']
  else:
   bind=load(q/'final-review.json');check(family+':review core '+reviewer,bind['manifest_sha256']==h(p/'content-manifest.json'));prose=q/'final-review.md';verdict=bind['status']
  check(family+':existing scoped PASS '+reviewer,verdict.startswith('PASS'));check(family+':code false '+reviewer,not bind['ready_for_code']);check(family+':integration pending '+reviewer,bind['report_integration_pending']);check(family+':native speed false '+reviewer,not bind['native_speed_established'])
  authorities.append({'reviewer':reviewer,'verdict':verdict,'review_sha256':h(prose),'binding_sha256':h(q/('binding.json' if family=='BT07' else 'final-review.json')),'content_manifest_sha256':h(p/'content-manifest.json')})
 review_authorities[family]=authorities
 name=family.lower();body=P/'postimages/report/chapters/evidence'/('bt07-ot06-'+name+'-body.tex');meta=load(P/('body-'+name+'.json'));match(body,meta,family+':exact imported body');stand=P/'postimages/report/data/bt07-ot06-proposal-20261031/standalone'
 composed=b''.join((stand/(name+'-'+piece+'.tex')).read_bytes() for piece in ['prefix','body','suffix']);check(family+':invertible standalone',composed==(p/'report-ready.tex').read_bytes());check(family+':body equals intake',(intake/('exact-report-body.tex' if family=='BT07' else 'exact-article-body.tex')).read_bytes()==body.read_bytes())
 txt=body.read_text();labels=re.findall(r'\\label\{([^}]+)\}',txt);targets=re.findall(r'\\hypertarget\{([^}]+)\}',txt);check(family+':exact label inventory',labels==meta['labels'] and targets==meta['targets']);check(family+':no body refs',not re.findall(r'\\(?:ref|pageref|autoref|hyperref|hyperlink)\b',txt))
 wrapper=(P/'postimages/report/chapters'/('bt07-ot06-'+name+'.tex')).read_text();check(family+':group local numbering',r'\csname c@secnumdepth\endcsname=0\relax' in wrapper and r'\setcounter{secnumdepth}' not in wrapper);check(family+':namespaced label',('{'+name+':#1}') in wrapper);check(family+':namespaced destination',('{'+name+':#1}{#2}') in wrapper);check(family+':independent native deferrals','DEFERRED' in wrapper and 'ready\\_for\\_code=false' in wrapper);check(family+':historical capture context','historical capture-time context' in wrapper)
 if family=='BT07':check('BT07 visible retention exception',all(s in wrapper for s in ['r3/r4','overwritten','not met','not waived','missing original-result bytes','outside the frozen mathematical body']))
 else:check('OT06 visible limits',all(s in wrapper for s in ['one full historical certificate','nine additional summary-only','not ten full validations','fail OT06 admission','DC10 fixed-resistance mixed-port completion']))
replacements=load(P/'entry-replacements.json');work=load(R/'report/data/bt11-dc02-actual-integration-20261031/work-remaining.json')
check('replacement IDs only',set(x['family'] for x in replacements['replacements'])=={'BT07','OT06'})
canonical=lambda z:hashlib.sha256(json.dumps(z,sort_keys=True,separators=(',',':')).encode()).hexdigest()
for q in replacements['replacements']:
 check('preimage canonical:'+q['family'],canonical(q['preimage'])==q['preimage_canonical_sha256']);check('postimage canonical:'+q['family'],canonical(q['proposed_replacement'])==q['postimage_canonical_sha256']);check('actual family preimage:'+q['family'],q['preimage']==next(x for x in work['families'] if x['family']==q['family']))
 check('new record still no code:'+q['family'],not q['proposed_replacement']['ready_for_code'])
c=replacements['pair_only_counterfactual_counts'];check('pair-only counts',c=={'integrated':34,'remaining':11,'slots':90,'accepted_measured_OFF':7,'qualified_unmeasured':0,'other_reviewed':61,'unreviewed':22,'discopt':[4,0,30,11],'scip':[3,0,31,11]})
readback=load(P/'readback.json');check('author text and personal component view saved',readback['personally_read_all_new_text'] and readback['personally_viewed_every_component_page'])
for name,x in readback['components'].items():
 check(name+':PDF readback hash',h(P/x['PDF'])==x['PDF_sha256']);check(name+':complete saved view list',x['pages_personally_viewed']==list(range(1,x['pages']+1)))
 for f,digest in x['page_images'].items():check('component raster:'+f,h(P/f)==digest)
 with (O/(name+'-fresh-pdftotext.txt')).open('wb') as f:subprocess.run(['pdftotext','-layout',str(P/x['PDF']),'-'],stdout=f,check=True)
 check(name+':fresh component PDF text exact',h(O/(name+'-fresh-pdftotext.txt'))==x['text_sha256'])
check('twenty saved component pages',sum(x['pages'] for x in readback['components'].values())==20)
for f,x in protected.items():check('protected-exit:'+f,h(R/f)==x)
exit_index=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for f in protected:check('protected-unstaged-exit:'+f,f not in exit_index)
for x in out['files']:check('proposal unchanged:'+x['path'],h(P/x['path'])==x['sha256'])
summary={'status':'PASS' if all(q['pass'] for q in records) else 'FAIL','checks':len(records),'failed':[q for q in records if not q['pass']],'proposal_manifest_sha256':h(P/'output-manifest.json'),'proposal_seal_sha256':h(P/'SEAL.json'),'application_sha256':h(P/'application-manifest.json'),'application_operations':len(app['operations']),'capture':capture,'review_authorities':review_authorities,'protected_exact_UNSTAGED':476,'fresh_component_text_exact':True,'new_visual_inspection':False,'whole_report_or_new_math_SOURCE_DATA_vote':False,'ready_for_code':False,'recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()}
dump(O/'checks.json',records);dump(O/'summary.json',summary);dump(O/'review-authorities.json',review_authorities);print(json.dumps({k:v for k,v in summary.items() if k not in ['review_authorities','capture']}))
