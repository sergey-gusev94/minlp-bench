from pathlib import Path
import os, sys, json, hashlib, subprocess, re, collections, difflib
from urllib.parse import urlparse, unquote
from pypdf import PdfReader
F=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
P=F/'delegated/publish-tooling-ninth-and-two-evidence-reports/output'
Q=F/'delegated/quadratic-path-cuts-accepted-private-report'
R=Path('/home/sgusev/worktrees/minlp-campaign-report'); H=Path('/home/sgusev/repo/minlp-bench')
O=Path(__file__).parent; D=R/'report/data/scip-quadratic-path-cuts-b4-accepted-41281921456'
ENV={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}; ENV.update(PYTHONDONTWRITEBYTECODE='1',GIT_OPTIONAL_LOCKS='0')
inputs={}; results={}; objections=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'sha256':sha(b),'bytes':len(b)};return b
def txt(p):return read(p).decode()
def load(p):return json.loads(read(p))
def out(n,v):
 with (O/n).open('x') as h:json.dump(v,h,indent=2);h.write('\n')
def check(ok,msg):
 if not ok:objections.append(msg)
 return bool(ok)
def cmd(name,args,cwd=R):
 p=subprocess.run(args,cwd=cwd,env=ENV,capture_output=True)
 out(name+'.command.json',{'args':args,'cwd':str(cwd),'exit_code':p.returncode,'GIT_environment':'all inherited GIT_* removed; GIT_OPTIONAL_LOCKS=0'})
 for suffix,b in [('stdout',p.stdout),('stderr',p.stderr)]:
  with (O/(name+'.'+suffix)).open('xb') as h:h.write(b)
 return p

def exact(p,d,regular=False):
 p=Path(p);b=read(p)
 return check((not regular or not p.is_symlink()) and sha(b)==d['sha256'] and len(b)==d['bytes'],'input identity: '+str(p))
def manifest(p):
 v=load(p);fs=v['files'];fs=fs.items() if isinstance(fs,dict) else ((x['path'],x) for x in fs)
 n=0
 for k,d in fs: exact(Path(k) if Path(k).is_absolute() else p.parent/k,d,True);n+=1
 return n

def git(name,args,cwd=R):
 p=cmd(name,['git',*args],cwd);check(p.returncode==0,'git failure '+name);return p.stdout

# Bound authority and the complete data-only proposal, not executable imports.
for p,h in [(P.parent/'TASK.md','dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'),(F/'ROOT-next-publication-and-intake-20261101/COMMON.md','6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'),(F/'ROOT-two-accepted-evidence-report-application-adoption.json','b49969a00ab27bad5089c723c18503fadb9b17ff6a3447754397c30938ed1a29'),(Q/'MANIFEST.json','74f25b009e8a7dde945b1d345c2ccea5b22582fff46d5d3126d6b1734b6ff279')]:
 check(sha(read(p))==h,'authority hash '+str(p))
for n in ['HANDOFF.txt','CURRENT-REVIEW.json','SEAL.json','SEAL.sha256','attempt-011-proposal-checks/APPLICATION-PLAN.txt','attempt-011-proposal-checks/RECOVERY.txt']:read(Q/n)
results['proposal_manifest_files']=manifest(Q/'MANIFEST.json')
results['R_head']=git('R-head',['rev-parse','HEAD']).decode().strip()
check(results['R_head']=='a6ac3862c5f49be55f43fe6171245042370431d4','R HEAD differs')
readback=load(P/'commands/ninth-readback/stdout')
check(readback['state']=='MERGED' and readback['mergeCommit']['oid']==results['R_head'] and readback['url'].endswith('/24'),'ninth must merge first')
results['ninth_merged_receipt']=readback
head_paths=set(git('R-head-paths',['ls-tree','-r','--name-only','HEAD']).decode().splitlines())
protected=load(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))
protected_bad=[]
for n,h in protected['files'].items():
 if sha(read(R/n))!=h:protected_bad.append(n)
staged=set(git('R-staged',['diff','--cached','--name-only','-z']).decode().split('\0'))-{''}
check(len(protected['files'])==476 and not protected_bad and not staged.intersection(protected['files']),'protected originals or staging changed')
results['protected']={'count':len(protected['files']),'mismatches':protected_bad,'staged_intersection':sorted(staged.intersection(protected['files']))}
results['H_head']=git('H-head',['rev-parse','HEAD'],H).decode().strip()
results['H_status']=git('H-status',['status','--porcelain=v1','--untracked-files=all'],H).decode()
check(results['H_head']=='255831890a6a446257916e8f9e2df039976a9456' and not results['H_status'],'H not pinned and clean')

