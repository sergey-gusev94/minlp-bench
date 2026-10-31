from pathlib import Path,PurePosixPath
import json,hashlib,subprocess,os,stat,re,io,tarfile,collections,difflib
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'report-im09-ot03-proposal-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=B/'im09-ot03-root-preflight-20261031/independent'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
def protect(tag):
 staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x}
 for f,x in prot.items():ck(tag+' protected '+f,h(R/f)==x and f not in staged)
protect('entry');dump(O/'protected-entry.json',{'count':len(prot),'exact_UNSTAGED':True})
ready=json.loads((P/'ready.json').read_text());seal=json.loads((P/'SEAL.json').read_text());m=json.loads((P/'MANIFEST.json').read_text())
ck('seal exact',h(P/'SEAL.json')=='5267f59bae760eea80254283d0e0fa0a135e99fa25274369ff69a8b7b744aaee'==ready['seal_sha256'])
ck('outer exact',h(P/'MANIFEST.json')==seal['manifest_sha256']==ready['manifest_sha256'])
for row in m['files']:
 p=P/row['path'];ck('outer '+row['path'],p.is_file() and p.stat().st_size==row['bytes'] and h(p)==row['sha256'])
for directory in m['directories']:ck('outer directory '+directory,(P/directory).is_dir())
for row in m['symlinks']:ck('outer symlink '+row['path'],(P/row['path']).is_symlink() and os.readlink(P/row['path'])==row['target'])
actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file() and not p.is_symlink() and not p.is_relative_to(P/'recovery')}
expected={x['path'] for x in m['files']}|{'MANIFEST.json','SEAL.json','ready.json'};ck('outer complete closure',actual==expected)
a=json.loads((P/'application-manifest.json').read_text());ck('application seal',h(P/'application-manifest.json')==seal['application_manifest_sha256'])
base=a['base_head'];base_main=subprocess.check_output(['git','-C',str(R),'show',base+':report/main.tex']);current_main=(R/'report/main.tex').read_bytes();proposed_main=(P/'proposed/report/main.tex').read_bytes()
ck('base main exact',hashlib.sha256(base_main).hexdigest()==a['main_preimage_sha256']==h(P/'preimages/report/main.tex'))
ck('current known HEAD',subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()=='8457cd50bb500ff00d8816a3776e66fd4ca540c1')
adds=b'\\include{chapters/im09-affine-norm-cycle-shortcut}\n\\include{chapters/ot03-regional-augmented-lagrangian-floors}\n'
ck('exact two include proposal',proposed_main==base_main.replace(b'\\include{chapters/bt11-dc02-dc02}\n',b'\\include{chapters/bt11-dc02-dc02}\n'+adds))
ck('known main preimage conflict only requires composition',hashlib.sha256(current_main).hexdigest()!=a['main_preimage_sha256'] and b'\\include{chapters/bt07-ot06-bt07}' in current_main and b'\\include{chapters/bt07-ot06-ot06}' in current_main)
ck('single appendix',current_main.count(b'\\appendix')==1)
composed=current_main.replace(b'\\appendix',adds+b'\n\\appendix')
(O/'current-main-composition-proposal.tex').write_bytes(composed)
(O/'current-main-composition.diff').write_text(''.join(difflib.unified_diff(current_main.decode().splitlines(True),composed.decode().splitlines(True),fromfile='current/report/main.tex',tofile='private-composed/report/main.tex')))
ck('preamble still exact',h(R/'report/preamble/ot05-calibration.tex')==a['preamble_dependency_sha256']==h(P/'preimages/report/preamble/ot05-calibration.tex'))
for f in a['new_root_absence_guards']:ck('new root absent '+f,not (R/f).exists())
seen=set()
for op in a['operations']:
 t=op['target'];ck('unique target '+t,t not in seen);seen.add(t);src=P/op['source'];post=op['postimage'];ck('postimage '+t,src.stat().st_size==post['bytes'] and h(src)==post['sha256'] and src.stat().st_size<=32*1024*1024)
 if op['preimage']['kind']=='absent':ck('target absent '+t,not (R/t).exists())
 else:ck('only main guarded edit',t=='report/main.tex')