payload=load(Q/'attempt-011-proposal-checks/CREATE-ONLY-PAYLOAD.json')
prepared=load(P/'path-application-01/prepared.json');applied=load(P/'path-application-01/applied.json');owned=load(P/'path-owned.json')
expected={x['destination']:dict(path=x['source'],sha256=x['sha256'],bytes=x['bytes']) for x in payload['mapped_original_files']}
qm=load(Q/'MANIFEST.json')['files']
for n in [*qm,'MANIFEST.json','SEAL.json','SEAL.sha256']:
 b=read(Q/n); expected[str((D/'proposal'/n).relative_to(R))]=dict(path=str(Q/n),sha256=sha(b),bytes=len(b))
check(set(expected)==set(prepared)==set(applied),'payload/prepared/applied membership differs')
for n,e in prepared.items():
 check(e=={'before':None,'after':expected[n]},'guarded exact create mapping '+n)
 for p in [R/n,P/'path-application-01/postimages'/n]:exact(p,e['after'],True)
 check(applied[n]==e['after']['sha256'],'applied digest '+n)
 check(n not in head_paths,'create destination existed at HEAD '+n)
 for p in [(R/n),*(R/n).parents]:check(not p.is_symlink(),'symlink in destination '+str(p))
 check('..' not in Path(n).parts and not Path(n).is_absolute(),'path escape '+n)
check(not set(prepared).intersection(protected['files']),'protected create collision')
expected_owned=set(prepared)|{'report/main.tex',str((D/'current-integration-advice.tex').relative_to(R)),'report/chapters/evidence/scip-quadratic-path-cuts-b4-accepted-41281921456.tex'}|{str(x.relative_to(R)) for x in (R/'report/data/path-publication-20261101').iterdir() if x.is_file()}
check(set(owned)==expected_owned and len(owned)==len(set(owned)),'owned paths mismatch')
for n in owned:
 read(R/n)
 for p in [(R/n),*(R/n).parents]:check(not p.is_symlink(),'owned symlink '+str(p))
check(not (set(owned)-{'report/main.tex'}).intersection(head_paths),'new owned paths already at HEAD')
results['application']={'payload_files':len(prepared),'owned_files':len(owned),'all_exact':True,'create_only_all_absent_at_HEAD':True,'no_symlink_or_path_escape':True}
for n in ['admin.py','reports.py','topics.py']:read(P/n) # Retained programs read solely as DATA.

# All external input identities, allowing recorded historical-main binding only.
external=load(Q/'attempt-002-input-audit/INPUT-MANIFEST.json');ext_bad=[];ext_links=[]
for n,d in external.items():
 p=Path(n);b=read(p)
 if p.is_symlink():ext_links.append({'path':n,'link':os.readlink(p),'resolved':str(p.resolve()),'sha256':sha(b)})
 if sha(b)!=d['sha256'] or len(b)!=d['bytes']:ext_bad.append({'path':n,'expected':d,'actual':inputs[n]})
results['external_inputs']={'count':len(external),'mismatches':ext_bad,'existing_read_only_symlink_dependencies':ext_links}
# Historical main input is expected to resolve through an exact frozen copy; do not replace current main.
if ext_bad:
 for e in ext_bad:
  matches=[n for n,d in inputs.items() if d==e['expected']]
  e['matching_retained_paths']=matches
  check(e['path']==str(R/'report/main.tex') and bool(matches),'external immutable mismatch '+e['path'])
for n,d in load(Q/'attempt-002-input-audit/frozen-bodies.json').items():exact(n,d,True)
results['frozen_bodies']=7
for n in ['reviews/A/review.md','reviews/B/attempt-008-review/review.md']:
 read(D/n)