ck('4287 operations',len(a['operations'])==4287)
# Exact normalization and local helper contracts.
normal=json.loads((P/'body-normalization.json').read_text());bodyinfo=[]
for row in normal['bodies']:
 stem='im09-affine-norm-cycle-shortcut' if row['family']=='IM09' else 'ot03-regional-augmented-lagrangian-floors';q=P/'proposed/report/data'/stem;n=q/'normalization';body=(n/'body.tex').read_bytes();full=(q/'packet/report-ready.tex').read_bytes()
 ck('inverse article '+stem,(n/'prefix.tex').read_bytes()+body+(n/'suffix.tex').read_bytes()==full)
 ck('exact body '+stem,len(body)==row['body_bytes'] and hashlib.sha256(body).hexdigest()==row['body_sha256'])
 ck('exact full article '+stem,hashlib.sha256(full).hexdigest()==row['standalone_sha256'])
 text=body.decode();labels=re.findall(r'\\label\{([^}]*)\}',text);targets=re.findall(r'\\hypertarget\{([^}]*)\}',text);refs=re.findall(r'\\(?:ref|eqref|autoref|pageref)\{([^}]*)\}',text)
 if row['family']=='IM09':ck('IM09 fourteen local labels/anchors and no refs',len(labels)==len(targets)==14 and set(labels)==set(targets) and not refs)
 else:ck('OT03 no labels/refs',not labels and not refs)
 wrapper=(P/'proposed/report/chapters'/(stem+'.tex')).read_text();ck('local wrapper group '+stem,'\\begingroup' in wrapper and '\\endgroup' in wrapper)
 if row['family']=='IM09':ck('IM09 namespaces',r'\imnineOriginalLabel{im09:#1}' in wrapper and r'\imnineOriginalHypertarget{im09:#1}' in wrapper)
 else:ck('OT03 local helper aliases',all(x in wrapper for x in [r'\let\theorem\imotthreetheorem',r'\let\lemma\imotthreelemma',r'\let\proposition\imotthreeproposition',r'\def\R',r'\def\PH',r'\def\norm',r'\ifmmode\texttt{\detokenize{#1}}\else\nolinkurl{#1}\fi']))
 bodyinfo.append({'family':row['family'],'bytes':len(body),'sha256':hashlib.sha256(body).hexdigest(),'labels':labels,'targets':targets,'references':refs,'proposed_target':'report/data/'+stem+'/normalization/body.tex'})
# Existing same-final mathematical authorities and ROOT accepted intakes.
root=json.loads((P/'inputs/im09-ot03-report-intake-20261031/ROOT-intake.json').read_text());authorities=[]
for family,stem in [('IM09','im09-affine-norm-cycle-shortcut'),('OT03','ot03-regional-augmented-lagrangian-floors')]:
 q=P/'proposed/report/data'/stem;pk=q/'packet';ri=q/'ROOT-intake';binding=root['inputs'][family]
 ck('ROOT intake receipt '+family,h(ri/'receipt.json')==binding['receipt_sha256']);ck('ROOT intake manifest '+family,h(ri/'output-manifest.json')==binding['manifest_sha256'])
 if family=='IM09':
  ck('IM09 seal binding',h(pk/'SEAL.json')==binding['packet_seal_sha256']);core=json.loads((pk/'MANIFEST.json').read_text());outer=json.loads((pk/'SEAL.json').read_text());ck('IM09 final149content',h(pk/'MANIFEST.json')==outer['manifest_sha256']=='6a821b55570479dd1e69c9603c7c6706b50b69b2ef604318b035e4020c72af58' and len(core['files'])==149)
  for row in core['files']+outer['files']:ck('IM09 authority member '+row['path'],h(pk/row['path'])==row['sha256'] and (pk/row['path']).stat().st_size==row['bytes'])
  for reviewer in ['A','B']:
   rp=pk/('reviews/final-'+reviewer+'/review.md');s=rp.read_text();ck('IM09 final reviewer '+reviewer,'PASS' in s and outer['manifest_sha256'] in s);authorities.append({'family':family,'reviewer':reviewer,'review_sha256':h(rp),'content_manifest_sha256':outer['manifest_sha256']})
 else:
  ck('OT03 seal binding',h(pk/'seal.json')==binding['packet_seal_sha256']);outer=json.loads((pk/'seal.json').read_text());core=json.loads((pk/'core-sha256.json').read_text());ck('OT03 final15core',h(pk/'core-sha256.json')==outer['core_sha256']=='47d919c54abf1f4b3c940c85920534c696ffac855daf15f18dbc4a4ad6d4bf0b' and len(core['files'])==15)
  for row in core['files']:ck('OT03 core '+row['path'],h(pk/row['path'])==row['sha256'] and (pk/row['path']).stat().st_size==row['bytes'])
  for reviewer in ['A','B']:
   rp=pk/('reviews/'+reviewer+'/final-review.md');bp=pk/('reviews/'+reviewer+'/final-binding.json');br=json.loads(bp.read_text());ck('OT03 final reviewer '+reviewer,br['verdict']=='PASS' and (br['core_sha256'] if reviewer=='A' else br['core_manifest_sha256'])==outer['core_sha256'] and 'PASS' in rp.read_text());rows=br['reviewed_core_files'];ck('OT03 reviewer final core rows '+reviewer,rows==core['files']);authorities.append({'family':family,'reviewer':reviewer,'review_sha256':h(rp),'binding_sha256':h(bp),'core_manifest_sha256':outer['core_sha256']})