# Fresh recursive expansion, with comments excluded and every expansion counted.
def clean(t):return '\n'.join(re.split(r'(?<!\\)%',x,maxsplit=1)[0] for x in t.splitlines())
def graph(main):
 paths=[];labels=collections.defaultdict(list);refs=set()
 def walk(p,stack=()):
  check(p not in stack,'input cycle '+str(p))
  check(p.resolve().is_relative_to((R/'report').resolve()),'input escape '+str(p))
  for s in [p,*p.parents]:check(not s.is_symlink(),'input symlink '+str(s))
  t=clean(main if p==R/'report/main.tex' else txt(p));name=str(p.relative_to(R));paths.append(name)
  for label in re.findall(r'\\label\s*\{([^}]+)\}',t):labels[label].append(name)
  refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}',t))
  refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]',t))
  for n in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',t):
   q=R/'report'/n
   if not q.suffix:q=q.with_suffix('.tex')
   walk(q,(*stack,p))
 walk(R/'report/main.tex')
 return {'paths':paths,'labels':dict(labels),'duplicates':{k:v for k,v in labels.items() if len(v)>1},'undefined':sorted(refs-labels.keys())}
before=txt(P/'path-semantic-01/main-before.tex');after=txt(P/'path-semantic-01/main-after.tex');current=txt(R/'report/main.tex')
check(after==current,'main no longer equals reviewed semantic after')
head_main=git('R-main-HEAD',['show','HEAD:report/main.tex']).decode();check(before==head_main,'semantic preimage differs from HEAD')
anchor='\\include{topics/quadratic-path-cuts}';wrapper_name='chapters/evidence/scip-quadratic-path-cuts-b4-accepted-41281921456'
insert='\n\\clearpage\n\\input{'+wrapper_name+'}\n\\clearpage'
check(clean(before).count(anchor)==1 and before.replace(anchor,anchor+insert,1)==after,'main delta is not exact authorized insertion')
check(re.search(re.escape(anchor)+r'\s*\\clearpage\s*\\input\{'+re.escape(wrapper_name)+r'\}\s*\\clearpage\s*\\include\{topics/onehot-transport-floor\}',clean(current)) is not None,'anchor or next topic order')
gb=graph(before);ga=graph(after)
for n,g in [('before',gb),('after',ga)]:
 saved=load(P/f'path-semantic-01/graph-{n}.json');check(all(g[k]==saved[k] for k in saved),'saved graph differs '+n)
check(gb['labels']==ga['labels'] and gb['duplicates']==ga['duplicates'] and len(ga['duplicates'])==7,'affected labels or inherited duplicate groups changed')
sg=load(Q/'attempt-011-proposal-checks/SEMANTIC-GUARDS.json')
for lab in sg['preserve_existing_labels']:check(len(ga['labels'].get(lab,[]))==1,'affected label not unique '+lab)
added=list((collections.Counter(ga['paths'])-collections.Counter(gb['paths'])).elements())
check(set(added)=={'report/'+wrapper_name+'.tex',str((D/'current-integration-advice.tex').relative_to(R))} and len(added)==2,'unexpected graph additions')
check(collections.Counter(gb['paths'])-collections.Counter(ga['paths'])=={},'existing graph inputs removed')
check(all(not n.startswith(str(D.relative_to(R))+'/') or n==str((D/'current-integration-advice.tex').relative_to(R)) for n in ga['paths']),'stored original source input twice')
pre=current.split('\\begin{document}')[0];pv=txt(P/'path-integration-preview-01/wrapper.tex')
check(sha(pre.encode())==sg['preamble']['sha256'] and pv.split('\\begin{document}')[0]==pre,'actual preview preamble mismatch')
exact(R/'report/preamble/ot05-calibration.tex',sg['preamble_calibration'],True)
wrapper=txt(R/('report/'+wrapper_name+'.tex'));advice=txt(D/'current-integration-advice.tex')
check(wrapper=='\\begingroup\n\\pagestyle{empty}\n\\input{data/'+D.name+'/current-integration-advice.tex}\n\\clearpage\n\\includepdf[pages=-,noautoscale=true,pagecommand={}]{data/'+D.name+'/intake/attempt-013-report-build/chapter.pdf}\n\\endgroup\n','wrapper changed order/pagestyle/noautoscale')
with (O/'main-diff.txt').open('x') as h:h.writelines(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='main-before',tofile='main-after'))
results['semantic']={'preamble_sha256':sha(pre.encode()),'preamble_exact':True,'added_expansions':added,'affected_labels':sg['preserve_existing_labels'],'duplicates_inherited_real_failures':ga['duplicates'],'undefined_before':gb['undefined'],'undefined_after':ga['undefined'],'original_graph_retained':True}
out('active-graph.json',ga)

# Reused current loader outcome and unchanged actual metadata/pins.
loader=load(P/'commands/ninth-real-loader/stdout')
counts=[len(loader['matrix']),len(loader['ledger']),len(loader['current_sources']),loader['baseline_events']]
check(counts==[78,91,51,2],'loader counts')
changed=git('R-tracked-diff',['diff','--name-only','HEAD','-z']).decode().split('\0')
check(set(changed)-{''}-set(protected['files'])=={'report/main.tex'},'unexpected tracked modifications')
check(not any(n.startswith(('report/data/source-history/','report/tools/')) or n=='report/decisions.csv' for n in owned),'report-only scope includes source history/pins')
results['counts_pins']={'counts':counts,'prior_actual_loader_reused':True,'tracked_nonprotected_diff':['report/main.tex'],'no_new_metadata_authority':True}
for n in ['INDEX.md','status.json','ROOT-two-accepted-evidence-report-application-adoption.json','ROOT-quadratic-path-cuts-decision.json','ROOT-grid-receipt-retention-disposition.json','ROOT-final-six-test-and-retention-disposition.json']:read(R/'report/data/path-publication-20261101'/n)
for n in ['ROOT-two-accepted-evidence-report-application-adoption.json','ROOT-grid-receipt-retention-disposition.json','ROOT-final-six-test-and-retention-disposition.json']:
 check(read(R/'report/data/path-publication-20261101'/n)==read(F/n),'publication authority changed '+n)
decision=load(F/'ROOT-path-potts-DATA-decisions/ROOT-quadratic-path-cuts-decision.json')
check(read(R/'report/data/path-publication-20261101/ROOT-quadratic-path-cuts-decision.json')==read(F/'ROOT-path-potts-DATA-decisions/ROOT-quadratic-path-cuts-decision.json'),'decision copy changed')
results['ROOT_science_reused']=decision
idx=txt(R/'report/data/path-publication-20261101/INDEX.md');links=[]
for href in re.findall(r'\]\(([^)]+)\)',idx):
 target=(R/'report/data/path-publication-20261101'/unquote(href)).resolve();check(target.exists() and target.is_relative_to(R),'index broken link '+href);links.append({'href':href,'target':str(target),'exists':target.exists()})
results['index_links']=links
for s in ['Canonical admission remains pending','OFF, no override','All 93 adverse quality names remain','radar-2000-10-a-6_lat_7','There are no finish gains or losses','20645 to missing','strict original retention is not claimed or waived']:
 check(s in advice,'missing advice contract '+s)
check('\\includepdf' not in advice and '\\label' not in advice,'advice should be live unlabeled text')
results['scientific_scope']='No recalculation; complete SOURCE/DATA/math and original ten-page visual coverage reused.'

# PDF data readers and a new exact-current-source LaTeX check in owned output only.
preview=P/'path-integration-preview-01/wrapper.pdf';original=D/'intake/attempt-013-report-build/chapter.pdf'
read(preview);read(original);a=PdfReader(preview);b=PdfReader(original)
check(len(a.pages)==12 and len(b.pages)==10,'PDF page count')
check(sha(read(original))=='0f737a494f25ffff2a38e77936ca1722e4c12473834e76ce035a9ee9fe570298','original standalone digest')
with (O/'all-preview-pages.txt').open('x') as h:
 for i,page in enumerate(a.pages):h.write(f'\n=== PAGE {i+1} ===\n'+page.extract_text()+'\n')
geometry=[]
def box(p):return {'media':list(map(float,p.mediabox)),'crop':list(map(float,p.cropbox)),'rotation':p.get('/Rotate',0),'unit':p.get('/UserUnit',1)}
for i,page in enumerate(a.pages):
 d=box(page);geometry.append(d);check(d['rotation']==0 and d['unit']==1 and abs(d['media'][2]-595.276)<.01 and abs(d['media'][3]-841.89)<.01,'non-native A4 page '+str(i+1))
 if i>=2:
  src=b.pages[i-2];check(box(src)==d,'original geometry '+str(i-1))
  check(page.extract_text()==src.extract_text(),'original text/order '+str(i-1))
  check(not page.get('/Annots'),'imported original annotations unexpectedly retained')