for row in json.loads((P/'proposed/report/data/im09-affine-norm-cycle-shortcut/context-originals/resolver.json').read_text()):
 q=P/'proposed/report'/row['included_path'];ck('external context original '+row['included_path'],q.stat().st_size==row['bytes'] and h(q)==row['sha256'])
# Planning remains unapplied; current2-family preimages unchanged and current counts compose to36/9.
old=json.loads((P/'preimages/report/data/bt11-dc02-actual-integration-20261031/work-remaining.json').read_text());plan=json.loads((P/'planning/families-snapshot-UNAPPLIED.json').read_text());replacements=json.loads((P/'planning/two-record-replacements-UNAPPLIED.json').read_text());current=json.loads((R/'report/data/bt07-ot06-actual-integration-20261031/work-remaining.json').read_text())
ck('plan45sameIDs',[x['family'] for x in old['families']]==[x['family'] for x in plan['families']] and len(plan['families'])==45)
ck('planother43 unchanged',[x for x in old['families'] if x['family'] not in ['IM09','OT03']]==[x for x in plan['families'] if x['family'] not in ['IM09','OT03']])
ck('outside plan fields unchanged',{k:v for k,v in old.items() if k!='families'}=={k:v for k,v in plan.items() if k!='families'})
for replacement in replacements:
 family=replacement['family'];ck('target preimage still same '+family,next(x for x in old['families'] if x['family']==family)==next(x for x in current['families'] if x['family']==family));ck('only proposed target changed '+family,next(x for x in plan['families'] if x['family']==family)==replacement)
counts=collections.Counter(x['full_report_theory_packet'] for x in current['families']);ck('current34remaining11',counts[True]==34 and counts[False]==11);ck('current same admissions',current['accepted_first_admissions']==old['accepted_first_admissions'] and len(current['accepted_first_admissions'])==7)
# Complete surviving source copies and existing saved recovery checked as data.
sinv=json.loads((P/'custody/source-inventory.json').read_text());prec=json.loads((P/'custody/preparation-inventory.json').read_text());source_count=collections.Counter();recovery_count=collections.Counter();atime_observations=collections.Counter()
for row in sinv['records']:
 q=P/row['included'];source_count[row['type']]+=1
 if row['type']=='file':ck('included source '+row['included'],q.stat().st_size==row['bytes'] and h(q)==row['sha256'])
 else:ck('included source directory '+row['included'],q.is_dir())
 ck('included source metadata '+row['included'],stat.S_IMODE(q.lstat().st_mode)==row['mode'] and q.lstat().st_mtime_ns==row['mtime_ns'] and q.lstat().st_uid==row['uid'] and q.lstat().st_gid==row['gid'])
for row in prec['records']:
 q=P/'recovery'/row['path'];s=q.lstat();recovery_count[row['type']]+=1;atime_observations[s.st_atime_ns==row['atime_ns']]+=1
 ck('saved recovery metadata '+row['path'],stat.S_IMODE(s.st_mode)==row['mode'] and s.st_mtime_ns==row['mtime_ns'] and s.st_uid==row['uid'] and s.st_gid==row['gid'])
 if row['type']=='file':ck('saved recovery bytes '+row['path'],q.stat().st_size==row['bytes'] and h(q)==row['sha256'])
 elif row['type']=='symlink':ck('saved recovery symlink '+row['path'],q.is_symlink() and os.readlink(q)==row['target'] and q.resolve().is_relative_to((P/'recovery').resolve()))
 else:ck('saved recovery directory '+row['path'],q.is_dir())
 if row['type']!='symlink':ck('saved recovery xattrs '+row['path'],{k:os.getxattr(q,k).hex() for k in os.listxattr(q)}==row['xattrs'])
ck('source4303files',source_count['file']==4303);ck('recovery4438files128dirs1symlink',recovery_count=={'file':4438,'directory':128,'symlink':1})
ck('known within-capture aliases none',not sinv['known_physical_alias_groups'] and not prec['known_physical_alias_groups'])
parts=json.loads((P/'custody/archive-index.json').read_text());stream=b''
for row in parts['parts']:
 q=P/row['path'];ck('archive chunk '+row['path'],q.stat().st_size==row['bytes']<=32*1024*1024 and h(q)==row['sha256']);stream+=q.read_bytes()
ck('archive ordered stream',len(stream)==parts['stream_bytes'] and hashlib.sha256(stream).hexdigest()==parts['stream_sha256'])
expected_tar={x['path']:x for x in prec['records']};seen_tar=set()
with tarfile.open(fileobj=io.BytesIO(stream),mode='r:gz') as tf:
 for member in tf:
  name=member.name;ck('safe archive path '+name,not PurePosixPath(name).is_absolute() and '..' not in PurePosixPath(name).parts and name in expected_tar and name not in seen_tar);seen_tar.add(name);x=expected_tar[name]
  ck('archive type/mode/owners '+name,(member.isfile() if x['type']=='file' else member.isdir() if x['type']=='directory' else member.issym()) and member.mode==x['mode'] and member.uid==x['uid'] and member.gid==x['gid'])
  if member.isfile():data=tf.extractfile(member).read();ck('archive member bytes '+name,len(data)==x['bytes'] and hashlib.sha256(data).hexdigest()==x['sha256'])
  elif member.issym():ck('archive symlink '+name,member.linkname==x['target'])
ck('complete archive closure',seen_tar==set(expected_tar))
# Fresh component text only; author already personally inspected all23pages.
subprocess.run(['pdftotext','-layout',str(P/'component/component.pdf'),str(O/'component-fresh-text.txt')],check=True)
visual=json.loads((P/'component/visual-receipt.json').read_text());ck('fresh component text exact',h(O/'component-fresh-text.txt')==visual['text_sha256']==h(P/'component/component.txt'));ck('component PDF/23page readback',h(P/'component/component.pdf')==visual['pdf_sha256'] and visual['personally_read_and_viewed_pages']==23 and len(visual['pages'])==23)
for row in visual['pages']:ck('author page render '+str(row['page']),h(P/'component'/row['image'])==row['sha256'] and row['pass'])
log=(P/'component/component.log').read_text();critical=[line for line in log.splitlines() if any(t in line for t in ['Overfull','Missing character','undefined','multiply defined','destination with the same identifier'])];ck('no critical final component diagnostics',not critical)
protect('exit');dump(O/'protected-exit.json',{'count':len(prot),'exact_UNSTAGED':True});dump(O/'checks.json',{'checks':checks,'total':len(checks),'all_pass':True});dump(O/'review-authorities.json',authorities);dump(O/'body-metadata.json',bodyinfo)
summary={'status':'PASS','checks':len(checks),'outer_members':len(m['files']),'application_operations':len(a['operations']),'source_custody_counts':dict(source_count),'recovery_counts':dict(recovery_count),'saved_recovery_atime_before_reads':{str(k):v for k,v in atime_observations.items()},'atime_fresh_equality_not_required_after_reads':True,'current_main_requires_composition':True,'composed_main_sha256':hashlib.sha256(composed).hexdigest(),'new_family_source_leaf_bindings_for_ROOT':bodyinfo,'component_pages_existing_author_visual_readback':23,'new_personal_visual_review':False,'new_mathematical_SOURCE_DATA_whole_report_native_vote':False,'ready_for_code':False,'protected_exact_UNSTAGED':476}
dump(O/'summary.json',summary);print(json.dumps(summary))