# Parse placement operators; each imported original is a form and must have unit scale.
placements=[]
for i,page in enumerate(a.pages[2:],3):
 ops=page.get_contents().operations; matrices=[]; forms=[]
 for args,op in ops:
  if op==b'cm':matrices.append([float(x) for x in args])
  if op==b'Do':
   form=page['/Resources']['/XObject'][args[0]].get_object();forms.append({'name':str(args[0]),'subtype':str(form.get('/Subtype')),'bbox':list(map(float,form.get('/BBox',[]))),'matrix':list(map(float,form.get('/Matrix',[1,0,0,1,0,0])))})
 check(len(forms)==1 and forms[0]['subtype']=='/Form','expected one original form on page '+str(i))
 check(all(m[:4]==[1.,0.,0.,1.] for m in matrices),'scaled imported form '+str(i))
 check(forms[0]['matrix'][:4]==[1.,0.,0.,1.],'form matrix scale '+str(i))
 placements.append({'page':i,'placement_matrices':matrices,'forms':forms})
results['pdf']={'preview_pages':12,'original_pages':10,'page_geometry':geometry,'placements':placements,'original_order_text_geometry_exact':True,'original_annotations_intentionally_not_imported':True}
# Check every URI in current pages maps to an installed candidate; no remote request.
ann=[]
for i,page in enumerate(a.pages[:2],1):
 for ref in page.get('/Annots',[]):
  x=ref.get_object();action=x.get('/A',{});uri=action.get('/URI')
  if uri:
   u=urlparse(str(uri));segments=u.path.split('/');target=R/('/'.join(segments[5:])) if len(segments)>5 and segments[3] in ['blob','tree'] else None
   check(u.netloc=='github.com' and target is not None and target.exists(),'current PDF URI target '+str(uri));ann.append({'page':i,'uri':str(uri),'local_target':str(target),'rect':list(map(float,x['/Rect']))})
expected_uris=re.findall(r'\\href\{([^}]+)\}',advice)
check(set(x['uri'] for x in ann)==set(expected_uris) and len(expected_uris)==4,'live current evidence link annotations missing')
standalone=[]
for i,page in enumerate(b.pages,1):
 for ref in page.get('/Annots',[]):
  x=ref.get_object();act=x.get('/A',{});u=act.get('/URI')
  if u:
   target=(original.parent/unquote(str(u))).resolve();check(target.exists(),'standalone relative evidence target '+str(u));standalone.append({'page':i,'URI':str(u),'target':str(target)})
results['pdf_links']={'current_links':ann,'original_standalone_links':standalone,'network_validation':'none; local candidate path identity checked before publication'}

build=O/'fresh-build-01';build.mkdir();(build/'wrapper.tex').write_bytes(read(P/'path-integration-preview-01/wrapper.tex'))
r=cmd('fresh-latex',['pdflatex','-interaction=nonstopmode','-halt-on-error','-recorder','-output-directory',str(build),str(build/'wrapper.tex')],R/'report');check(r.returncode==0,'fresh exact-source preview compilation')
if r.returncode==0:
 fresh=PdfReader(build/'wrapper.pdf');check(len(fresh.pages)==12,'fresh exact-source preview page count')
 check([p.extract_text() for p in fresh.pages]==[p.extract_text() for p in a.pages],'fresh current-source text changed from reviewed preview')
 fls=(build/'wrapper.fls').read_text();check(str(D/'current-integration-advice.tex').removeprefix(str(R/'report')+'/') in fls,'live advice absent from build recorder')
 results['fresh_build']={'exit_code':0,'pages':len(fresh.pages),'all_pages_text_equal_to_parent_preview':True,'recorder_retained':True}
for i in [1,2]:
 render=cmd('render-'+str(i),['pdftoppm','-f',str(i),'-l',str(i),'-r','110','-singlefile','-png',str(preview),str(O/f'page-{i:02d}')]);check(render.returncode==0,'render page '+str(i))
results['objections']=objections
out('audit-results.json',results);out('input-bindings.json',inputs)
print(json.dumps({'objections':objections,'proposal_files':results['proposal_manifest_files'],'payload':len(prepared),'owned':len(owned),'external':len(external),'external_mismatches':ext_bad,'pages':12,'inputs':len(inputs)},indent=2))
